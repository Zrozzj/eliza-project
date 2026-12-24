# 第 5 章 用 uv 管理依赖

> 所属：第 2 部分 · 从零搭建项目（步骤篇） ｜ [返回教程目录](../README.md)

```powershell
uv add --dev pyinstaller
```

**这一条命令做了什么**：

1. 在 `pyproject.toml` 追加：

   ```toml
   [dependency-groups]
   dev = [
       "pyinstaller>=6.22.3",
   ]
   ```

2. 创建 `.venv/` 虚拟环境；
3. 在其中安装 PyInstaller 及其依赖（`altgraph`、`pefile`、`pywin32-ctypes` 等）；
4. 生成 `uv.lock`，锁定全部依赖的确切版本。

**为什么用 `--dev`**：PyInstaller 只在打包时用，程序运行本身零第三方依赖（只用 `re`、`random`），所以归入"开发依赖组 `dev`"，与运行依赖 `dependencies` 区分开，语义清晰。

✅ 验证：命令末尾显示 `Installed xx packages`；`dir` 出现 `.venv`、`uv.lock`；`git status` 能看到 `uv.lock`、`pyproject.toml`，**没有 `.venv`**。

---

[← 上一章：第 4 章 `.gitignore`：什么不该进仓库](第4章-gitignore忽略规则.md) ｜ [返回目录](../README.md) ｜ [下一章：第 6 章 改造 `main.py` →](第6章-改造main.py.md)
