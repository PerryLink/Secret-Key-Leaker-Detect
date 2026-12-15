import sys
from rich.console import Console
from rich.markup import escape
from .core import SecretDetector
from .exceptions import SecretLeakException


def main():
    """CLI 主函数"""
    console = Console()
    detector = SecretDetector()

    try:
        for chunk in detector.wrap(sys.stdin):
            # 流内容来自任意输入，必须原样转发；不要交给 Rich 解析 markup，
            # 否则 `[/red]` 之类内容会抛 MarkupError 并中断输出。
            sys.stdout.write(chunk)
            sys.stdout.flush()
    except SecretLeakException as e:
        console.print(f"\n{escape(str(e))}")
        sys.exit(1)


if __name__ == "__main__":
    main()
