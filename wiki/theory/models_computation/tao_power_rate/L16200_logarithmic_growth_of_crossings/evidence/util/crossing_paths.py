"""Integer shortcut steps and exact transport on the increasing chains."""

from fractions import Fraction as Q


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def step(x, c=1, a=3):
    return (a * x + c) >> 1 if x & 1 else x >> 1


M = 10**12 + 3


def chain(z, q, length):
    x = z
    changed = {}
    u = Q(1)
    error = Q(0)
    energy = Q(0)
    main = Q(0)
    for j in range(length):
        y = t = step(x)
        if q:
            stride = 2 * (q & -q)
            check((x + 1) % stride == 0, 'chain class')
            if (y + 1) % stride:
                y += q
            check((y + 1) % stride == 0, 'class preserved')
        elif not y & 1:
            y -= 1
        check(y & 1 and y % 3 and 3 * y >= 4 * x, 'chain growth')
        if t != y:
            changed[x] = y
        v = u * Q(3 * x, 2 * y)
        check(y * v == z * Q(3, 2) ** (j + 1), 'transport')
        energy += x * (v - u) ** 2
        main += Q(1, 9 * x) * u * u
        error += (Q(x * (2 * y - 3 * x) ** 2, 4 * y * y) - Q(1, 9 * x)) * u * u
        check(energy == main + error, 'critical energy')
        u, x = v, y
    check(energy > 0, 'nonconstant')
    return changed


def exact_cut(edges, u, v):
    residual = {}
    for a, b, w in edges:
        for x, y in ((a, b), (b, a)):
            row = residual.setdefault(x, {})
            row[y] = row.get(y, Q(0)) + w
    value = Q(0)
    while True:
        prev = {u: u}
        queue = [u]
        for x in queue:
            for y, w in residual[x].items():
                if w > 0 and y not in prev:
                    prev[y] = x
                    queue.append(y)
        if v not in prev:
            break
        path = []
        x = v
        while x != u:
            y = prev[x]
            path.append((y, x))
            x = y
        amount = min(residual[i][j] for i, j in path)
        for i, j in path:
            residual[i][j] -= amount
            residual[j][i] += amount
        value += amount
    cut = sum(w for x, y, w in edges if (x in prev) != (y in prev))
    check(value == cut > 0, 'exact cut and flow')
    return cut
