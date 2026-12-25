"""Prints digests and codes that Python's hashlib and hmac make."""

import hashlib
import hmac

KINDS = ["sha224", "sha256", "sha384", "sha512", "sha512_256"]


def data(size):
    return bytes((at * 7 + size) % 256 for at in range(size))


for size in [*range(0, 300), 1000, 4096, 10007]:
    sums = [hashlib.new(kind, data(size)).hexdigest() for kind in KINDS]
    key = data(size % 200)
    codes = [hmac.new(key, data(size), kind).hexdigest() for kind in KINDS]
    print(size, *sums, *codes)
