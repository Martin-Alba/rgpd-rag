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

**Missing before a public deployment:**

- rate limiting per IP;
- a cap on simultaneous questions (each one holds a worker thread for 10–70 s, and there are 40);
- a shorter model timeout (600 s now);
- a daily spending limit;
- `/docs` turned off;
- a read-only database user.
