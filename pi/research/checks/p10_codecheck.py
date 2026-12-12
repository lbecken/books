total = 0
for k in range(1_000_000):
    total += (-1)**k / (2*k + 1)
print(4 * total)

from math import sqrt
outer, inner, sides = 2*sqrt(3), 3.0, 6
for _ in range(10):
    outer = 2*outer*inner / (outer + inner)
    inner = sqrt(outer * inner)
    sides *= 2
    print(sides, inner, outer)

def arctan_inv(x, digits):
    """arctan(1/x) times 10**(digits + 10), using whole numbers only"""
    term = 10 ** (digits + 10) // x
    total, n, sign = term, 1, 1
    while term:
        term //= x * x
        n += 2
        sign = -sign
        total += sign * (term // n)
    return total

digits = 50
pi = 4 * (4 * arctan_inv(5, digits) - arctan_inv(239, digits))
s = str(pi // 10**10)
print(s[0] + "." + s[1:])
import time; t=time.time()
digits=1000
pi = 4 * (4 * arctan_inv(5, digits) - arctan_inv(239, digits))
s = str(pi // 10**10)
D=open('../../src/data/pi-digits.txt').read().strip()
print('1000 ok', s[1:]==D[:1000], time.time()-t)

import re
text = "How I want a drink, alcoholic of course"
print(''.join(str(len(w) % 10) for w in re.findall(r"[A-Za-z]+", text)))
