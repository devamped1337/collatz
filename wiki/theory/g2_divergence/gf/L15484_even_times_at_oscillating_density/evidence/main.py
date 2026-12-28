"""Even-time series identities over a complete grid of parity words.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/evidence/main.py
The repository tools are required. Quick mode uses seven steps instead
of ten. The identities apply to finite pieces of periodic orbits too.
"""

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    h = 7 if args.quick else 10
    words = set()
    jumps = paid = cancellations = 0
    for start in range(1, 2**h + 1):
        sites = [start]
        dates = []
        for n in range(h):
            x = sites[-1]
            if x % 2:
                sites.append((3 * x + 1) // 2)
            else:
                dates.append(n)
                sites.append(x // 2)
        words.add(tuple(dates))
        g = [3 ** sum(t < n for t in dates) for n in range(h + 1)]
        w = [factor * (x + 1) for factor, x in zip(g, sites, strict=True)]
        d = [0] * h
        for j, t in enumerate(dates):
            d[t] = 3 ** (j + 1)
        for n in range(h):
            jumps += 3 * (g[n + 1] - g[n]) == 2 * d[n]
            paid += 2 * w[n + 1] - 3 * w[n] == d[n]

        # Clear denominators at z=2/3 and keep the final coefficient.
        tail = sum(2**n * 3 ** (h - 1 - n) * d[n] for n in range(h))
        cancellations += 3**h * w[0] + tail == 2**h * w[h]

    check.check(f'all {h}-step words', len(words) == 2**h)
    check.check('jumps of G', jumps == h * 2**h)
    check.check('corrections in W', paid == h * 2**h)
    check.check('two-adic cancellation with exact tail', cancellations == 2**h)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
