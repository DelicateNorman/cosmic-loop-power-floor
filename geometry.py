"""Symbolic checks: planar widths, drift and the radiation norm."""

from sympy import (
    Rational as Q,
    symbols,
    pi,
    cos,
    sin,
    integrate,
    diff,
    trigsimp,
    Matrix,
    I,
    expand,
    simplify,
    eye,
)


def require(test):
    if not test:
        raise ValueError("identity failed")


t = symbols("theta", real=True)
for e in [-1, 1]:
    rho = 1 - e * cos(2 * t) / 2
    z = cos(2 * t) + Q(e, 4)
    velocity = Matrix([rho * cos(t), rho * sin(t), rho * z])
    require(all(integrate(v, (t, 0, 2 * pi)) == 0 for v in velocity))
    require(integrate(velocity[-1], (t, 0, pi)) == 0)
    require(trigsimp(velocity.dot(velocity) - rho**2 * (1 + z**2)) == 0)
    delta = [simplify(integrate(v, (t, 0, pi))) for v in velocity]
    other = [simplify(integrate(v, (t, -pi / 2, pi / 2))) for v in velocity]
    require(delta == [0, 2 + Q(e, 3), 0] and other == [2 - Q(e, 3), 0, 0])
    print("half-chords before scaling", e, delta, other)

# Helicity product in a positive transverse frame.
a, b, c, d = symbols("a b c d")
plus = a * c - b * d
cross = a * d + b * c
for s in (-1, 1):
    require(expand(plus + s * I * cross - (a + s * I * b) * (c + s * I * d)) == 0)
ex = Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
P = eye(3) - Matrix.diag(0, 0, 1)
require(P == -(ex**2))
require(eye(3) + ex**2 != P)
require((P - I * ex) * Matrix([a, b, c]) == Matrix([a + I * b, b - I * a, 0]))
print("helicity factorization and far-field projection OK")

# Sum j^2 r^j obtained by applying r d/dr twice.
r = symbols("r")
geometric = r / (1 - r)
require(simplify(r * diff(r * diff(geometric, r), r) - r * (1 + r) / (1 - r) ** 3) == 0)
print("summation identity OK")
