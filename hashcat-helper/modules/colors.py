"""ANSI color helpers. No external dependency, works in any real terminal."""

import sys


class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_CYAN = "\033[96m"


def _supports_color() -> bool:
    return sys.stdout.isatty()


def colorize(text: str, *codes: str) -> str:
    if not _supports_color():
        return text
    return "".join(codes) + text + C.RESET


def ok(text: str) -> str:
    return colorize(text, C.BRIGHT_GREEN, C.BOLD)


def err(text: str) -> str:
    return colorize(text, C.BRIGHT_RED, C.BOLD)


def warn(text: str) -> str:
    return colorize(text, C.BRIGHT_YELLOW)


def info(text: str) -> str:
    return colorize(text, C.BRIGHT_CYAN)


def title(text: str) -> str:
    return colorize(text, C.MAGENTA, C.BOLD)


def dim(text: str) -> str:
    return colorize(text, C.DIM)
