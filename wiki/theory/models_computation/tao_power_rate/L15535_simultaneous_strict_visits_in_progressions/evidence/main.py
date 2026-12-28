"""Check binary lifts, odd image classes, and strict simultaneous arrivals.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/evidence/main.py
Use repository tools and integer arithmetic. Both runs take a few seconds
or less. The quick run tests fewer lifts and odd moduli. These examples
test identities of the proof, not the asymptotic estimates.
"""

from collections import Counter

from tools import Checker, evidence_parser

T = 17
N = 21
DEADLINE = 192
TARGETS = (1, 2, 5, 7, 11)


def path(x, length):
    """Record the sites and odd counts from date zero through length."""
    odds = 0
    states = [(x, odds)]
    for _ in range(length):
        if x % 2:
            odds += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
        states.append((x, odds))
    return states


def image(base, low, high, q, count, offset):
    """Compare direct images of every odd class with the predicted progressions."""
    power = 3**count
    modulus = power * q
    left = power * low + offset
    right = power * high + offset
    for s in range(q):
        x = low + (s << N)
        residue = ((power * x + offset) >> N) % modulus
        first = (left >> N) + 1
        first += (residue - first) % modulus
        expected = range(first, (right >> N) + 1, modulus)
        starts = range(x if s else x + (q << N), high + 1, q << N)
        if [(v, count) for v in expected] != [path(z, N)[-1] for z in starts]:
            return False
        for v in expected:
            z, rem = divmod((v << N) - offset, power)
            if rem or z not in starts or (z - base) % (1 << N):
                return False
    return True


def arrivals(x):
    """Locate strict visits by running minima on the suffix alone."""
    center = path(x, N)
    v, k = center[-1]
    found = set()
    minimum = v**16
    for h, (y, n) in enumerate(path(v, DEADLINE - N)[1:], 1):
        height = y**16 << h
        if height < minimum and y in TARGETS:
            found.add((y, N + h, k + n))
        minimum = min(minimum, height)

    # Independently test each first visit on every full track.
    for a in (0, 1):
        for b in range(-2, 3):
            z = 3**a * x + b
            if z**16 <= max(TARGETS) ** 16 << (DEADLINE + 16 * N):
                return None
            states = path(z, DEADLINE)
            w, j = states[T]
            if (w, j + a) != center[T] or states[N] != (v, k - a):
                return None
            actual = set()
            unseen = set(TARGETS)
            for date, (y, n) in enumerate(states):
                if y in unseen:
                    unseen.remove(y)
                    if all(
                        site**16 > y**16 << (date - i)
                        for i, (site, _) in enumerate(states[:date])
                    ):
                        actual.add((y, date, n + a))
            if actual != found:
                return None
    return found


def main():
    """Check all sixteen binary continuations of one early merger."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    width = 4 if args.quick else 24
    moduli = (1, 9) if args.quick else (1, 5, 9, 15)
    hits = Counter()
    counts = Counter()
    for lift in range(1 << (N - T)):
        base = 1996 + (lift << T)
        low = base + (1 << (N + 16))
        high = low + (width << N)
        v, k = path(base, N)[-1]
        counts[k] += 1
        offset = (v << N) - 3**k * base
        check.check(
            f'image classes at lift {lift}',
            0 <= offset < 3**k << N
            and all(image(base, low, high, q, k, offset) for q in moduli),
        )
        for x in range(low + (1 << N), high + 1, 1 << N):
            found = arrivals(x)
            if found is None:
                check.check('strict visit or adjusted count', False, str(x))
                return check.finish()
            hits.update(y for y, _, _ in found)
    check.check('intermediate counts', counts == {8: 1, 9: 4, 10: 6, 11: 4, 12: 1})
    expected = [52, 41, 40, 3, 21] if args.quick else [297, 243, 219, 46, 100]
    check.check(
        'strict visits by target', [hits[y] for y in TARGETS] == expected, str(hits)
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
