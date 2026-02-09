def eval_polynomial(coefficients: list[float], x: float) -> float:
    """Evaluates a polynomial with horner's method.

    Args:
        coefficients (list[float]): coefficients of the polynomial in degree order
        x (float): number to evaluate in the polynomial

    Returns:
        float: result of evaluating x in the polynomial
    """
    if not coefficients:
        raise ValueError("Coefficients must not be empty")

    reversed_coefficients = reversed(coefficients)
    result = next(reversed_coefficients)
    for c in reversed_coefficients:
        result = x * result + c

    return result


x = 1.00001
print(eval_polynomial([1 for _ in range(51)], 1.00001))
print((x**51 - 1) / (x - 1))
