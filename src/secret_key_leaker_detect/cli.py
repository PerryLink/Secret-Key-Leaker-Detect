import sys
from rich.console import Console
from .core import SecretDetector
from .exceptions import SecretLeakException


def main():
    """CLI 主函数"""
    console = Console()
    detector = SecretDetector()

    try:
        for chunk in detector.wrap(sys.stdin):
            console.print(chunk, end="")
    except SecretLeakException as e:
        console.print(f"\n{e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
