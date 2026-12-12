"""Compute the decimal digits of pi two independent ways and check they agree.

Writes data/pi-digits.txt: the first N decimals after "3." on one line.

Method A: mpmath (arbitrary precision library).
Method B: Machin's formula, pi = 16 arctan(1/5) - 4 arctan(1/239),
          using plain Python integers (fixed-point arithmetic with guard digits).
"""
import sys
from pathlib import Path

import mpmath

sys.set_int_max_str_digits(0)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
GUARD = 20


def digits_mpmath(n: int) -> str:
    mpmath.mp.dps = n + GUARD
    s = mpmath.nstr(+mpmath.pi, n + GUARD - 5, strip_zeros=False)
    return s[2 : 2 + n]


def arctan_inv(x: int, unity: int) -> int:
    """arctan(1/x) * unity, by the Gregory series, in integer arithmetic."""
    total = term = unity // x
    x2 = x * x
    k = 1
    sign = -1
    while term:
        term //= x2
        total += sign * (term // (2 * k + 1))
        sign = -sign
        k += 1
    return total


def digits_machin(n: int) -> str:
    unity = 10 ** (n + GUARD)
    pi = 4 * (4 * arctan_inv(5, unity) - arctan_inv(239, unity))
    s = str(pi)
    return s[1 : 1 + n]


def main() -> None:
    a = digits_mpmath(N)
    b = digits_machin(N)
    if a != b:
        first = next(i for i, (x, y) in enumerate(zip(a, b)) if x != y)
        raise SystemExit(f"Methods disagree at decimal {first + 1}")
    # Sanity checks against well-known facts.
    assert a.startswith("14159265358979323846"), "wrong start"
    assert a[761:767] == "999999", "Feynman point should start at decimal 762"
    out = Path(__file__).resolve().parent.parent / "data" / "pi-digits.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(a + "\n")
    print(f"OK: {N} decimals agree (mpmath and Machin). Wrote {out}")
    print("Decimals 762-767:", a[761:767])
    print("Last 10 of first 10,000:", a[9990:10000])


if __name__ == "__main__":
    main()
