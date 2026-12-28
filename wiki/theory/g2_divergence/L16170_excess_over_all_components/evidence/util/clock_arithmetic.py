"""Exact shortcut and odd-date arithmetic for the carry clock."""


def require(test: bool, label: str) -> None:
    """Stop at a failed obligation inside an enumeration."""
    if not test:
        raise RuntimeError(label)


def step(x: int) -> int:
    """Take one positive integer shortcut step."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def lg_floor(a: int, b: int) -> int:
    """Round the binary logarithm of a/b down, including below one."""
    k = a.bit_length() - b.bit_length()
    return k - ((a << max(0, -k)) < (b << max(0, k)))


def odd_dates(x: int, length: int) -> tuple[list[int], list[int]]:
    """Include the terminal odd arrival."""
    odd = [x]
    dates = [0]
    while len(odd) <= length:
        y = 3 * odd[-1] + 1
        power = y & -y
        odd.append(y // power)
        dates.append(dates[-1] + power.bit_length() - 1)
    return odd, dates
