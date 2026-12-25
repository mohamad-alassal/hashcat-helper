"""Builds the hashcat argument list for each attack mode (-a),
asking only the questions relevant to the chosen attack."""

import os

from modules.colors import info, warn
from modules.mask_builder import interactive_mask

ATTACK_MENU = {
    "0": "Dictionary attack (wordlist)",
    "1": "Combinator attack (wordlist + wordlist)",
    "3": "Mask / brute-force attack",
    "6": "Hybrid attack: wordlist + mask (word, then more chars)",
    "7": "Hybrid attack: mask + wordlist (chars, then a word)",
}

# Common locations to look for rule files, searched in order.
COMMON_RULE_PATHS = [
    "/usr/share/hashcat/rules/best64.rule",
    "/usr/share/hashcat/rules/",
    "/opt/hashcat/rules/best64.rule",
]


def _ask(prompt: str) -> str:
    return input(prompt).strip()


def _ask_yes_no(prompt: str) -> bool:
    return _ask(prompt).lower().startswith("y")


def _ask_mask() -> str:
    print("[?] Mask input — type it directly (e.g. ?l?l?l?l?d?d),")
    print("    or type 'build' to answer a few questions instead.")
    raw = _ask("> ")
    if raw.strip().lower() == "build":
        return interactive_mask()
    return raw


def _ask_wordlist() -> str:
    return _ask("[?] Wordlist path (Tab to autocomplete): ")


def _find_default_rule() -> str | None:
    for path in COMMON_RULE_PATHS:
        if os.path.isfile(path):
            return path
    return None


def _ask_custom_charsets() -> list[str]:
    """Optional -1/-2/-3/-4 custom charset definitions for use inside a mask,
    e.g. -1 abcdef012345 then a mask like ?1?1?1?1."""
    flags = []
    if not _ask_yes_no("[?] Define a custom charset (-1/-2/-3/-4) for use in the mask? (y/n): "):
        return flags
    for slot in ("1", "2", "3", "4"):
        charset = _ask(f"[?] Charset for -{slot} (blank to skip): ")
        if charset:
            flags += [f"-{slot}", charset]
        else:
            break
    return flags


def build_attack_args(attack_mode: str) -> list[str]:
    """Ask the relevant follow-up questions for `attack_mode` and return the
    list of arguments to place after the hash target in the final command."""

    if attack_mode == "0":
        wordlist = _ask_wordlist()
        args = [wordlist]

        if _ask_yes_no("[?] Use a rule file? (y/n): "):
            default_rule = _find_default_rule()
            if default_rule:
                use_default = _ask_yes_no(f"[?] Found {default_rule} — use it? (y/n): ")
                if use_default:
                    args += ["-r", default_rule]
                    return args
            rule_path = _ask("[?] Rule file path (Tab to autocomplete): ")
            args += ["-r", rule_path]
        return args

    elif attack_mode == "1":
        wl1 = _ask("[?] First wordlist path: ")
        wl2 = _ask("[?] Second wordlist path: ")
        return [wl1, wl2]

    elif attack_mode == "3":
        charset_flags = _ask_custom_charsets()
        mask = _ask_mask()
        return charset_flags + [mask]

    elif attack_mode == "6":
        wordlist = _ask_wordlist()
        charset_flags = _ask_custom_charsets()
        mask = _ask_mask()
        return [wordlist] + charset_flags + [mask]

    elif attack_mode == "7":
        charset_flags = _ask_custom_charsets()
        mask = _ask_mask()
        wordlist = _ask_wordlist()
        return charset_flags + [mask, wordlist]

    else:
        print(warn(f"[!] Attack mode -a {attack_mode} isn't wired up yet."))
        return []
