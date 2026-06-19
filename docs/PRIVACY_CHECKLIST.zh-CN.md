# 隐私发布清单

发布到 GitHub 前，请逐项检查。

## 绝对不要提交

- 真实姓名、昵称、备注名。
- 原始聊天记录、聊天截图、HTML 导出、JSON 导出、TXT 导出。
- 图片、视频、语音、表情包、文件附件。
- `.db`、`.sqlite`、`.dat`、`.wal`、`.shm`、`.kvdb`。
- 任何密钥、token、cookie、session、数据库 key。
- 手机号、邮箱、微信号、wxid、QQ、地址、学校、公司。
- 带有本机用户名的绝对路径截图或日志。

## 推荐使用的占位符

- `person-a`
- `ex-person-a`
- `friend-a`
- `<private-data-root>`
- `<export-folder>`
- `<codex-skills-root>`
- `D:\CodexPrivate\Personas`

## 本地扫描建议

可以用这些命令做第一轮搜索：

```powershell
rg -n "真实姓名|手机号|wxid_|token|key|cookie|session" .
rg -n "C:\\Users\\|D:\\CodexPrivate\\Exes\\" .
Get-ChildItem -Recurse -File | Where-Object {
  $_.Extension -match "\\.(db|sqlite|dat|wal|shm|mp4|jpg|jpeg|png|gif|mp3|wav|silk)$"
}
```

注意：自动扫描不能替代人工检查。尤其是 README、截图、日志、JSON 里可能藏有隐私。

## GitHub 发布建议

- 第一次发布前先建私有仓库检查。
- 确认没有隐私后再改成公开。
- 如果误提交隐私，不要只删文件；需要重写 Git 历史或废弃仓库。
- 不要在 issue、PR、release notes 里粘贴真实聊天。

## 本项目的原则

公开仓库只保存通用模板和脚本。真实 persona profile 永远留在本机私密目录。
