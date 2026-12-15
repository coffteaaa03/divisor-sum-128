import os
from math import gcd, prod


def prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    c = 1
    while True:
        x = y = 2
        g = 1
        while g == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            g = gcd(x - y, n)
        if g < n:
            return g
        c += 1


def sigma(x):
    f = []
    for d in range(2, 38):
        while x % d == 0:
            x //= d
            f.append(d)
        if x == 1:
            break
    stack = [x] if x > 1 else []
    while stack:
        n = stack.pop()
        if prime(n):
            f.append(n)
        else:
            d = rho(n)
            stack += [d, n // d]
    return prod((p ** (f.count(p) + 1) - 1) // (p - 1) for p in set(f))


def main():
    i = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    o = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(i)[0]
    data = open(f"{i}/{name}").read().split()
    out = "\n".join(str(sigma(int(v))) for v in data[1:]) + "\n"
    open(f"{o}/{name[:-3]}.out", "w").write(out)


main()
