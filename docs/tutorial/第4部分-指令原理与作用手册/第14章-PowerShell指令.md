# 第 14 章 PowerShell 指令

> 所属：第 4 部分 · 指令原理与作用手册（专题篇） ｜ [返回教程目录](../README.md)

## 14.1 PowerShell 基础特性

| 特性 | 说明 |
|---|---|
| cmdlet 命名 | `动词-名词`：`Get-Content`、`Set-Content`、`New-Item` |
| 别名 | `dir`、`ls` 都是 `Get-ChildItem` 的别名；`cd` 是 `Set-Location` 的别名 |
| 管道 `\|` | 传递的是**对象**而非纯文本（所以 `Get-Content` 的结果是行数组，可以继续 `-replace`） |
| 双引号 vs 单引号 | 双引号会展开 `$变量`；单引号是字面量。here-string `@' ... '@`（单引号版）不解析任何变量，适合粘贴脚本/文档正文 |
| 相对路径执行 | PowerShell 不会从当前目录自动找可执行文件，必须写 `.\release\ELIZA.exe`（`.` 表示当前目录） |
| 路径含空格 | 必须用双引号包住；`-LiteralPath` 按字面解析，不把 `[ ] * ?` 当通配符 |
| 隐藏文件 | `dir` 默认不显示隐藏项（`.git`），加 `-Force` 才显示 |
| 编码 | `-Encoding utf8`（PowerShell 7 无 BOM）、`-Encoding ascii`（纯英文最稳） |

## 14.2 本项目中用到的 PowerShell 指令逐条讲解

### `New-Item -ItemType Directory -Path "..."`

- **作用**：创建文件夹（若不存在）。
- **原理**：PowerShell 的"新建项"通用 cmdlet；`-ItemType Directory` 指定建目录而不是文件。
- **项目体现**：创建 `eliza-project`、`scripts`、`assets`、`tests` 目录。
- **注意**：建**文件**要用 `Set-Content` 或 `New-Item -ItemType File`；`mkdir` 只能建目录，不能建文件。

### `Set-Location -LiteralPath "..."`（别名 `cd`）

- **作用**：切换当前工作目录。
- **原理**：后续所有相对路径、uv 查找 `pyproject.toml`、git 查找仓库都以当前目录为起点。
- **项目体现**：每次打开终端先 `Set-Location` 到项目根。

### `Copy-Item -LiteralPath "..\ELIZA.py" -Destination "main.py"`

- **作用**：复制文件/目录并可选重命名。
- **原理**：`..\` 表示上一级目录；`-Destination` 为目标路径。
- **项目体现**：把原脚本复制为入口 `main.py`，不破坏原文件。

### `Get-ChildItem`（别名 `dir` / `ls`）

- **作用**：列出目录内容。
- **原理**：返回 `FileInfo`/`DirectoryInfo` 对象数组；`-Force` 包含隐藏项（`.git`）；`-Filter` 按通配符筛选。
- **项目体现**：`dir` 检查文件清单；`dir -Force` 看 `.git`、`.gitignore`；`dir .\release` 检查 exe 大小与修改时间。

### `Get-Content -LiteralPath "file"`

- **作用**：读取文本文件内容，返回"行数组"。
- **原理**：每行一个字符串元素，所以可以索引 `[4]` 取第 5 行、可以 `-TotalCount` 取前几行、可以接 `-replace`。
- **项目体现**：`Get-Content scripts\build_exe.bat` 核对第 5 行参数；`Get-Content README.md` 检查内容。

### `Set-Content -LiteralPath "file" -Encoding utf8`

- **作用**：把字符串/字符串数组写入文件；文件不存在则新建，存在则**覆盖**。
- **原理**：配合 here-string `@' ... '@` 或管道，实现"用命令写整个文件"。
- **项目体现**：创建 `.gitignore`、`README.md`、`CHANGELOG.md`、`scripts\run.bat`、`scripts\build_exe.bat`、`scripts\make_icon.py`、`tests\test_eliza.py`。

### here-string `@' ... '@`

- **作用**：多行字符串字面量。
- **原理**：单引号版本内部不解析 `$`、反引号；开头 `@'` 后必须立即换行，结尾 `'@` 必须在行首（前面不能有空格）。
- **项目体现**：所有多行文件内容都是通过它 + `| Set-Content` 写入。
- **常见错误**：结尾 `'@` 不在行首 → PowerShell 进入 `>>` 续行状态，按 `Ctrl+C` 取消重贴。

### `Select-String -Pattern "..."`

- **作用**：在文件中按正则搜索匹配行（类似 grep）。
- **原理**：返回 `MatchInfo` 对象，含行号与整行文本。
- **项目体现**：`Select-String -LiteralPath "scripts\build_exe.bat" -Pattern "--icon"` 验证参数已写入；`Select-String main.py -Pattern "__version__"` 看当前版本号。

### `(Get-Content "file") -replace '旧', '新' | Set-Content "file"`

- **作用**：对文件内容做正则替换后写回。
- **原理**：`-replace` 第一个参数是正则、第二个是替换文本；**外层括号不能省**——它让 `Get-Content` 先把文件完整读进内存，再写回同一文件，否则读写同一文件会冲突。
- **项目体现**：给 `scripts\build_exe.bat` 批量插入 `--icon` 参数、后来替换成按脚本位置拼出的 `"%~dp0..\assets\icon.ico"`。

### `Remove-Item -LiteralPath "..." [-Recurse] [-Force]`

- **作用**：删除文件或目录。
- **原理**：`-Recurse` 递归删子项，`-Force` 强制（含只读/隐藏）。**不可恢复**，删除前确认路径。
- **项目体现**：删掉坏掉的 `release\ELIZA.exe` 后再打包；别人用它清理临时目录。

### `Measure-Object -Line`

- **作用**：统计行数等度量。
- **原理**：`Get-Content file | Measure-Object -Line` 输出 `.Lines`。
- **项目体现**：检查 README 改写后行数是否符合预期。

### `explorer .\release`

- **作用**：用资源管理器窗口打开指定目录。
- **原理**：调用 `explorer.exe`，目录路径作为参数。
- **项目体现**：打开 `release` 目录查看 exe 图标与大小。

### `.\release\ELIZA.exe`

- **作用**：运行当前目录下指定相对路径的可执行文件。
- **原理**：`.\` 强制指定"当前目录"，这是 PowerShell 的安全机制（防止当前目录中同名恶意程序被误执行）。
- **项目体现**：在终端直接测试打包产物；双击是等价的 GUI 启动方式（会新开一个控制台窗口）。

### 变量与其它

- `$LASTEXITCODE`：上一条外部命令的退出码（0 成功）；
- `Get-Date`：当前时间；`Test-Path`：判断路径是否存在；`Where-Object`：过滤对象；
- `Out-Null`：丢弃输出（如 `New-Item ... | Out-Null` 避免打印目录对象表格）。

---

[← 上一章：第 13 章 部署到生产环境与日常维护](../第3部分-打包成exe与发布/第13章-部署到生产环境与日常维护.md) ｜ [返回目录](../README.md) ｜ [下一章：第 15 章 uv 指令 →](第15章-uv指令.md)
