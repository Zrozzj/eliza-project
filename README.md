<div align="center">

# ELIZA 聊天机器人

**一个用纯 Python 标准库实现的规则版 ELIZA 心理治疗师对话程序**  
从一个单文件脚本，到一个可测试、可打包、可发布、可维护的完整小项目

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/managed%20with-uv-DE5FE9)](https://docs.astral.sh/uv/)
[![PyInstaller](https://img.shields.io/badge/packaged%20with-PyInstaller-yellow)](https://pyinstaller.org/)
[![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11%20x64-0078D6?logo=windows&logoColor=white)](#-快速开始)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-unittest-brightgreen)](tests/test_eliza.py)

[项目简介](#-项目简介) · [快速开始](#-快速开始) · [项目结构](#️-项目结构) · [教程文档](#-教程文档) · [参与贡献](CONTRIBUTING.md)

</div>

---

## 📖 项目简介

**ELIZA** 是 1966 年美国麻省理工学院（MIT）Joseph Weizenbaum 编写的早期自然语言对话程序，名字取自《卖花女》（Pygmalion）中的 Eliza Doolittle。它最有名的脚本叫 **DOCTOR**，模拟一位罗杰斯式（人本主义）心理治疗师：程序并不真正理解用户在说什么，而是靠关键词识别与反问，引导用户自己继续讲下去。

它的核心手法只有三条：

1. **关键词 / 模式匹配**：例如用户说 `I need ...`，就反问 `Why do you need ...?`；
2. **模板回复**：把用户原话的片段套进预设句式；
3. **人称代词互换**：`my → your`、`I → you`，让反问读起来自然。

ELIZA 没有理解能力，却常让人产生“被理解”的错觉，是对话系统与自然语言处理领域的重要历史里程碑。本项目是它的一个极简教学复刻版。

**这个项目可以用来做什么？**

- **学习**：一个完整的小型 Python 工程样本，涵盖正则表达式、字典规则库、函数拆分、单元测试、uv 环境管理、git 版本管理、PyInstaller 打包与 GitHub 开源项目规范；
- **演示**：命令行交互程序、规则驱动对话、代词反转技巧；
- **消遣**：输入英文句子，体验 1960 年代“AI 聊天”是什么感觉；
- **二次开发**：规则和模板集中在 `main.py` 顶部的 `rules` 字典和 `pronoun_swap` 表里，改几行就能定制自己的对话机器人。

## ✨ 特性

- **零运行时依赖**：只使用 Python 标准库，逻辑清晰、易于阅读；
- **规则驱动**：正则匹配 → 捕获关键短语 → 代词反转 → 随机模板回复，按规则插入顺序决定优先级；
- **可测试**：`unittest` 覆盖规则匹配与代词转换，改代码后一条命令验证；
- **可移植**：PyInstaller 打成单文件 `release\ELIZA.exe`，没有 Python 的 Windows 电脑双击即用；
- **可自定义图标**：内置 `scripts/make_icon.py`，把任意方形图片转成含 6 种尺寸的规范 ICO；
- **工程化配套**：uv 锁依赖、git 语义化版本标签、Issue/PR 模板、CI 跨平台测试与自动打包 Release；
- **零基础教程**：配套 21 章中文分步教程，从建目录一直讲到部署与日常维护。

## 🚀 快速开始

### 前置要求

- 开发机：Windows 10/11 x64、[uv](https://docs.astral.sh/uv/)（自动管理 Python，无需单独安装）、[git](https://git-scm.com/)
- 生产机（运行 exe 的干净电脑）：**什么都不需要装**，只要有 `release\ELIZA.exe` 即可

### 运行源码（开发机）

```powershell
# 方式一：一键同步环境并运行
uv sync
uv run python main.py

# 方式二：直接双击 scripts\run.bat
```

启动后显示 `Therapist-v1.0.1: Hello! How can I help you today?`，输入英文句子回车，输入 `quit` / `exit` / `bye` 退出。

```text
Therapist-v1.0.1: Hello! How can I help you today?
You: I need some help with my project.
Therapist: Are you sure you need some help with my project?
You: My mother is not happy with my work.
Therapist: Tell me more about your mother.
You: quit
Therapist: Goodbye. It was nice talking to you.
```

### 运行测试

```powershell
uv run python -m unittest discover -s tests -v
```

### 打包成独立 exe（发版 / 拷到生产机）

```powershell
.\scripts\build_exe.bat
```

打包完成后产物位于 `release\ELIZA.exe`（约 8 MB），**把这一个文件拷到生产机双击即可**，不需要 Python、uv 或项目里的其他文件。

> 图标来源：`assets\icon.png` 经 `scripts\make_icon.py` 生成 `assets\icon.ico`，打包脚本会自动嵌入。更换图标见 [教程第 12 章](docs/tutorial/第3部分-打包成exe与发布/第12章-自定义exe图标.md)。

## 🗂️ 项目结构

```text
eliza-project/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md              # Bug 报告模板
│   │   └── feature_request.md         # 功能建议模板
│   ├── workflows/
│   │   ├── ci.yml                     # CI：双平台跑测试 + Windows 打包冒烟
│   │   └── release.yml                # 推送 v* 标签自动构建并发布 GitHub Release
│   ├── dependabot.yml                 # 每周检查 uv 与 Actions 依赖更新
│   └── PULL_REQUEST_TEMPLATE.md       # PR 模板
├── assets/
│   ├── icon.png                       # 图标源图（方形透明 PNG）
│   └── icon.ico                       # 规范多尺寸 ICO（16/32/48/64/128/256）
├── docs/
│   └── tutorial/                      # 21 章分步教程（见下方“教程文档”）
├── scripts/
│   ├── run.bat                        # 开发时双击运行源码
│   ├── build_exe.bat                  # 双击一键打包到 release\ELIZA.exe
│   └── make_icon.py                   # PNG → 规范多尺寸 ICO 转换脚本
├── tests/
│   └── test_eliza.py                  # unittest 单元测试
├── .editorconfig                      # 编辑器风格约定
├── .gitattributes                     # 换行符与二进制处置规则
├── .gitignore                         # 忽略虚拟环境、缓存与打包产物
├── .python-version                    # 固定 Python 3.13
├── CHANGELOG.md                       # 版本更新记录（Keep a Changelog）
├── CODE_OF_CONDUCT.md                 # 贡献者行为准则
├── CONTRIBUTING.md                    # 贡献指南
├── LICENSE                            # MIT 许可证
├── SECURITY.md                        # 安全策略与漏洞报告方式
├── README.md                          # 本文件
├── main.py                            # 核心源码：规则库 + 代词反转 + 主循环
├── pyproject.toml                     # 项目元数据与开发依赖声明
├── uv.lock                            # 依赖锁文件（精确版本）
└── release/                           # 打包产物目录（不进 git，打包后生成）
```

### 核心文件说明

| 文件 / 目录 | 作用 |
|---|---|
| `main.py` | 唯一核心源码：`__version__`、`rules` 规则库、`pronoun_swap` 代词表、`swap_pronouns()`、`respond()`、命令行主循环 |
| `tests/test_eliza.py` | 两个 `unittest` 用例，保护规则匹配与代词转换行为 |
| `scripts/run.bat` | 切到项目根后执行 `uv run python main.py` |
| `scripts/build_exe.bat` | 切到项目根 → `uv sync` → 调用 PyInstaller 打包 → 清理 `build\` → 提示产物路径；含失败检查 |
| `scripts/make_icon.py` | 把 `assets\icon.png` 居中裁方并生成 6 尺寸 `assets\icon.ico` |
| `pyproject.toml` / `uv.lock` / `.python-version` | 声明项目、锁定依赖（开发依赖仅 PyInstaller）、固定 Python 3.13 |
| `.github/` | 开源协作配套：Issue/PR 模板、CI、Release 工作流、Dependabot |
| `LICENSE` / `CONTRIBUTING.md` / `CODE_OF_CONDUCT.md` / `SECURITY.md` | 开源项目的社区健康文件 |
| `docs/tutorial/` | 从零搭建本项目的完整教程（21 章） |
| `release/ELIZA.exe` | 自包含单文件 exe（约 8 MB），生产机只需要它；被 `.gitignore` 忽略 |

## 🧠 工作原理

1. **启动**：打印带版本号的问候语，进入 `while True` 循环，用 `input()` 读取用户输入；
2. **退出判断**：`strip().lower()` 后等于 `quit` / `exit` / `bye` 就告别并退出；
3. **规则匹配**：按 `rules` 字典的插入顺序逐条用 `re.search(..., re.IGNORECASE)` 匹配，顺序即优先级，第一条命中的规则直接返回；
4. **捕获短语**：若模式含捕获组就取第 1 组内容（如 `I need (.*)` 从 `I need some help` 中捕获 `some help`）；
5. **代词反转**：`swap_pronouns()` 转小写、按空白切词后用 `pronoun_swap` 表逐词替换（`my → your`、`I → you` 等）；
6. **生成回复**：`random.choice()` 随机选一条模板，用 `.format()` 把转换后的短语填进去并输出。

## 📚 教程文档

项目附带一套**给零基础读者的实战教程**，以本项目为真实案例，讲清“如何把一个 `.py` 脚本包装成可维护、可打包、可发布的完整项目”，并单独讲解 PowerShell / uv / git / bat 指令的原理与在项目中的体现。

👉 **从 [教程总目录](docs/tutorial/README.md) 开始阅读**

| 部分 | 内容 | 章节 |
|---|---|---|
| 第 1 部分 | 认识项目与工具 | 第 1–2 章：起点与终点、工具准备 |
| 第 2 部分 | 从零搭建项目 | 第 3–10 章：初始化 uv / git、`.gitignore`、改造 `main.py`、单元测试、批处理脚本、项目文档、首次提交与标签 |
| 第 3 部分 | 打包成 exe 与发布 | 第 11–13 章：PyInstaller 原理、自定义图标、部署到生产环境与日常维护 |
| 第 4 部分 | 指令原理与作用手册 | 第 14–17 章：PowerShell、uv、git、批处理 bat 指令 |
| 第 5 部分 | 附录 | 第 18–21 章：常见问题排查、学习路线、完整命令回放、术语表 |

## 🛠️ 开发与维护

### 日常改动（改功能 / 改话术）

1. 编辑 `main.py`；改规则通常只需动顶部的 `rules` 字典和 `pronoun_swap` 表；
2. 行为有变化时把 `__version__` 加一（如 `1.0.2`）；
3. 验证源码：`uv run python main.py`；
4. 跑测试：`uv run python -m unittest discover -s tests -v`；修 bug 或加功能时在 `tests/test_eliza.py` 补断言；
5. 新增第三方**开发**依赖：`uv add --dev 库名`（会自动更新 `pyproject.toml` 与 `uv.lock`）；项目运行时尽量保持零依赖。

### 发版流程

1. 修改 `main.py` 的 `__version__`，在 `CHANGELOG.md` 的 `[Unreleased]` 下记录改动；
2. 提交并打标签：

   ```powershell
   git add .
   git commit -m "release: v1.0.2 修改说明"
   git tag v1.0.2
   ```

3. 打包：`.\scripts\build_exe.bat`，产物 `release\ELIZA.exe`；
4. 推送（如使用 GitHub）：`git push && git push --tags`，推送 `v*` 标签会自动触发 Release 工作流构建并上传 `ELIZA.exe` 到 Releases 页面；
5. 更新生产机：旧 exe 先备份到 `history\ELIZA-v1.0.1.exe`，新 exe 覆盖 `ELIZA.exe`，启动看横幅版本号确认。

### 回滚

- 生产机：把 `history\` 里的旧版 exe 改名回 `ELIZA.exe` 即可；
- 开发机：`git checkout v1.0.0` 回到对应版本重新打包，或 `git revert` 撤销某次提交。

### 换开发电脑

拷走项目文件夹（可不带 `.venv`）→ 装好 uv → 在项目目录执行 `uv sync` 重建环境 → `.\scripts\build_exe.bat` 重新打包。

### 常用命令速查

| 目的 | 命令 |
|---|---|
| 跑源码 | `uv run python main.py` 或双击 `scripts\run.bat` |
| 跑测试 | `uv run python -m unittest discover -s tests -v` |
| 重新打包 | `.\scripts\build_exe.bat` |
| 换图标（重新生成 ICO） | `uv run --with pillow python scripts\make_icon.py` |
| 看提交历史 | `git log --oneline` |
| 看具体改动 | `git diff` |
| 撤销未提交的修改 | `git restore main.py` |

更多指令原理见教程[第 4 部分](docs/tutorial/README.md)。

## 🗺️ Roadmap

- [x] 规则版 ELIZA 核心对话与代词反转
- [x] uv 环境管理 + 单元测试 + PyInstaller 单文件打包
- [x] 自定义多尺寸图标与一键打包脚本
- [x] 完整中文分章教程
- [x] 开源项目结构规范化（社区文件、Issue/PR 模板、CI、Release 工作流）
- [ ] 支持可配置规则文件（外置 JSON，无需改源码）
- [ ] 为 exe 增加轻量 GUI 窗口（可选）
- [ ] 英文版 README / 教程

## 🤝 参与贡献

欢迎任何形式的贡献！提交 Issue 或 PR 前请先阅读：

- [贡献指南 CONTRIBUTING.md](CONTRIBUTING.md)
- [行为准则 CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- [更新记录 CHANGELOG.md](CHANGELOG.md)
- [安全策略 SECURITY.md](SECURITY.md)

使用 [Bug 报告模板](.github/ISSUE_TEMPLATE/bug_report.md) 或 [功能建议模板](.github/ISSUE_TEMPLATE/feature_request.md) 提交 Issue；Pull Request 请按 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md) 填写，CI 会自动在 Ubuntu / Windows 上运行测试，并在 Windows 上构建 + 冒烟测试 `ELIZA.exe`。

## 🔐 安全

本项目是本地离线程序：不联网、不收集用户数据、运行时零第三方依赖。如发现安全问题，请勿公开提 Issue，按 [SECURITY.md](SECURITY.md) 私下报告。

## 📄 许可证

本项目采用 [MIT License](LICENSE)。你可以自由使用、修改、分发，保留版权与许可声明即可。

---

<details>
<summary>📦 附录：改造前的原始 README 存档</summary>

```text
# ELIZA 聊天机器人

## 开发机运行
    uv run python main.py

## 打包
    双击 build_exe.bat，产物 release\ELIZA.exe（生产机只需这一个 exe）

## 测试
    uv run python -m unittest discover -s tests -v
```

</details>