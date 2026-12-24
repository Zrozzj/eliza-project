# ELIZA 聊天机器人

一个用纯 Python 标准库实现的规则版 ELIZA 心理治疗师对话程序：正则匹配关键词 → 捕获关键短语 → 第一/第二人称代词互换 → 随机模板回复。无第三方运行依赖，可打包成独立 exe，在没有 Python 的电脑上双击即用。

## ELIZA 背景简介

ELIZA 是 1966 年美国麻省理工学院（MIT）Joseph Weizenbaum 编写的早期自然语言对话程序，名字取自《卖花女》（Pygmalion）中的 Eliza Doolittle。它最有名的脚本叫 DOCTOR，模拟一位罗杰斯式（人本主义）心理治疗师：程序并不真正理解用户在说什么，而是靠关键词识别与反问，引导用户自己继续讲下去。

它的核心手法只有三条：

1. 关键词/模式匹配：例如用户说 `I need ...`，就反问 `Why do you need ...?`；
2. 模板回复：把用户原话的片段套进预设句式；
3. 人称代词互换：`my → your`、`I → you`，让反问读起来自然。

ELIZA 没有理解能力，却常让人产生"被理解"的错觉，是对话系统与自然语言处理领域的重要历史里程碑。本项目是它的一个极简教学复刻版。

## 这个项目能用来做什么

- 学习：一个完整的小型 Python 工程示例，涵盖正则表达式、字典规则库、函数拆分、单元测试、uv 管理环境与 git 版本管理；
- 演示：命令行交互程序、规则驱动对话、代词反转技巧；
- 消遣：输入英文句子，体验 1960 年代"AI 聊天"是什么感觉；
- 二次开发：规则和模板集中在 `main.py` 顶部的 `rules` 字典和 `pronoun_swap` 表里，改几行就能定制自己的对话机器人。

## 使用方法

开发机（本项目所在电脑）在 PowerShell 中运行：

    uv run python main.py

或直接双击 `run.bat`。启动后显示 `Therapist-v1.0.0: Hello! How can I help you today?`，输入英文句子回车，输入 `quit` / `exit` / `bye` 退出。

对话示例：

    Therapist-v1.0.0: Hello! How can I help you today?
    You: I need some help with my project.
    Therapist: Are you sure you need some help with your project?
    You: My mother is not happy with my work.
    Therapist: Tell me more about your mother.
    You: quit
    Therapist: Goodbye. It was nice talking to you.

生产机（没有装 Python 的干净电脑）只需拷贝 `release\ELIZA.exe`，双击运行即可，不需要安装任何东西。

## 项目文件说明

| 文件 / 目录 | 作用 |
|---|---|
| `main.py` | 唯一的核心源码：版本号 `__version__`、规则库 `rules`、代词表 `pronoun_swap`、`swap_pronouns()`、`respond()`、命令行主循环 |
| `tests/test_eliza.py` | unittest 单元测试，保护规则匹配与代词转换行为，改代码后跑一遍防止改坏 |
| `pyproject.toml` | 项目声明：项目名、Python 版本要求，以及开发依赖 PyInstaller |
| `uv.lock` | 依赖版本锁文件，保证任何电脑 `uv sync` 都能还原同样的环境 |
| `.python-version` | 固定本项目使用的 Python 版本（3.13） |
| `.gitignore` | 告诉 git 忽略 `.venv`、`__pycache__`、`build`、`release`、`*.spec`、`ELIZA.exe` 等可再生文件 |
| `run.bat` | 开发时双击运行源码（内部执行 `uv run python main.py`） |
| `build_exe.bat` | 双击一键打包：`uv sync` 后调用 PyInstaller 生成 `release\ELIZA.exe`，并清理临时目录 `build` |
| `release/ELIZA.exe` | 打包产物：自包含单文件 exe（约 8 MB），生产机只需要它；不进 git |
| `CHANGELOG.md` | 版本更新记录，每次发版记一行 |
| `README.md` | 本说明文档 |
| `.venv/` | uv 创建的虚拟环境，不进 git，删掉后 `uv sync` 可重建 |

## 实现步骤

