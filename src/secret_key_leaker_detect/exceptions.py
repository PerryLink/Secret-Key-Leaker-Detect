from rich.console import Console
from rich.text import Text


class SecretLeakException(Exception):
    """检测到密钥泄露时抛出的异常"""

    def __init__(self, message: str = None):
        if message is None:
            message = "[CENSORED]"
        super().__init__(message)

    def __str__(self):
        console = Console()
        text = Text(self.args[0], style="bold red")
        with console.capture() as capture:
            console.print(text)
        return capture.get().rstrip()
