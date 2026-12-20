#!/usr/bin/env python3
"""
Level 2 Assessment Lab 3 - Bitcoin block header decode and double-SHA256 verification
Options21 Bitcoin Course (Ivanhoe International Pty Ltd, AFSL 247412) - general information only.

Parses real 80-byte mainnet block headers (the Genesis block and block 170) field by
field, converts little-endian values, decodes nBits into the target, recomputes the
block hash with HASH256 and checks it against the target.

Usage:
    python3 lab3_block_header_decode.py                 # Genesis + block 170
    python3 lab3_block_header_decode.py <160 hex chars> # any 80-byte header
"""
import datetime
import hashlib
import sys

HEADERS = {
    "Genesis block (height 0)":
        "01000000" "0000000000000000000000000000000000000000000000000000000000000000"
        "3ba3edfd7a7b12b27ac72c3e67768f617fc81bc3888a51323a9fb8aa4b1e5e4a"
        "29ab5f49" "ffff001d" "1dac2b7c",
    "Mainnet block 170":
        "01000000" "55bd840a78798ad0da853f68974f3d183e2bd1db6a842c1feecf222a00000000"
        "ff104ccb05421ab93e63f8c3ce5c2c2e9dbb37de2764b3a3175c8166562cac7d"
        "51b96a49" "ffff001d" "283e9e70",
}


def hash256(b):
    return hashlib.sha256(hashlib.sha256(b).digest()).digest()


def decode_bits(bits_le):
    value = int.from_bytes(bits_le, "little")
    exponent = value >> 24
    mantissa = value & 0x007FFFFF
    target = mantissa * 256 ** (exponent - 3)
    return value, exponent, mantissa, target


def decode(name, header_hex):
    h = bytes.fromhex(header_hex)
    print("=" * 78)
    print(f"{name}: {len(h)} bytes")
    print("=" * 78)
    if len(h) != 80:
        raise SystemExit("A block header must be exactly 80 bytes (160 hex characters).")
    fields = [
        ("version", 0, 4), ("previous block hash", 4, 36), ("merkle root", 36, 68),
        ("timestamp", 68, 72), ("nBits", 72, 76), ("nonce", 76, 80),
    ]
    for label, a, b in fields:
        raw = h[a:b]
        print(f"  [{a:2d}:{b:2d}] {label:<20} raw (little-endian) {raw.hex()}")
    version = int.from_bytes(h[0:4], "little")
    prev = h[4:36][::-1].hex()
    merkle = h[36:68][::-1].hex()
    ts = int.from_bytes(h[68:72], "little")
    nonce = int.from_bytes(h[76:80], "little")
    bits_value, exponent, mantissa, target = decode_bits(h[72:76])
    when = datetime.datetime.fromtimestamp(ts, datetime.timezone.utc)
    print("\nDecoded values")
    print(f"  version             : {version} (0x{version:08x})")
    print(f"  previous block hash : {prev}   (reversed for display)")
    print(f"  merkle root         : {merkle}   (reversed for display)")
    print(f"  timestamp           : {ts} = {when:%Y-%m-%d %H:%M:%S} UTC")
    print(f"  nBits               : 0x{bits_value:08x} -> exponent 0x{exponent:02x}, mantissa 0x{mantissa:06x}")
    print(f"  target              : {target:064x}")
    print(f"  nonce               : {nonce} (0x{nonce:08x})")
    inner = hash256(h)
    block_hash = inner[::-1].hex()
    hash_int = int.from_bytes(inner, "little")
    max_target = 0xFFFF * 256 ** (0x1D - 3)
    print("\nProof-of-work check")
    print(f"  HASH256(header), internal order : {inner.hex()}")
    print(f"  block hash (display order)      : {block_hash}")
    print(f"  hash as integer                 : {hash_int:064x}")
    print(f"  hash < target ?                 : {hash_int < target}")
    print(f"  difficulty (target_max/target)  : {max_target / target:.4f}")
    print()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        decode("Custom header", sys.argv[1].strip())
    else:
        for name, hexstr in HEADERS.items():
            decode(name, hexstr)
