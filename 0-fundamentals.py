import numpy as np


def eval_polynomial(coefficients: list[float], base: list[float], x: float) -> float:
    reversed_coefficients = reversed(coefficients)
    reversed_base = reversed(base)

    result = next(reversed_coefficients)
    for c in reversed_coefficients:
        result = c + (x - next(reversed_base)) * result

    return result


def sec(x):
    return 1 / np.cos(x)


x = 1
print((1 - sec(x)) / np.tan(x) ** 2)


print((1 - (1 - x**3)) / x)
