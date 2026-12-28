"""Check parameter margins and finite Witt identities for L15376.

Run at the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15376_witt_relation_bound/evidence/main.py
Both modes take a few seconds or less with tools and python-flint.
Use exact integer polynomials for the margins and ghost coordinates.
The vanishing and elimination theorems remain hypotheses.
"""

from __future__ import annotations

from flint import fmpz_mpoly_ctx, fmpz_poly

from tools import Checker, evidence_parser


def check_parameters(checker: Checker) -> None:
    """Clear positive denominators and certify positivity on k >= 16."""

    def positive(name: str, margin: fmpz_poly) -> None:
        checker.check(name, margin[0] > 0 and all(c >= 0 for c in margin.coeffs()))

    k = fmpz_poly([16, 1])
    depth = 2**64 * k**5
    m = depth - 1
    degree = 2**32 * k**3 * depth
    extra = 2**92 * k**7
    inverse_eta = 2**28 * k**2
    ratio = 2**20 * k**2  # J / gamma
    checker.check(
        'integral degree increments',
        16 * k * extra == degree
        and 2**68 * k**6 * inverse_eta == degree
        and inverse_eta == 256 * ratio,
    )

    # The atlas width is tested separately at r >= 2.
    r = fmpz_poly([2, 1])
    positive('width', 20 * r**2 - (4 * r**2 + r + 22))
    positive('size against width', degree - 20 * k**2)
    positive('size against depth', degree - 256 * depth)
    # log2 B <= 32 log2 k. For Y = B^(N+3), compare after dividing by log2 k.
    positive(
        'vanishing range exponent',
        2**179 * k**12 - 2**40 * 20 * k**2 * depth * (depth + 3) * 32,
    )
    checker.check('two rounds', 25 * 2**35 < 2**40 and 25 * 2**13 < 2**40)
    # log2(16000 k^2) <= 14 + 2k and log2 k >= 4.
    positive('height slack', 4 * 2**180 * k**12 - 12 * k - 14 - 2 * k)

    # Ten linear functionals and the separate upper tails for the rows.
    positive('mean error', degree - 4 * k * inverse_eta)
    positive(
        'total exceptional probability',
        depth - 40 * k * inverse_eta**2 - 256 * k**3,
    )
    # Use c_vi <= B and eta B <= B for both multipliers.
    exponent = degree * ((k + 1) * degree + 2 * m * k)
    positive('total degree', degree**5 - 2 * exponent - 2 * k * degree)
    # Allow gamma/16 for the lattice bound and use 1/B <= 1.
    positive(
        'clearing with signed column weights',
        (192 - 16 - 5 - 128) * degree - 1024 * ratio * (k + 2 * m * k + 1),
    )
    positive('clearing surplus', degree - 2 * ratio)
    positive('exceptional row degrees', degree - 8 * ((k - 2) * extra + 1))
    positive(
        'Taylor cutoff',
        (256 - 192 - 1) * degree - 256 * ((k - 2) * extra + 1),
    )

    # kappa <= B^(2m+6). Divide the loss and D_* by B^(2m).
    positive('elimination base', degree**2 - depth * (k * (degree + extra) + 1) - 2)
    positive(
        'translation and elimination losses',
        degree**8 - 2 * k * degree**2 - 4 * k * degree**3 - (k + 1) * (degree**6 + 1),
    )
    positive('graph height term', degree**8 - 200 * 16 * k**2 * ratio)
    # Use h_w <= gamma/100 and 2^(12k) D < gamma/1000.
    checker.check(
        'wedge after the lattice loss',
        1000 + 16 * (3 * (10 + 1) + 50) < 16000,
    )


def check_ghost(checker: Checker, prime: int, depth: int) -> None:
    """Solve the ghost equations of AX + BY over an integer polynomial ring."""
    ring = fmpz_mpoly_ctx.get(tuple(f'v{i}' for i in range(4 * depth)))
    variables = ring.gens()
    output = []
    for j in range(depth):
        weight = prime**j
        ghosts = [
            sum(
                prime**i * variables[start + i] ** (prime ** (j - i))
                for i in range(j + 1)
            )
            for start in range(0, 4 * depth, depth)
        ]
        residual = ghosts[0] * ghosts[1] + ghosts[2] * ghosts[3]
        residual -= sum(
            prime**i * coordinate ** (prime ** (j - i))
            for i, coordinate in enumerate(output)
        )
        coordinate = residual // weight
        output.append(coordinate)
        label = f'p={prime}, coordinate {j}'
        checker.check(f'integral lift at {label}', weight * coordinate == residual)
        # Keep both sides of each product separate before assigning signed weights.
        degrees = {
            tuple(
                sum(powers[start + i] * prime**i for i in range(depth))
                for start in range(0, 4 * depth, depth)
            )
            for powers, coefficient in coordinate.to_dict().items()
            if coefficient % prime
        }
        checker.check(
            f'paired degrees at {label}',
            (weight, weight, 0, 0) in degrees
            and (0, 0, weight, weight) in degrees
            and all(a == x and b == y and a + b == weight for a, x, b, y in degrees),
        )


def check_nilpotence(checker: Checker, prime: int, depth: int) -> None:
    """Lift a generic vector with zero head and test two successive powers."""
    ring = fmpz_mpoly_ctx.get(tuple(f'z{i}' for i in range(depth)))
    z = ring.gens()
    for power in (depth - 1, depth):
        output = []
        for j in range(depth):
            ghost = sum(
                (prime**i * z[i] ** (prime ** (j - i)) for i in range(1, j + 1)),
                ring.constant(0),
            )
            residual = ghost**power - sum(
                prime**i * c ** (prime ** (j - i)) for i, c in enumerate(output)
            )
            coordinate = residual // (prime**j)
            output.append(coordinate)
            survives = any(c % prime for c in coordinate.to_dict().values())
            checker.check(
                f'zero head at p={prime}, power {power}, coordinate {j}',
                prime**j * coordinate == residual and survives == (j >= power),
            )


def main() -> int:
    """Run all parameter and ghost checks in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_parameters(checker)
    for prime, depth in ((2, 3), (3, 3), (5, 2), (7, 2)):
        check_ghost(checker, prime, depth)
        check_nilpotence(checker, prime, depth)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
