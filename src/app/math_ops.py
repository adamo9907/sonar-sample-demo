def bad_function():
    # This function is intentionally bad for SonarQube demo
    x = 1
    y = 2
    z = 3
    if x == 1:
        if y == 2:
            if z == 3:
                print('deeply nested!')
    unused_var = 42
    return None

from __future__ import annotations

def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b  

def divide(a: float, b: float) -> float:
    """Safe division with explicit zero guard."""
    if b == 0:
        raise ZeroDivisionError("b must not be zero")
    return a / b

def fibonacci(n: int) -> int:
    """Return n-th Fibonacci number (0-indexed). Uses iterative DP for clarity."""
    if n < 0:
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def parse_int(value: str, default: int | None = None) -> int:
    """
    Parse an integer from string.
    If parsing fails and default is provided, return default; otherwise re-raise.
    """
    try:
        return int(value.strip())
    except Exception as exc:
        if default is not None:
            return default
        raise ValueError(f"cannot parse int from: {value!r}") from exc
