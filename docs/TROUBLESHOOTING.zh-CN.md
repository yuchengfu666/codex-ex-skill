# 故障排查

## Codex 没有触发 skill

检查：

- `SKILL.md` 是否在 Codex skills 目录下的一级子目录中。
- frontmatter 是否有 `name` 和 `description`。
- 用户请求是否明确提到了创建 persona、导入聊天、更新记忆等触发词。

## 生成的 skill 入口能触发，但找不到私密资料

检查 `ex-<person-id>/SKILL.md` 里的 profile 路径是否存在。移动私密目录后，需要重新运行：

```powershell
python skills/create-ex/scripts/profile_manager.py create `
  --name "person-a" `
  --private-root "D:\CodexPrivate\Personas" `
  --codex-skills-root "$env:USERPROFILE\.codex\skills"
```

## 导入后文件数不对

检查：

- `--source` 是否指向导出目录的最内层，而不是上一级空目录。
- 是否有权限读取全部媒体文件。
- 复制过程中是否有杀毒软件或同步盘锁定文件。
- `generated/import-<label>-inventory.json` 的 `file_count` 和实际目录是否一致。

## 中文路径或中文文件名乱码

优先确认文件本身是否是 UTF-8。PowerShell 显示乱码不一定代表文件损坏。

用 Python 检查：

```powershell
python -c "from pathlib import Path; print(Path('path/to/file.md').read_text(encoding='utf-8')[:200])"
```

## 导入很慢

脚本会为每个文件计算 SHA-256。大量视频、语音、图片会比较慢，这是为了后续完整性核验。

## Codex 输出过于“编”

让 Codex 重新读取：

- `generated/manifest.json`
- 最新 inventory
- `persona.md`
- `memory.md`
- `style.md`

并明确要求区分“直接证据 / 用户记忆 / 推断”。如果缺少证据，就写未知。

## 想开源自己的改版

先跑隐私扫描：

```powershell
python scripts/privacy_scan.py .
```

再人工检查所有 README、docs、examples、scripts。
