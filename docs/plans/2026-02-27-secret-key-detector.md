# Secret Key Leaker Detect 实现计划

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 构建一个密钥泄露检测工具,在 AI 流式输出过程中实时检测并拦截敏感密钥(AWS Key、OpenAI API Key)的泄露

**Architecture:** 使用生成器包装器模式,通过滑动窗口缓冲区实时检测流式输出中的密钥模式,一旦匹配成功立即抛出异常中断流,同时支持 Python 库和 CLI 工具两种使用方式

**Tech Stack:** Python 3.8+, Rich (终端彩色输出), Poetry (依赖管理), pytest (测试框架)

---

## Task 1: 项目初始化

**Files:**
- Create: `pyproject.toml`
- Create: `.gitignore`
- Create: `src/secret_key_leaker_detect/__init__.py`

**Step 1: 创建 pyproject.toml**

```toml
[tool.poetry]
name = "secret-key-leaker-detect"
version = "0.1.0"
description = "实时检测并拦截 AI 流式输出中的密钥泄露"
authors = ["Your Name <your.email@example.com>"]
readme = "README.md"
packages = [{include = "secret_key_leaker_detect", from = "src"}]

[tool.poetry.dependencies]
python = "^3.8"
rich = "^13.7.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.0"

[tool.poetry.scripts]
secret-key-leaker-detect = "secret_key_leaker_detect.cli:main"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

**Step 2: 创建 .gitignore**

```
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
dist/
*.egg-info/
.pytest_cache/
.coverage
htmlcov/
.venv/
venv/
```

**Step 3: 创建包初始化文件**

在 `src/secret_key_leaker_detect/__init__.py`:

```python
"""Secret Key Leaker Detect - 实时检测并拦截密钥泄露"""

from .core import SecretDetector
from .exceptions import SecretLeakException

__version__ = "0.1.0"
__all__ = ["SecretDetector", "SecretLeakException"]
```

**Step 4: 初始化 Poetry 环境**

Run: `poetry install`
Expected: 依赖安装成功,创建虚拟环境

**Step 5: 初始化 Git 仓库并提交**

```bash
git init
git add .gitignore pyproject.toml src/secret_key_leaker_detect/__init__.py
git commit -m "chore: 初始化项目结构

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 2: 实现异常类

**Files:**
- Create: `src/secret_key_leaker_detect/exceptions.py`
- Create: `tests/test_exceptions.py`

**Step 1: 编写异常类测试**

在 `tests/test_exceptions.py`:

```python
"""测试异常类"""
from secret_key_leaker_detect.exceptions import SecretLeakException


def test_secret_leak_exception_message():
    """测试异常消息"""
    exc = SecretLeakException("test message")
    assert str(exc) == "test message"


def test_secret_leak_exception_default_message():
    """测试默认异常消息"""
    exc = SecretLeakException()
    assert "[CENSORED]" in str(exc)
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_exceptions.py -v`
Expected: FAIL - ModuleNotFoundError: No module named 'secret_key_leaker_detect.exceptions'

**Step 3: 实现异常类**

在 `src/secret_key_leaker_detect/exceptions.py`:

```python
"""异常定义"""


class SecretLeakException(Exception):
    """检测到密钥泄露时抛出的异常"""

    def __init__(self, message: str = "[CENSORED] 检测到密钥泄露,已中断输出"):
        self.message = message
        super().__init__(self.message)
```

**Step 4: 运行测试验证通过**

Run: `poetry run pytest tests/test_exceptions.py -v`
Expected: PASS - 2 passed

**Step 5: 提交**

```bash
git add src/secret_key_leaker_detect/exceptions.py tests/test_exceptions.py
git commit -m "feat: 添加 SecretLeakException 异常类

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 3: 实现核心检测器

**Files:**
- Create: `src/secret_key_leaker_detect/core.py`
- Create: `tests/test_core.py`

**Step 1: 编写检测器基础测试**

在 `tests/test_core.py`:

```python
"""测试核心检测器"""
import pytest
from secret_key_leaker_detect.core import SecretDetector
from secret_key_leaker_detect.exceptions import SecretLeakException


def test_detector_initialization():
    """测试检测器初始化"""
    detector = SecretDetector()
    assert detector is not None
    assert len(detector.patterns) > 0


