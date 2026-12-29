# 🏮 Izakaya Local Score: Jorbis worker

This folder is the Jorbis worker "local-score". Matt's chat for it is in his Claude Desktop sidebar on Pepe;
watcher runs resume that same chat, so keep it tidy and readable.

- How the whole system works: G:\My Drive\Jorbis\README.md
- This worker's status note (keep it current, exact format in the README): G:\My Drive\Jorbis\projects\local-score\status.md
- Stay inside this folder. No deletes (move things to a _to_delete folder), no force-pushes (push code through PRs as worker-rules.md says), no Gmail, no sign-ups or payments.
- Hard-to-undo or taste decisions: stop and ask Matt under "Questions for Matt" in the status note.

Jorbis workers (every run and every chat in this folder): read and follow `G:\My Drive\Jorbis\worker-rules.md` before starting work.

## Applied learning
- Browser checks of index.html: the pane's localStorage holds Matt's real key and saved places. Before any test, replace Storage.prototype.setItem and removeItem with no-ops, never save a dummy key, and do not close a tab Matt used (its saved data goes with it). (2026-12-29: a test overwrote the key.)
- Matt wants each verified change committed, pushed and merged as it lands, not saved up. Real changes only, no filler commits. (2026-12-29)
