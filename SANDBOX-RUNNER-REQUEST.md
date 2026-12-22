# Request to Jorbis: disposable mock-test runner for local-score (2026-12-15)

Matt asked for this (brief 2026-12-15-0440). It's setup only: the pilot doesn't start until Matt says go.

## What the runner must be
- **Contents:** a disposable copy holding only `index.html` and `tests/` from C:\Projects\LocalScore. Nothing else: no CLAUDE.md, no docs, no settings.
- **No network:** the copy can't reach the internet or any local service.
- **No credentials:** no environment variables carried over from Pepe, no keys or tokens.
- **No write access back to Pepe:** the copy is mounted read-only. Nothing in the sandbox can write to Pepe's disks. The log comes back as the command's output (stdout), not as a file.
- **One command only:** `node --test tests/`, run from the copy's root, with Node 18 or newer. Nothing is installed from the network.
- **Disposable:** the copy is thrown away after each run.

## Suggested way (Jorbis may choose another that meets the list)
Docker on Pepe, if it's installed and has a Node image already pulled:
```
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges ^
  --user 1000:1000 --tmpfs /tmp -v "<copy>:/app:ro" -w /app node:22-alpine node --test tests/
```
`<copy>` is a fresh folder holding only index.html and tests/, made for each run.
Windows Sandbox is the fallback (networking disabled, folder mapped read-only, Pepe's Node folder mapped read-only). In that case the "host paths" check in runner-check.test.js needs adjusting, because C:\Users exists inside Windows Sandbox.

## How to verify the runner before relying on it
`tests/runner-check.test.js` checks the sandbox itself:
- one check that always passes;
- an outbound request must fail;
- writing to the app folder must fail;
- no Pepe paths are visible;
- no credential-like environment variables;
- only index.html and tests/ are present.

1. **Good run:** a fresh copy, run the command. Expect exit code 0 and the log showing **7 tests, 7 passed**. Zero tests found means the runner isn't working, even if the exit code is 0: some Node versions treat a folder argument differently, so check the count.
2. **Known-bad run:** a second fresh copy that also contains an empty file `tests/fixtures/KNOWN_BAD`. Run the same command. Expect a non-zero exit code, with exactly the "known-bad switch" check failing.
3. **Return both full logs and both exit codes** to the local-score worker chat (or into this folder as `runner-verification.txt`, written from outside the sandbox).

The runner counts as verified only if both runs come out as expected.

## Not allowed
- Live Google calls, a Google key, deploying, or broader shell access for the worker.
- Installing anything from the network inside the sandbox.
