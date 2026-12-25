"""Interactive helper that builds a hashcat mask from plain-language choices,
for people who don't want to memorize ?l ?u ?d ?s syntax."""

from modules.colors import info


def interactive_mask() -> str:
    print(info("[mask builder] Describe the password structure, left to right."))
    print(info("Enter a sequence of characters where:"))
    print("  l = lowercase letter   u = uppercase letter")
    print("  d = digit              s = special character")
    print("  (example: 'uldddd' = 1 uppercase + 1 lowercase + 4 digits)")
    spec = input("[?] Pattern: ").strip().lower()

    mapping = {"l": "?l", "u": "?u", "d": "?d", "s": "?s"}
    mask_parts = []
    for ch in spec:
        if ch not in mapping:
            print(f"[!] Ignoring unknown character '{ch}' (only l/u/d/s are valid).")
            continue
        mask_parts.append(mapping[ch])

    mask = "".join(mask_parts)
    print(info(f"[mask builder] Built mask: {mask}"))
    return mask
