# 安全策略

## 受支持的版本

| 版本 | 是否接收安全更新 |
|---|---|
| 1.0.x | ✅ |
| < 1.0 | ❌ |

## 报告安全漏洞

**请不要通过公开 Issue 报告安全漏洞。**

请通过以下任一方式私下报告：

1. 在 GitHub 仓库页面点击 **Security → Report a vulnerability**（GitHub Security Advisories，推荐）；
2. 直接联系仓库维护者。

报告中请尽量包含：

- 项目版本号（启动横幅中的 `Therapist-vX.Y.Z`）；
- 运行方式（源码 `uv run python main.py` 或 `release\ELIZA.exe`）与 Windows 版本；
- 复现步骤、实际影响与可能的修复建议。

维护者会在 7 天内确认收到报告，并在修复后公开致谢（如你愿意）。

## 适用范围与威胁模型

本项目是一个**本地离线**命令行程序：

- 不发起任何网络请求，不收集、不上传、不持久化用户输入（仅在当前进程内存中处理）；
- 运行时零第三方依赖，只使用 Python 标准库；
- 开发依赖仅 PyInstaller（由 `uv.lock` 锁定版本）；
- 发布形态为 PyInstaller 生成的单文件 `release\ELIZA.exe`，仅在 Windows 10/11 x64 上测试。

我们主要关注以下安全问题：

- 特制输入导致程序崩溃、死循环或异常资源消耗；
- 打包脚本、图标转换脚本被篡改或注入恶意命令；
- 依赖供应链风险（`uv.lock`、GitHub Actions 工作流版本）；
- 发布产物被替换或再分发时被植入恶意代码（请始终从官方 Release 下载）。

## 依赖与工作流安全

- 开发依赖通过 `uv.lock` 锁定，CI 使用 `uv sync --locked`；
- CI 使用官方 Action 并保持定期更新（Dependabot 每周检查 `uv` 与 `github-actions` 生态）。