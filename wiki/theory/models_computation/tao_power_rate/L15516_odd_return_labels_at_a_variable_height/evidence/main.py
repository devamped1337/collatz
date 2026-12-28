"""Check first-visit cuts by two constructions with integer arithmetic.

Run from the repository root with uv run --no-sync python and this file.
Both modes take a few seconds or less. The sample checks the partition
before cycle entry, not the asymptotic estimates or smooth profiles.
"""

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def first_visits(x):
    """Record the first visit to each site before any repetition."""
    visits = {}
    count = 0
    while x not in visits:
        visits[x] = len(visits), count
        count += x % 2
        x = step(x)
    return visits, x


def strict_prefixes(visits):
    path = list(visits)
    for z, (m, count) in visits.items():
        if z in (1, 2):
            continue
        if all(path[i] ** 16 > (z**16 << (m - i)) for i in range(m)):
            yield z, m, count


def weak_suffixes(z):
    """Stop the weak test on the last site before cycle entry."""
    y = z
    length = count = 0
    while y not in (1, 2):
        if y**16 << length < z**16:
            return
        yield y, length, count
        length += 1
        count += y % 2
        y = step(y)
    yield y, length, count
    yield step(y), length + 1, count + y % 2


def main():
    args = evidence_parser(__doc__).parse_args()
    limit = 64 if args.quick else 512
    check = Checker(quiet=True)
    columns = {}
    totals = [0, 0, 0]
    for x in range(1, limit + 1):
        visits, repeated = first_visits(x)
        check.check(f'ordinary cycle from {x}', repeated in (1, 2))
        if x in (1, 2):
            columns[x] = set()
            continue
        reconstructed = {}
        prefixes = set()
        for z, m, count in strict_prefixes(visits):
            prefixes.add((z, count))
            for y, length, extra in weak_suffixes(z):
                if y in reconstructed:
                    check.check(f'double cut from {x} to {y}', False)
                reconstructed[y] = m + length, count + extra
                totals[0] += 1
                totals[1] += z != y
                totals[2] += z % 2 == 0
        check.check(f'first dates and counts from {x}', reconstructed == visits)
        columns[x] = {(z, q) for z, q in prefixes if q > 0}
        if x % 2 == 0:
            check.check(f'initial halving at {x}', columns[x] == columns[x // 2])

    expected = [1220, 957, 234] if args.quick else [18552, 15038, 2619]
    check.check('visits, nonterminal cuts, even cuts', totals == expected, str(totals))
    print('First visits, nonterminal cuts, even cuts', totals)
    check.check('entropy bound', 100**100 < 2**99 * 57**57 * 43**43)
    check.check('periodic image bound', 3**57 < 2**99)
    check.check('strict offset bound', 25**16 < 2 * 24**16)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
