import random
N = 1_000_000
inside = 0
for _ in range(N):
    x, y = random.random(), random.random()
    if x*x + y*y < 1:
        inside += 1
print(4 * inside / N)

def arctan_inv(x, digits):
    """arctan(1/x), times 10**(digits + 10)"""
    term = 10 ** (digits + 10) // x
    total, n, sign = term, 1, 1
    while term:
        term //= x * x
        n += 2
        sign = -sign
        total += sign * (term // n)
    return total

digits = 50
pi = 16 * arctan_inv(5, digits) - 4 * arctan_inv(239, digits)
s = str(pi // 10**10)
print(s[0] + "." + s[1:])
