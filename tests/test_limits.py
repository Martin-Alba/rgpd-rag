"""Limits of the public API: per-IP rates, questions at once and the daily token budget."""

from dataclasses import replace
from datetime import UTC, datetime

import pytest

from rgpd_rag.api.limits import (
    BUDGET_SPENT,
    BUSY,
    TOO_MANY_QUESTIONS,
    DailyBudget,
    QuestionGate,
    RateLimiter,
    Refused,
    SlidingWindow,
)
from rgpd_rag.config import get_settings


class Clock:
    def __init__(self):
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


def test_sliding_window_allows_the_limit_then_says_how_long_to_wait():
    clock = Clock()
    limiter = RateLimiter([SlidingWindow(2, 60)], clock)
    for _ in range(2):
        assert limiter.wait("1.2.3.4") == 0
        limiter.record("1.2.3.4")
    assert limiter.wait("1.2.3.4") == pytest.approx(60)
    assert limiter.wait("5.6.7.8") == 0  # per address
    clock.now += 30
    assert limiter.wait("1.2.3.4") == pytest.approx(30)
    clock.now += 30
    assert limiter.wait("1.2.3.4") == 0  # the oldest event left the window


def test_every_window_must_allow_the_event():
    clock = Clock()
    limiter = RateLimiter([SlidingWindow(5, 60), SlidingWindow(2, 3600)], clock)
    limiter.record("ip")
    clock.now += 61
    limiter.record("ip")
    clock.now += 61
    # The minute window is empty, but the hour already has 2.
    assert limiter.wait("ip") == pytest.approx(3600 - 122)


def test_a_limit_of_zero_is_no_limit():
    limiter = RateLimiter([SlidingWindow(0, 60)], Clock())
    for _ in range(100):
        limiter.record("ip")
    assert limiter.wait("ip") == 0


def test_memory_is_bounded_when_many_addresses_arrive(monkeypatch):
    monkeypatch.setattr(SlidingWindow, "MAX_KEYS", 3)
    clock = Clock()
    window = SlidingWindow(1, 60)
    for n in range(10):
        clock.now += 1
        window.record(f"10.0.0.{n}", clock.now)
    assert len(window._events) <= 3
    assert "10.0.0.9" in window._events  # the newest is kept


def test_daily_budget_counts_tokens_and_starts_again_at_midnight_utc():
    now = datetime(2026, 12, 16, 23, 0, tzinfo=UTC)
    budget = DailyBudget(1000, now=lambda: now)
    budget.add(600, 300)
    assert budget.wait() == 0
    budget.add(80, 20)
    assert budget.used == 1000
    assert budget.wait() == pytest.approx(3600)  # until 00:00 UTC
    now = datetime(2026, 12, 17, 0, 0, 1, tzinfo=UTC)
    assert budget.used == 0 and budget.wait() == 0


def test_daily_budget_of_zero_never_runs_out():
    budget = DailyBudget(0)
    budget.add(10**9, 10**9)
    assert budget.wait() == 0


def _gate(**limits) -> QuestionGate:
    return QuestionGate(replace(get_settings(), **limits), Clock())


def test_gate_refuses_when_the_budget_is_spent():
    gate = _gate(daily_token_budget=10)
    gate.budget.add(10, 0)
    with pytest.raises(Refused) as e:
        gate.enter("ip")
    assert (e.value.status, e.value.detail) == (503, BUDGET_SPENT)
    assert e.value.retry_after >= 1


def test_gate_refuses_an_address_over_its_rate():
    gate = _gate(questions_per_minute=2, max_concurrent_questions=10)
    for _ in range(2):
        gate.enter("ip")
        gate.leave()
    with pytest.raises(Refused) as e:
        gate.enter("ip")
    assert (e.value.status, e.value.detail) == (429, TOO_MANY_QUESTIONS)
    gate.enter("other-ip")  # other addresses still get in


def test_gate_refuses_when_every_slot_is_busy_without_counting_it():
    gate = _gate(max_concurrent_questions=1, questions_per_minute=2)
    gate.enter("a")
    with pytest.raises(Refused) as e:
        gate.enter("b")
    assert (e.value.status, e.value.detail, e.value.retry_after) == (503, BUSY, 10)
    gate.leave()
    gate.enter("b")  # the refused attempt didn't use up b's rate
    gate.leave()
    gate.enter("b")
    gate.leave()
