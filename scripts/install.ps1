param(
  [string]$CodexSkillsRoot = "$env:USERPROFILE\.codex\skills"
)

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$source = Join-Path $repoRoot "skills\create-ex"
$target = Join-Path $CodexSkillsRoot "create-ex"

if (!(Test-Path -LiteralPath $source)) {
  throw "Cannot find skill source: $source"
}

New-Item -ItemType Directory -Force -Path $CodexSkillsRoot | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse -Force

Write-Host "Installed create-ex skill to: $target"
Write-Host "Next: ask Codex to use the create-ex skill, or run profile_manager.py to create a profile."
