"""Compare odd harmonic sums with the dated signed inputs.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16213_harmonic_increments_and_time_to_a_cycle/evidence/main.py
Allow a few seconds. All arithmetic is rational through depth five.
Each infinite gap sum uses one period and its geometric tail.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser, syracuse


def next_row(row: list[F]) -> list[F]:
    """Apply the geometric gap law to a periodic density."""
    m = len(row)
    period = 2 * m
    result = [F(0)] * (3 * m)
    for g in range(1, period + 1):
        weight = F(3 << (period - g), (1 << period) - 1)
        for x, value in enumerate(row):
            y = (3 * x + 1) * pow(2, -g, 3 * m) % (3 * m)
            result[y] += weight * value
    return result


def advance(values: dict[int, F]) -> dict[int, F]:
    """Take one discounted odd step from each of finitely many inputs."""
    output: dict[int, F] = {}
    for x, value in values.items():
        y = syracuse(x)
        output[y] = output.get(y, F(0)) + F(3 * x, 3 * x + 1) * value
    return output


def main() -> int:
    """Compute each correction using the complement of the high parents."""
    evidence_parser(__doc__ or 'Check the dated sums.', quick=False).parse_args()
    checker = Checker()
    previous = [F(1)]
    centered = {1: F(0)}
    correction: dict[int, F] = {}
    sources: dict[int, F] = {}
    delta = {1: F(0)}
    for m in range(1, 6):
        row = next_row(previous)
        checker.check(f'Mean at depth {m}', sum(row) == len(row))
        limit = len(row)
        sites = range(1, limit + 1, 2)
        # A beta_(m-1) minus beta_m, computed using the full periodic
        # difference and subtracting the parents excluded by the cutoff.
        old = advance(delta)
        correction = advance(correction)
        delta = {}
        for x in sites:
            r = row[x % limit]
            diff = (r - previous[x % len(previous)]) / x
            if x <= limit // 3:
                delta[x] = diff
                sources[x] = sources.get(x, F(0)) + diff - old.get(x, F(0))
                correction[x] = correction.get(x, F(0)) + sources[x]
            else:
                centered[x] = (r - 1) / x
        direct = sum((row[x % limit] - 1) / x for x in sites)
        checker.check(
            f'Exact harmonic sum at depth {m}',
            direct == sum(centered.values()) + sum(correction.values()),
        )
        previous = row
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
