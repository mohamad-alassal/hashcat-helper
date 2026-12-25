"""Runs hashcat commands, streaming their output live instead of waiting
silently and dumping everything at the end."""

import shlex
import subprocess

from modules.colors import dim, err, info, ok, warn


def _print_command(cmd: list[str]) -> None:
    printable = " ".join(shlex.quote(part) for part in cmd)
    print(info(f"\n[*] Running: {printable}"))


def run_one(cmd: list[str]) -> str:
    """Run a single hashcat command, streaming output live. Returns the
    full combined output text so the caller can inspect it afterwards."""
    _print_command(cmd)

    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )

    collected = []
    for line in process.stdout:
        print(line, end="")
        collected.append(line)
    process.wait()

    return "".join(collected)


def run_sequence(commands: list[list[str]], dry_run: bool) -> dict:
    """Run each command in order, stopping at the first crack.
    Returns a summary dict: {"cracked": bool, "mode": str|None, "output": str}"""

    for cmd in commands:
        mode = cmd[2]  # ["hashcat", "-m", "<mode>", ...]

        if dry_run:
            _print_command(cmd)
            continue

        output = run_one(cmd)

        if "Status" in output and "Cracked" in output:
            print(ok(f"\n[+] Cracked with mode {mode}!"))
            return {"cracked": True, "mode": mode, "output": output}

        if "found as potfile" in output.lower():
            print(warn(
                f"\n[i] Mode {mode}: this hash was already cracked in an earlier "
                f"run and hashcat found it cached in its potfile, so it skipped "
                f"recomputing it. Re-run with --potfile-disable for a fresh crack, "
                f"or add --show to that exact command to see the cached plaintext."
            ))
            return {"cracked": None, "mode": mode, "output": output}

        print(dim(f"[-] Not cracked with mode {mode}, trying the next one..."))

    if not dry_run:
        print(err("\n[!] None of the tried modes cracked the hash."))

    return {"cracked": False, "mode": None, "output": ""}
