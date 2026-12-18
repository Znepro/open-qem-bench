"""Locate and verify a dataset's upstream checkout at its pinned commit.

Upstream data is fetched by `scripts/fetch_dataset.py <slug>` into
`cache/<slug>@<sha12>/` (git-ignored) and is never copied into the tracked tree.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def source_info(slug: str) -> dict:
    return yaml.safe_load((ROOT / "datasets" / slug / "source.yaml").read_text())


def cache_dir(slug: str) -> Path:
    return ROOT / "cache" / f"{slug}@{source_info(slug)['pinned_commit'][:12]}"


def _git(*cmd, cwd=None) -> str:
    return subprocess.run(["git", *cmd], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def verify(slug: str) -> Path:
    """Return the cache path if it is exactly the pinned commit and clean; exit otherwise."""
    src = source_info(slug)
    dest = cache_dir(slug)
    if not dest.exists():
        sys.exit(f"{slug}: not fetched; run: python scripts/fetch_dataset.py {slug}")
    head = _git("rev-parse", "HEAD", cwd=dest)
    if head != src["pinned_commit"] or _git("status", "--porcelain", cwd=dest):
        sys.exit(f"{slug}: cache does not match pinned commit {src['pinned_commit']}")
    return dest
