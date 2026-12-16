// Standalone proxy built with the checkout's httpxy, to compare upstream agent modes.
// Usage: node mini-ingress.mjs <listenPort> <target> <mode: default|noagent>
import { createServer } from "node:http";
import { createProxyServer } from "/home/user/OpenHands/node_modules/httpxy/dist/index.mjs";

const [port, target, mode = "default"] = process.argv.slice(2);
const opts = { changeOrigin: true, xfwd: true, timeout: 120000, proxyTimeout: 120000 };
if (mode === "noagent") opts.agent = false; // new upstream connection per request
const proxy = createProxyServer(opts);
proxy.on("error", (err, _req, res) => {
  if (!res.headersSent) {
    res.writeHead(502, { "content-type": "text/plain" });
    res.end(`Bad Gateway: ${err.message}`);
  }
});
createServer((req, res) => proxy.web(req, res, { target }).catch(() => {})).listen(
  Number(port),
  "127.0.0.1",
  () => console.log(`mini-ingress ${mode} on ${port} -> ${target}`),
);
