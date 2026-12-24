# 更新记录

本项目的所有重要变更都记录在此文件中。

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [Unreleased]

### Added
- 新增社区健康文件：`LICENSE`（MIT）、`CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`
- 新增 `.github/` 模板与自动化：Bug/功能 Issue 模板、PR 模板、CI 工作流、Release 工作流、Dependabot 配置
- 新增 `.editorconfig`、`.gitattributes`，统一换行符与编辑器风格

### Changed
- 规范项目目录结构：教程迁至 `docs/tutorial/`、脚本迁至 `scripts/`、图标资源迁至 `assets/`
- `scripts/run.bat` 与 `scripts/build_exe.bat` 改为以脚本所在目录的上一级为项目根运行
- `scripts/make_icon.py` 改为基于脚本自身位置定位 `assets/` 目录
- 重写 `README.md` 为展示型文档（徽章、特性、快速开始、项目结构、贡献入口），原始内容保留在文末折叠区

## [1.0.1] - 2026-12-24

### Added
- 为 exe 嵌入自定义图标（多尺寸 `icon.ico`，16/32/48/64/128/256）
- 提供 `make_icon.py` 将普通图片转换为规范多尺寸 ICO
- `build_exe.bat` 增加 `if errorlevel 1` 错误检查，构建失败立即停止

### Fixed
- 修复 `--icon` 使用相对路径时被 PyInstaller 按 `--workpath` 解析导致找不到图标的问题（改用绝对路径）

## [1.0.0] - 2026-12-24

### Added
- 首个版本：规则版 ELIZA 对话程序（正则规则库 + 代词反转 + 随机模板）
- 使用 uv 管理 Python 3.13 环境与开发依赖，使用 git 管理版本
- `unittest` 单元测试
- PyInstaller 一键打包脚本与开发运行脚本
- 中文 `README.md` 与分章教程