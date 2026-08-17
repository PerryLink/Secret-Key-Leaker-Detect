<div align="center">

# Secret-Key-Leaker-Detect

**实时检测并中断 AI 流式输出中的密钥泄露（`sk-*` API 密钥）。**

*已移植到 [dsh-defend](https://github.com/PerryLink/dsh-defend) —— PerryLink DSH 插件家族的一员。*

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

[English](README.md) · [简体中文](README.zh.md)

</div>

---

## 功能简介

`Secret-Key-Leaker-Detect` 包装文本块流，并实时扫描匹配 `sk-[a-zA-Z0-9]{20,}` 模式（OpenAI 风格的
API 密钥）的密钥。它维护一个滑动窗口缓冲区（默认 100 字符），因此跨多个块分割的密钥同样会被捕获。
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

## 开发

```bash
python -m pytest -v
```

## 许可证

[Apache License 2.0](LICENSE) © 2026 PerryLink
