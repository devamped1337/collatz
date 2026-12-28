"""Count two-block starts, check minima, and test growth of the column ranks.

Run python3 -I -B checks/heights.py from paper/. The companion C++17
enumerator needs c++ with unsigned __int128. The --quick option stops at
depth 73, the last count in Muralidhara Subbarao's companion, Section 7.3.
The full check through depth 86 takes about half an hour on one core.
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

# First depth, exclusive height bound 2**bits, last depth. Consecutive
# searches overlap so that both the counts and the minima can be compared.
_RANGES = (
    (16, 44, 20),
    (20, 56, 26),
    (26, 68, 33),
    (33, 84, 40),
    (40, 98, 48),
    (48, 114, 55),
    (55, 130, 62),
    (62, 146, 73),
    (72, 172, 86),
)


def _check(name: str, condition: bool) -> None:
    if not condition:
        raise ArithmeticError(name)


def _survives(x: int, n: int) -> bool:
    """Test a single height directly."""
    for _ in range(n):
        digit = (-x) % 8
        if digit > 1:
            return False
        x = (9 * x + digit) // 8
    return True


def _weights(n: int) -> list[int]:
    return [(-(8**i) * pow(9, -i - 1, 8**n)) % 8**n for i in range(n)]


def _small(n: int) -> tuple[int, int]:
    """Try every word, using the first positive representative in each class."""
    residues = [0]
    for w in _weights(n):
        residues += [(x + w) % 8**n for x in residues]
    _check('Distinct words', len(set(residues)) == 2**n)
    starts = [x or 8**n for x in residues]
    return sum(3 <= x <= 4**n for x in starts), min(starts)


def _extend(
    binary: Path, table: dict[int, tuple[int, int]], n: int, bits: int, last: int
) -> None:
    """Collect all starts below the cutoff and handle equality separately."""
    _check('Coverage', 2 * last <= bits < 3 * n)
    limbs = [w >> s & (2**64 - 1) for w in _weights(n) for s in (0, 64, 128, 192)]
    result = subprocess.run(  # noqa: S603 -- run bundled verifier
        [str(binary)],
        input=' '.join(map(str, (n, bits, last, *limbs))) + '\n',
        text=True,
        stdout=subprocess.PIPE,
        check=True,
    )
    lines = result.stdout.splitlines()
    _check('Search depths', len(lines) == last - n + 1)
    for j, line in enumerate(lines, n):
        depth, total, inner, count, a, b, c, d = map(int, line.split())
        least = a + (b << 64) + (c << 128) + (d << 192)
        _check('Depth and witness', j == depth and (not total or _survives(least, j)))
        _check('Empty rows', (total == 0) == (least == 0))
        if 2 * j == bits and _survives(2**bits, j):
            count += 1
            least = least or 2**bits
        if j in table:
            old_count, old_least = table[j]
            _check('Overlapping counts', old_count == count)
            _check('Overlapping minima', not old_least or old_least == least)
        if (n, j) == (62, 62):
            _check('First cutoff', (total, inner) == (4192895, 261968))
        if (n, j) == (62, 71):
            _check('Six survivors', (total, inner) == (6, 1))
        if (n, j) == (62, 72):
            _check('No survivor', total == 0)
        table[j] = count, least
        print(
            f'{j}  below 2^{bits}: {total}  count: {count}  least: {least or "-"}',
            flush=True,
        )


def _row(x: int, width: int) -> int:
    """Read until the first illegal digit, including a possible terminal seven."""
    row = 0
    for i in range(width):
        digit = x % 8
        if digit in (1, 7):
            row |= 1 << i
        if digit > 1:
            break
        x += x // 8
    return row


def _spanning(starts: set[int], n: int, end: int) -> list[int]:
    """First start giving full rank on each prefix of columns n through end-1."""
    basis: dict[int, int] = {}
    first = [0] * (end - n)
    for x in sorted(starts):
        value = _row(x, end) >> n
        while value:
            j = (value & -value).bit_length() - 1
            if j not in basis:
                basis[j] = value
                first[j] = x
                break
            value ^= basis[j]
    _check('Spanning rows', len(basis) == end - n)
    for j in range(1, len(first)):
        first[j] = max(first[j], first[j - 1])
    return first


def _early_columns() -> None:
    """Compute exact ranks through 20 columns, including the short failures."""
    starts: set[int] = set()
    for j in range(20):
        bound = 2 ** (2 * j + 7)
        # In follower coordinates the sign of each residue weight is positive.
        residues = [0]
        for w in _weights(j):
            residues += [(x - w) % 8**j for x in residues]
        terminal = False
        for x in residues:
            for y in range(x, bound, 8**j):
                if y < 2:
                    continue
                starts.add(y)
                z = y
                for _ in range(j):
                    _check('Legal prefix', z % 8 <= 1)
                    z += z // 8
                terminal |= z % 8 == 7
        _check('Terminal seven', terminal)
    failures = {
        11: (4679801, 5545024, 7017921, 7017921),
        15: (891711489, 1003175425, 1269643897, 1269643897),
    }
    for n in range(16):
        first = _spanning(starts, n, 20)
        for j in range(16 - n):
            length = n + j + 1
            test = 2 * (first[j] - 2)
            _check('Four more columns', first[j + 4] - 2 >= test)
            _check(
                'Three more columns', (first[j + 3] - 2 < test) == (length in failures)
            )
            if length in failures:
                _check(
                    'Thresholds on a diagonal',
                    tuple(first[j : j + 4]) == failures[length],
                )


def _columns(table: dict[int, tuple[int, int]], quick: bool) -> None:
    """Use the minima and 13 extra rows to bound the rank on every diagonal."""
    _early_columns()
    starts = {
        134475513340657664,
        956156331440220793,
        68540979060074053633,
        982564160389405863937,
        7574405320377548141000,
        234422601876375156987329,
        54256443754399819200651720,
        614688658274765843083728312045113,
        7827555223691664470612494822334920,
        40913646694186397654774260106053785130433,
        108445498339779638852055567783524933152257,
        16809313180269218390199657036416705986570873,
        21921067519379314437289462139296319587852232,
    }
    last = 69 if quick else 86
    for j in range(1, 72 if quick else 87):
        h = table[j][1]
        _check('Positive minimum', h > 0)
        x = h + 1
        for _ in range(j + 1):
            starts.add(x)
            x += x // 8
    first = _spanning(starts, 0, last)
    exceptional = []
    for length in range(17, last + 1):
        t = length + 2
        target = 2 * (first[length - 1] - 2)
        # A strictly cheaper full rank needs a last-column one by start target+1.
        if t >= 87:
            _check('Last interval', target <= 4**86)
            continue
        count, h = table[t]
        if target <= h - 1:
            continue
        exceptional.append(length)
        _check('One survivor suffices', count == 1 and target <= 4**t)
        _check('Last bit zero', _row(h + 1, t + 1) >> t == 0)
    _check('Exceptional lengths', exceptional == [25, 27, 57, 59, 66])
    print(f'Checked rank comparisons through n+m={last}.')


def main() -> None:
    """Check every population, the reported examples, and both endpoints."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true', help='stop at depth 73')
    args = parser.parse_args()
    table = {j: _small(j) for j in range(1, 17)}
    source = Path(__file__).with_suffix('.cpp')
    with TemporaryDirectory() as directory:
        binary = Path(directory) / 'heights'
        command = ['c++', '-O3', '-std=c++17', str(source), '-o', str(binary)]
        subprocess.run(command, check=True)  # noqa: S603 -- compile bundled verifier
        for n, bits, last in _RANGES:
            if args.quick and last > 73:
                break
            _extend(binary, table, n, bits, last)

    counts = '0121011110042125311211100010101101011101000010012101210102111105102100100'
    minima = {
        16: 891711488,
        24: 464845552193080,
        50: 802803144164391302560775355904,
        71: 2112347311864822830816747804336451048461703,
    }
    if not args.quick:
        counts += '0001000002111'
        minima[85] = 390969783458548687577724344541100016875774565447800
        minima[86] = 3612231423092690366171444289046368049025785586798648
        _check(
            'Last two depths',
            not _survives(minima[85], 86) and not _survives(minima[86], 87),
        )
    _check('All depths', sorted(table) == list(range(1, len(counts) + 1)))
    for j, count in enumerate(counts, 1):
        _check(f'Population at {j}', table[j][0] == int(count))
    for j, x in minima.items():
        _check(f'Minimum at {j}', table[j][1] == x)
    _columns(table, args.quick)
    print(f'Checked through depth {len(counts)}.')


if __name__ == '__main__':
    main()
