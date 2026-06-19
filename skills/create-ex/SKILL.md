---
name: create-ex
description: Create, maintain, import data for, and talk with local private persona profiles in Codex. Use this when the user asks to create a personal/ex persona skill, import chat records or media, update persona notes, or generate a thin Codex skill entrypoint that points to private local data.
---

# create-ex for Codex

This skill helps Codex build private, local persona skills from exported chat
material while keeping raw data out of public repositories and project folders.

## Privacy Model

- Keep thin Codex skill entrypoints under your Codex skills directory.
- Keep private source material under a separate private data directory.
- Never copy raw chat logs, images, videos, voice files, stickers, or keys into
  Git repositories.
- Create one dedicated skill per person, named `ex-<person-id>` or another
  non-sensitive identifier.
- Use generated notes as an interpretive aid, not as a claim that the real
  person is present.

Recommended layout:

```text
<private-data-root>/<person-id>/
  profile.json
  source-data/
    chat/
    media/
    notes/
  generated/
    persona.md
    memory.md
    style.md
    manifest.json
  versions/
```

## Create Or Repair A Profile

Run the profile manager from this skill:

```powershell
python "<path-to-this-skill>/scripts/profile_manager.py" create `
  --name "<person-id>" `
  --private-root "D:\CodexPrivate\Personas" `
  --codex-skills-root "$env:USERPROFILE\.codex\skills"
```

This creates:

- a private profile directory under `--private-root`
- a thin Codex skill entrypoint under `--codex-skills-root/ex-<person-id>`
- starter `persona.md`, `memory.md`, `style.md`, and `manifest.json`

## Import Exported Chat Material

After you have an exported folder containing text, JSON, HTML, images, videos,
voice files, stickers, or other media, run:

```powershell
python "<path-to-this-skill>/scripts/import_material.py" `
  --profile "<private-data-root>/<person-id>" `
  --source "<export-folder>" `
  --label "wechat-full-export-YYYYMMDD"
```

The importer copies the folder into `source-data/chat/<label>` and writes a
SHA-256 inventory into `generated/import-<label>-inventory.json`.

## Update Generated Notes

After import, summarize evidence into:

- `generated/persona.md`: voice, temperament, interaction shape
- `generated/memory.md`: important events and relationship context
- `generated/style.md`: phrase patterns, response length, emoji/sticker habits
- `generated/manifest.json`: import status, evidence paths, known gaps

Keep notes evidence-based. Mark direct evidence, user memory, and inference
separately.

## Completeness Checklist

Before treating an import as complete, verify:

- the exported source folder exists and is copied into the private profile
- the inventory file count and byte count match the copied folder
- structured message count is recorded if a JSON/TXT/HTML export exists
- media folders are present when the source claims to include media
- the thin skill entrypoint points to the private profile path
- generated notes are refreshed from the latest import
- no private material is present in the Git repository

## When WeChat Or Other Chat Apps Are Involved

Prefer official migration/backup first, then export from the restored desktop
dataset using a tool appropriate for the app/version. If an app can display the
conversation but Codex cannot read it as files, you still need a structured
export such as JSON, HTML, Markdown, TXT, and copied media folders.

Do not expose raw chat excerpts unless the user explicitly asks for a specific
quote.
