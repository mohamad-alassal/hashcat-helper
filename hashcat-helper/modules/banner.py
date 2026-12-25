"""Startup banner with a small typewriter-style animation."""

import sys
import time

from modules.colors import C, colorize

LOGO = r"""
 _   _           _         _   _      _
| | | |         | |       | | | |    | |
| |_| | __ _ ___| |__   __| | | |__  | |_ __
|  _  |/ _` / __| '_ \ / _` | | '_ \ | __/ _ \
| | | | (_| \__ \ | | | (_| | | | | || ||  __/
\_| |_/\__,_|___/_| |_|\__,_| |_| |_(_)__\___|

        Hashcat Helper — CTF Edition
"""


def show_banner(animate: bool = True) -> None:
    """Print the banner. Animated line-by-line unless stdout isn't a tty
    or the caller disabled it (e.g. for a quick --dry-run test)."""
    lines = LOGO.splitlines()
    animate = animate and sys.stdout.isatty()

    for line in lines:
        print(colorize(line, C.BRIGHT_CYAN, C.BOLD))
        if animate:
            time.sleep(0.03)

    tagline = "  [ dictionary | mask | combinator | hybrid | rules ]"
    print(colorize(tagline, C.DIM))
    print()
