# 第 6 章 改造 `main.py`

> 所属：第 2 部分 · 从零搭建项目（步骤篇） ｜ [返回教程目录](../README.md)

## 6.1 加版本号与启动横幅

在 `import random` 下面加一行：

```python
__version__ = "1.0.1"
```

把问候语：

```python
print("Therapist: Hello! How can I help you today?")
```

改成：

```python
print(f"Therapist-v{__version__}: Hello! How can I help you today?")
```

**为什么**：生产机只有 exe 没有源码，启动横幅是识别"这台跑的是哪一版"的唯一依据；版本号只写一处（`__version__`），以后发版只改这一行。初始版本为 `1.0.0`，嵌入自定义图标时升到 `1.0.1`。

## 6.2 保持 `if __name__ == '__main__':` 入口保护

主循环包在 `if __name__ == '__main__':` 里。这样：

- 直接运行 `python main.py` 时启动对话；
- 被测试文件 `import main` 时只加载函数和规则数据，不会启动对话循环。

## 6.3 运行验证

```powershell
uv run python main.py
```

输入 `I need some help` 看回复，输入 `quit` 退出。

---

[← 上一章：第 5 章 用 uv 管理依赖](第5章-用uv管理依赖.md) ｜ [返回目录](../README.md) ｜ [下一章：第 7 章 单元测试 →](第7章-单元测试.md)
