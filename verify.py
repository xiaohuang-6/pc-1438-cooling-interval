"""Python 3.8+ standard library. Independent checks for PC-1438."""
from fractions import Fraction as Q
from math import pi

if not __debug__:
    raise SystemExit("Please run without optimization.")


def ceiling(rate, heating, mode, eta_milli, ceiling_value, n=2**18):
    """Integer upper sum for Z in the test at the stated rational eta."""
    u, v = Q(rate, 10000), Q(rate, heating)
    eta = Q(eta_milli, 1000)
    # k(x) = c0+c1*x+c2*x^2+c3*x^3+c4*(1-x)^3.
    c = [Q(0), Q(0), Q(0), Q(1), eta * v**4]
    if mode != "fresh":
        c[0] += eta * u * v**3
        c[1] += eta * 3 * u**2 * v**2
        c[2] += eta * 3 * u**3 * v
        if mode == "total":
            c[3] += eta * u**4
    assert all(z >= 0 for z in c)
    den = 1
    for z in c:
        den *= z.denominator
    a, b, c2, d, e = [int(z * den) for z in c]
    assert [Q(z, den) for z in (a, b, c2, d, e)] == c
    a, b, c2 = a*n**3, b*n**2, c2*n
    scale = 10**8
    target = den * n**3 * scale**3
    upper_sum = 0
    for i in range(n):
        # Take the left endpoint in nondecreasing terms, right in decreasing.
        lower = a + i*(b + i*(c2 + d*i)) + e*(n-1-i)**3
        assert lower > 0
        # Float is a hint only. Every summand must pass the integer test.
        m = int((target / lower)**(1/3)) + 1
        while m**3 * lower < target:
            m += 1
        assert m > 0 and m**3 * lower >= target
        upper_sum += m
    bound4 = Q(rate**4, 4) * (1+eta) * Q(upper_sum, n*scale)**3
    assert bound4 < ceiling_value**4
    print("certified", mode, "C <=", rate, "H =", heating,
          "A <", ceiling_value, "K/s")


def grid(count):
    """Midpoint quadrature with extra resolution near both endpoints."""
    for i in range(count):
        t = (i + 0.5)/count
        for x in (t**4/2, 1-t**4/2):
            yield x, 2*t**3/count


def inverse(count):
    # Dimensionless rates in units of 2500 K/s. A=5000 K/s is illustrative.
    a, p, h = 2, 4, 18
    def w(x):
        return (x/p+1/h)**3/p + (1-x)**3/h**4
    nodes = [(x**3, w(x), delta) for x, delta in grid(count)]

    def moments(lam):
        z = m = v = 0.
        for cubed, w0, delta in nodes:
            k = w0 + lam*cubed
            f = k**(-1/3)*delta
            z += f
            m += w0*f/k
            v += cubed*f/k
        return m/z**4, v/z**4

    target = 1/(4*a**4)
    assert moments(0)[0] < target
    values = []
    for end in (100, -w(1)+1e-8):
        assert moments(end)[0] > target
        low, high = 0., end
        for _ in range(60):
            mid = (low+high)/2
            if moments(mid)[0] > target:
                high = mid
            else:
                low = mid
        m, v = moments(mid)
        assert abs(m - target) < 1e-10
        values.append(2500*a*(4*v)**.25)
    return values


def direct_ramps():
    # Independent integration of the growth law on a layered temperature grid.
    # Each row is (width, J, U) in order of increasing temperature.
    layers = [(1/8, 3, .4), (2/8, 8, 3), (3/8, .2, .7), (2/8, 4, 5)]
    b, dose, prep, heat = 4*pi/3, .01, 15, 40
    growth = sum(dt*u for dt, j, u in layers)
    masses = [dt*(b*j*u**3/(4*dose))**.25 for dt, j, u in layers]
    a = sum(masses)
    x = m = v = 0.
    for (dt, j, u), mass in zip(layers, masses):
        width = dt*u/growth
        density = mass/a/width
        assert abs(growth*(mass/dt)/(a*density)-u) < 1e-12
        assert abs(4*dose*(mass/dt)**4/(b*u**3)-j) < 1e-12
        y = x+width
        m += density**4 * ((y/prep+1/heat)**4 - (x/prep+1/heat)**4
                          + ((1-x)**4 - (1-y)**4)/heat**4)/4
        v += density**4 * (y**4-x**4)/4
        x = y
    assert abs(x-1) < 1e-13

    def scan(steps):
        radius = y = 0.
        for dt, j, u in reversed(steps):
            # Integral of the cube of a linearly growing radius.
            length = dt*u
            y += b*j*dt*(radius**3 + 1.5*length*radius**2
                         + length**2*radius + length**3/4)
            radius += length
        return y/dose

    def cool(speed):
        return [(dt/speed, j, u) for dt, j, u in reversed(layers)]

    critical = a*(4*v)**.25
    assert abs(scan(cool(critical))-1) < 1e-12
    ramp = cool(prep) + [(dt/heat, j, u) for dt, j, u in layers]
    assert abs(scan(ramp)/(4*a**4*m)-1) < 1e-12
    print("PASS direct cooling and reheating doses and kinetic reconstruction")


if __name__ == "__main__":
    direct_ramps()
    ceiling(2500, 45000, "total", 319, 5805)
    ceiling(2500, 45000, "increment", 317, 5807)
    ceiling(2500, 45000, "fresh", 236, 6416)
    ceiling(5000, 50000, "total", 728, 9588)
    coarse, fine = inverse(2048), inverse(4096)
    assert max(abs(c-f) for c, f in zip(coarse, fine)) < 0.02
    assert [round(x) for x in fine] == [2059, 8562]
    print("illustrative endpoints at A = 5000 K/s",
          *(round(x) for x in fine), "K/s")
    print("PASS exact ceiling checks and numerical endpoint checks")
