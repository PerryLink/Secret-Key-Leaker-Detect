import sys
from io import StringIO
from secret_key_leaker_detect.cli import main
from secret_key_leaker_detect.exceptions import SecretLeakException


def test_clean_input(monkeypatch, capsys):
    """测试干净输入不触发异常"""
    test_input = StringIO("Hello world\nThis is safe")
    monkeypatch.setattr('sys.stdin', test_input)

    main()
    captured = capsys.readouterr()
    assert "Hello world" in captured.out
    assert "This is safe" in captured.out


def test_detect_secret_in_input(monkeypatch, capsys):
    """测试检测到密钥时显示警告"""
    test_input = StringIO("Your key is sk-abc123def456ghi789jkl")
    monkeypatch.setattr('sys.stdin', test_input)

    try:
        main()
    except SystemExit as e:
        assert e.code == 1

    captured = capsys.readouterr()
    assert "[CENSORED]" in captured.out


def test_stream_markup_is_forwarded_literally(monkeypatch, capsys):
    """输入中的 Rich 标记应原样输出，而不是解析成样式或抛错"""
    test_input = StringIO("正常[/red]文本 [bold]x\n")
    monkeypatch.setattr('sys.stdin', test_input)

    main()

    captured = capsys.readouterr()
    assert "正常[/red]文本 [bold]x" in captured.out