### 一、程序工作原理

1. 启动：打印带版本号的问候语，进入 `while True` 循环，用 `input()` 读取用户输入；
2. 退出判断：输入 `strip().lower()` 后等于 `quit` / `exit` / `bye` 就告别并退出；
3. 规则匹配：按 `rules` 字典的插入顺序逐条用 `re.search(..., re.IGNORECASE)` 匹配，顺序就是优先级，第一条命中的规则直接返回；
4. 捕获短语：若模式含捕获组就取第 1 组内容（如 `I need (.*)` 从 `I need some help` 中捕获 `some help`）；
5. 代词反转：`swap_pronouns()` 把小写、按空白切词后用 `pronoun_swap` 表逐词替换（`my → your`、`I → you` 等）；
6. 生成回复：`random.choice()` 随机选一条模板，用 `.format()` 把转换后的短语填进去并输出。

### 二、项目搭建过程（从零复现）

1. 新建 `eliza-project` 目录，把 `ELIZA.py` 复制改名为 `main.py`；
2. `uv init --bare` 初始化 uv 项目，`uv python pin 3.13` 固定 Python 版本；
3. `git init -b main` 初始化仓库，先写 `.gitignore`；
4. `uv add --dev pyinstaller` 安装开发依赖，生成 `.venv` 和 `uv.lock`；
5. `uv run python main.py` 验证源码，在 `main.py` 中加入 `__version__` 和启动横幅；
6. 编写 `tests/test_eliza.py`，用 `uv run python -m unittest discover -s tests -v` 跑通；
7. 写 `README.md`、`CHANGELOG.md`、`run.bat`、`build_exe.bat`；
8. `git add .` → `git commit` → `git tag v1.0.0` 固化第一个版本；
9. 运行 `build_exe.bat` 生成 `release\ELIZA.exe`，测试后拷到生产机。

## 日后维护

### 日常改动（改功能 / 改话术）

1. 编辑 `main.py`；改规则通常只需动顶部的 `rules` 字典和 `pronoun_swap` 表；
2. 行为有变化时把 `__version__` 加一（如 `1.0.1`）；
3. 验证源码：`uv run python main.py`；
4. 跑测试：`uv run python -m unittest discover -s tests -v`；修 bug 或加功能时在 `tests/test_eliza.py` 补一条断言；
5. 若新增第三方库：`uv add 库名`，会自动更新 `pyproject.toml` 和 `uv.lock`。

### 发版流程

1. 修改 `main.py` 的 `__version__`，在 `CHANGELOG.md` 记一行改动内容；
2. 存档并打标签：

    git add .
    git commit -m "release: v1.0.1 修改说明"
    git tag v1.0.1

3. 双击 `build_exe.bat`（或执行 `.\build_exe.bat`），生成新的 `release\ELIZA.exe`；
4. 更新生产机：旧 exe 先备份到 `history\ELIZA-v1.0.0.exe`，新 exe 覆盖 `ELIZA.exe`，启动看横幅版本号确认。

### 回滚

- 生产机：把 `history\` 里的旧版 exe 改名回 `ELIZA.exe` 即可；
- 开发机：`git checkout v1.0.0` 回到对应版本重新打包，或 `git revert` 撤销某次提交。

### 换开发电脑

拷走项目文件夹（不带 `.venv` 也可以）→ 装好 uv → 在项目目录执行 `uv sync` 重建环境 → `build_exe.bat` 重新打包。

### 常用命令速查

| 目的 | 命令 |
|---|---|
| 跑源码 | `uv run python main.py` |
| 跑测试 | `uv run python -m unittest discover -s tests -v` |
| 重新打包 | `.\build_exe.bat` |
| 看提交历史 | `git log --oneline` |
| 看具体改动 | `git diff` |
| 撤销未提交的修改 | `git restore main.py` |

## 附录：原 README 内容（改造前原文）

```text
# ELIZA 聊天机器人

## 开发机运行
    uv run python main.py

## 打包
    双击 build_exe.bat，产物 release\ELIZA.exe（生产机只需这一个 exe）

## 测试
    uv run python -m unittest discover -s tests -v
```
