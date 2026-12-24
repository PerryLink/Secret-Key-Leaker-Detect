<!-- perrylink-dsh-ported-banner -->
> **Status: Reference Archive — Active development moved to `PerryLink/dsh-defend`.**
> 核心能力已迁入 `dsh-defend` 持续演进，本仓作为独立 Python 参考实现归档保存。

<div align="center">

# Secret-Key-Leaker-Detect
[![Gitee](https://img.shields.io/badge/Gitee-mirror-c71d23?logo=gitee)](https://gitee.com/perrylink/secret-key-leaker-detect)

**Real-time detection and interruption of secret key leaks (`sk-*` API keys) in AI streaming output.**

*Ported into [dsh-defend](https://github.com/PerryLink/dsh-defend) — part of the PerryLink DSH Plugin Family.*

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

[English](README.md) · [简体中文](README.zh.md)

</div>

---

## What it does

`Secret-Key-Leaker-Detect` wraps a stream of text chunks and scans them in real time for secret
keys matching `sk-*` API keys, including OpenAI legacy keys (`sk-...`), project/service keys
(`sk-proj-...`, `sk-svcacct-...`) and Anthropic keys (`sk-ant-...`). It keeps a sliding-window
buffer (default 100 characters), so a key split across multiple chunks is still caught. The full
buffer is checked before trimming, so a key at the start of a large chunk is not missed. On a match
it raises `SecretLeakException`, interrupting the stream and printing a red `[CENSORED]` alert
before any more of the key can leak.

## Features

- 🔍 Real-time detection across streaming chunks
- 🚫 Immediate interruption when a secret is detected
- 🔗 Cross-chunk detection via a sliding-window buffer
- 🐍 Usable as a Python library
- 💻 CLI tool that reads from stdin
- 🎨 Red `[CENSORED]` visual alert (Rich)

## Quick start

```bash
pip install -e .
```

## Usage

As a Python library:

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

As a CLI tool:

```bash
echo "Your key is sk-abc123def456ghi789jkl" | secret-key-leaker-detect
```

## Detected pattern

`sk-[A-Za-z0-9][A-Za-z0-9_-]{19,}` — OpenAI-style, OpenAI project/service and Anthropic API keys.
The sliding-window buffer defaults to 100 characters and can be tuned with
`SecretDetector(buffer_size=...)`. The buffer is used for cross-chunk matches; detection always
runs on the untrimmed buffer.

## Project structure

```
secret-key-leaker-detect/
├── src/secret_key_leaker_detect/
│   ├── __init__.py          # Package entry point
│   ├── core.py              # Core detector (SecretDetector)
│   ├── exceptions.py        # SecretLeakException definition
│   ├── cli.py               # CLI entry point
│   └── __main__.py          # python -m support
├── tests/                   # test_core.py, test_exceptions.py, test_cli.py
├── pyproject.toml           # Poetry configuration
├── LICENSE                  # Apache License 2.0
└── CONTRIBUTING.md
```

## Tech stack

- **Python 3.8+** — programming language
- **Rich** — terminal color output
- **pytest** — testing framework
- **Poetry** — dependency management

## Development

```bash
python -m pytest -v
```

## Related

- [dsh-defend](https://github.com/PerryLink/dsh-defend) — the DSH plugin this project was ported into
- [PerryLink](https://github.com/PerryLink) — the PerryLink DSH Plugin Family

## License

[Apache License 2.0](LICENSE) © 2026 PerryLink
