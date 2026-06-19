# Codex Ex Skill / Codex 前任 Skill

Build private, local persona skills for Codex from exported chat history, while
keeping raw conversations, media, and names out of your Git repository.

用导出的聊天记录为 Codex 构建本地私密 persona / 前任 skill，同时把原始聊天、
图片、视频、语音、真实姓名和密钥留在本机私密目录，不进入公开仓库。

## What It Does / 它是做什么的

This project provides a Codex-ready skill template and helper scripts for:

- creating one thin Codex skill entrypoint per person
- storing private source data outside the repository
- importing exported chat folders with images, videos, voice, stickers, files
- writing SHA-256 inventories for completeness checks
- maintaining evidence-based `persona.md`, `memory.md`, `style.md`, and
  `manifest.json`
- avoiding accidental privacy leaks before publishing your workflow

这个项目提供一套适合 Codex 的前任/persona skill 模板和辅助脚本，用来：

- 为每个对象创建一个很薄的 Codex skill 入口
- 把真实聊天记录和媒体放在本地私密目录，不放进 GitHub
- 导入包含文字、图片、视频、语音、表情、文件的聊天导出包
- 生成 SHA-256 完整性清单
- 维护基于证据的 `persona.md`、`memory.md`、`style.md`、`manifest.json`
- 在开源/分享前降低隐私泄露风险

## Quick Start / 快速开始

Requirements: Python 3.6+ and PowerShell on Windows for the examples below.

环境要求：Python 3.6+。下面示例使用 Windows PowerShell。

```powershell
git clone <this-repo>
cd codex-ex-skill

python skills/create-ex/scripts/profile_manager.py create `
  --name "person-a" `
  --private-root "D:\CodexPrivate\Personas" `
  --codex-skills-root "$env:USERPROFILE\.codex\skills"

python skills/create-ex/scripts/import_material.py `
  --profile "D:\CodexPrivate\Personas\person-a" `
  --source "D:\Exports\person-a-full-chat" `
  --label "full-chat-20260620"
```

Then ask Codex to refresh:

```text
Use the create-ex skill to summarize the latest import into persona.md,
memory.md, style.md, and manifest.json. Do not expose raw chat logs.
```

然后让 Codex 刷新生成笔记：

```text
使用 create-ex skill，把最新导入的聊天记录总结到 persona.md、memory.md、
style.md、manifest.json。不要暴露原始聊天内容。
```

## Documentation / 文档

- [中文完整指南](docs/README.zh-CN.md)
- [English Guide](docs/README.en.md)
- [微信导出路线与踩坑说明](docs/WECHAT_EXPORT.zh-CN.md)
- [WeChat Export Workflow And Pitfalls](docs/WECHAT_EXPORT.en.md)
- [隐私发布清单](docs/PRIVACY_CHECKLIST.zh-CN.md)
- [Privacy Checklist](docs/PRIVACY_CHECKLIST.en.md)
- [故障排查](docs/TROUBLESHOOTING.zh-CN.md)
- [Troubleshooting](docs/TROUBLESHOOTING.en.md)
- [发布到 GitHub](docs/PUBLISHING.zh-CN.md)
- [Publishing To GitHub](docs/PUBLISHING.en.md)

## Repository Safety / 仓库安全原则

This repository should contain templates, docs, and scripts only. It should not
contain real chat exports, real person names, screenshots, database keys,
decrypted databases, or private media.

这个仓库只应该包含模板、文档和脚本，不应该包含真实聊天导出、真实姓名、截图、
数据库密钥、解密后的数据库或私密媒体。

Run the privacy scan before publishing:

```powershell
python scripts/privacy_scan.py .
```

发布前请运行隐私扫描：

```powershell
python scripts/privacy_scan.py .
```

## Why This Exists / 为什么需要它

Desktop chat apps can display history, but Codex needs files it can inspect:
JSON, Markdown, TXT, HTML, images, videos, voice files, and inventories. This
project turns a messy local recovery workflow into a repeatable, privacy-aware
Codex skill workflow.

聊天软件能显示历史记录，不代表 Codex 能稳定读取它。Codex 需要可检查的文件：
JSON、Markdown、TXT、HTML、图片、视频、语音和清单。这个项目把混乱的本地
恢复流程整理成可重复、重视隐私的 Codex skill 工作流。

## License / 许可证

MIT
