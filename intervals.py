"""Independent interval audit: variation on vertical segments and ACO series."""

from flint import arb, acb, ctx

ctx.prec = 160


def check(ok):
    if not ok:
        raise ValueError("interval verification failed")


def contour():
    # Bound Re(phi'(x+i t))-phi'(x) by integrating the imaginary
    # part of phi'' at all intermediate heights, directly on boxes.
    pi = arb.pi()
    ymax = arb(1) / 1000
    step = pi / 4096
    maximum = arb(0)
    for i in range(4096):
        u = acb(step * (2 * i + 1) + arb(0, step), ymax / 2 + arb(0, ymax / 2))
        c, s = (2 * u).cos(), (2 * u).sin()
        for eps in (-1, 1):
            rho = 1 - eps * c / 2
            z = c + eps * arb(1) / 4
            g = (1 + z * z).sqrt()
            a, b = u.cos(), u.sin()
            check((1 + z * z).real > 0)
            derivs = [
                eps * s * g - 2 * rho * z * s / g,
                eps * s * a - rho * b,
                eps * s * b + rho * a,
                eps * s * z - 2 * rho * s,
            ]
            imag = sum(abs(t.imag) for t in derivs)
            maximum = maximum.max(imag)
    print("vertical variation coefficient at most", maximum.upper())
    drop = maximum.upper() * ymax / 2
    check(2 * pi * (1 + arb(25) / 16).sqrt() < 11)
    check((arb(1) / 3600 - drop) * ymax / 11 > arb(1) / 50000000)
    m = 10**9 + 1
    n = m + 2
    r = (-4 * pi * m / 50000000).exp()
    check(r < 1)
    value = 64 * pi**2 * 64 * (m * n) ** 2 * r * (1 + r) / (1 - r) ** 3
    print("exponential bound", value)
    check(value < arb(2) ** (-60))


def aco():
    z = 2 * arb.pi()
    # 16 times the alternating series for integral of (1-cos x)/x.
    total = arb(0)
    for j in range(1, 64):
        term = 16 * (-1) ** (j + 1) * z ** (2 * j) / (arb.fac_ui(2 * j) * (2 * j))
        total += term
        if j == 62:
            lower = total
    check(lower > arb("39.00245") and total < arb("39.00246"))
    print("ACO", lower.union(total))


if __name__ == "__main__":
    contour()
    aco()
