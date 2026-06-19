#!/usr/bin/env python3
"""Copy exported chat material into a private profile and write a hash inventory."""

import argparse
import datetime as dt
import hashlib
import json
import shutil
from pathlib import Path


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_tree(source, destination):
    destination.mkdir(parents=True, exist_ok=True)
    for item in source.iterdir():
        target = destination / item.name
        if item.is_dir():
            shutil.copytree(item, target, dirs_exist_ok=True)
        else:
            shutil.copy2(item, target)


def inventory(root):
    files = []
    by_extension = {}
    by_top_level = {}
    total_bytes = 0

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        size = path.stat().st_size
        rel = path.relative_to(root).as_posix()
        ext = path.suffix.lower() or "<no_ext>"
        top = rel.split("/")[0] if "/" in rel else "<root>"
        by_extension[ext] = by_extension.get(ext, 0) + 1
        by_top_level.setdefault(top, {"files": 0, "bytes": 0})
        by_top_level[top]["files"] += 1
        by_top_level[top]["bytes"] += size
        total_bytes += size
        files.append(
            {
                "relative_path": rel,
                "bytes": size,
                "mtime": dt.datetime.fromtimestamp(path.stat().st_mtime).isoformat(timespec="seconds"),
                "sha256": sha256_file(path),
            }
        )

    return {
        "created_at": dt.datetime.now().isoformat(timespec="seconds"),
        "root": str(root),
        "file_count": len(files),
        "total_bytes": total_bytes,
        "by_extension": dict(sorted(by_extension.items())),
        "by_top_level": dict(sorted(by_top_level.items())),
        "files": files,
    }


def update_manifest(profile, label, destination, inv, inventory_path):
    generated = profile / "generated"
    manifest_path = generated / "manifest.json"
    manifest = {}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    manifest.setdefault("schema", "codex-create-ex-manifest/v1")
    manifest["updated_at"] = dt.datetime.now().isoformat(timespec="seconds")
    manifest["status"] = "material_imported_pending_generated_notes"
    manifest.setdefault("source_items", [])
    manifest["source_items"].append(
        {
            "label": label,
            "type": "dir",
            "path": str(destination),
            "exists": True,
            "file_count": inv["file_count"],
            "total_bytes": inv["total_bytes"],
            "inventory": str(inventory_path),
        }
    )
    manifest["known_gaps"] = [
        "Generated persona/memory/style notes still need to be refreshed from the latest import."
    ]
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True, type=Path, help="Private profile directory.")
    parser.add_argument("--source", required=True, type=Path, help="Exported chat/media folder.")
    parser.add_argument("--label", required=True, help="Import label, e.g. wechat-full-export-20260620.")
    args = parser.parse_args()

    if not args.source.exists() or not args.source.is_dir():
        raise SystemExit(f"Source folder does not exist or is not a directory: {args.source}")
    if not args.profile.exists() or not args.profile.is_dir():
        raise SystemExit(f"Profile folder does not exist: {args.profile}")

    destination = args.profile / "source-data" / "chat" / args.label
    copy_tree(args.source, destination)
    inv = inventory(destination)

    generated = args.profile / "generated"
    generated.mkdir(parents=True, exist_ok=True)
    inventory_path = generated / f"import-{args.label}-inventory.json"
    inventory_path.write_text(json.dumps(inv, ensure_ascii=False, indent=2), encoding="utf-8")
    update_manifest(args.profile, args.label, destination, inv, inventory_path)

    print(json.dumps({"destination": str(destination), "inventory": str(inventory_path), **inv}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
