"""Race DELETE /api/agent-profiles/x against POST /api/agent-profiles/x/rename (#7588)."""
import json, sys, threading, time
import httpx

base = sys.argv[1]
trials = int(sys.argv[2])
delays = [float(d) / 1000 for d in sys.argv[3].split(",")]
c = httpx.Client(base_url=base, timeout=60)
c.get("/api/agent-profiles").raise_for_status()  # seed default
stats = {"bug": 0, "rename_won": 0, "delete_won": 0, "other": 0}
per_delay = {}
for i in range(trials):
    d = delays[i % len(delays)]
    for n in ("qa-race-x", "qa-race-y"):
        c.delete(f"/api/agent-profiles/{n}")
    assert c.post("/api/agent-profiles/qa-race-x", json={"llm_profile_ref": "default"}).status_code == 201
    xid = c.get("/api/agent-profiles/qa-race-x").json()["profile"]["id"]
    assert c.post(f"/api/agent-profiles/{xid}/activate").status_code == 200
    bar = threading.Barrier(2)
    res = {}
    def do_delete():
        cc = httpx.Client(base_url=base, timeout=60)
        bar.wait(); res["del"] = cc.delete("/api/agent-profiles/qa-race-x").status_code
    def do_rename():
        cc = httpx.Client(base_url=base, timeout=60)
        bar.wait(); time.sleep(d)
        res["ren"] = cc.post("/api/agent-profiles/qa-race-x/rename", json={"new_name": "qa-race-y"}).status_code
    ts = [threading.Thread(target=do_delete), threading.Thread(target=do_rename)]
    [t.start() for t in ts]; [t.join() for t in ts]
    listing = c.get("/api/agent-profiles").json()
    names = {p["name"]: p["id"] for p in listing["profiles"]}
    active = listing["active_agent_profile_id"]
    y_alive = names.get("qa-race-y") == xid
    if res == {"del": 200, "ren": 200} and y_alive and active != xid:
        k = "bug"
    elif y_alive and active == xid:
        k = "rename_won"
    elif not y_alive and "qa-race-x" not in names:
        k = "delete_won"
    else:
        k = "other"
    stats[k] += 1
    pd = per_delay.setdefault(d * 1000, {"n": 0, "bug": 0}); pd["n"] += 1; pd["bug"] += k == "bug"
print(json.dumps({"trials": trials, **stats, "per_delay_ms": per_delay}))
