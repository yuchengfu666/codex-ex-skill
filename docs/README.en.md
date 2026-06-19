# Codex Ex Skill Guide

## One-Sentence Summary

This project turns exported chat history into a private local Codex persona
skill. It is useful when you want Codex to analyze a relationship, summarize
memories, or approximate a writing style from evidence, without putting raw
private data in GitHub.

## Architecture

Use two layers:

```text
Codex skills directory
  ex-person-a/
    SKILL.md        # thin entrypoint pointing to private notes

Private data directory
  person-a/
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

The public repository contains templates, docs, and helper scripts. Your real
chat history and media stay in the private data directory on your machine.

## Install

Requirements: Python 3.6+. The examples use Windows PowerShell.

```powershell
git clone <repo-url>
cd codex-ex-skill
```

Create a profile:

```powershell
python skills/create-ex/scripts/profile_manager.py create `
  --name "person-a" `
  --private-root "D:\CodexPrivate\Personas" `
  --codex-skills-root "$env:USERPROFILE\.codex\skills"
```

Use a non-sensitive profile ID if you might ever share screenshots, logs, or
templates.

## Import A Chat Export

Your export folder may contain JSON, HTML, Markdown, TXT, images, videos, voice
files, stickers, and attachments.

```powershell
python skills/create-ex/scripts/import_material.py `
  --profile "D:\CodexPrivate\Personas\person-a" `
  --source "D:\Exports\person-a-full-chat" `
  --label "full-chat-20260620"
```

The importer copies the export into the private profile and writes a SHA-256
inventory so you can verify file counts and bytes later.

## Refresh Codex Notes

After import, ask Codex:

```text
Use the create-ex skill. Read the latest import inventory and exported chat
material. Refresh persona.md, memory.md, style.md, and manifest.json from
evidence. Do not expose raw chat logs.
```

Suggested note roles:

- `persona.md`: interaction style, temperament, emotional patterns
- `memory.md`: verified events, timelines, shared context
- `style.md`: phrase patterns, response length, emoji/sticker habits
- `manifest.json`: import status, evidence paths, counts, known gaps

## Recommendations

- Treat the persona as an interpretive writing aid, not as the real person.
- Separate direct evidence, user memory, and inference.
- Verify completeness before summarizing style.
- Prefer structured exports over UI scraping.
- Keep raw data out of public repos and project folders.

## Lessons Learned

### A chat app showing history is not the same as Codex being able to use it.

Codex works best with readable files: JSON, Markdown, TXT, HTML, and media
folders. A desktop UI is not a durable knowledge base.

### Backup size and export size can differ.

Official backup tools may use compressed or internal formats. A structured
export with copied media may be larger. Check message count, time range, media
folders, and inventory bytes, not only the number shown in the app.

### Search indexes are not full exports.

FTS/search databases can be useful, but they may omit message structure, media
mappings, voice, stickers, and attachments. Use them as supporting evidence,
not as the only source of truth.

### Generated notes must be refreshed after each import.

If `persona.md`, `memory.md`, and `style.md` are stale, Codex will behave as if
the new import does not exist.

## Before Publishing

Check that the repository contains no real names, chat excerpts, screenshots,
database files, tokens, wxids, phone numbers, emails, or private media. See
[Privacy Checklist](PRIVACY_CHECKLIST.en.md).

## Local Smoke Test

The repository includes a fictional sample export:

```powershell
$tmp = Join-Path $env:TEMP "codex-ex-skill-test"
python skills/create-ex/scripts/profile_manager.py create `
  --name "person-a" `
  --private-root (Join-Path $tmp "private") `
  --codex-skills-root (Join-Path $tmp "skills")

python skills/create-ex/scripts/import_material.py `
  --profile (Join-Path $tmp "private\person-a") `
  --source "examples/sample-chat-export" `
  --label "sample-import"
```
