<div align="center">

# Secret-Key-Leaker-Detect

**实时检测并中断 AI 流式输出中的密钥泄露（`sk-*` API 密钥）。**

*已移植到 [dsh-defend](https://github.com/PerryLink/dsh-defend) —— PerryLink DSH 插件家族的一员。*

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

[English](README.md) · [简体中文](README.zh.md)

</div>

---

## 功能简介

`Secret-Key-Leaker-Detect` 包装文本块流，并实时扫描 `sk-*` API 密钥，包括 OpenAI 旧式
密钥（`sk-...`）、项目/服务密钥（`sk-proj-...`、`sk-svcacct-...`）以及 Anthropic 密钥
（`sk-ant-...`）。它维护一个滑动窗口缓冲区（默认 100 字符），因此跨多个块分割的密钥同样会被捕获。
检测始终在截断之前对完整缓冲区执行，因此大 chunk 行首的密钥不会被漏掉。
一旦匹配成功，它会抛出 `SecretLeakException`，中断输出流并打印红色 `[CENSORED]` 告警，防止密钥继续泄露。

## 特性

- 🔍 实时检测流式输出块中的密钥
- 🚫 检测到密钥时立即中断输出
- 🔗 通过滑动窗口缓冲区实现跨块检测
- 🐍 可作为 Python 库使用
- 💻 支持从 stdin 读取的 CLI 工具
- 🎨 红色 `[CENSORED]` 视觉告警（基于 Rich）

## 快速开始

```bash
pip install -e .
```

## 使用方法

作为 Python 库：

```python
from secret_key_leaker_detect.core import SecretDetector
from secret_key_leaker_detect.exceptions import SecretLeakException

detector = SecretDetector()
test_stream = ["Hello ", "your key is sk-", "abc123def456ghi789jkl"]

try:
    for chunk in detector.wrap(test_stream):
        print(chunk, end="")
except SecretLeakException as e:
    print(f"\n{e}")
```

作为 CLI 工具：

```bash
echo "Your key is sk-abc123def456ghi789jkl" | secret-key-leaker-detect
```

## 检测模式

`sk-[A-Za-z0-9][A-Za-z0-9_-]{19,}` —— OpenAI 旧式、OpenAI 项目/服务密钥及 Anthropic API 密钥。
滑动窗口缓冲区默认为 100 字符，可通过 `SecretDetector(buffer_size=...)` 调整；
缓冲区仅用于跨 chunk 匹配，检测始终在截断前对完整内容执行。

## 项目结构

```
secret-key-leaker-detect/
├── src/secret_key_leaker_detect/
│   ├── __init__.py          # 包入口
│   ├── core.py              # 核心检测器（SecretDetector）
│   ├── exceptions.py        # SecretLeakException 异常定义
│   ├── cli.py               # CLI 入口
│   └── __main__.py          # 支持 python -m 运行
├── tests/                   # test_core.py、test_exceptions.py、test_cli.py
├── pyproject.toml           # Poetry 配置
├── LICENSE                  # Apache License 2.0
└── CONTRIBUTING.md
```

## 技术栈

- **Python 3.8+** — 编程语言
- **Rich** — 终端彩色输出
- **pytest** — 测试框架
- **Poetry** — 依赖管理

## 开发

```bash
python -m pytest -v
```

## 相关项目

- [dsh-defend](https://github.com/PerryLink/dsh-defend) — 本项目被移植进的 DSH 插件
- [PerryLink](https://github.com/PerryLink) — PerryLink DSH 插件家族

## 许可证

[Apache License 2.0](LICENSE) © 2026 PerryLink
