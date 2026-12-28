"""Odd paths, losses and lag differences for the reflected and positive laws."""

import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = next(
    p
    for p in Path(__file__).resolve().parents
    if (p.joinpath('tools', '__init__.py')).is_file()
)
sys.path.insert(0, str(ROOT.joinpath('scripts')))
import collatz_controls as oracle


def check(test, label):
    if not test:
        raise RuntimeError(label)


def step(x, sign=1):
    a = 3 * x + sign
    b = a & -a
    return a // b, b.bit_length() - 1


def loss(x):
    return Q(3 * x, 3 * x + 1)


def read_path(p, cut, edits):
    x = p
    path = []
    seen = set()
    while x <= cut and x not in seen:
        seen.add(x)
        y, g = edits.get(x, step(x))
        path.append((x, y, g))
        x = y
    return path, x


def norm_sq(coeff):
    return sum(v * v for v in coeff)


def difference(coeff, h):
    result = list(coeff) + [Q(0)] * h
    for t, val in enumerate(coeff):
        result[t + h] -= val
    return result
