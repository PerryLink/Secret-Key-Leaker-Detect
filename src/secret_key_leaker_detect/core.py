import re
from typing import Iterator
from .exceptions import SecretLeakException


class SecretDetector:
    """实时检测流式输出中的密钥泄露"""

    def __init__(self, buffer_size: int = 100):
        # OpenAI legacy keys (sk-...), project/service keys (sk-proj-...,
        # sk-svcacct-..., sk-admin-...) and Anthropic keys (sk-ant-...).
        # Key bodies may contain '-' and '_' after the first alphanumeric
        # character.
        self.pattern = re.compile(r'sk-[A-Za-z0-9][A-Za-z0-9_-]{19,}')
        self.buffer_size = buffer_size

    def _detect(self, text: str) -> bool:
        """检测文本中是否包含密钥"""
        return self.pattern.search(text) is not None

    def wrap(self, stream: Iterator[str]) -> Iterator[str]:
        """包装流式输出并实时检测密钥"""
        buffer = ""

        for chunk in stream:
            buffer += chunk

            # 先检测完整缓冲区，再截断。若先截断，大 chunk 行首的密钥会被丢弃。
            if self._detect(buffer):
                raise SecretLeakException()

            # 保持用于跨 chunk 检测的滑动窗口大小
            if len(buffer) > self.buffer_size:
                buffer = buffer[-self.buffer_size:]

            yield chunk
