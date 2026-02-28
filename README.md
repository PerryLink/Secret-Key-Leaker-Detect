# Secret Key Leaker Detect

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)

Real-time detection and prevention of secret key leaks in AI streaming outputs.

实时检测并阻止 AI 流式输出中的密钥泄露。

---

## Features / 功能特性

- 🔍 **Real-time Detection** - Monitors streaming output in real-time / 实时流式密钥检测
- 🚫 **Immediate Interruption** - Stops output immediately when secrets are detected / 检测到密钥立即中断输出
- 🐍 **Python Library** - Easy integration as a Python library / 支持 Python 库集成
- 💻 **CLI Tool** - Command-line interface for quick testing / 支持 CLI 工具
- 🎨 **Visual Warning** - Red `[CENSORED]` visual alert / 红色 `[CENSORED]` 视觉警告
- 🔗 **Cross-chunk Detection** - Detects secrets split across multiple chunks / 处理跨块边界的密钥

---

## Quick Start / 快速开始

### Installation / 安装

```bash
pip install -e .
```

### Usage / 使用方法

#### As Python Library / Python 库方式

```python
from secret_key_leaker_detect import SecretDetector, SecretLeakException

detector = SecretDetector()
test_stream = ["Hello ", "your key is sk-", "abc123def456ghi789jkl"]

try:
    for chunk in detector.wrap(test_stream):
        print(chunk, end="")
except SecretLeakException as e:
    print(f"\n{e}")  # Displays red [CENSORED] / 显示红色 [CENSORED]
```

#### As CLI Tool / CLI 工具方式

```bash
echo "Your key is sk-abc123def456ghi789jkl" | python -m secret_key_leaker_detect
```

---

## Supported Secret Types / 检测的密钥类型

- OpenAI API Key: `sk-[a-zA-Z0-9]{20,}`
- AWS Access Key: `sk-[a-zA-Z0-9]{20,}`

---

## How It Works / 工作原理

Uses a sliding window buffer (default 100 characters) to detect secret key patterns in streaming output in real-time. Once a match is found, it immediately raises an exception to interrupt the stream and prevent secret leakage.

使用滑动窗口缓冲区（默认 100 字符）实时检测流式输出中的密钥模式。一旦匹配成功立即抛出异常中断流，防止密钥泄露。

---

## Project Structure / 项目结构

```
142-secret-key-leaker-detect/
├── src/secret_key_leaker_detect/
│   ├── __init__.py          # Package entry point / 包入口
│   ├── core.py              # Core detector / 核心检测器
│   ├── exceptions.py        # Exception definitions / 异常定义
│   ├── cli.py               # CLI tool / CLI 工具
│   └── __main__.py          # Module entry / 模块入口
├── tests/
│   ├── test_core.py         # Core detector tests / 核心检测器测试
│   ├── test_exceptions.py   # Exception tests / 异常测试
│   └── test_cli.py          # CLI tests / CLI 测试
├── pyproject.toml           # Poetry configuration / Poetry 配置
├── .gitignore               # Git ignore rules / Git 忽略规则
├── README.md                # Project documentation / 项目文档
├── LICENSE                  # Apache License 2.0
└── CONTRIBUTING.md          # Contribution guide / 贡献指南
```

---

## Tech Stack / 技术栈

- **Python 3.8+** - Programming language / 编程语言
- **Rich** - Terminal colored output / 终端彩色输出
- **pytest** - Testing framework / 测试框架
- **Poetry** - Dependency management / 依赖管理

---

## Development / 开发

Run tests / 运行测试:

```bash
python -m pytest -v
```

Run tests with coverage / 运行测试并查看覆盖率:

```bash
python -m pytest --cov
```

---

## License / 许可证

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

本项目采用 Apache License 2.0 许可证 - 详见 [LICENSE](LICENSE) 文件。

Copyright 2026 Chance Dean <novelnexusai@outlook.com>

---

## Author / 作者

**Chance Dean** ([@PerryLink](https://github.com/PerryLink))

- Email: novelnexusai@outlook.com
- GitHub: https://github.com/PerryLink
