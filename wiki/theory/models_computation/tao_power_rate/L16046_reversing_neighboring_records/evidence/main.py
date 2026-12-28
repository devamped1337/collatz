"""Compare nested reversal matchings with exhaustive counts.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/evidence/main.py
Use exact integers and tools. Check low deadlines through 11 (quick 8)
and full octaves for B=4 through 7 (quick 5). Allow a few seconds.
This does not estimate any limiting constant.
"""

from __future__ import annotations

from collections import Counter, defaultdict

from tools import Checker, evidence_parser

Record = tuple[int, int]
Pair = tuple[Record, Record]


def record(x: int, n: int) -> Record:
    """Compute site and count."""
    k = 0
    for _ in range(n):
        k += x % 2
        x = (3 * x + 1 if x % 2 else x) // 2
    return x, k


def pair(x: int, n: int) -> Pair:
    """Return the ordered records of consecutive starts."""
    return record(x, n), record(x + 1, n)


def capacity(records: dict[int, Pair], t: int) -> int:
    """Count eligible points directly by opposing multiplicities."""
    counts = Counter((x % (1 << t), a, b) for x, (a, b) in records.items() if a != b)
    return sum(min(n, counts[u, b, a]) for (u, a, b), n in counts.items())


def nested(top: int, check: Checker) -> int:
    """Lift old partners, then search for unused reversals at each deadline."""
    total = 0
    for t in range(top + 1):
        partners = {}
        for n in range(t, top + 1):
            size = 1 << n
            records = {u: pair(size + u, n) for u in range(size)}
            partners = {
                u + h: v + h for u, v in partners.items() for h in (0, size // 2)
            }
            waiting = defaultdict(list)
            for u, (a, b) in records.items():
                if u in partners or a == b:
                    continue
                prefix = u % (1 << t)
                if waiting[prefix, b, a]:
                    v = waiting[prefix, b, a].pop(0)
                    partners[u], partners[v] = v, u
                else:
                    waiting[prefix, a, b].append(u)
            live = 0
            for u, v in partners.items():
                check.check(
                    f'lift {n} {t} {u}',
                    u != v
                    and partners[v] == u
                    and (u - v) % (1 << t) == 0
                    and records[u] == records[v][::-1]
                    and pair(5 * size + u, n + 3) == pair(5 * size + v, n + 3)[::-1],
                )
                live += records[u][0] != records[u][1]
            check.check(f'optimal {n} {t}', live == capacity(records, t))
            total += live
    return total


def full_octave(b: int, check: Checker) -> list[int]:
    """Count actual opposing multiplicities and bound coverage by late ties."""
    size = 1 << (2 * b)
    records = {}
    for x in range(size, 2 * size):
        a, c = pair(x, 2 * b)
        if a != c:
            records[x] = pair(x, b)
    result = []
    for t in range(b + 1):
        covered = capacity(records, t)
        ties = 0
        for x in records:
            ties += any(record(x, j)[1] == record(x + 1, j)[1] for j in range(t, b + 1))
        check.check(f'charge {b} {t}', covered <= 2 * ties)
        result.append(covered)
    return result


def main() -> int:
    """Run the nested and full-octave tests."""
    args = evidence_parser(__doc__).parse_args()
    top, end = (8, 5) if args.quick else (11, 7)
    check = Checker(quiet=True)
    total = nested(top, check)
    check.check('summed coverage', total == (108 if args.quick else 1212))
    print('Last low deadline and summed live coverage', top, total)
    expected = {4: (32, 0), 5: (126, 0), 6: (606, 0), 7: (3050, 218)}
    for b in range(4, end + 1):
        counts = full_octave(b, check)
        check.check(f'coverage {b}', counts == [*expected[b], *([0] * (b - 1))])
        print('B and maximum coverage by retained bits', b, counts)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
