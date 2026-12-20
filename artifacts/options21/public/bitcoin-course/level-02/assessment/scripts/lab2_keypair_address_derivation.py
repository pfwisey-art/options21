#!/usr/bin/env python3
"""
Level 2 Assessment Lab 2 - Keypair and address derivation (EDUCATIONAL, TOY KEYS ONLY)
Options21 Bitcoin Course (Ivanhoe International Pty Ltd, AFSL 247412) - general information only.

Derives the secp256k1 public key for a SMALL, PUBLIC toy scalar (default k = 7) and
then the HASH160, P2PKH, P2SH-P2WPKH, P2WPKH and P2TR (key-path) addresses.
These toy keys are publicly known. NEVER send bitcoin to addresses derived from them,
and never paste a real private key or seed phrase into any script.

Uses only the Python standard library. If the 'ecdsa' package is installed, its
result is cross-checked as well.

Usage:
    python3 lab2_keypair_address_derivation.py        # toy k = 7
    python3 lab2_keypair_address_derivation.py 3      # another toy scalar (< 1000)
"""
import hashlib
import sys

# secp256k1 domain parameters
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)


def point_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    if p1[0] == p2[0] and (p1[1] + p2[1]) % P == 0:
        return None
    if p1 == p2:
        lam = (3 * p1[0] * p1[0]) * pow(2 * p1[1], -1, P) % P
    else:
        lam = (p2[1] - p1[1]) * pow(p2[0] - p1[0], -1, P) % P
    x3 = (lam * lam - p1[0] - p2[0]) % P
    return (x3, (lam * (p1[0] - x3) - p1[1]) % P)


def point_mul(k, point=G):
    """Double-and-add scalar multiplication."""
    result = None
    while k:
        if k & 1:
            result = point_add(result, point)
        point = point_add(point, point)
        k >>= 1
    return result


def hash160(b):
    return hashlib.new("ripemd160", hashlib.sha256(b).digest()).digest()


def hash256(b):
    return hashlib.sha256(hashlib.sha256(b).digest()).digest()


def tagged_hash(tag, msg):
    t = hashlib.sha256(tag.encode()).digest()
    return hashlib.sha256(t + t + msg).digest()


B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def base58check(payload):
    data = payload + hash256(payload)[:4]
    num = int.from_bytes(data, "big")
    out = ""
    while num:
        num, rem = divmod(num, 58)
        out = B58[rem] + out
    return "1" * (len(data) - len(data.lstrip(b"\x00"))) + out


BECH32 = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"


def polymod(values):
    gen = [0x3B6A57B2, 0x26508E6D, 0x1EA119FA, 0x3D4233DD, 0x2A1462B3]
    chk = 1
    for v in values:
        top = chk >> 25
        chk = ((chk & 0x1FFFFFF) << 5) ^ v
        for i in range(5):
            chk ^= gen[i] if (top >> i) & 1 else 0
    return chk


def convertbits(data, frombits, tobits):
    acc = bits = 0
    ret = []
    maxv = (1 << tobits) - 1
    for value in data:
        acc = (acc << frombits) | value
        bits += frombits
        while bits >= tobits:
            bits -= tobits
            ret.append((acc >> bits) & maxv)
    if bits:
        ret.append((acc << (tobits - bits)) & maxv)
    return ret


def segwit_address(hrp, witver, program):
    """BIP 173 (witness v0, Bech32) and BIP 350 (witness v1+, Bech32m)."""
    data = [witver] + convertbits(program, 8, 5)
    hrp_exp = [ord(c) >> 5 for c in hrp] + [0] + [ord(c) & 31 for c in hrp]
    const = 1 if witver == 0 else 0x2BC830A3
    pm = polymod(hrp_exp + data + [0] * 6) ^ const
    checksum = [(pm >> 5 * (5 - i)) & 31 for i in range(6)]
    return hrp + "1" + "".join(BECH32[d] for d in data + checksum)


def derive(k):
    print("=" * 72)
    print(f"TOY EDUCATIONAL PRIVATE KEY k = {k}  (publicly known - never use for funds)")
    print("=" * 72)
    x, y = point_mul(k)
    print(f"Public key K = k*G\n  x = {x:064x}\n  y = {y:064x}  ({'even' if y % 2 == 0 else 'odd'})")
    comp = bytes([2 + (y & 1)]) + x.to_bytes(32, "big")
    uncomp = b"\x04" + x.to_bytes(32, "big") + y.to_bytes(32, "big")
    print(f"  compressed (33 bytes)   : {comp.hex()}")
    print(f"  uncompressed (65 bytes) : {uncomp.hex()}")
    h = hash160(comp)
    print(f"\nHASH160(compressed pubkey) = {h.hex()}")
    print(f"  P2PKH (compressed)   : {base58check(b'\x00' + h)}")
    print(f"  P2PKH (uncompressed) : {base58check(b'\x00' + hash160(uncomp))}")
    redeem = b"\x00\x14" + h
    print(f"  P2SH-P2WPKH          : {base58check(b'\x05' + hash160(redeem))}")
    print(f"  P2WPKH (Bech32)      : {segwit_address('bc', 0, h)}")
    # Taproot key path only: Q = P_even + int(TapTweak(x_only))*G
    ix, iy = (x, y) if y % 2 == 0 else (x, P - y)
    tweak = int.from_bytes(tagged_hash("TapTweak", ix.to_bytes(32, "big")), "big")
    qx, qy = point_add((ix, iy), point_mul(tweak))
    print(f"  Taproot output key   : {qx:064x}")
    print(f"  P2TR (Bech32m)       : {segwit_address('bc', 1, qx.to_bytes(32, 'big'))}")
    try:
        import ecdsa  # optional cross-check
        sk = ecdsa.SigningKey.from_secret_exponent(k, curve=ecdsa.SECP256k1)
        vk = sk.get_verifying_key().pubkey.point
        print(f"\n'ecdsa' package cross-check: {'MATCH' if (vk.x(), vk.y()) == (x, y) else 'MISMATCH'}")
    except ImportError:
        print("\n(Optional: pip install ecdsa to cross-check with the 'ecdsa' library.)")


if __name__ == "__main__":
    k = int(sys.argv[1], 0) if len(sys.argv) > 1 else 7
    if not 1 <= k < 1000:
        sys.exit("This lab only accepts toy scalars from 1 to 999. Never enter a real private key.")
    derive(k)
    print("\nKnown check: k = 1 gives P2PKH 1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH and "
          "P2WPKH bc1qw508d6qejxtdg4y5r3zarvary0c5xw7kv8f3t4 (BIP 173 example).")
