"""Divisor Sum Sprint: fastest exact sigma(X) for up to 128 X < 2^62.

Reads the sole /input/<id>.in and writes /output/<id>.out; falls back
to stdin/stdout for local checks. Strategy: strip small prime factors
by trial division, prove primality with the deterministic Miller-Rabin
base set for < 2^64, split hard composites with Brent's Pollard rho,
and multiply the geometric series of each prime power. Results are
cached, since hidden batches may repeat values.
"""

import os
import sys
from math import gcd, isqrt


def _small_primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i, v in enumerate(sieve) if v]


SMALL = _small_primes()
# Deterministic for n < 2^64 (known 7-base set).
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    # Deterministic polynomial seeds keep runs reproducible; Brent's
    # batched gcd keeps the modular multiplications cheap.
    seed = 1
    while True:
        y = seed % n
        c = (seed * 2654435761 + 1) % n
        m = 128
        g = r = q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        seed += 1


def _factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    # Perfect squares (and higher powers via recursion) split instantly
    # and spare Pollard rho its slowest shapes.
    s = isqrt(n)
    if s * s == n:
        _factor(s, out)
        _factor(s, out)
        return
    # Perfect cubes of large primes are the other slow Pollard shape;
    # a float cube root plus local correction finds them exactly.
    c = round(n ** (1.0 / 3.0))
    for cand in (c - 2, c - 1, c, c + 1, c + 2):
        if cand > 1 and cand * cand * cand == n:
            _factor(cand, out)
            _factor(cand, out)
            _factor(cand, out)
            return
    d = pollard(n)
    _factor(d, out)
    _factor(n // d, out)


_cache = {}


def sigma(x):
    hit = _cache.get(x)
    if hit is not None:
        return hit
    n = x
    result = 1
    for p in SMALL:
        if p * p > n:
            break
        if n % p == 0:
            term = 1
            power = 1
            while n % p == 0:
                n //= p
                power *= p
                term += power
            result *= term
            if n == 1:
                break
    if n > 1:
        if is_prime(n):
            result *= n + 1
        else:
            factors = []
            _factor(n, factors)
            factors.sort()
            i = 0
            while i < len(factors):
                p = factors[i]
                term = 1
                power = 1
                while i < len(factors) and factors[i] == p:
                    power *= p
                    term += power
                    i += 1
                result *= term
    _cache[x] = result
    return result


def solve(data: bytes) -> bytes:
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    count = nums[0]
    values = nums[1:1 + count]
    return ("\n".join(str(sigma(v)) for v in values) + "\n").encode()


def main():
    names = []
    if os.path.isdir("/input"):
        names = [x for x in os.listdir("/input") if x.endswith(".in")]
    if names:
        name = sorted(names)[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", name[:-3] + ".out"), "wb") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
