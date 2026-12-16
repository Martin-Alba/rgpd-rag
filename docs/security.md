# Security review

The API was attacked locally (2026-12-16): HTTP, the web UI in Chrome, the agent and the MCP server, with prompt injection run against the local model.

**Held up from the start:**

- **SQL injection** through search, MCP and the agent: every query is parameterized.
- **HTML injection into the page:** tried through 13 fields of the API response; every dynamic value is escaped.
- **Cross-site requests:** there's no CORS, and a `text/plain` body from another site isn't parsed.
- **Prompt injection:** the agent can be steered from the question. The damage is contained: its tools only read the official text, ids are validated, and the rule it names has to be in an article it read.
- **Abuse of the model:** it didn't reveal its prompt, invent citations or follow a false premise, and it refused a harmful request.

**Fixed after the attack** (`src/rgpd_rag/api/security.py`, `api/app.py`, `text.py`):

- **Host header checked** (`ALLOWED_HOSTS`). Without this, a malicious page could reach the server on `localhost` through DNS rebinding and spend the API key.
- **Request body limit of 16 KB.** Before, a 5 MB body was read in full. Validation errors no longer echo the input back.
- **Control characters rejected.** A NUL byte reached PostgreSQL and caused a 500. Queries from the agent and MCP clients are cleaned as well.
- **Generic generation errors.** Before, the response could include the model server's internal URL. The cause now goes to the server log only.
- **Security headers:**
  - a CSP that allows scripts and styles only from the app itself (`main.js`, `style.css`) plus the one inline theme script by its hash, as a second layer after escaping (checked in Chrome: an injected `<script>`, `onerror` or `javascript:` link is blocked);
  - `nosniff`, `X-Frame-Options` and no `Server` header.
- **Source links:** only `https://www.boe.es/` URLs become links.
- **No third-party requests from the page:** the typeface (Public Sans, SIL Open Font License) is served by the app itself, and the CSP allows fonts only from it (`font-src 'self'`). Loading it from Google Fonts would send every visitor's IP address to Google, which a German court found contrary to the GDPR (LG München I, 2022).

**Added before a public deployment** (`api/limits.py`, `api/security.py`, `docker-compose.yml`), each one with its tests:

- **Requests per IP address:** 5 questions a minute and 50 a day, 60 searches a minute. Over the limit, a 429 with `Retry-After`, before the model is called.
- **Questions at once:** 4. Each one holds a worker thread for 10–70 s; a fifth gets a 503 "busy" with `Retry-After` instead of waiting in line, and isn't counted against its address.
- **Daily spending limit:** a budget of model tokens per day for all users together (1,000,000 by default), counted from the usage every model response reports: answers, pre-checks and agent steps. No prices are hard-coded. Once it's spent, new questions get a 503 until midnight UTC; a question already running still finishes.
- **Model timeout:** 120 s per call, down from the SDKs' 10 minutes.
- **`/docs`, `/redoc` and `/openapi.json` off** unless `API_DOCS=1`: they map the whole API, and Swagger UI loads its code from a CDN.
- **Read-only database user:** the API connects as `rgpd_reader`, which can read the index but not change it (checked against a real PostgreSQL: `DELETE`, `DROP` and `CREATE TABLE` are refused). Only the `indexer` service has the owner's password. A database created before this change needs the user once: `docker compose up -d db && docker compose exec db sh /docker-entrypoint-initdb.d/10-read-only-user.sh`.
- **The per-IP limits key on the real connection peer.** `X-Forwarded-For` is read only when the peer is a configured reverse proxy (`FORWARDED_ALLOW_IPS`, empty by default). A local attack run found that trusting the header from the loopback let a client rotate it to pose as many addresses and slip past the limits; now, with no proxy configured, the header is ignored and the socket peer is used, so it can't be spoofed. Behind a proxy, set `FORWARDED_ALLOW_IPS` to the proxy's address: its forwarded header is then used, and a forged one from a direct client (whose peer isn't the proxy) is ignored. The global token budget and the concurrency cap don't depend on the address, so they bound the cost either way.
- **More headers:** HSTS (honoured once the site is on HTTPS), `Permissions-Policy` (no camera, microphone, location…), `Cross-Origin-Opener-Policy` and `Cross-Origin-Resource-Policy`.
- **Privacy:** questions aren't logged, and the access log drops query strings (`/api/search?q=…` carries what people type). The page says where the question goes (Claude's API or the configured model) and that the server logs IP addresses and times.
- **Dependencies:** `pip-audit` checks the locked versions for known vulnerabilities in CI, and Dependabot opens weekly update pull requests for Python, GitHub Actions and the Docker images.

The limits live in memory, which is enough for one server process. Several processes or machines would need a shared store (Redis, for example).

**Still to do when deploying** (they depend on the server, not on the code):

- HTTPS, with a reverse proxy such as Caddy, and the domain in `ALLOWED_HOSTS`; then `FORWARDED_ALLOW_IPS` set to the proxy's address.
- Database passwords of your own (`POSTGRES_PASSWORD`, `READER_PASSWORD`) before the first start.
- A monthly spending limit in the Claude Console as well, as a second barrier.
- A first test with the real Claude API: every figure so far comes from a local model.
