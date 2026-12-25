#!/usr/bin/env python3
"""
Hashcat Helper — CTF Edition
=============================
An interactive wrapper around hashcat for CTF hash-cracking challenges.
It is NOT a replacement for hashcat: it builds and runs real hashcat
commands for you, lets you try several suspected -m modes in one go,
stops as soon as one cracks, and keeps a small catalog of CTF-relevant
hash modes so you don't have to memorize numbers.

Deliberately out of scope: encrypted file formats (zip/rar/pdf/ssh keys...).
This tool is for hash cracking only.

Usage:
    python3 hc.py                  # interactive, runs commands for real
    python3 hc.py --dry-run        # only print the commands, don't run them
"""

import subprocess
import sys

from modules import modes_catalog
from modules.attacks import ATTACK_MENU, build_attack_args
from modules.banner import show_banner
from modules.colors import dim, err, info, ok, title, warn
from modules.completer import enable_path_completion
from modules.runner import run_sequence


def ask(prompt: str) -> str:
    return input(prompt).strip()


def ask_yes_no(prompt: str) -> bool:
    return ask(prompt).lower().startswith("y")


def ask_list(prompt: str) -> list[str]:
    raw = ask(prompt).replace(",", " ")
    return [x for x in raw.split() if x]


def menu_identify_hash() -> None:
    print(title("\n== Identify hash type =="))
    target = ask("[?] Hash value or path to hash file: ")
    print(info("[*] Running: hashcat --identify"))
    try:
        result = subprocess.run(
            ["hashcat", "--identify", target],
            capture_output=True, text=True,
        )
        print(result.stdout or result.stderr)
    except FileNotFoundError:
        print(err("[!] hashcat isn't on PATH — can't run --identify here."))


def menu_search_catalog() -> None:
    print(title("\n== Search CTF hash-mode catalog =="))
    keyword = ask("[?] Keyword (e.g. 'ntlm', 'salted', 'kerberos'): ")
    matches = modes_catalog.search(keyword)
    if not matches:
        print(warn("[!] No matches. Try a broader keyword."))
        return
    for mode, name in matches:
        print(f"  {mode:>6}  {name}")


def menu_new_session(dry_run: bool) -> None:
    print(title("\n== New crack session =="))
    hash_target = ask("[?] Hash value or path to hash file (Tab to autocomplete): ")

    if ask_yes_no("[?] Run hashcat --identify first to see candidate modes? (y/n): "):
        try:
            result = subprocess.run(
                ["hashcat", "--identify", hash_target],
                capture_output=True, text=True,
            )
            print(result.stdout or result.stderr)
        except FileNotFoundError:
            print(err("[!] hashcat isn't on PATH — skipping --identify."))

    modes = ask_list("[?] Suspected -m modes to try, in order (e.g. 0 1400 1000): ")
    if not modes:
        print(err("[!] No modes given, nothing to do."))
        return

    print(dim("Attack types:"))
    for key, desc in ATTACK_MENU.items():
        print(dim(f"   {key} = {desc}"))
    attack_mode = ask("[?] Attack mode -a: ")

    attack_args = build_attack_args(attack_mode)
    if not attack_args:
        return

    extra_flags = []
    if ask_yes_no("[?] Add -O (optimized kernel)? (y/n): "):
        extra_flags.append("-O")
    if ask_yes_no("[?] Add --potfile-disable (ignore previously-cracked cache)? (y/n): "):
        extra_flags.append("--potfile-disable")

    commands = [
        ["hashcat", "-m", m, "-a", attack_mode, hash_target] + attack_args + extra_flags
        for m in modes
    ]

    summary = run_sequence(commands, dry_run)

    print(title("\n== Summary =="))
    if summary["cracked"] is True:
        print(ok(f"Cracked using mode {summary['mode']}."))
    elif summary["cracked"] is None:
        print(warn(f"Hash already in potfile from an earlier run (mode {summary['mode']})."))
    else:
        print(err("No mode cracked the hash this run."))


def main_menu(dry_run: bool) -> None:
    while True:
        print(title("\n===== Main menu ====="))
        print("  1) New crack session")
        print("  2) Identify hash type")
        print("  3) Search CTF hash-mode catalog")
        print("  4) Exit")
        choice = ask("[?] Choice: ")

        if choice == "1":
            menu_new_session(dry_run)
        elif choice == "2":
            menu_identify_hash()
        elif choice == "3":
            menu_search_catalog()
        elif choice == "4":
            print("Bye.")
            return
        else:
            print(warn("[!] Invalid choice."))


def main():
    dry_run = "--dry-run" in sys.argv
    enable_path_completion()
    show_banner(animate=not dry_run)
    if dry_run:
        print(warn("(dry-run mode: commands are printed, never executed)\n"))
    main_menu(dry_run)


if __name__ == "__main__":
    main()
