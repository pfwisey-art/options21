#!/usr/bin/env python3
"""
Level 2 Assessment Lab 1 - SHA-256 by hand walkthrough
Options21 Bitcoin Course (Ivanhoe International Pty Ltd, AFSL 247412) - general information only.

Pure-Python SHA-256 written step by step so every intermediate value can be printed
and checked against the lesson. Default message is the NIST test vector b"abc".

Usage:
    python3 lab1_sha256_by_hand.py            # walk through "abc"
    python3 lab1_sha256_by_hand.py "hello"    # walk through another ASCII message
    python3 lab1_sha256_by_hand.py --all-rounds
"""
import hashlib
import struct
import sys

MASK = 0xFFFFFFFF

# Fractional parts of the square roots of the first 8 primes (initial hash values)
H0 = [0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
      0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19]

# Fractional parts of the cube roots of the first 64 primes (round constants)
K = [
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
]


def rotr(x, n):
    return ((x >> n) | (x << (32 - n))) & MASK


def pad(msg: bytes) -> bytes:
    """Step 1: append 0x80, then zero bytes, then the 64-bit big-endian bit length."""
    bit_len = len(msg) * 8
    out = msg + b"\x80"
    while len(out) % 64 != 56:
        out += b"\x00"
    return out + struct.pack(">Q", bit_len)


def schedule(block: bytes):
    """Step 2: sixteen big-endian words expanded to 64 words."""
    W = list(struct.unpack(">16I", block))
    for t in range(16, 64):
        s0 = rotr(W[t - 15], 7) ^ rotr(W[t - 15], 18) ^ (W[t - 15] >> 3)
        s1 = rotr(W[t - 2], 17) ^ rotr(W[t - 2], 19) ^ (W[t - 2] >> 10)
        W.append((W[t - 16] + s0 + W[t - 7] + s1) & MASK)
    return W


def compress(state, W, show_rounds):
    """Step 3: 64 rounds on working variables a..h."""
    a, b, c, d, e, f, g, h = state
    print("  t |    a        b        c        d        e        f        g        h")
    for t in range(64):
        S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25)
        ch = (e & f) ^ (~e & g) & MASK
        t1 = (h + S1 + ch + K[t] + W[t]) & MASK
        S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22)
        maj = (a & b) ^ (a & c) ^ (b & c)
        t2 = (S0 + maj) & MASK
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & MASK, c, b, a, (t1 + t2) & MASK
        if t < show_rounds:
            print(f" {t:2d} | " + " ".join(f"{v:08x}" for v in (a, b, c, d, e, f, g, h))
                  + f"   T1={t1:08x} T2={t2:08x}")
    return [(x + y) & MASK for x, y in zip(state, (a, b, c, d, e, f, g, h))]


def sha256_verbose(msg: bytes, all_rounds=False) -> str:
    padded = pad(msg)
    print(f"Message: {msg!r}  ({len(msg)} bytes = {len(msg) * 8} bits)")
    print(f"\nSTEP 1 - PADDING -> {len(padded)} bytes ({len(padded) // 64} block(s))")
    for i in range(0, len(padded), 16):
        print("  " + padded[i:i + 16].hex())
    state = list(H0)
    for bi in range(len(padded) // 64):
        block = padded[bi * 64:(bi + 1) * 64]
        W = schedule(block)
        print(f"\nSTEP 2 - MESSAGE SCHEDULE (block {bi})")
        print("  W[0..15]:  " + " ".join(f"{w:08x}" for w in W[:16]))
        print("  W[16..19]: " + " ".join(f"{w:08x}" for w in W[16:20]))
        print(f"\nSTEP 3 - COMPRESSION ROUNDS (block {bi})")
        state = compress(state, W, 64 if all_rounds else 4)
        print("  state after adding working variables: " + " ".join(f"{v:08x}" for v in state))
    digest = "".join(f"{v:08x}" for v in state)
    print(f"\nSTEP 4 - DIGEST: {digest}")
    ref = hashlib.sha256(msg).hexdigest()
    print(f"hashlib reference: {ref}")
    print("MATCH" if digest == ref else "MISMATCH")
    return digest


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--all-rounds"]
    msg = args[0].encode("utf-8") if args else b"abc"
    sha256_verbose(msg, "--all-rounds" in sys.argv)
    print("\nBitcoin double SHA-256 (HASH256):",
          hashlib.sha256(hashlib.sha256(msg).digest()).hexdigest())
