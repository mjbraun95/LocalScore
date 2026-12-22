# Pilot: fake-data tests for today's page (staged 2026-12-15, NOT started)

Status: **staged only.** I start when Matt says "go" for this pilot.
In scope: tests for the current index.html, using fake Google data.
Out of scope: the key-holding server, real Google calls, a Google key, deployment, installing anything.
Draft default recorded for later: free users get 5 checks a day. It isn't used in this pilot.

## Exact command
Run in C:\Projects\LocalScore:
```
node --test tests/
```
- It uses only what's built into Node.js (node:test, node:assert, node:vm). No npm install and no packages.
- It needs Node 18 or newer. The version on Pepe isn't confirmed yet: `node --version` would show it.

## How it stays isolated (no key, no real data, no network)
- The test reads index.html as text, takes its script, and runs it inside Node's `vm` sandbox with fake browser parts: the page elements, browser storage, and a fake `fetch` that returns fixture files from `tests/fixtures/`.
- The sandbox gets no real `fetch`, no `require` and no file access, so the page code can't reach the network or disk.
- The fake `fetch` fails the test if it's asked for any address other than the expected Google URLs. It also checks that the key header is a dummy value.
- index.html is not changed. The tests run the real page code.

## Files it would create (all new, inside the folder)
- `tests/page.test.js`: the tests.
- `tests/fixtures/*.json`: made-up Google responses. No real places, no real reviews.

## Cases (each one passes or fails)
1. Known-good: 3 Japanese and 4 other-language reviews give the right locals and visitors averages, and the "hype" verdict.
2. Merging: a review that appears in both the Japanese and English sets is counted once.
3. Known-bad: no Japanese reviews shows "no locals" with locals "–". A deliberately wrong expectation is run once to prove the test can fail.
4. Ranking: a place with one 5-star local review doesn't outrank a place with eight 4.5-star local reviews.
5. Short share links (maps.app.goo.gl) show the "can't be read" message and make no fetch.
6. Usage counter: one restaurant check adds 2 review lookups.

## Done
`node --test tests/` exits with code 0, all 6 cases pass, and the deliberately broken run fails. The log comes back as the runner's output, because the sandbox is read-only.

## How it runs (Matt's decision, 2026-12-15)
A dedicated disposable sandbox prepared by Jorbis, not a PowerShell allow rule: only the app and fake fixtures, no network, no credentials, no write access back to Pepe. Spec and verification steps: SANDBOX-RUNNER-REQUEST.md.
