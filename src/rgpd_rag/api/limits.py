"""Limits that keep a public server usable and its bill bounded.

- Requests per IP: questions per minute and per day, searches per minute (sliding windows).
- Questions at once: each one holds a worker thread for 10–70 s while the model answers.
- Tokens per day, across all users: the spending limit. Counted from the usage every model
  response reports (answers, pre-checks and agent steps), so no prices are hard-coded.

Everything lives in memory, for one process, which is enough for a single server. Several
processes or machines would need a shared store (Redis, for example).
"""

from __future__ import annotations

import threading
import time
from collections import deque
from collections.abc import Callable
from datetime import UTC, date, datetime, timedelta

from rgpd_rag.config import Settings

# What the user sees. Formal "usted", like the rest of the web UI.
TOO_MANY_QUESTIONS = "Ha hecho demasiadas preguntas en poco tiempo. Inténtelo de nuevo más tarde."
TOO_MANY_SEARCHES = "Ha hecho demasiadas búsquedas en poco tiempo. Inténtelo de nuevo en un minuto."
BUSY = "Hay muchas consultas en curso. Inténtelo de nuevo en unos segundos."
BUDGET_SPENT = "El servicio ha alcanzado su límite de uso de hoy. Inténtelo de nuevo mañana."
BUSY_RETRY_SECONDS = 10


class Refused(Exception):
    """A request turned away by a limit: HTTP status, message for the user, seconds to wait."""

    def __init__(self, status: int, detail: str, retry_after: float):
        super().__init__(detail)
        self.status = status
        self.detail = detail
        self.retry_after = max(1, round(retry_after))


class SlidingWindow:
    """At most `limit` events per key in the last `seconds`. A limit of 0 allows everything.

    Not thread-safe on its own: `RateLimiter` holds the lock.
    """

    MAX_KEYS = 100_000  # bounded memory: a flood of addresses can't make it grow for ever

    def __init__(self, limit: int, seconds: float):
        self.limit = limit
        self.seconds = seconds
        self._events: dict[str, deque[float]] = {}

    def wait(self, key: str, now: float) -> float:
        """Seconds until `key` may have another event; 0 if it may now."""
        if self.limit <= 0:
            return 0
        events = self._events.get(key)
        if not events:
            return 0
        while events and events[0] <= now - self.seconds:
            events.popleft()
        if len(events) < self.limit:
            return 0
        return events[0] + self.seconds - now

    def record(self, key: str, now: float) -> None:
        if self.limit <= 0:
            return
        if key not in self._events and len(self._events) >= self.MAX_KEYS:
            self._forget_idle(now)
        self._events.setdefault(key, deque()).append(now)

    def _forget_idle(self, now: float) -> None:
        idle = [k for k, ev in self._events.items() if not ev or ev[-1] <= now - self.seconds]
        for k in idle:
            del self._events[k]
        if len(self._events) >= self.MAX_KEYS:  # all of them active: drop the quietest one
            del self._events[min(self._events, key=lambda k: self._events[k][-1])]


class RateLimiter:
    """Several windows for the same key (per minute and per day): all must allow the event."""

    def __init__(self, windows: list[SlidingWindow], clock: Callable[[], float] = time.monotonic):
        self.windows = windows
        self.clock = clock
        self._lock = threading.Lock()

    def wait(self, key: str) -> float:
        with self._lock:
            now = self.clock()
            return max((w.wait(key, now) for w in self.windows), default=0)

    def record(self, key: str) -> None:
        with self._lock:
            now = self.clock()
            for w in self.windows:
                w.record(key, now)


class DailyBudget:
    """Model tokens (input + output) allowed per day, all users together. 0 = no limit.

    The count starts again at midnight UTC. A question already running when the budget runs out
    still finishes, so a day can end slightly over.
    """

    def __init__(self, tokens: int, now: Callable[[], datetime] = lambda: datetime.now(UTC)):
        self.tokens = tokens
        self.now = now
        self._day: date | None = None
        self._used = 0
        self._lock = threading.Lock()

    def add(self, input_tokens: int, output_tokens: int) -> None:
        with self._lock:
            self._roll()
            self._used += max(0, input_tokens) + max(0, output_tokens)

    @property
    def used(self) -> int:
        with self._lock:
            self._roll()
            return self._used

    def wait(self) -> float:
        """Seconds until the next day if the budget is spent; 0 otherwise."""
        if self.tokens <= 0:
            return 0
        with self._lock:
            self._roll()
            if self._used < self.tokens:
                return 0
            now = self.now()
            midnight = datetime.combine(now.date() + timedelta(days=1), datetime.min.time(), UTC)
            return (midnight - now).total_seconds()

    def _roll(self) -> None:
        today = self.now().date()
        if today != self._day:
            self._day, self._used = today, 0


class QuestionGate:
    """Decides whether a question may start, and holds its slot until it ends.

    Checked in this order: the daily budget (503), the IP's rate (429), a free slot (503). A
    question turned away for being busy doesn't count towards the IP's limit.
    """

    def __init__(self, settings: Settings, clock: Callable[[], float] = time.monotonic):
        self.budget = DailyBudget(settings.daily_token_budget)
        self.rate = RateLimiter(
            [
                SlidingWindow(settings.questions_per_minute, 60),
                SlidingWindow(settings.questions_per_day, 24 * 3600),
            ],
            clock,
        )
        self.slots = threading.BoundedSemaphore(settings.max_concurrent_questions)

    def enter(self, ip: str) -> None:
        """Takes a slot for a question from `ip`, or raises `Refused`. Pair it with `leave()`."""
        if wait := self.budget.wait():
            raise Refused(503, BUDGET_SPENT, wait)
        if wait := self.rate.wait(ip):
            raise Refused(429, TOO_MANY_QUESTIONS, wait)
        if not self.slots.acquire(blocking=False):
            raise Refused(503, BUSY, BUSY_RETRY_SECONDS)
        self.rate.record(ip)

    def leave(self) -> None:
        self.slots.release()


def search_limiter(settings: Settings, clock: Callable[[], float] = time.monotonic) -> RateLimiter:
    return RateLimiter([SlidingWindow(settings.searches_per_minute, 60)], clock)
