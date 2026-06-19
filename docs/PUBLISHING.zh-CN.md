# 发布到 GitHub

## 推荐仓库名

`codex-ex-skill`

## 发布前检查

```powershell
python scripts/privacy_scan.py .
rg -n "真实姓名|手机号|wxid_[a-zA-Z0-9_]{6,}|token|secret|cookie|session" .
git status --short
```

`rg` 如果只命中文档里的示例搜索语句，通常没问题；如果命中真实身份信息，先删除再提交。

## 使用 GitHub CLI 发布

先登录：

```powershell
gh auth login
```

然后创建公开仓库并推送：

```powershell
gh repo create codex-ex-skill --public --source . --remote origin --push
```

## 如果想先私有再公开

```powershell
gh repo create codex-ex-skill --private --source . --remote origin --push
```

确认 GitHub 页面没有隐私内容后，再在 GitHub 网页设置里改成 public。

## 发布后建议

- 给仓库加 topics：`codex`、`skills`、`persona`、`chat-export`、`wechat`、`privacy`。
- 在 README 顶部保留中英文简介。
- 不要上传真实 profile。
- 不要在 issue 里贴真实聊天记录。
