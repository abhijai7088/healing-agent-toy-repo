def add(a: int, b: int) -> int:
    # BUG 1: wrong operation
    return a + b

def safe_div(a: float, b: float) -> float:
    # BUG 2: doesn't handle division by zero properly
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b
