# Publishing To GitHub

## Recommended Repository Name

`codex-ex-skill`

## Pre-Publish Checks

```powershell
python scripts/privacy_scan.py .
rg -n "real-name|phone|wxid_[a-zA-Z0-9_]{6,}|token|secret|cookie|session" .
git status --short
```

If `rg` only matches example scan commands in docs, that is usually fine. If it
matches real identifiers, remove them before publishing.

## Publish With GitHub CLI

Log in first:

```powershell
gh auth login
```

Create a public repo and push:

```powershell
gh repo create codex-ex-skill --public --source . --remote origin --push
```

## Private First, Public Later

```powershell
gh repo create codex-ex-skill --private --source . --remote origin --push
```

Review the GitHub page, then switch visibility to public in repository settings.

## After Publishing

- Add topics: `codex`, `skills`, `persona`, `chat-export`, `wechat`, `privacy`.
- Keep the bilingual README visible.
- Do not upload real profiles.
- Do not paste real chats into issues.
