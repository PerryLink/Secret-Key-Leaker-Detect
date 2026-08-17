<div align="center">

# Secret-Key-Leaker-Detect

**Real-time detection and interruption of secret key leaks (`sk-*` API keys) in AI streaming output.**

*Ported into [dsh-defend](https://github.com/PerryLink/dsh-defend) — part of the PerryLink DSH Plugin Family.*

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

[English](README.md) · [简体中文](README.zh.md)

</div>

---

## What it does

`Secret-Key-Leaker-Detect` wraps a stream of text chunks and scans them in real time for secret
keys matching the pattern `sk-[a-zA-Z0-9]{20,}` (OpenAI-style API keys). It keeps a sliding-window
buffer (default 100 characters), so a key split across multiple chunks is still caught. On a match it
raises `SecretLeakException`, interrupting the stream and printing a red `[CENSORED]` alert before any
more of the key can leak.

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

## Development

```bash
python -m pytest -v
```

## License

[Apache License 2.0](LICENSE) © 2026 PerryLink
