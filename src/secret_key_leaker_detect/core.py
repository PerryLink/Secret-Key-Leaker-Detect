import re
from typing import Iterator
from .exceptions import SecretLeakException


class SecretDetector:
    """实时检测流式输出中的密钥泄露"""

    def __init__(self, buffer_size: int = 100):
        self.pattern = re.compile(r'sk-[a-zA-Z0-9]{20,}')
        self.buffer_size = buffer_size

    def _detect(self, text: str) -> bool:
        """检测文本中是否包含密钥"""
        return self.pattern.search(text) is not None

    def wrap(self, stream: Iterator[str]) -> Iterator[str]:
        """包装流式输出并实时检测密钥"""
        buffer = ""

        for chunk in stream:
            buffer += chunk

            # 保持缓冲区大小
            if len(buffer) > self.buffer_size:
                buffer = buffer[-self.buffer_size:]

            # 检测密钥
            if self._detect(buffer):
                raise SecretLeakException()

            yield chunk
