"""Finite checks of seven comparison families for the shortcut map.

Separate the cycle examples from the escape tests. The unbounded
behavior of the 5x+1 example from seven is not assumed. The functions
use integer arithmetic and reduced fractions with odd denominators.
"""

from __future__ import annotations

from fractions import Fraction


def syracuse_step(x: int, a: int = 3, c: int = 1) -> tuple[int, int]:
    """Return (next_odd, g) for the accelerated step (a*x + c) / 2^g."""
    num = a * x + c
    if num == 0:
        raise ValueError('hit zero')
    g = (num & -num).bit_length() - 1
    return num >> g, g


def shortcut_step(x: int, a: int = 3, c: int = 1) -> int:
    return x >> 1 if (x & 1) == 0 else (a * x + c) >> 1


def tampered_step(x: int, M: int = 10**12 + 3, target: int | None = None) -> int:
    """One-point tampered map T_M agrees with the shortcut outside x=M."""
    if x == M:
        return M if target is None else target
    return shortcut_step(x, 3, 1)


def rational_syracuse_step(x: Fraction, a: int = 3, c: int = 1) -> tuple[Fraction, int]:
    """Odd-denominator rational Syracuse step."""
    num = a * x.numerator + c * x.denominator
    g = (num & -num).bit_length() - 1
    return Fraction(num >> g, x.denominator), g


# Scoped control registries
L526_CONTROLS = {
    '3x-1_cycles': [
        {'a': 3, 'c': -1, 'start': 1, 'expected_period': 1, 'expected_gaps': [1]},
        {'a': 3, 'c': -1, 'start': 5, 'expected_period': 2, 'expected_gaps': [1, 2]},
        {
            'a': 3,
            'c': -1,
            'start': 17,
            'expected_period': 7,
            'expected_gaps': [1, 1, 1, 2, 1, 1, 4],
        },
    ],
    '3x+5_cycle': {
        'a': 3,
        'c': 5,
        'start': 19,
        'expected_period': 3,
        'expected_gaps': [1, 1, 3],
    },
    '3x+7_cycle_mod6_match': {
        # 7 == 1 mod 6 (matches 3x+1 mod 6, unlike 3x+5 where the residue of 5 is different)
        'a': 3,
        'c': 7,
        'start': 5,
        'expected_period': 2,
        'expected_gaps': [1, 3],
    },
    'Q_gt_1_cycles': [
        {'start': Fraction(1, 17), 'expected_period': 2, 'expected_gaps': [2, 5]},
        {'start': Fraction(19, 5), 'expected_period': 3, 'expected_gaps': [1, 1, 3]},
    ],
}

L529_CONTROLS = {
    '5x+1_cycles_and_escape_candidate': {
        'cycles': [
            {'a': 5, 'c': 1, 'start': 1, 'expected_period': 2, 'expected_gaps': [1, 4]},
            {
                'a': 5,
                'c': 1,
                'start': 13,
                'expected_period': 3,
                'expected_gaps': [1, 1, 5],
            },
            {
                'a': 5,
                'c': 1,
                'start': 17,
                'expected_period': 3,
                'expected_gaps': [1, 3, 3],
            },
        ],
        'empirical_escape_start': 7,  # Note: only empirically unbounded, NOT proved divergent
    },
    '445_positive_gap_scc': {
        'anchor': 445,
        'native_successor': 167,
        'relaxed_successors': [167, 83, 41],
        'loop_odd_steps': 17,
        'loop_delta_E': 10,
    },
    'one_point_tampered_T_M': {
        'description': 'Change one large odd M to a fixed point or redirect its edge.',
        'example_M': 10**12 + 3,
    },
}


def verify_oracle() -> None:
    def check(cond: bool, msg: str) -> None:
        if not cond:
            raise RuntimeError(f'Control check failed: {msg}')

    for spec in (
        L526_CONTROLS['3x-1_cycles']
        + [
            L526_CONTROLS['3x+5_cycle'],
            L526_CONTROLS['3x+7_cycle_mod6_match'],
        ]
        + L529_CONTROLS['5x+1_cycles_and_escape_candidate']['cycles']
    ):
        x = spec['start']
        gaps = []
        for _ in range(spec['expected_period']):
            x, g = syracuse_step(x, spec['a'], spec['c'])
            gaps.append(g)
        check(x == spec['start'], f'cycle return failed for {spec}')
        check(
            gaps == spec['expected_gaps'],
            f'gap mismatch {gaps} != {spec["expected_gaps"]}',
        )

    for rspec in L526_CONTROLS['Q_gt_1_cycles']:
        x = rspec['start']
        gaps = []
        for _ in range(rspec['expected_period']):
            x, g = rational_syracuse_step(x)
            gaps.append(g)
        check(x == rspec['start'], f'rational cycle failed for {rspec}')
        check(gaps == rspec['expected_gaps'], f'rational gaps failed for {rspec}')

    # Verify 445 native vs relaxed successors
    nxt, g = syracuse_step(445, 3, 1)
    check((nxt, g) == (167, 3), f'445 native step mismatch: {(nxt, g)}')
    check(
        (167 + 1) // 2 - 1 == 83 and (83 + 1) // 2 - 1 == 41,
        '445 relaxed gaps mismatch',
    )

    # Verify T_M agrees off M and traps M
    M = L529_CONTROLS['one_point_tampered_T_M']['example_M']
    check(tampered_step(M, M) == M and tampered_step(27, M) == 41, 'T_M check failed')


if __name__ == '__main__':
    verify_oracle()
