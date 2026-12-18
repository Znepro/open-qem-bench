#!/usr/bin/env python3
"""Fetch a dataset's upstream repository at its pinned commit into cache/ (git-ignored).

    python scripts/fetch_dataset.py qbench                 # clone from GitHub
    python scripts/fetch_dataset.py qbench --from /path/to/existing/clone

Nothing from upstream is ever copied into the tracked tree. The checkout is
verified to be exactly the pinned SHA before any adapter may read it.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from common.fetch import cache_dir, source_info  # noqa: E402


def _git(*cmd, cwd=None) -> str:
    return subprocess.run(["git", *cmd], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def fetch(slug: str, from_path: str | None = None) -> Path:
    src = source_info(slug)
    sha = src["pinned_commit"]
    dest = cache_dir(slug)
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        _git("clone", "--quiet", "--no-checkout", from_path or src["repo_url"], str(dest))
    _git("-c", "advice.detachedHead=false", "checkout", "--quiet", sha, cwd=dest)
    head = _git("rev-parse", "HEAD", cwd=dest)
    if head != sha:
        sys.exit(f"{slug}: checkout is {head}, expected pinned {sha}")
    dirty = _git("status", "--porcelain", cwd=dest)
    if dirty:
        sys.exit(f"{slug}: cache is not clean at {sha}: {dirty[:200]}")
    return dest


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--from", dest="from_path", help="clone from a local repository instead of the network")
    a = ap.parse_args()
    print(fetch(a.slug, a.from_path))
