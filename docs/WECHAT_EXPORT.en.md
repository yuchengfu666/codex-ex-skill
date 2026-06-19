# WeChat Export Workflow And Pitfalls

> This document contains general workflow advice only. It does not include any
> private chats or personal identifiers.

## The Easiest Reliable Path

For Codex persona work, the most reliable order is usually:

1. Use WeChat's official chat migration/backup feature on the phone.
2. Restore or migrate the target conversation to WeChat for Windows.
3. Confirm the desktop client can display the expected history.
4. Use a local export tool that supports your current WeChat version.
5. Export JSON/HTML/Markdown/TXT plus media folders.
6. Import that export into a private profile with `import_material.py`.
7. Refresh `persona.md`, `memory.md`, `style.md`, and `manifest.json`.

## Why Not Just Read The WeChat Window?

UI reading is possible but weak as a long-term knowledge base:

- scrolling is fragile
- completeness is hard to prove
- media and voice files are hard to collect reliably
- every future analysis would depend on the UI state
- Codex works better with readable files and inventories

For a skill, structured export is the practical target.

## About Decryption

WeChat local databases are usually not plain SQLite. Version, install channel,
account state, and desktop restore status all matter. General advice:

- use official migration/backup first
- then use a tool that supports the current desktop version
- never publish keys, database files, or raw exports
- never include real wxids, phone numbers, usernames, or contact names in docs

## How To Judge Completeness

Do not rely only on folder size. Check:

- total message count
- first and last message time
- sender split
- image/video/voice/sticker/file folders
- copied folder bytes versus inventory bytes
- existence of JSON/HTML/TXT/Markdown
- whether the last exported message matches the expected date range

A backup UI showing 200 MB and an expanded export folder showing 500 MB can
both be reasonable. Backups may be compressed or stored in internal formats;
exports may contain expanded media files.

## Recommended Export Shape

Private data directory:

```text
source-data/chat/full-export-YYYYMMDD/
  chat.html
  chat.html.json
  chat.md
  chat.txt
  image/
  video/
  voice/
  emoji/
  file/
```

Generated evidence:

```text
generated/import-full-export-YYYYMMDD-inventory.json
generated/manifest.json
generated/persona.md
generated/memory.md
generated/style.md
```

## Common Pitfalls

### Old and new WeChat clients can coexist.

Windows may keep more than one WeChat client. Make sure you are restoring and
exporting from the client that actually contains the full history.

### Official backup succeeded, but the export tool sees only partial history.

The restored data may live in a new version-specific directory. A tool built
for older database layouts may see only old records or search indexes.

### Search indexes are not full records.

FTS/search tables can contain useful text fragments but often miss message
structure, media mappings, voice, stickers, and attachments.

### Media can dominate folder size.

This is normal. Video and voice files often account for most bytes.

### Chinese paths may look broken in PowerShell.

PowerShell display encoding can make valid UTF-8 content look garbled. Verify
with a UTF-8 reader before assuming the file is corrupt.

## Minimum Standard For Codex Use

An import is practically useful when it has:

- structured message files
- media folders
- a hash inventory
- message count and date range
- refreshed generated notes
- a skill entrypoint pointing to the private profile
- no private data in the public repository
