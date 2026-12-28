"""Block certificates for the sharp triple thresholds."""

from fractions import Fraction
from pathlib import Path

from .triple_graph import advance


def read_inputs():
    asset = Path(__file__).resolve().parents[1] / 'assets/triple_words.txt'
    result = {}
    for line in asset.read_text(encoding='utf-8').splitlines():
        letter, digits = line.split()
        word = tuple(map(int, digits))
        if letter in result or not all(word):
            raise ValueError('duplicate or invalid gap word')
        result[letter] = word
    if set(result) != {'P', 'B', 'W', 'O'}:
        raise ValueError('missing or unexpected word')
    return result


def source(word):
    modulus = 2
    x = 1
    for g in reversed(word):
        modulus <<= g
        x = ((x << g) - 1) * pow(3, -1, modulus) % modulus
    return x + ((1 - x) * modulus % 3) * modulus


def follow(x, n):
    clocks = [(x, 0)]
    h = 0
    for _ in range(n):
        m = 3 * x + 1
        g = (m & -m).bit_length() - 1
        h += g
        x = m >> g
        clocks.append((x, h))
    return clocks


def reference(word):
    row = follow(source(word), len(word))
    if any(row[i + 1][1] - row[i][1] != g for i, g in enumerate(word)):
        raise ArithmeticError('gap specification failed')
    return row


def compare_block(word, start, end, extra):
    x = source(word)
    y, clock = reference(word)[-1]
    z = start[0] * x + start[1]
    arrival = follow(z, len(word))[-1]
    return arrival == (end[0] * y + end[1], clock + extra) and start[0] << max(
        0, -extra
    ) == end[0] << max(0, extra)


def offset_sets(word, cut):
    """Track every possible last violation through the repetition cuts."""
    scale = 1 << 50
    path = reference(word)
    date = cut + 27
    sites = set()
    offsets = []
    previous = 0
    for i, (x, h) in enumerate(path):
        cap = (25 * i + int(i >= date)) // 16
        if not 0 <= cap - h <= 50:
            raise ArithmeticError('uncapped reference or insufficient scale')
        center = x * (scale >> (cap - h))
        if center <= 40 * scale:
            raise ArithmeticError('need a larger reference lift')
        if i:
            g = cap - previous
            if g not in (1, 2):
                raise ArithmeticError('cap increment')
            images = {advance(z, g) for z in sites}
            sites = {
                z for z in images if z % (2 * scale) and abs(z - center) <= 40 * scale
            }
            if g == 2:
                for v in range(center // scale - 40, center // scale + 41):
                    if (
                        v % 6 == 5
                        and v % 9 != 5
                        and abs(v * scale - center) <= 40 * scale
                    ):
                        sites.add(v * scale)
        if center in sites:
            raise ArithmeticError('a shorter suffix was found')
        if i in (92, cut):
            if h != cap or x % 6 != 5:
                raise ArithmeticError('bad block endpoint')
            offsets.append(
                tuple(sorted(Fraction(16 * (z - center), scale) for z in sites))
            )
        previous = cap
    if 16 * path[date][1] != 25 * date + 1:
        raise ArithmeticError('slope equality missing')
    return offsets


def check_examples(check, quick, witness):
    words = read_inputs()
    p, b, w, o = (words[k] for k in 'PBWO')
    check.check(
        'durations of the four supplied gap lists',
        [(len(u), sum(u)) for u in (p, b, w, o)]
        == [(92, 143), (16, 25), (222, 347), (522, 815)],
    )
    endpoint = (32, 831)
    check.check('lower pair merges', compare_block(p, (1, 4), (1, 0), 0))
    check.check('remaining site after prefix', compare_block(p, (1, 12), endpoint, -5))
    check.check('remaining site repeats', compare_block(b, endpoint, endpoint, 0))
    check.check('all three merge', compare_block(w, endpoint, (1, 0), 5))
    denominator = 3**16 - 2**25
    widths = [
        sum(
            3 ** (15 - j) << ((25 * (i + j) + 1) // 16 - 25 * i // 16)
            for j in range(16)
        )
        for i in range(16)
    ]
    check.check(
        'marked-site range and maximum span',
        max(widths) == 303081610 < 40 * denominator
        and widths[0] == 158259269 < 17 * denominator,
    )
    offsets = (-544, -538, -480, -376, -288, 71, 72, 96, 320, 384)
    for r in (0, 1):
        word = p + b * r + w + (1,) * 15
        check.check(
            f'same ten offsets with {r} repetitions',
            offset_sets(word, 92 + 16 * r) == [offsets] * (1 + r),
        )
    x = source(o)
    y, h = reference(o)[-1]
    check.check(
        'triple in units at the all-odd threshold',
        x % 3 == 1
        and h == 815
        and all(follow(x + a, len(o))[-1] == (y, h) for a in (4, 12)),
    )
    for extra in (0,) if quick else (0, 3 * 293):
        check.check(
            f'all-odd triple, slope and full list after {extra} extra returns',
            witness(522, 293, x, y, Fraction(261, 167), False, [0, 4, 12], extra),
        )
