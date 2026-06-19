#!/usr/bin/env python3
"""Best-effort privacy scan for public Codex persona skill repositories."""

import argparse
import re
import sys
from pathlib import Path

TEXT_SUFFIXES = {
    ".md",
    ".txt",
    ".py",
    ".ps1",
    ".json",
    ".yaml",
    ".yml",
    ".gitignore",
    ".gitattributes",
}

BLOCKED_EXTENSIONS = {
    ".db",
    ".sqlite",
    ".sqlite3",
    ".dat",
    ".wal",
    ".shm",
    ".kvdb",
    ".mp4",
    ".mov",
    ".avi",
    ".mkv",
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".webp",
    ".mp3",
    ".wav",
    ".silk",
    ".amr",
}

PATTERNS = {
    "wechat_wxid": re.compile(r"wxid_[a-zA-Z0-9_]{6,}"),
    "windows_user_path": re.compile(r"C:\\Users\\[^\\\s]+", re.IGNORECASE),
    "private_exes_path": re.compile(r"D:\\CodexPrivate\\Exes\\", re.IGNORECASE),
    "tokenish": re.compile(r"(?i)(api[_-]?key|secret|token|cookie|session)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{12,}"),
    "phone_cn": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)"),
}


def should_read(path):
    if path.name in {".git"}:
        return False
    return path.suffix.lower() in TEXT_SUFFIXES or path.name in {"LICENSE", "README"}


def scan(root):
    findings = []
    for path in sorted(root.rglob("*")):
        if ".git" in path.parts:
            continue
        if path.is_file() and path.suffix.lower() in BLOCKED_EXTENSIONS:
            findings.append(f"blocked file type: {path}")
        if not path.is_file() or not should_read(path):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            findings.append(f"non-utf8 text-like file: {path}")
            continue
        for label, pattern in PATTERNS.items():
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                findings.append(f"{label}: {path}:{line}: {match.group(0)[:120]}")
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", type=Path)
    args = parser.parse_args()
    findings = scan(args.root.resolve())
    if findings:
        print("Privacy scan found potential issues:", file=sys.stderr)
        for item in findings:
            print(f"- {item}", file=sys.stderr)
        raise SystemExit(1)
    print("Privacy scan passed.")


if __name__ == "__main__":
    main()
