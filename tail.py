"""Rational majorants for the analytic family; no sampling of directions."""

from fractions import Fraction as F
from math import gcd


def check(c):
    if not c:
        raise ValueError("invalid certificate")


def certify(
    m=10**9 + 1,
    n=10**9 + 3,
    shift=F(1, 1000),
    separation=F(1, 15),
    phase_gain=F(1, 50 * 10**6),
):
    check(n == m + 2 and m % 2 == 1 and m > 0 and gcd(m, n) == 1)
    check(F(7, 6) / n > F(5, 6) / m)
    check(0 < shift <= F(1, 1000) and phase_gain > 0 and separation > 0)
    # Distances: 4/sqrt(41)>3/5; slope and angular changes per unit chord.
    check(16 * 25 > 9 * 41)
    check((F(15, 4) + F(10, 3)) * separation < F(1, 2))
    # Elementary analytic majorants on the displaced theta contour.
    trig = F(101, 100)
    check(1 / (1 - 2 * shift) < trig)
    z = trig + F(1, 4)
    rho = 1 + trig / 2
    lo = F(99, 100)
    check(1 - (2 * trig * shift) ** 2 > lo**2 and 1 + z * z < 4)
    G1 = z * 2 * trig / lo
    G2 = (2 * trig) ** 2 / lo**3 + z * 4 * trig / lo
    check(G1 < 3 and G2 < 10)
    D0 = 2 + 2 * trig + z
    D1 = G1 + 4 * trig
    D2 = G2 + 6 * trig
    check(D0 < 6 and D1 < 8 and D2 < 17)
    check(2 * trig * 6 + 2 * trig * 8 + rho * 17 < 60)
    check(4 * F(22, 7) < 13 and rho * (2 * trig + z) < 8)
    # L <= 13. Use the imaginary part of the third-order remainder estimate.
    check(shift * (separation**2 / 16 - 10 * shift**2) / 13 > phase_gain)
    check(6 * phase_gain > F(1, 10**7))
    # exp(-2*m/10^7) < 2^(-200). Sum j^2 times geometric progression.
    check(2 * m >= 200 * 10**7)
    r = F(1, 2**200)
    bound = 64 * F(22, 7) ** 2 * 8**2 * (m * n) ** 2 * r * (1 + r) / (1 - r) ** 3
    check(bound < F(1, 2**60))
    return m * n, bound


if __name__ == "__main__":
    k, b = certify()
    print("first possible mode", k, "bound in units 2^-60:", float(b * 2**60))
    for change in [
        dict(m=10**9, n=10**9 + 2),
        dict(shift=F(1, 10000)),
        dict(separation=F(1, 14)),
        dict(phase_gain=F(1, 40 * 10**6)),
        dict(m=101, n=103),
    ]:
        try:
            certify(**change)
        except ValueError:
            print("rejected", change)
        else:
            raise RuntimeError("failed negative control")
