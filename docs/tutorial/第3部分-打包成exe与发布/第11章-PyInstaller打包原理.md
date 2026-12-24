# 第 11 章 PyInstaller 打包原理

> 所属：第 3 部分 · 打包成 exe 与发布 ｜ [返回教程目录](../README.md)

## 11.1 打包命令

在 `scripts\build_exe.bat` 中核心是这一行：

```bat
uv run python -m PyInstaller --onefile --console --name ELIZA --icon "%~dp0..\assets\icon.ico" --distpath release --workpath build --specpath build main.py
```

## 11.2 每个参数的含义

| 参数 | 作用 |
|---|---|
| `uv run` | 在项目虚拟环境里执行命令（自动同步环境，不用 activate） |
| `python -m PyInstaller` | 以模块方式运行 `.venv` 里的 PyInstaller，等价于 `pyinstaller.exe` 但不受 PATH 影响，更稳 |
| `--onefile` | 打成**单个** exe（内部为自解压归档）；默认 `--onedir` 是文件夹 |
| `--console` | 保留控制台黑框。本程序靠 `input()` 交互，必须保留；`--noconsole` 会导致 `input()` 失败 |
| `--name ELIZA` | 产物命名为 `ELIZA.exe` |
| `--icon "%~dp0..\assets\icon.ico"` | 把图标嵌入 exe 的 PE 资源。**必须写绝对路径**：PyInstaller 会把相对图标路径解析到 `--workpath`（即 `build\`）下，写成相对路径会找不到文件 |
| `--distpath release` | 最终产物输出到 `release\`（默认 `dist\`） |
| `--workpath build` | 中间文件（分析结果、引导程序拷贝、toc 等）放 `build\` |
| `--specpath build` | `.spec` 打包配方也写入 `build\`，不污染项目根目录 |
| `main.py` | 入口脚本 |

## 11.3 打包时发生了什么

1. **静态分析**：从 `main.py` 出发顺着 `import` 找出所有用到的模块（`re`、`random` 及标准库内部依赖）；
2. **编译收集**：编译成字节码，收集 Python 运行时（`python313.dll`）、标准库模块、资源；
3. **生成引导程序**：PyInstaller 自带一个 C 写的 bootloader（exe 外壳），把运行时和资源打包成一个归档（onefile 模式下追加在 exe 尾部），再把 `assets\icon.ico` 的各尺寸图像作为 PE 资源（`RT_GROUP_ICON` / `RT_ICON`）写入 exe；
4. **运行时**：双击 exe → bootloader 把归档解压到 `%TEMP%\_MEIxxxxxx\` → 启动 Python 解释器执行你的脚本 → 退出时清理临时目录。

因此生产机**不需要装 Python**；代价是：exe 约 8.3 MB、首次启动多 1～2 秒。

## 11.4 打包后的验收

```powershell
.\scripts\build_exe.bat
dir .\release
.\release\ELIZA.exe
```

✅ 应看到：

- `release\ELIZA.exe` 约 **8.3 MB**（8,330,000 字节左右；未嵌入图标时约 8.2 MB，图标另加约 124 KB）；
- 启动横幅 `Therapist-v1.0.1: ...`；能对话；`quit` 正常退出；
- `git status` 仍是 clean（产物都被 `.gitignore` 忽略，仓库不被污染）。

> 判断 exe 是否损坏的一个经验值：如果大小只有几百 KB 且运行报 `Could not load PyInstaller's embedded PKG archive`，说明打包中途失败留下半成品，重新打包即可（见第 18 章）。

---

[← 上一章：第 10 章 git 首次提交与打标签](../第2部分-从零搭建项目/第10章-git首次提交与打标签.md) ｜ [返回目录](../README.md) ｜ [下一章：第 12 章 自定义 exe 图标 →](第12章-自定义exe图标.md)
