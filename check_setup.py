#!/usr/bin/env python3
"""Day 0 setup check. Run it, then paste ALL of the output into the course page.

    python3 check_setup.py      (on Windows: py check_setup.py)

Uses only the standard library, so it works before anything else is installed.
It never prints passwords or keys.
"""
from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Callable


@dataclass
class Result:
    name: str
    ok: bool
    detail: str
    fix: str = ""


def _run(cmd: list[str]) -> str:
    """Output of a command, or an empty string if it failed (a broken tool must not look like a working one)."""
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.SubprocessError):
        return ""
    return done.stdout.strip() if done.returncode == 0 else ""


def check_python() -> Result:
    v = sys.version_info
    ok = (v.major, v.minor) >= (3, 11)
    return Result("Python 3.11 or newer", ok, f"found {v.major}.{v.minor}.{v.micro}", "Install Python 3.11+ from python.org, or use the Codespace.")


def check_git() -> Result:
    if not shutil.which("git"):
        return Result("Git installed", False, "git not found", "Install Git from git-scm.com.")
    version = _run(["git", "--version"])
    return Result("Git installed", bool(version), version or "git is installed but does not run", "On a Mac, run: xcode-select --install")


def check_git_identity() -> Result:
    name = _run(["git", "config", "user.name"]) if shutil.which("git") else ""
    email = _run(["git", "config", "user.email"]) if shutil.which("git") else ""
    ok = bool(name and email)
    return Result("Git knows who you are", ok, "name and email are set" if ok else "name or email missing",
                  'Run: git config --global user.name "Your Name" and git config --global user.email "you@example.com"')


def check_uv() -> Result:
    if not shutil.which("uv"):
        return Result("uv installed", False, "uv not found", "Install uv: https://docs.astral.sh/uv/getting-started/installation/")
    version = _run(["uv", "--version"])
    return Result("uv installed", bool(version), version or "uv is installed but does not run", "Reinstall uv: https://docs.astral.sh/uv/getting-started/installation/")


def check_node() -> Result:
    if not shutil.which("node"):
        return Result("Node 20 or newer", False, "node not found", "Install Node 20+ from nodejs.org, or use the Codespace.")
    version = _run(["node", "--version"]).lstrip("v")
    try:
        major = int(version.split(".")[0])
    except ValueError:
        return Result("Node 20 or newer", False, f"could not read version '{version}'", "Reinstall Node 20+.")
    return Result("Node 20 or newer", major >= 20, f"found {version}", "Install Node 20+ from nodejs.org, or use the Codespace.")


def check_repo() -> Result:
    here = os.path.dirname(os.path.abspath(__file__))
    ok = os.path.isdir(os.path.join(here, ".git"))
    return Result("This folder is a git repository", ok, "yes" if ok else "no .git folder",
                  "Open the lab from the course page (Use this template, then clone or open in a Codespace).")


def check_api_call(url: str = "https://api.github.com/zen") -> Result:
    """The hello-world API call: a plain HTTPS request."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "obsidi-bootcamp-setup-check"})
        with urllib.request.urlopen(req, timeout=10) as r:
            body = r.read(200).decode("utf-8", "replace").strip()
            return Result("API call works", 200 <= r.status < 300, f"GitHub says: {body}")
    except urllib.error.HTTPError as exc:
        hint = "GitHub limits anonymous requests from shared networks. Wait a few minutes and run the check again." if exc.code in (403, 429) else "The service answered with an error. Run the check again in a minute."
        return Result("API call works", False, f"HTTP {exc.code}", hint)
    except Exception as exc:  # noqa: BLE001 - any failure is a failed check, reported plainly
        return Result("API call works", False, f"{type(exc).__name__}: {exc}", "Check your internet connection, VPN or firewall. On a Mac with Python from python.org, run its 'Install Certificates.command'.")


CHECKS: list[Callable[[], Result]] = [check_python, check_git, check_git_identity, check_uv, check_node, check_repo, check_api_call]


def render(results: list[Result]) -> str:
    where = "GitHub Codespace" if os.environ.get("CODESPACES") else "your own computer"
    lines = ["OBSIDI BOOTCAMP SETUP CHECK", f"System: {platform.system()} {platform.release()} ({platform.machine()}), running in: {where}", ""]
    for r in results:
        lines.append(f"[{'PASS' if r.ok else 'FAIL'}] {r.name}: {r.detail}")
        if not r.ok and r.fix:
            lines.append(f"       Fix: {r.fix}")
    passed = sum(r.ok for r in results)
    lines += ["", f"SETUP CHECK: {passed}/{len(results)} passed"]
    return "\n".join(lines)


def run_all(checks: list[Callable[[], Result]] | None = None) -> list[Result]:
    out = []
    for check in checks or CHECKS:
        try:
            out.append(check())
        except Exception as exc:  # noqa: BLE001 - one broken check must not hide the others
            out.append(Result(getattr(check, "__name__", "check"), False, f"could not run: {exc}"))
    return out


if __name__ == "__main__":
    results = run_all()
    print(render(results))
    sys.exit(0 if all(r.ok for r in results) else 1)
