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


def test_detect_secret_at_start_of_long_chunk():
    """大 chunk 行首的密钥不应因缓冲截断而漏检"""
    detector = SecretDetector()
    secret = "sk-" + "a" * 30
    chunk = secret + "x" * 200

    with pytest.raises(SecretLeakException):
        list(detector.wrap([chunk]))


def test_detect_secret_after_long_safe_prefix():
    """长 chunk 中任何位置的密钥都应被检测到"""
    detector = SecretDetector()
    chunk = "x" * 300 + "sk-" + "b" * 25 + "y" * 50

    with pytest.raises(SecretLeakException):
        list(detector.wrap([chunk]))


@pytest.mark.parametrize("secret", [
    "sk-proj-AbCdEfGhIjKlMnOpQrStUvWxYz0123456789",
    "sk-ant-api03-AbCdEfGhIjKlMnOpQrStUvWxYz0123456789",
    "sk-svcacct-AbCdEfGhIjKlMnOpQrStUvWxYz0123456789",
    "sk-" + "a" * 30,
])
def test_detect_current_key_formats(secret):
    """现行 OpenAI/Anthropic 密钥格式都应被识别"""
    detector = SecretDetector()

    with pytest.raises(SecretLeakException):
        list(detector.wrap(["prefix ", secret, " suffix"]))


def test_long_non_secret_stream_is_forwarded_unchanged():
    """普通长文本应原样通过"""
    detector = SecretDetector()
    chunks = ["a" * 150, "b" * 150]

    assert list(detector.wrap(chunks)) == chunks
