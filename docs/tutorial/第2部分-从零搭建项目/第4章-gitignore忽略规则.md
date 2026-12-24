# 第 4 章 `.gitignore`：什么不该进仓库

> 所属：第 2 部分 · 从零搭建项目（步骤篇） ｜ [返回教程目录](../README.md)

**必须在第一次提交之前建好**。`.gitignore` 是一个**文件**（不是文件夹），每行一条忽略规则：

```
.venv/
__pycache__/
*.pyc
build/
dist/
release/
*.spec
ELIZA.exe
```

创建命令（注意 `Set-Content` 写文件，不能用 `mkdir`）：

```powershell
@(".venv/","__pycache__/","*.pyc","build/","dist/","release/","*.spec","ELIZA.exe") | Set-Content -LiteralPath ".gitignore" -Encoding utf8
```

**原理与作用**：

- 末尾带 `/` 表示只匹配目录（`.venv/`、`__pycache__/`、`build/` 等）；
- `*.pyc`、`*.spec` 通配后缀；
- `.venv/`：虚拟环境可由 `uv sync` 重建，体积大、含本机路径，不进仓库；
- `release/`、`build/`、`ELIZA.exe`：打包产物是可再生的二进制，每次改代码都产生新 diff，不进仓库；
- `__pycache__/`：Python 字节码缓存，自动生成。

✅ 验证：`dir .gitignore` 的 `Mode` 是 `-a----`（文件）而不是 `d-----`（目录）；后续 `git status` 看不到 `.venv`、`__pycache__`、`release`。

---

[← 上一章：第 3 章 创建项目骨架](第3章-创建项目骨架.md) ｜ [返回目录](../README.md) ｜ [下一章：第 5 章 用 uv 管理依赖 →](第5章-用uv管理依赖.md)
