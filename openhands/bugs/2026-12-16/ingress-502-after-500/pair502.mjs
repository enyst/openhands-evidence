// Minimal repro: POST /api/profiles/<name>/validate (server answers 500 and then
// closes the TCP connection) immediately followed by POST /api/profiles/<name>.
// Usage: node pair502.mjs <baseUrl> <sessionKeyFile> [iterations] [delayMs] [mode]
//   mode: "refused" (max_input_tokens 16000 -> 500) | "ok" (control: GET pair, all 200)
import { readFileSync } from "node:fs";
import http from "node:http";

const [base, keyFile, itersArg = "200", delayArg = "0", mode = "refused"] =
  process.argv.slice(2);
const key = readFileSync(keyFile, "utf8").trim();
const iterations = Number(itersArg);
const delayMs = Number(delayArg);
const name = "QA_LOOPBACK";
const body = JSON.stringify({
  llm: {
    model: "openai/gpt-4o",
    base_url: "http://127.0.0.1:1/v1",
    api_key: "sk-qa-dummy",
    max_input_tokens: 16000,
  },
});
// Client side: one keep-alive socket, like a browser tab reusing its connection.
const agent = new http.Agent({ keepAlive: true, maxSockets: 1 });

function send(method, path, payload) {
  return new Promise((resolve) => {
    const u = new URL(path, base);
    const req = http.request(
      u,
      {
        method,
        agent,
        headers: {
          "X-Session-API-Key": key,
          ...(payload
            ? {
                "content-type": "application/json",
                "content-length": Buffer.byteLength(payload),
              }
            : {}),
        },
      },
      (res) => {
        let data = "";
        res.on("data", (c) => (data += c));
        res.on("end", () =>
          resolve({ status: res.statusCode, conn: res.headers.connection, data }),
        );
      },
    );
    req.on("error", (err) =>
      resolve({ status: "ERR", data: `${err.code ?? ""} ${err.message}` }),
    );
    if (payload) req.write(payload);
    req.end();
  });
}

const counts = {};
const samples = {};
for (let i = 0; i < iterations; i++) {
  let a, b;
  if (mode === "ok") {
    a = await send("GET", `/api/profiles/${name}`);
    b = await send("GET", `/api/profiles`);
  } else {
    a = await send("POST", `/api/profiles/${name}/validate`, body);
    if (delayMs) await new Promise((r) => setTimeout(r, delayMs));
    b = await send("POST", `/api/profiles/${name}`, body);
  }
  const k = `${a.status}->${b.status}`;
  counts[k] = (counts[k] ?? 0) + 1;
  if (b.status !== 500 && b.status !== 200 && !samples[k])
    samples[k] = { second: b.data.slice(0, 200), firstConnHeader: a.conn ?? null };
  if (!samples.first500 && a.status === 500)
    samples.first500 = { connectionHeader: a.conn ?? null, body: a.data.slice(0, 120) };
}
agent.destroy();
console.log(JSON.stringify({ base, iterations, delayMs, mode, counts, samples }, null, 2));
