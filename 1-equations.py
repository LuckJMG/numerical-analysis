import matplotlib.pyplot as plt
import numpy as np


def find_interval_with_zero(f, length, center=0, skips=0):
    a = center
    b = center + length

    if f(a) * f(b) < 0:
        skips -= 1

    steps = 0
    while skips >= 0:
        offset = steps // 2
        if steps % 2 != 0:
            a = center + offset * length
            b = center + (offset + 1) * length
        else:
            a = center - (offset + 1) * length
            b = center - offset * length

        if f(a) * f(b) < 0:
            skips -= 1

        steps += 1

    return (a, b)


def tol_from_decimals(n):
    return 0.5 * (10**-n)


def bisect(f, a, b, tol=2e-16, maxSteps=np.inf, printSteps=False):
    c = 0
    steps = 0
    while (b - a) / 2 > tol and steps <= maxSteps:
        c = (a + b) / 2
        if f(c) == 0:
            return c

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

        steps += 1

    if printSteps:
        print(f"Steps taken: {steps}")

    c = (a + b) / 2
    return c


def is_fixed_point(g, x, tol=2e-16):
    return g(x) - x <= tol


def fpi(g, x0, tol=2e-16, maxSteps=100):
    x_curr = x0
    step = 0

    e_p = 1.0
    e_i = 1.0

    while e_i > tol and step < maxSteps:
        x_prev = x_curr
        x_curr = g(x_curr)

        e_p = e_i
        e_i = abs(x_curr - x_prev)

        if e_i / e_p > 2:
            break

        step += 1

    S = e_i / e_p if e_p != 0 else 0
    return x_curr, S


def plot_f(f, xlim=None, ylim=None):
    fig, ax = plt.subplots()
    x = np.linspace(-3, 3, 5000)
    y = f(x)

    ax.plot(x, y)
    ax.grid(True)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.spines["bottom"].set_position(("data", 0))
    ax.spines["left"].set_position(("data", 0))

    fig.tight_layout(pad=0)
    fig.savefig("plot.png", pad_inches=0)


def f(x):
    y = (6 + 6 * x**2 - x**3) / 11
    return y


print(is_fixed_point(f, 1))
print(is_fixed_point(f, 2))
print(is_fixed_point(f, 3))
