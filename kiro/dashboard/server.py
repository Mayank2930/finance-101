#!/usr/bin/env python3
"""Local-only dashboard server for finance-101's Kiro runs (own copy, port 8766; separate from GiftBrandz). Stdlib only.

GET /            -> index.html
GET /api/status  -> state.json merged with live data (kiro processes, worktree diff, log activity)
"""
import json, os, subprocess, sys, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state.json")
PORT = int(os.environ.get("PORT", "8766"))
MODELS = {"planner": "claude-opus-5.5", "reviewer": "gpt-5.6-sol"}  # finance-101: Opus runs are Planner/Explorer


def sh(args, cwd=None, timeout=5):
    try:
        return subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout).stdout
    except Exception:
        return ""


def kiro_running():
    out = sh(["ps", "-axo", "pid=,etime=,command="])
    running = {}
    for line in out.splitlines():
        if "kiro-cli" not in line or " chat " not in line:
            continue
        for role, model in MODELS.items():
            if f"--model {model}" in line:
                parts = line.split(None, 2)
                running[role] = {"pid": parts[0], "etime": parts[1]}
    return running


def worktree_info(wt):
    if not wt or not os.path.isdir(wt):
        return None
    files = []
    for line in sh(["git", "diff", "--numstat", "HEAD"], cwd=wt).splitlines():
        a, d, path = line.split("\t", 2)
        files.append({"path": path, "add": a, "del": d, "new": False})
    for path in sh(["git", "ls-files", "--others", "--exclude-standard"], cwd=wt).splitlines():
        try:
            n = sum(1 for _ in open(os.path.join(wt, path), errors="ignore"))
        except Exception:
            n = 0
        files.append({"path": path, "add": str(n), "del": "0", "new": True})
    last = 0
    for f in files:
        try:
            last = max(last, os.path.getmtime(os.path.join(wt, f["path"])))
        except OSError:
            pass
    branch = sh(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=wt).strip()
    return {"path": wt, "branch": branch, "files": files, "lastWrite": last or None}


def file_activity(path):
    try:
        st = os.stat(path)
        return {"bytes": st.st_size, "mtime": st.st_mtime}
    except OSError:
        return None


def status():
    try:
        with open(STATE) as f:
            s = json.load(f)
    except Exception:
        s = {"task": {}, "agents": {}, "stages": {}, "events": []}
    run = kiro_running()
    for role in MODELS:
        a = s["agents"].setdefault(role, {})
        a["live"] = run.get(role)
        if a.get("log"):
            a["logActivity"] = file_activity(a["log"])
        if a.get("report"):
            a["reportActivity"] = file_activity(a["report"])
    s["worktree"] = worktree_info(s.get("task", {}).get("worktree"))
    s["now"] = time.time()
    return s


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.startswith("/api/status"):
            self._send(200, json.dumps(status()).encode(), "application/json")
        elif self.path in ("/", "/index.html"):
            with open(os.path.join(HERE, "index.html"), "rb") as f:
                self._send(200, f.read(), "text/html; charset=utf-8")
        else:
            self._send(404, b"not found", "text/plain")


if __name__ == "__main__":
    print(f"kiro dashboard on http://127.0.0.1:{PORT}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
