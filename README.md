# Codex Skills

这个仓库用于维护个人 Codex 技能包。

## Skills

- `bid-demo-docx-generator`：从投标/招标要求文档提取建设要求，生成可截图演示系统、系统截图和无手动分页符的 Word 投标文件。

## 使用方式

将需要使用的技能目录复制到本机 Codex 技能目录：

```powershell
Copy-Item -Recurse .\skills\bid-demo-docx-generator $env:USERPROFILE\.codex\skills\
```

## 校验

技能更新后，使用 Codex 内置的 `skill-creator` 校验脚本检查：

```powershell
$env:PYTHONUTF8='1'
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" ".\skills\bid-demo-docx-generator"
```
