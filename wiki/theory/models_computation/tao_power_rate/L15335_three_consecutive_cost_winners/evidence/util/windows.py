"""Exact finite part of two rational witnesses for long windows of winners."""

# The entry point supplies the adjacent search for the integer examples.


def step(b, c):
    t = 3 * b + c
    g = (t & -t).bit_length() - 1
    return t >> g, g


def verify_cycle(winners, c, cycle, word, limit, expected, samples):
    r = len(cycle)
    if tuple(step(b, c) for b in cycle) != tuple(
        zip(cycle[1:] + cycle[:1], word, strict=True)
    ):
        raise ValueError('cycle')
    maximum = max(cycle)
    if maximum * 2 <= c:
        raise ValueError('large negative parent')
    found = {}
    count = longest = 0
    for b in range(1, maximum + 1, 2):
        if b % 3 == 0:
            continue
        count += 1
        y, h = b, 0
        seen = set()
        while y not in cycle and y not in seen and len(seen) < limit:
            seen.add(y)
            y, g = step(y, c)
            h += g
        n = len(seen)
        longest = max(longest, n)
        if y in seen:
            continue
        if y not in cycle:
            raise ValueError(('unresolved', c, b))
        for g in range(1, c.bit_length() + 1):
            z = (b << g) - c
            if z > 0:
                break
            if z % 9 in (3, 6):
                raise ValueError(('negative parent', c, b, g))
        if n:
            start = cycle[(cycle.index(y) - n) % r]
            v, k = start, 0
            for _ in range(n):
                v, g = step(v, c)
                k += g
            if v != y or (b << k) <= (start << h):
                raise ValueError(('rival', c, b, start))
            found[b] = (n, y, h, start, k)
    if found != expected:
        raise ValueError(('classification', found))
    if (count, longest) != ((30, 43) if c == 101 else (171, 37)):
        raise ValueError('range or duration')
    for copies in samples:
        d = r * copies
        m = 3 ** (d + 1)
        residue = cycle[0] * pow(c, -1, m) % m
        y = residue + m * (2 if residue % 2 else 1)
        rows = winners(y, d)
        x, h = y, 0
        for i, g in enumerate(reversed(word * copies), 1):
            x, rem = divmod((x << g) - 1, 3)
            h += g
            if rem or rows[i] != (x, h):
                raise ValueError(('transfer', c, copies, i))
        if copies == samples[-1] and (x, y) != (
            (10464997, 98221) if c == 101 else (1408645, 35257)
        ):
            raise ValueError('integer example')
    return True


def check_windows(check, winners):
    """Run both finite cycle classifications and integer transfers."""
    check.check(
        'Repeated 412 and the 101 cycle',
        verify_cycle(winners, 101, (89, 23, 85), (4, 1, 2), 43, {}, (1, 2, 3)),
    )
    check.check(
        'Repeated 4212 and the 431 cycle',
        verify_cycle(
            winners,
            431,
            (491, 119, 197, 511),
            (4, 2, 1, 2),
            37,
            {461: (2, 197, 5, 491, 6)},
            (1, 2),
        ),
    )
