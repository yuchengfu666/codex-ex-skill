# Troubleshooting

## Codex Does Not Trigger The Skill

Check:

- `SKILL.md` is inside a first-level subdirectory of the Codex skills root.
- frontmatter contains `name` and `description`.
- the user request clearly mentions persona creation, chat import, memory
  updates, or similar triggers.

## The Skill Triggers But Cannot Find Private Data

Check the profile path inside `ex-<person-id>/SKILL.md`. If you moved the
private directory, rerun:

```powershell
python skills/create-ex/scripts/profile_manager.py create `
  --name "person-a" `
  --private-root "D:\CodexPrivate\Personas" `
  --codex-skills-root "$env:USERPROFILE\.codex\skills"
```

## Imported File Count Looks Wrong

Check:

- `--source` points at the actual export folder, not an empty parent folder.
- all media files are readable.
- antivirus or sync software did not lock files during copy.
- `generated/import-<label>-inventory.json` matches the copied folder.

## Chinese Paths Look Garbled

PowerShell display encoding can be misleading. Verify the file with UTF-8:

```powershell
python -c "from pathlib import Path; print(Path('path/to/file.md').read_text(encoding='utf-8')[:200])"
```

## Import Is Slow

The importer hashes every file with SHA-256. Large video, image, and voice
folders take time, but this makes completeness checks possible later.

## Codex Hallucinates Too Much

Ask Codex to reread:

- `generated/manifest.json`
- latest inventory
- `persona.md`
- `memory.md`
- `style.md`

Require it to separate direct evidence, user memory, and inference.

## Publishing Your Own Fork

Run:

```powershell
python scripts/privacy_scan.py .
```

Then manually review README, docs, examples, and scripts.
