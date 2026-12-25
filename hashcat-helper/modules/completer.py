"""
Filesystem path tab-completion for input(), like bash.

Plain input() treats a Tab key press as a literal tab character, which is
why typing a path and hitting Tab used to insert four spaces instead of
completing the path. This module wires Python's `readline` to complete
file/directory paths, so Tab behaves the way it does in a normal shell.
"""

import glob
import os

try:
    import readline
    _HAS_READLINE = True
except ImportError:
    # readline isn't available on some platforms (e.g. stock Windows
    # Python). Tab completion is simply skipped there.
    readline = None
    _HAS_READLINE = False


def _path_completer(text: str, state: int):
    """readline completer: expands `text` as a filesystem path glob."""
    if not text:
        matches = glob.glob("./*")
    else:
        expanded = os.path.expanduser(text)
        matches = glob.glob(expanded + "*")

    # Add a trailing slash to directories so you can keep tabbing deeper.
    matches = [m + os.sep if os.path.isdir(m) else m for m in matches]

    try:
        return matches[state]
    except IndexError:
        return None


def enable_path_completion() -> None:
    """Call this once at startup to turn on path tab-completion."""
    if not _HAS_READLINE:
        return
    readline.set_completer(_path_completer)
    readline.set_completer_delims(" \t\n;")
    # libedit (used on macOS) needs a different bind syntax than GNU readline.
    if "libedit" in (readline.__doc__ or ""):
        readline.parse_and_bind("bind ^I rl_complete")
    else:
        readline.parse_and_bind("tab: complete")
