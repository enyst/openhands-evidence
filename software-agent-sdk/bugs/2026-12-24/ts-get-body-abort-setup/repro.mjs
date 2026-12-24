// Independent repro: abort signal ignored on the Node GET-with-body path
// (HttpClient.requestWithBodyOnGet) when aborted during its internal awaits.
import http from 'node:http';
import { RemoteWorkspace } from './client/dist/index.js';

const DELAY_MS = 3000;
const server = http.createServer((req, res) => {
  let body = '';
  req.on('data', (c) => (body += c));
  req.on('end', () => {
    const t = setTimeout(() => {
      res.writeHead(200, { 'content-type': 'application/json' });
      res.end('[null]');
    }, DELAY_MS);
    res.on('close', () => clearTimeout(t));
    console.error(`  [server] ${req.method} ${req.url} body=${JSON.stringify(body)}`);
  });
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const host = `http://127.0.0.1:${server.address().port}`;

function describe(x) {
  if (x instanceof Error || (x && typeof x === 'object' && 'name' in x && 'message' in x))
    return `${x.name}: ${x.message}`;
  return JSON.stringify(x);
}

async function runCase(label, call, abortHow) {
  const ws = new RemoteWorkspace({ host, workingDir: '/tmp' });
  const ctrl = new AbortController();
  const reason = new Error(`caller-reason-${label}`);
  reason.name = 'CallerAbort';
  const t0 = performance.now();
  const p = call(ws, ctrl.signal);
  if (abortHow === 'sync') ctrl.abort(reason);
  else if (abortHow === 'timeout0') setTimeout(() => ctrl.abort(reason), 0);
  else setTimeout(() => ctrl.abort(reason), abortHow);
  let out;
  try {
    const v = await p;
    out = { case: label, outcome: 'RESOLVED', detail: JSON.stringify(v) };
  } catch (e) {
    out = { case: label, outcome: 'REJECTED', detail: describe(e), isCallerReason: e === reason };
  }
  out.elapsedMs = Math.round(performance.now() - t0);
  return out;
}

const batch = (ws, signal) => ws.bash.batchGetEvents(['a'], { signal });
const fetchGet = (ws, signal) => ws.bash.getEvent('a', { signal });

const results = [];
results.push(await runCase('a) batchGetEvents, abort sync', batch, 'sync'));
results.push(await runCase('b) batchGetEvents, abort setTimeout 0', batch, 'timeout0'));
results.push(await runCase('c) batchGetEvents, abort 500ms', batch, 500));
results.push(await runCase('d) getEvent (fetch path), abort sync', fetchGet, 'sync'));
console.table(results);
console.log(JSON.stringify(results, null, 2));
server.close();
process.exit(0);