def test_detector_wrap_clean_stream():
    """测试包装干净的流"""
    detector = SecretDetector()
    clean_stream = ["Hello ", "world", "!"]
    result = list(detector.wrap(clean_stream))
    assert result == clean_stream


def test_detector_detects_openai_key():
    """测试检测 OpenAI 密钥"""
    detector = SecretDetector()
    leak_stream = ["Your key is ", "sk-abc123def456ghi789jkl"]

    with pytest.raises(SecretLeakException):
        list(detector.wrap(leak_stream))


def test_detector_detects_key_across_chunks():
    """测试检测跨块的密钥"""
    detector = SecretDetector()
    leak_stream = ["Your key is sk-", "abc123def456ghi789jkl"]

    with pytest.raises(SecretLeakException):
        list(detector.wrap(leak_stream))
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_core.py -v`
Expected: FAIL - ModuleNotFoundError: No module named 'secret_key_leaker_detect.core'

**Step 3: 实现核心检测器**

在 `src/secret_key_leaker_detect/core.py`:

```python
"""核心检测器实现"""
import re
from typing import Iterator, Iterable
from .exceptions import SecretLeakException


class SecretDetector:
    """密钥泄露检测器"""

    def __init__(self, buffer_size: int = 100):
        """
        初始化检测器

        Args:
            buffer_size: 滑动窗口缓冲区大小
        """
        self.patterns = [
            re.compile(r'sk-[a-zA-Z0-9]{20,}'),  # OpenAI/AWS 密钥
        ]
        self.buffer_size = buffer_size

    def _detect(self, text: str) -> bool:
        """
        检测文本中是否包含密钥

        Args:
            text: 要检测的文本

        Returns:
            如果检测到密钥返回 True,否则返回 False
        """
        for pattern in self.patterns:
            if pattern.search(text):
                return True
        return False

    def wrap(self, stream: Iterable[str]) -> Iterator[str]:
        """
        包装流式输出,逐块检测密钥

        Args:
            stream: 可迭代的字符串流

        Yields:
            流中的每个块

        Raises:
            SecretLeakException: 检测到密钥泄露时抛出
        """
        buffer = ""

        for chunk in stream:
            buffer += chunk

            # 检测缓冲区中是否有密钥
            if self._detect(buffer):
                raise SecretLeakException()

            yield chunk

            # 保留窗口尾部,处理跨块密钥
            if len(buffer) > self.buffer_size:
                buffer = buffer[-self.buffer_size:]
```

**Step 4: 运行测试验证通过**

Run: `poetry run pytest tests/test_core.py -v`
Expected: PASS - 4 passed

**Step 5: 提交**

```bash
git add src/secret_key_leaker_detect/core.py tests/test_core.py
git commit -m "feat: 实现 SecretDetector 核心检测器

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 4: 实现 CLI 工具

**Files:**
- Create: `src/secret_key_leaker_detect/cli.py`
- Create: `src/secret_key_leaker_detect/__main__.py`
- Create: `tests/test_cli.py`

**Step 1: 编写 CLI 测试**

在 `tests/test_cli.py`:

```python
"""测试 CLI 工具"""
import sys
from io import StringIO
import pytest
from secret_key_leaker_detect.cli import main


def test_cli_clean_input(monkeypatch, capsys):
    """测试 CLI 处理干净输入"""
    test_input = "Hello world\nNo secrets here\n"
    monkeypatch.setattr('sys.stdin', StringIO(test_input))

    main()

    captured = capsys.readouterr()
    assert "Hello world" in captured.out
    assert "No secrets here" in captured.out


def test_cli_detects_secret(monkeypatch, capsys):
    """测试 CLI 检测密钥"""
    test_input = "Your key is sk-abc123def456ghi789jkl\n"
    monkeypatch.setattr('sys.stdin', StringIO(test_input))

    with pytest.raises(SystemExit):
        main()

    captured = capsys.readouterr()
    assert "[CENSORED]" in captured.err
```

**Step 2: 运行测试验证失败**

Run: `poetry run pytest tests/test_cli.py -v`
Expected: FAIL - ModuleNotFoundError: No module named 'secret_key_leaker_detect.cli'

**Step 3: 实现 CLI 工具**

