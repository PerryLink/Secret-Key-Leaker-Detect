import pytest
from secret_key_leaker_detect.exceptions import SecretLeakException


def test_exception_with_custom_message():
    """测试自定义消息的异常"""
    msg = "检测到 AWS 密钥"
    exc = SecretLeakException(msg)
    assert str(exc) == msg


def test_exception_with_default_message():
    """测试默认消息的异常"""
    exc = SecretLeakException()
    assert "[CENSORED]" in str(exc)
