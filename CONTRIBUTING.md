# 贡献指南

感谢你愿意参与改进 ELIZA 项目！无论是修复 Bug、补充对话规则、完善文档，还是改进脚本与 CI，都欢迎提交 Issue 或 Pull Request。

## 目录

- [行为准则](#行为准则)
- [项目结构速览](#项目结构速览)
- [开发环境准备](#开发环境准备)
- [提交 Issue](#提交-issue)
- [提交 Pull Request](#提交-pull-request)
- [提交信息规范](#提交信息规范)
- [代码与文档约定](#代码与文档约定)

## 行为准则

参与本项目即表示你同意遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。请保持友善、尊重与建设性沟通。

## 项目结构速览

| 路径 | 说明 |
|---|---|
| `main.py` | 核心源码：规则库、代词反转、对话主循环 |
| `tests/test_eliza.py` | `unittest` 单元测试 |
| `scripts/` | 开发/打包脚本（`run.bat`、`build_exe.bat`、`make_icon.py`） |
| `assets/` | 图标资源（`icon.png` 源图、`icon.ico` 多尺寸规范图标） |
| `docs/tutorial/` | 从零搭建本项目的 21 章分步教程 |
| `.github/` | Issue / PR 模板、CI 与 Release 工作流、Dependabot 配置 |
| `release/` | 打包产物目录（被 `.gitignore` 忽略，不提交） |

## 开发环境准备

前置要求：Windows 10/11 x64、[git](https://git-scm.com/)、[uv](https://docs.astral.sh/uv/)（自动管理 Python 版本，无需单独安装 Python）。

```powershell
git clone <本仓库地址>
cd eliza-project
uv sync
uv run python main.py
uv run python -m unittest discover -s tests -v
```

打包验证（可选，会重新生成 `release\ELIZA.exe`）：

```powershell
.\scripts\build_exe.bat
```

## 提交 Issue

- 反馈 Bug 请使用 [Bug 报告模板](.github/ISSUE_TEMPLATE/bug_report.md)，写明项目版本（启动横幅中的 `Therapist-vX.Y.Z`）、Windows 版本、复现步骤与实际报错；
- 提建议请使用 [功能建议模板](.github/ISSUE_TEMPLATE/feature_request.md)；
- 安全问题请**不要**公开提 Issue，按 [SECURITY.md](SECURITY.md) 私下报告。

## 提交 Pull Request

1. 从 `main` 切出新分支：`git switch -c fix/简短描述` 或 `feat/简短描述`、`docs/简短描述`；
2. 完成改动并本地验证；
3. 提交前自查：
   - [ ] `uv run python -m unittest discover -s tests -v` 全部通过
   - [ ] 手动运行 `uv run python main.py` 验证对话
   - [ ] 涉及打包或图标：运行 `scripts\build_exe.bat` 并确认 `release\ELIZA.exe` 正常启动
   - [ ] 涉及目录或脚本路径：同步更新 `README.md`、`CHANGELOG.md` 与 `docs/tutorial/` 中相关说明
   - [ ] 改动单一聚焦，未夹带无关格式化
4. 推送分支并创建 PR，填写 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md)；
5. 等 CI（GitHub Actions）通过后由维护者审阅合并。

## 提交信息规范

推荐使用 [Conventional Commits](https://www.conventionalcommits.org/zh-hans/) 风格，简洁描述“做了什么”：

| 前缀 | 含义 | 示例 |
|---|---|---|
| `feat:` | 新功能 / 新规则 | `feat: 增加 I am 开头句式的反问规则` |
| `fix:` | 修复问题 | `fix: 修正代词 my 未反转的问题` |
| `docs:` | 文档 / 教程 | `docs: 补充脚本目录迁移说明` |
| `chore:` | 工程化 / 构建 / 杂项 | `chore: 规范化仓库结构与社区文件` |
| `refactor:` | 不改变行为的重构 | `refactor: 抽取规则匹配函数` |
| `test:` | 测试相关 | `test: 补充 goodbye 退出用例` |
| `ci:` | CI 配置 | `ci: 增加打包产物上传` |

## 代码与文档约定

- **零运行时依赖**：`main.py` 只使用 Python 标准库；确有需要的新增开发依赖用 `uv add --dev 包名`，由 uv 同步更新 `pyproject.toml` 与 `uv.lock`；
- **规则集中**：对话规则在 `main.py` 顶部 `rules` 字典与 `pronoun_swap` 表，改行为时同步补充 `tests/test_eliza.py` 断言，并在 `CHANGELOG.md` 的 `[Unreleased]` 记一笔；
- **编码与换行**：UTF-8；`.py`/`.md` 用 LF，`.bat` 用 CRLF，具体见 `.editorconfig` 与 `.gitattributes`；
- **文档链接**：文档中引用项目文件时使用相对项目根的路径（`scripts/`、`assets/`、`docs/`），不要写个人电脑的绝对路径；
- **不提交生成物**：`.venv/`、`build/`、`release/`、`__pycache__/`、`*.spec` 均已加入 `.gitignore`。