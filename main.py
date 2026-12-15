import os
from math import gcd, isqrt


def _primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            start = i * i
            sieve[start:limit + 1:i] = b"\x00" * ((limit - start) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


PRIMES = _primes()
# Deterministic Miller-Rabin bases for every n < 2**64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    d = n - 1
    s = ((n - 1) & -(n - 1)).bit_length() - 1
    d >>= s
    if n < 4759123141:
        bases = (2, 7, 61)
    elif n < 1152302898747:
        bases = (2, 3, 5, 7, 11)
    else:
        bases = BASES
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """One proper factor of composite n, Pollard-Brent, gcd every 128 steps."""
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        x = ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                steps = r - k
                if steps > 128:
                    steps = 128
                for _ in range(steps):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            while n % p == 0:
                out.append(p)
                n //= p
            if n == 1:
                return
    else:
        # No factor below 1000; n is 1, prime, or a product of larger primes.
        if n == 1:
            return
        stack = [n]
        while stack:
            m = stack.pop()
            if m == 1:
                continue
            root = isqrt(m)
            if root * root == m:
                stack.append(root)
                stack.append(root)
                continue
            if m > 1000000000:
                guess = round(m ** (1 / 3))
                for cand in (guess - 2, guess - 1, guess, guess + 1, guess + 2):
                    if cand > 1 and cand * cand * cand == m:
                        stack.append(cand)
                        stack.append(cand)
                        stack.append(cand)
                        break
                else:
                    cand = 0
                if cand:
                    continue
            if is_prime(m):
                out.append(m)
                continue
            d = rho(m)
            stack.append(d)
            stack.append(m // d)
        return
    if n > 1:
        out.append(n)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    nums = list(map(int, data[1:1 + int(data[0])])) if data else []
    cache = {}
    lines = []
    for x in nums:
        line = cache.get(x)
        if line is None:
            out = []
            factor(x, out)
            out.sort()
            line = " ".join(map(str, out))
            cache[x] = line
        lines.append(line)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        if lines:
            fh.write("\n".join(lines) + "\n")


main()
