# Privacy Checklist

Before publishing to GitHub, check every item.

## Never Commit

- real names, nicknames, contact remarks
- raw chat logs, screenshots, HTML exports, JSON exports, TXT exports
- images, videos, voice files, stickers, attachments
- `.db`, `.sqlite`, `.dat`, `.wal`, `.shm`, `.kvdb`
- keys, tokens, cookies, sessions, database keys
- phone numbers, emails, wxids, addresses, schools, companies
- screenshots or logs containing local usernames or private paths

## Recommended Placeholders

- `person-a`
- `ex-person-a`
- `friend-a`
- `<private-data-root>`
- `<export-folder>`
- `<codex-skills-root>`
- `D:\CodexPrivate\Personas`

## Local Scan Ideas

```powershell
rg -n "real-name|phone|wxid_|token|key|cookie|session" .
rg -n "C:\\Users\\|D:\\CodexPrivate\\Exes\\" .
Get-ChildItem -Recurse -File | Where-Object {
  $_.Extension -match "\\.(db|sqlite|dat|wal|shm|mp4|jpg|jpeg|png|gif|mp3|wav|silk)$"
}
```

Automated scans are not enough. Review README files, screenshots, logs, and
JSON by hand.

## GitHub Publishing Advice

- Publish privately first if you are unsure.
- Make it public only after privacy review.
- If private material is committed, deleting the file is not enough; rewrite
  history or abandon the repository.
- Do not paste real chat content into issues, pull requests, or release notes.

## Project Rule

The public repository stores generic templates and scripts only. Real persona
profiles stay in private local folders.
