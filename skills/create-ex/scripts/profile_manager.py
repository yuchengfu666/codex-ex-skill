#!/usr/bin/env python3
"""Create or repair a private persona profile and thin Codex skill entrypoint."""

import argparse
import datetime as dt
import json
from pathlib import Path


def now():
    return dt.datetime.now().isoformat(timespec="seconds")


def write_if_missing(path, content):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def create_profile(name, private_root, codex_skills_root):
    profile_root = private_root / name
    generated = profile_root / "generated"
    skill_root = codex_skills_root / f"ex-{name}"

    for folder in [
        profile_root / "source-data" / "chat",
        profile_root / "source-data" / "media",
        profile_root / "source-data" / "notes",
        generated,
        profile_root / "versions",
        skill_root,
    ]:
        folder.mkdir(parents=True, exist_ok=True)

    profile = {
        "name": name,
        "created_at": now(),
        "updated_at": now(),
        "data_dir": str(profile_root),
        "skill_dir": str(skill_root),
        "source_policy": "Raw private data stays under the private profile directory.",
        "current_import_status": "profile_created_waiting_for_import",
    }
    profile_path = profile_root / "profile.json"
    if profile_path.exists():
        existing = json.loads(profile_path.read_text(encoding="utf-8"))
        existing.update(
            {
                "name": name,
                "updated_at": now(),
                "data_dir": str(profile_root),
                "skill_dir": str(skill_root),
            }
        )
        profile = existing
    profile_path.write_text(json.dumps(profile, ensure_ascii=False, indent=2), encoding="utf-8")

    manifest = {
        "schema": "codex-create-ex-manifest/v1",
        "name": name,
        "updated_at": now(),
        "profile_root": str(profile_root),
        "skill_entrypoint": str(skill_root / "SKILL.md"),
        "status": "profile_created_waiting_for_import",
        "source_items": [],
        "generated_notes": [],
        "known_gaps": ["No chat export has been imported yet."],
    }
    write_if_missing(generated / "manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2))
    write_if_missing(
        generated / "persona.md",
        f"# {name} Persona Notes\n\nNo source material has been imported yet.\n",
    )
    write_if_missing(
        generated / "memory.md",
        f"# {name} Memory Notes\n\nNo source material has been imported yet.\n",
    )
    write_if_missing(
        generated / "style.md",
        f"# {name} Style Notes\n\nNo source material has been imported yet.\n",
    )

    skill_md = f"""---
name: ex-{name}
description: Talk with or analyze the local private profile for {name}. Use when the user asks to invoke this persona, update its memory/persona/style, or analyze imported chat material for this profile.
---

# ex-{name}

Private profile data is stored at:

```text
{profile_root}
```

Before responding in this persona, read the generated notes when available:

- `{generated / "persona.md"}`
- `{generated / "memory.md"}`
- `{generated / "style.md"}`
- `{generated / "manifest.json"}`

Use the profile as an interpretive writing aid, not as a claim that the real
person is present. If evidence is missing, say what is inferred. Do not expose
raw private chat records unless the user specifically asks for a quoted excerpt.
"""
    (skill_root / "SKILL.md").write_text(skill_md, encoding="utf-8")

    print(json.dumps({"profile": str(profile_root), "skill": str(skill_root)}, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command")
    create = sub.add_parser("create", help="Create or repair a private persona profile.")
    create.add_argument("--name", required=True, help="Non-sensitive person identifier.")
    create.add_argument("--private-root", required=True, type=Path, help="Private data root.")
    create.add_argument("--codex-skills-root", required=True, type=Path, help="Codex skills root.")
    args = parser.parse_args()

    if args.command == "create":
        create_profile(args.name, args.private_root, args.codex_skills_root)
    else:
        parser.print_help()
        raise SystemExit(2)


if __name__ == "__main__":
    main()
