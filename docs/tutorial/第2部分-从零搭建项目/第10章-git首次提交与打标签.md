# 第 10 章 git 首次提交与打标签

> 所属：第 2 部分 · 从零搭建项目（步骤篇） ｜ [返回教程目录](../README.md)

```powershell
git status
git add .
git commit -m "feat: 初始化 ELIZA 项目（uv + 测试 + 打包脚本）"
git tag v1.0.0
git log --oneline
```

**每一步在做什么**：

1. `git status`：提交前核对清单，确认只有源码、配置、文档，没有 `.venv/`、`__pycache__/`、`release/`；
2. `git add .`：把当前目录所有未被忽略的改动放入**暂存区**；
3. `git commit -m "..."`：把暂存区固化为一条提交记录；消息前缀 `feat:` 是约定式提交（`feat` 新功能、`fix` 修复、`docs` 文档、`test` 测试、`chore` 杂务）；
4. `git tag v1.0.0`：给当前提交贴发布标签，以后可 `git checkout v1.0.0` 精确回到这一版；
5. `git log --oneline`：一行一条查看历史，确认提交成功。

✅ 验证：`git status` 显示 `nothing to commit, working tree clean`；`git tag` 显示 `v1.0.0`。

之后每次完整发版：`git add .` → `git commit -m "release: vX.Y.Z 说明"` → `git tag vX.Y.Z`。

---

[← 上一章：第 9 章 项目文档：README 与 CHANGELOG](第9章-项目文档.md) ｜ [返回目录](../README.md) ｜ [下一章：第 11 章 PyInstaller 打包原理 →](../第3部分-打包成exe与发布/第11章-PyInstaller打包原理.md)
