# Hashcat Helper — CTF Edition

An interactive wrapper around [hashcat](https://hashcat.net/hashcat/) built for
CTF hash-cracking challenges. It builds and runs real hashcat commands for
you, lets you try several suspected `-m` modes in one go (stopping as soon as
one cracks), and ships a small catalog of CTF-relevant hash modes so you
don't have to memorize numbers.

**This tool does not crack anything itself** — it is a command builder and
runner around your own hashcat install. It intentionally does **not** cover
encrypted file formats (zip/rar/pdf/ssh keys, etc.) — hash cracking only.

## Features

- Interactive menu: new crack session / identify a hash / search the mode
  catalog
- Supports attack modes `-a 0` (dictionary), `-a 1` (combinator), `-a 3`
  (mask), `-a 6` / `-a 7` (hybrid), including rule files (`-r`) and custom
  charsets (`-1`/`-2`/`-3`/`-4`)
- Tries multiple suspected `-m` modes in sequence and stops automatically at
  the first crack (or detects "already in potfile" and tells you what that
  means instead of reporting a false failure)
- Mask builder: describe a password as `l`/`u`/`d`/`s` characters instead of
  writing `?l?u?d?s` syntax by hand
- Real filesystem Tab-completion for paths (via `readline`) — typing a path
  and pressing Tab completes it like a normal shell, instead of inserting a
  literal tab
- Live-streamed hashcat output (you see hashcat's own progress as it runs,
  not a frozen wait followed by a dump at the end)
- Curated catalog of ~45 hash modes that actually show up in CTFs (raw,
  salted/iterated, OS hashes, Kerberos, bcrypt/KDFs, common CMS/app hashes)

## Requirements

- Python 3.10+
- `hashcat` installed and on your `PATH`
- No third-party Python packages (see `requirements.txt`)

## Usage

```bash
python3 hc.py              # interactive, runs commands for real
python3 hc.py --dry-run    # only print the commands, don't execute them
```

## Project layout

```
hc.py                   entry point / menu
modules/
  colors.py              ANSI color helpers
  banner.py               startup banner
  completer.py            readline path tab-completion
  modes_catalog.py        searchable catalog of CTF-relevant hashcat modes
  mask_builder.py         plain-language -> mask syntax helper
  attacks.py              builds -a specific argument lists, asks follow-ups
  runner.py               streams hashcat output live, detects crack/potfile
```

## Notes

- `--potfile-disable` is available as an option when building a command — use
  it if you want to force a fresh crack instead of hashcat silently returning
  a cached result from an earlier run.
- The mode catalog (`modules/modes_catalog.py`) is a plain Python list —
  add your own entries freely as you run into new hash types during practice.
