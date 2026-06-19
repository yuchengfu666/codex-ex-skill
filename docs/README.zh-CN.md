# Codex 前任 Skill 完整指南

## 一句话说明

这是一个把聊天记录整理成本地 Codex persona skill 的模板。它适合用在“我有一份
导出的聊天记录，希望 Codex 能根据这些记录分析、总结、模仿语气或帮助我整理记忆”
这类场景。

它不上传你的聊天记录，也不要求把私密数据放进 GitHub。公开仓库只保存通用模板、
脚本和说明；真实资料应该只留在你自己的电脑里。

## 核心设计

推荐把系统分成两层：

```text
Codex skills 目录
  ex-person-a/
    SKILL.md        # 很薄的入口，只写“资料在哪里，使用前读哪些 notes”

私密数据目录
  person-a/
    profile.json
    source-data/
      chat/         # 导出的聊天记录和媒体
      media/
      notes/
    generated/
      persona.md    # 性格/互动风格
      memory.md     # 记忆/事件线索
      style.md      # 语言风格
      manifest.json # 导入状态、证据、缺口
    versions/
```

这样做的好处：

- Codex 能自动发现 skill。
- 大文件和隐私文件不挤在系统盘和仓库里。
- 公开分享模板时不会带出私人聊天。
- 每个人一个独立 profile，后续维护更清楚。

## 安装步骤

环境要求：Python 3.6+。示例命令使用 Windows PowerShell。

### 1. 克隆仓库

```powershell
git clone <repo-url>
cd codex-ex-skill
```

### 2. 创建一个 persona profile

```powershell
python skills/create-ex/scripts/profile_manager.py create `
  --name "person-a" `
  --private-root "D:\CodexPrivate\Personas" `
  --codex-skills-root "$env:USERPROFILE\.codex\skills"
```

建议 `--name` 使用不敏感 ID，比如 `person-a`、`ex-2024`、`friend-a`。
如果你不希望真实姓名出现在电脑路径或截图里，不要把真实姓名当作 profile 名。

### 3. 准备聊天导出包

导出包可以包含：

- `.json`
- `.html`
- `.md`
- `.txt`
- 图片
- 视频
- 语音
- 表情/贴纸
- 文件附件

重点不是格式多漂亮，而是 Codex 能读取，并且媒体文件还在。

### 4. 导入聊天导出包

```powershell
python skills/create-ex/scripts/import_material.py `
  --profile "D:\CodexPrivate\Personas\person-a" `
  --source "D:\Exports\person-a-full-chat" `
  --label "full-chat-20260620"
```

导入器会：

- 复制导出包到 `source-data/chat/<label>`
- 计算每个文件的 SHA-256
- 写出 `generated/import-<label>-inventory.json`
- 更新 `generated/manifest.json`

### 5. 让 Codex 刷新生成笔记

导入后对 Codex 说：

```text
使用 create-ex skill，读取最新导入清单和聊天导出，把 persona.md、memory.md、
style.md、manifest.json 更新成基于证据的版本。不要引用大段原始聊天。
```

建议生成笔记遵循：

- `persona.md`：这个人的互动气质、情绪表达方式、关系节奏。
- `memory.md`：确定发生过的事件、时间线、共同语境。
- `style.md`：句子长度、常用词、表情/贴纸习惯、回复节奏。
- `manifest.json`：消息数、文件数、时间范围、已知缺口。

## 使用建议

### 不要追求“像真人一样”

这个 skill 的定位不是复活某个人，而是用本地证据帮助 Codex 理解一段关系或一种
表达风格。公开说明和生成笔记里都应该保留这个边界。

### 不要直接让 Codex 编故事

如果没有足够证据，就写“未确认”。如果只是用户记忆，就标记为“用户回忆”。
如果是从聊天中推断出来的，就标记为“推断”。

### 先完整性，再风格

先确认：

- 消息数量是多少
- 时间范围到哪一天
- 图片/视频/语音是否存在
- 导出清单和实际文件数是否一致

再去总结语气和 persona。否则很容易用一小段样本误判整个人。

## 我踩过的坑

### 坑 1：微信客户端能看到，不代表 Codex 能用

人可以打开微信窗口翻聊天，但 Codex 更适合读取文件。要长期稳定使用，最好导出为
JSON/HTML/Markdown/TXT 加媒体目录。

### 坑 2：备份大小和导出大小可能不一致

官方备份可能是压缩/内部格式；导出的结构化文本和媒体目录可能更大。判断完整性不要
只看 MB，要看消息数、时间范围、媒体目录和清单。

### 坑 3：把真实姓名放进 skill 名会泄露隐私

如果你要开源模板，不要把真实姓名、头像、截图、聊天片段、路径用户名放进仓库。
公开版建议使用 `person-a` 这类占位名。

### 坑 4：只导出 FTS/搜索索引不够

搜索索引通常只覆盖文本，可能缺少完整消息结构、图片、语音、撤回、文件、表情映射。
它可以作为辅助证据，但不应当当作完整导出。

### 坑 5：生成笔记需要刷新

导入新数据后，如果不更新 `persona.md`、`memory.md`、`style.md`，Codex 还是会依据旧
摘要工作。

## 发布到 GitHub 前

至少检查：

- 没有真实姓名
- 没有聊天原文
- 没有截图
- 没有 `.db`、`.sqlite`、`.dat`、`.mp4`、`.jpg` 等私密数据
- 没有密钥、token、微信 wxid、手机号、邮箱
- 文档里的路径都是示例路径

详见 [隐私发布清单](PRIVACY_CHECKLIST.zh-CN.md)。

## 本地自测

仓库自带一个虚构示例导出包，可以这样测试脚本：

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