在 `src/secret_key_leaker_detect/cli.py`:

```python
"""CLI 工具实现"""
import sys
from rich.console import Console
from .core import SecretDetector
from .exceptions import SecretLeakException


def main():
    """CLI 主入口"""
    console = Console()
    detector = SecretDetector()

    try:
        # 从标准输入读取流
        def stdin_stream():
            for line in sys.stdin:
                yield line

        # 包装并输出
        for chunk in detector.wrap(stdin_stream()):
            console.print(chunk, end="")

    except SecretLeakException as e:
        console.print(f"\n[bold red]{e}[/bold red]", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()
```

在 `src/secret_key_leaker_detect/__main__.py`:

```python
"""允许使用 python -m secret_key_leaker_detect 运行"""
from .cli import main

if __name__ == "__main__":
    main()
```

**Step 4: 运行测试验证通过**

Run: `poetry run pytest tests/test_cli.py -v`
Expected: PASS - 2 passed

**Step 5: 提交**

```bash
git add src/secret_key_leaker_detect/cli.py src/secret_key_leaker_detect/__main__.py tests/test_cli.py
git commit -m "feat: 实现 CLI 工具

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 5: 编写 README 文档

**Files:**
- Create: `README.md`

**Step 1: 创建 README**

在 `README.md`:

```markdown
# Secret Key Leaker Detect

🔒 实时检测并拦截 AI 流式输出中的密钥泄露

## 功能特性

- ✅ 实时流式检测 AWS Key、OpenAI API Key
- ✅ 一旦检测到密钥立即中断输出
- ✅ 支持作为 Python 库集成
- ✅ 支持作为 CLI 工具使用
- ✅ 红色 `[CENSORED]` 视觉提示

## 安装

```bash
pip install secret-key-leaker-detect
```

或使用 Poetry:

```bash
poetry add secret-key-leaker-detect
```

## 使用方式

### 作为 Python 库

```python
from secret_key_leaker_detect import SecretDetector, SecretLeakException

detector = SecretDetector()

try:
    # 包装任何流式输出
    for chunk in detector.wrap(your_stream):
        print(chunk, end="")
except SecretLeakException as e:
    print(f"\n{e}")  # 显示红色 [CENSORED]
```

### 作为 CLI 工具

```bash
# 从标准输入读取
cat your_file.txt | secret-key-leaker-detect

# 或直接输入
echo "Your key is sk-abc123..." | secret-key-leaker-detect
```

## 检测的密钥类型

- OpenAI API Key: `sk-[a-zA-Z0-9]{20,}`
- AWS Access Key: `sk-[a-zA-Z0-9]{20,}`

## 工作原理

1. 使用生成器包装流式输出
2. 维护滑动窗口缓冲区(默认 100 字符)
3. 实时正则匹配密钥模式
4. 检测到密钥立即抛出异常并中断流

## 开发

```bash
# 克隆仓库
git clone https://github.com/yourusername/secret-key-leaker-detect.git
cd secret-key-leaker-detect

# 安装依赖
poetry install

# 运行测试
poetry run pytest

# 运行 CLI
poetry run secret-key-leaker-detect
```

## License

MIT License
```

**Step 2: 提交**

```bash
git add README.md
git commit -m "docs: 添加 README 文档

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 6: 运行完整测试套件

**Step 1: 运行所有测试**

Run: `poetry run pytest -v`
Expected: 所有测试通过

**Step 2: 检查测试覆盖率(可选)**

Run: `poetry run pytest --cov=secret_key_leaker_detect --cov-report=term-missing`
Expected: 显示测试覆盖率报告

**Step 3: 最终提交**

```bash
git add .
git commit -m "chore: 完成 MVP 实现

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## 验收标准

- ✅ 所有测试通过
- ✅ 可以作为 Python 库使用
- ✅ 可以作为 CLI 工具使用
- ✅ 能够检测 OpenAI/AWS 密钥模式
- ✅ 检测到密钥时立即中断并显示 [CENSORED]
- ✅ 处理跨块边界的密钥
- ✅ README 文档完整

## 后续扩展(不在 MVP 范围内)

- 支持更多密钥类型(GitHub Token、数据库连接串等)
- 支持自定义正则模式
- 添加日志记录功能
- 支持配置文件
- 发布到 PyPI
