import pytest
from secret_key_leaker_detect.core import SecretDetector
from secret_key_leaker_detect.exceptions import SecretLeakException


def test_detector_initialization():
    """测试检测器初始化"""
    detector = SecretDetector()
    assert detector is not None


def test_clean_stream():
    """测试干净的流不会触发异常"""
    detector = SecretDetector()
    test_stream = ["Hello ", "world ", "this is safe"]

    result = list(detector.wrap(test_stream))
    assert result == test_stream


def test_detect_secret_key():
    """测试检测到密钥时抛出异常"""
    detector = SecretDetector()
    test_stream = ["Hello ", "your key is sk-", "abc123def456ghi789jkl"]

    with pytest.raises(SecretLeakException):
        list(detector.wrap(test_stream))


def test_detect_secret_across_chunks():
    """测试跨块边界的密钥检测"""
    detector = SecretDetector()
    # 密钥被分割在两个块中
    test_stream = ["Your key is sk-", "abc123def456ghi789jkl"]

    with pytest.raises(SecretLeakException):
        list(detector.wrap(test_stream))
