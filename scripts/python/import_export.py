#!/usr/bin/env python3
"""Bring a Cortex brain export into this repo: guides only.

Cortex encrypts notes at rest, so the repo is refreshed from the zip that
Cortex's Brains page downloads (Export, clear text). This script copies only
the files this repo tracks or would track (the ones .gitignore lets through)
from the brain's folders, deletes tracked guides the brain no longer has, and
never writes a personal note, knowledge note, project hub or SYNAPSE/ENGRAM to
disk. Then review with git diff, commit and push by hand.

Usage:
  py -3.14 scripts/python/import_export.py <export.zip> [--dry-run] [--prune-ignored]

  --dry-run         print what would change, change nothing
  --prune-ignored   also delete files .gitignore excludes from the brain's
                    folders (old clear copies of personal or knowledge notes)

Exit codes: 0 done, 1 refused (bad zip or not a brain export), 2 git failed.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOTS = ("CORTEX.md", "NEOCORTEX", "PREFRONTAL", "HIPPOCAMPUS")
ENTRY = "CORTEX.md"
EXIT_OK, EXIT_REFUSED, EXIT_GIT = 0, 1, 2


class Refused(Exception):
    """The zip can't be used: nothing was changed."""


def in_roots(path: str) -> bool:
    """Whether a repo-relative POSIX path is in one of the brain's folders."""
    first = path.split("/", 1)[0]
    return first in ROOTS and (first != ENTRY or path == ENTRY)


def safe_member(name: str) -> str | None:
    """The member's relative path, or None for a folder entry; refuses paths that leave the repo."""
    if name.endswith("/"):
        return None
    pure = PurePosixPath(name)
    if pure.is_absolute() or ".." in pure.parts or "\\" in name or ":" in name:
        raise Refused(f"unsafe path in zip: {name!r}")
    return pure.as_posix()


def read_export(zip_path: Path) -> dict[str, bytes]:
    """The zip's files in the brain's folders, by relative path."""
    try:
        with zipfile.ZipFile(zip_path) as archive:
            files = {}
            for info in archive.infolist():
                relative = safe_member(info.filename)
                if relative and in_roots(relative):
                    files[relative] = archive.read(info)
    except (zipfile.BadZipFile, OSError) as error:
        raise Refused(f"can't read {zip_path}: {error}") from error
    if ENTRY not in files or not any(p.startswith("NEOCORTEX/INSTRUCTIONS/") for p in files):
        raise Refused(f"{zip_path} isn't a brain export (no {ENTRY} or NEOCORTEX/INSTRUCTIONS/)")
    return files


def git(repo: Path, *args: str, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    """Run git in the repo; bytes on the pipes so Windows never turns \\n into \\r\\n in paths."""
    done = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", *args],
                          input=stdin.encode("utf-8") if stdin is not None else None, capture_output=True, check=False)
    return subprocess.CompletedProcess(done.args, done.returncode, done.stdout.decode("utf-8"), done.stderr.decode("utf-8"))


def ignored(repo: Path, paths: list[str]) -> set[str]:
    """Which paths .gitignore excludes (tracked files count as not ignored)."""
    if not paths:
        return set()
    done = git(repo, "check-ignore", "--stdin", stdin="\n".join(paths) + "\n")
    if done.returncode not in (0, 1):
        raise RuntimeError(f"git check-ignore failed: {done.stderr.strip()}")
    return {line for line in done.stdout.splitlines() if line}


def tracked(repo: Path) -> list[str]:
    done = git(repo, "ls-files", "--", *ROOTS)
    if done.returncode:
        raise RuntimeError(f"git ls-files failed: {done.stderr.strip()}")
    return [p for p in done.stdout.splitlines() if in_roots(p)]


def ignored_on_disk(repo: Path) -> list[str]:
    done = git(repo, "ls-files", "--others", "--ignored", "--exclude-standard", "--", *ROOTS)
    if done.returncode:
        raise RuntimeError(f"git ls-files failed: {done.stderr.strip()}")
    return [p for p in done.stdout.splitlines() if in_roots(p)]


def same(path: Path, data: bytes) -> bool:
    """Whether the file already holds this text (line endings aside: .gitattributes makes them LF)."""
    return path.is_file() and path.read_bytes().replace(b"\r\n", b"\n") == data.replace(b"\r\n", b"\n")


def remove_empty_dirs(repo: Path) -> None:
    for root in ROOTS[1:]:
        base = repo / root
        if base.is_dir():
            for folder in sorted((p for p in base.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
                if not any(folder.iterdir()):
                    folder.rmdir()


def run(repo: Path, zip_path: Path, dry_run: bool, prune_ignored: bool) -> list[str]:
    """Apply the export to the repo; returns the report lines."""
    files = read_export(zip_path)
    excluded = ignored(repo, sorted(files))
    keep = {path: data for path, data in files.items() if path not in excluded}
    report: list[str] = []
    for path, data in sorted(keep.items()):
        target = repo / path
        if same(target, data):
            continue
        report.append(f"{'update' if target.exists() else 'add'}    {path}")
        if not dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data.replace(b"\r\n", b"\n"))
    for path in tracked(repo):
        if path not in keep and (repo / path).exists():
            report.append(f"delete  {path}")
            if not dry_run:
                (repo / path).unlink()
    leftovers = ignored_on_disk(repo)
    if prune_ignored:
        for path in leftovers:
            report.append(f"prune   {path}")
            if not dry_run:
                (repo / path).unlink()
    elif leftovers:
        report.append(f"note    {len(leftovers)} ignored file(s) still on disk in the brain's folders; "
                      f"--prune-ignored deletes them")
    if not dry_run:
        remove_empty_dirs(repo)
    report.append(f"skipped {len(excluded)} ignored file(s) from the zip (never written)")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("zip", type=Path, help="the export zip from Cortex's Brains page")
    parser.add_argument("--dry-run", action="store_true", help="print what would change, change nothing")
    parser.add_argument("--prune-ignored", action="store_true", help="delete ignored files from the brain's folders")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2], help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    try:
        report = run(args.repo, args.zip, args.dry_run, args.prune_ignored)
    except Refused as error:
        print(f"refused: {error}", file=sys.stderr)
        return EXIT_REFUSED
    except RuntimeError as error:
        print(f"error: {error}", file=sys.stderr)
        return EXIT_GIT
    print("\n".join(report))
    if not args.dry_run:
        print("\nNext: git diff, then commit and push.")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
