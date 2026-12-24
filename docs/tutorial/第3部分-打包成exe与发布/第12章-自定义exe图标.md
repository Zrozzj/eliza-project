# 第 12 章 自定义 exe 图标

> 所属：第 3 部分 · 打包成 exe 与发布 ｜ [返回教程目录](../README.md)

## 12.1 为什么图标必须是"规范 ICO"

- `.ico` 是一个**容器文件**，可同时装入多张不同尺寸的图（16/32/48/64/128/256 px）。Windows 在不同位置自动选合适尺寸：16 标题栏/小图标、32 桌面/任务栏、48 中等图标、256 大图标。
- 每张图应为**正方形**、**32 位 RGBA（带透明通道）**。
- **不能把 png 直接改后缀为 .ico**：ICO 文件头有固定结构（`00 00 01 00`），改名不改变内容，资源管理器不认、PyInstaller 也会报 "icon file is not in .ico format"。
- 单一尺寸会导致某些位置模糊；非方形会被拉伸或留边；没有透明通道会在深色任务栏上出现白底方块。

## 12.2 用 Pillow 把任意图片转成规范 `assets\icon.ico`

项目把图标资源集中放在 `assets\` 目录。把源图片（png/jpg/webp/bmp 均可）放到 `assets\` 并命名为 `assets\icon.png`；在 `scripts\make_icon.py` 写转换脚本：

```python
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "icon.png"
DST = ROOT / "assets" / "icon.ico"

im = Image.open(SRC).convert("RGBA")   # 统一转成带透明通道

# 非正方形：居中放入透明方形画布，避免拉伸变形
w, h = im.size
s = max(w, h)
canvas = Image.new("RGBA", (s, s), (0, 0, 0, 0))
canvas.paste(im, ((s - w) // 2, (s - h) // 2), im)

# 高质量缩放到 256，并一次性输出多尺寸 ICO
canvas.resize((256, 256), Image.LANCZOS).save(
    DST,
    format="ICO",
    sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)],
)
print(f"{DST.name} created -> {DST}")
```

**为什么要用 `Path(__file__).resolve().parent.parent` 定位目录**：`__file__` 是当前脚本自身的路径；`.resolve()` 转成绝对路径；第一个 `.parent` 是 `scripts\`，第二个 `.parent` 才是项目根。这样无论你从哪个目录执行脚本，都能准确找到 `assets\icon.png` 并把结果写回 `assets\icon.ico`，不依赖"当前工作目录"。

运行（`--with pillow` 为临时依赖，不写入项目）：

```powershell
New-Item -ItemType Directory -Path "assets" -Force | Out-Null
# 把准备好的源图另存为 assets\icon.png 后执行：
uv run --with pillow python scripts\make_icon.py
```

验证：

```powershell
uv run --with pillow python -c "from PIL import Image; im = Image.open('assets/icon.ico'); print(im.format, im.size, sorted(im.info['sizes']))"
```

✅ 输出：`ICO (256, 256) [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]`

## 12.3 让 `scripts\build_exe.bat` 引用图标

关键片段（**按脚本位置拼出的绝对路径**）：

```bat
cd /d "%~dp0.."
uv run python -m PyInstaller --onefile --console --name ELIZA --icon "%~dp0..\assets\icon.ico" --distpath release --workpath build --specpath build main.py
```

`%~dp0` 在批处理执行时展开为"bat 所在目录（`scripts\`）+ 反斜杠"，`..\assets\icon.ico` 回退到项目根再进入 `assets\`，所以 `"%~dp0..\assets\icon.ico"` 永远指向项目根下的 `assets\icon.ico`。

## 12.4 重新打包并验证

```powershell
.\scripts\build_exe.bat
explorer .\release
.\release\ELIZA.exe
```

应看到 exe 文件图标、窗口标题栏左上角图标、任务栏图标都变为新图标；若资源管理器显示旧图标，按 `F5` 刷新（图标缓存）。

> 经验证：从打包后的 exe 提取内嵌图标，与 `assets\icon.ico` 的 32×32 帧逐像素对比差异为 0，确认嵌入成功。

## 12.5 提交图标相关改动

```powershell
git status
git add assets/icon.png assets/icon.ico scripts/make_icon.py scripts/build_exe.bat main.py CHANGELOG.md
git commit -m "chore: 为 exe 嵌入自定义图标，发布 v1.0.1"
git tag v1.0.1
git log --oneline --decorate
```

**为什么 `assets\icon.ico` 也要提交**：`scripts\build_exe.bat` 依赖它，换电脑 clone 后没有图标就无法打包；它是小二进制（约 180 KB），放仓库没问题。`.gitignore` 并未忽略 `assets\`。`assets\icon.png` 是生成 ICO 的源图，一并保留便于日后换图重生成。

---

[← 上一章：第 11 章 PyInstaller 打包原理](第11章-PyInstaller打包原理.md) ｜ [返回目录](../README.md) ｜ [下一章：第 13 章 部署到生产环境与日常维护 →](第13章-部署到生产环境与日常维护.md)