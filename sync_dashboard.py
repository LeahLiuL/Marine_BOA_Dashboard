#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sync the region dashboard from Schedule-Simulation into this repo and push.

Usage:
    python sync_dashboard.py

Token: env GITHUB_TOKEN or .update_token in this directory (gitignored).
"""
import datetime
import os
import re
import shutil
import subprocess

SRC = r"C:\Users\leahliu\WorkBuddy\Schedule-Simulation"
DST = os.path.dirname(os.path.abspath(__file__))
FILES = ("region_dashboard.html", "region_dashboard_data.json")
REMOTE = "https://github.com/LeahLiuL/Marine_BOA_Dashboard.git"
TOKEN_FILE = os.path.join(DST, ".update_token")


def sh(args, check=True):
    r = subprocess.run(args, cwd=DST, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    out = ((r.stdout or "") + (r.stderr or "")).strip()
    if out:
        print("  " + out.replace("\n", "\n  "))
    if check and r.returncode != 0:
        raise RuntimeError("command failed: " + " ".join(args))
    return r


def get_token():
    tok = os.environ.get("GITHUB_TOKEN", "").strip()
    if not tok and os.path.exists(TOKEN_FILE):
        tok = open(TOKEN_FILE, encoding="utf-8").read().strip()
    return tok


def main():
    for f in FILES:
        src = os.path.join(SRC, f)
        if not os.path.isfile(src):
            raise RuntimeError("source file missing: " + src)
        shutil.copy2(src, os.path.join(DST, f))
        print("copied " + f)

    # cache-bust: replace the data JSON version query string
    stamp = datetime.datetime.now().strftime("%Y%m%d%H%M")
    page = os.path.join(DST, "region_dashboard.html")
    raw = open(page, "rb").read()
    new = re.sub(rb"region_dashboard_data\.json\?v=[A-Za-z0-9]+",
                 ("region_dashboard_data.json?v=" + stamp).encode(), raw)
    if new == raw:
        new = re.sub(rb"fetch\('region_dashboard_data\.json'\)",
                     ("fetch('region_dashboard_data.json?v=" + stamp + "')").encode(), raw)
    if new != raw:
        open(page, "wb").write(new)
        print("cache-bust -> v=" + stamp)

    sh(["git", "add", "-A"])
    status = sh(["git", "status", "--porcelain"]).stdout.strip()
    if not status:
        print("no change, skip push")
        return
    sh(["git", "commit", "-m", "sync region dashboard " + stamp])

    tok = get_token()
    if tok:
        sh(["git", "remote", "set-url", "origin",
            "https://" + tok + "@github.com/LeahLiuL/Marine_BOA_Dashboard.git"])
    try:
        sh(["git", "push", "origin", "main"])
    finally:
        if tok:
            sh(["git", "remote", "set-url", "origin", REMOTE], check=False)
    print("done")


if __name__ == "__main__":
    main()
