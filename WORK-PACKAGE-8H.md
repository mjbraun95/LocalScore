# Proposed 8h unattended package: public website, built and tested locally (draft 2026-12-15)

Status: **proposed, not approved.** Nothing in here runs until Matt says go.

**Outcome:** a public-ready version of Local Score that runs on Pepe, with tests that prove it works. Nothing goes online.
**Excluded:** deploying, sign-ups, store work, pricing, real Google calls, any spending.

| # | Step | Time | Proof (pass/fail) |
|---|---|---|---|
| 1 | Fake-Google tests for today's page: averages, local/visitor split, merged reviews not double-counted, ranking | 1h | Test run passes. A known-bad case (no Japanese reviews) shows "no locals". |
| 2 | Small server that holds the key and enforces daily limits (Cloudflare Worker code, run locally) | 2h | Tests: a normal request works; going over the limit is refused; the key never appears in the page. |
| 3 | Page switched to call that server; key box hidden in public mode, kept for personal mode | 1h | Step 1 tests still pass through the server. |
| 4 | Google terms fixes: saved list keeps place IDs only, Google attribution, review authors linked | 1h | Test checks what's in browser storage, and that attribution shows. |
| 5 | Phone polish: installable on the home screen, "izakayas near me" using location | 1.5h | Tests with a fake location. |
| 6 | Draft privacy note page | 30m | The page exists and is linked from the app. |
| 7 | Fresh reviewer runs all tests and tries to break it; I fix what it finds | 1h | Reviewer's notes and the test output saved in the folder. |

**Stop points:** each step ends with its test passing. Stop early if a step needs a sign-up, the real key, money, or a taste call, and ask under Questions for Matt.

**Needs before starting:**
- Matt's "go".
- A shell tool with Node.js, to run tests and the local server.
- WebSearch, for step 4 (Google's terms).
