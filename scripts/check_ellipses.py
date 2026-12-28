"""Independent finite checks for the ellipse spacing and action arguments."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import asin, gcd, pi, sin, sqrt


def multiply(a, b):
    terms = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            terms[i+j] += x*y
    return terms


def derivative(poly):
    return [i*x for i, x in enumerate(poly) if i]


def invariants(y):
    y2 = multiply(y, y)
    u = multiply(multiply(y2, y), derivative(derivative(y)))
    du = multiply(y2, derivative(u))
    ddu = multiply(y2, derivative(du))
    return u[0], du[0], ddu[0]


def check_line_invariants():
    count = 0
    for scale, slope, speed, y0, y1, y2 in product(
            range(1, 5), range(-2, 3), (-4, -1, 1, 3), (1, 3), (-1, 2), (-2, 0, 5)):
        # z(x)=scale+slope*x. Take u(x)=speed*x/z(x).
        # Compute z J(u(x)) through order 4 by truncated polynomial composition.
        z = [F(scale), F(slope)]
        u = [F(0)] + [F(speed, scale)*F(-slope, scale)**j for j in range(4)]
        j = list(map(F, [y0, y1, y2, -5, 7]))
        lifted = [j[-1]]
        for coefficient in reversed(j[:-1]):
            lifted = multiply(lifted, u)[:5]
            lifted[0] += coefficient
        actual = invariants(multiply(z, lifted)[:5])
        delta = scale*speed
        assert actual == tuple(delta**n*c for n, c in enumerate(invariants(j), 2))
        count += 1
    print(f"{count} exact four-jet transformations passed.")


def legendre(phi, m):
    # Composite Simpson sums in the independent angular coordinate.
    steps = 1024
    first = second = 0.
    for i in range(steps+1):
        weight = 1 if i in (0, steps) else 2+2*(i % 2)
        f = sqrt(1-m*sin(phi*i/steps)**2)
        first += weight/f
        second += weight*f
    return first*phi/(3*steps), second*phi/(3*steps)


def branch(e, m, hyperbola):
    b = sqrt(1-e*e)
    if hyperbola:
        phi = asin(b/sqrt(1-e*e*m))
        scale = e
    else:
        phi = asin(sqrt(1-e*e/m)/b)
        scale = e/sqrt(m)
    k, complete = legendre(pi/2, m)
    first, second = legendre(phi, m)
    t = first/(2*k)
    value = 2*sin(phi)-2*scale*(second-2*t*complete)
    if hyperbola:
        slope = 4*e*(complete-(1-m)*k)
        slope_m = 2*e*k
    else:
        slope = 4*e*complete/sqrt(m)
        slope_m = -2*e*k/m**1.5
    return t, value, slope, slope_m


def check_branches():
    errors = [0., 0.]
    count = 0
    for hyperbola, e, fraction in product((False, True), (0.25, 0.60, 0.90),
                                          (0.1, 0.4, 0.7, 0.9)):
        m = fraction if hyperbola else e*e+(1-e*e)*fraction
        h = min(1e-4, (1-m)/1000)
        values = [branch(e, m+i*h, hyperbola) for i in (-2, -1, 0, 1, 2)]
        dt, dl, d_slope = [(a-8*b+8*d-f)/(12*h) for a, b, _, d, f in zip(*values)][:3]
        assert dt > 0
        for i, measured in enumerate((dl/dt, d_slope)):
            difference = abs(measured-values[2][i+2])
            errors[i] = max(errors[i], difference)
            assert difference < 5e-8
        count += 1
    print(f"{count} branch derivative pairs passed, largest absolute errors {errors}.")


def check_quadratic_measurement():
    # Compare the Fourier formula with a direct inverse via the resistance kernel
    # of the cyclic Laplacian. The input has independent value and step jets.
    coefficients = [0, 1+2j, -3-0.75j, 0.5j, 3+2j, -1+0j]
    derivatives = [7, -1j, 0.1-2j, 1+0j, 0.5+1j, 4j]
    count = 0
    worst = 0.
    for q in (11, 12, 13, 16, 20, 25, 33):
        for p in range(1, q):
            if gcd(p, q) != 1:
                continue
            w = 2*pi*p/q
            spectral = 0.
            for k in range(1, len(coefficients)):
                multiplier = exp(1j*k*w)
                residual = 1j*k*coefficients[k] + (multiplier.conjugate()-1)*derivatives[k]
                spectral += 2*abs(residual/(multiplier-1))**2
            for x in (0, 0.38, 1.33):
                force = [0.]*q
                for l in range(q):
                    for k, (a, b) in enumerate(zip(coefficients, derivatives)):
                        mode = exp(1j*k*(x+l*w))
                        force[l] += 2*((1j*k*a-b)*mode).real
                        force[(l+1) % q] += 2*(b*mode).real
                value = 0.
                for i, a in enumerate(force):
                    for j, b in enumerate(force):
                        distance = abs(i-j)
                        value -= a*b*distance*(q-distance)/(2*q*q)
                difference = abs(value/spectral-1)
                assert difference < 2e-12
                worst = max(worst, difference)
                count += 1
    print(f"{count} discrete inverse-Hessian tests passed, max relative error {worst}.")


def check_poles():
    worst = 0.
    count = 0
    for q in range(2, 12):
        for p in range(1, q):
            if gcd(p, q) != 1:
                continue
            limit = sum(1+k*k for k in range(q, 24, q))
            for delta in (2e-6, -2e-6):
                value = 0
                for k in range(1, 24):
                    angle = 2*pi*((p*k) % q)/q + k*delta
                    term = 1j*k*(1+k*1j + delta*k)+(exp(-1j*angle)-1)*k
                    value += abs(delta*term/(exp(1j*angle)-1))**2
                difference = abs(value/limit-1)
                worst = max(worst, difference)
                assert difference < 5e-7
                count += 1
    print(f"{count} double-pole tests passed, max relative error {worst}.")


if __name__ == "__main__":
    check_line_invariants()
    check_branches()
    check_quadratic_measurement()
    check_poles()
