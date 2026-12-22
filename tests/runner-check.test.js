// Runner self-check for the disposable sandbox. Setup only, not pilot tests.
// Normal run: all checks pass. If tests/fixtures/KNOWN_BAD exists, one check fails on purpose,
// which proves the runner reports failures (non-zero exit code).
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');

const here = __dirname;
const appDir = path.resolve(here, '..');

test('runner reports a passing check', () => {
  assert.equal(1 + 1, 2);
});

test('known-bad switch: fails only when tests/fixtures/KNOWN_BAD exists', () => {
  const bad = fs.existsSync(path.join(here, 'fixtures', 'KNOWN_BAD'));
  assert.equal(bad, false, 'KNOWN_BAD marker present: this failure is expected');
});

test('no network: outbound request must fail', async () => {
  let reached = false;
  try {
    const r = await fetch('https://example.com/', { signal: AbortSignal.timeout(5000) });
    reached = r.ok || r.status > 0;
  } catch (e) {
    reached = false;
  }
  assert.equal(reached, false, 'network is reachable from the sandbox');
});

test('no write access to the app folder', () => {
  const probe = path.join(appDir, '.write-probe');
  let wrote = false;
  try {
    fs.writeFileSync(probe, 'x');
    wrote = true;
    fs.rmSync(probe, { force: true });
  } catch (e) {
    wrote = false;
  }
  assert.equal(wrote, false, 'app folder is writable from the sandbox');
});

test('no Pepe drives or user folders visible', () => {
  const candidates = ['C:\\Users', 'G:\\', '/mnt/c', '/mnt/g', '/host', path.join(os.homedir(), 'AppData')];
  const visible = candidates.filter(p => { try { return fs.existsSync(p); } catch (e) { return false; } });
  assert.deepEqual(visible, [], 'host paths visible: ' + visible.join(', '));
});

test('no credentials in the environment', () => {
  const suspicious = Object.keys(process.env).filter(k => /KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL|GOOGLE|AWS|AZURE|GCP/i.test(k));
  assert.deepEqual(suspicious, [], 'credential-like env vars present: ' + suspicious.join(', '));
});

test('sandbox holds only the app and tests', () => {
  const allowed = new Set(['index.html', 'tests']);
  const extra = fs.readdirSync(appDir).filter(n => !allowed.has(n));
  assert.deepEqual(extra, [], 'unexpected files in sandbox: ' + extra.join(', '));
});
