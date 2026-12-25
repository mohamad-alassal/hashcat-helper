"""
A curated catalog of hashcat -m modes that commonly show up in CTF
cryptography / hash-cracking challenges, grouped by category.

This is NOT the full hashcat list (hashcat ships 300+ modes) — it's the
subset that actually appears often in CTFs, so you can search it instead
of memorizing numbers or scrolling the full `hashcat --help` output.
File-encryption formats (zip/rar/pdf/ssh keys, ...) are intentionally
left out of this catalog on purpose.
"""

# (mode, name, example keywords to match on search)
CATALOG = [
    # --- Raw hashes ---
    (0,     "MD5",                              "md5 raw"),
    (900,   "MD4",                              "md4 raw"),
    (100,   "SHA1",                             "sha1 sha-1"),
    (1400,  "SHA2-256",                         "sha256 sha-256 sha2"),
    (10800, "SHA2-384",                         "sha384 sha-384"),
    (1700,  "SHA2-512",                         "sha512 sha-512"),
    (17300, "SHA3-256",                         "sha3 sha3-256 keccak"),
    (6000,  "RIPEMD-160",                       "ripemd ripemd160"),
    (11700, "GOST R 34.11-2012 (Streebog) 256", "gost streebog"),

    # --- Salted / iterated raw hashes ---
    (10,    "md5($pass.$salt)",                 "salted md5 pass.salt"),
    (20,    "md5($salt.$pass)",                 "salted md5 salt.pass"),
    (3800,  "md5($salt.$pass.$salt)",           "salted md5 sandwich"),
    (3710,  "md5($salt.md5($pass))",            "salted md5 nested"),
    (2600,  "md5(md5($pass))",                  "double md5 iterated"),
    (3500,  "md5(md5(md5($pass)))",             "triple md5 iterated"),
    (4400,  "md5(sha1($pass))",                 "md5 of sha1"),
    (30,    "md5(utf16le($pass).$salt)",        "unicode salted md5"),
    (101,   "SHA1(Base64)",                     "nsldap sha1 base64"),
    (4600,  "SHA1(SHA1($pass))",                "double sha1"),
    (140,   "sha1($salt.$pass)",                "salted sha1"),
    (110,   "sha1($pass.$salt)",                "salted sha1"),
    (1410,  "sha256($pass.$salt)",              "salted sha256"),
    (1420,  "sha256($salt.$pass)",              "salted sha256"),
    (1710,  "sha512($pass.$salt)",              "salted sha512"),
    (1720,  "sha512($salt.$pass)",              "salted sha512"),

    # --- Operating systems ---
    (1000,  "NTLM",                             "windows ntlm sam"),
    (3000,  "LM",                               "windows lm legacy"),
    (1100,  "Domain Cached Credentials (DCC)",  "mscash dcc windows"),
    (2100,  "Domain Cached Credentials 2 (DCC2)", "mscash2 dcc2 windows"),
    (500,   "md5crypt ($1$)",                   "unix linux shadow md5crypt"),
    (1800,  "sha512crypt ($6$)",                "unix linux shadow sha512crypt"),
    (7400,  "sha256crypt ($5$)",                "unix linux shadow sha256crypt"),
    (1500,  "descrypt / DES(Unix)",             "unix old crypt des"),
    (13100, "Kerberos 5 TGS-REP (krb5tgs)",     "kerberos ad tgs kerberoasting"),
    (18200, "Kerberos 5 AS-REP (krb5asrep)",    "kerberos ad asrep asreproast"),

    # --- Slow / modern KDFs ---
    (3200,  "bcrypt",                           "bcrypt $2a $2b $2y"),
    (7900,  "Drupal7 (phpass-like)",            "drupal7 phpass"),
    (400,   "phpass / WordPress / Joomla",      "phpass wordpress joomla"),
    (16800, "WPA-PMKID-PBKDF2",                 "wifi wpa pmkid"),
    (22000, "WPA-PBKDF2-PMKID+EAPOL",           "wifi wpa handshake"),
    (13400, "KeePass 1/2 (AES/Argon2)",         "keepass password manager"),
    (10900, "PBKDF2-HMAC-SHA256",               "pbkdf2 kdf"),
]

# --- Application / CMS hashes (common in web-exploitation + crypto mixed CTFs) ---
CATALOG += [
    (2811,  "MyBB / IPB (Invision Power Board)", "mybb invision forum"),
    (2611,  "vBulletin < v3.8.5",                "vbulletin forum"),
    (2711,  "vBulletin >= v3.8.5",               "vbulletin forum"),
    (12,    "PostgreSQL",                        "postgres database"),
    (131,   "MSSQL(2000)",                        "mssql database"),
    (1731,  "MSSQL(2012/2014)",                   "mssql database"),
    (3711,  "MediaWiki B type",                   "mediawiki wiki"),
    (16500, "JWT (JSON Web Token)",               "jwt json web token"),
]


def search(keyword: str):
    """Return (mode, name) tuples whose name or keywords match `keyword`."""
    keyword = keyword.lower().strip()
    results = []
    for mode, name, keywords in CATALOG:
        haystack = f"{name} {keywords}".lower()
        if keyword in haystack:
            results.append((mode, name))
    return results


def by_mode(mode: int):
    for m, name, _ in CATALOG:
        if m == mode:
            return name
    return None
