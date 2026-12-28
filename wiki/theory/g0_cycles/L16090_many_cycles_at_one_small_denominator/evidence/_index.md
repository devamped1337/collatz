---
name: theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/evidence
desc: |
  Test both signs, shared primes, exact denominators, and the
  strip through one lap. Enumerate short mixed words to compare
  the chosen prefixes and the marked primitive second moment.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/evidence

[[theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/_index|..]]

[[theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/evidence/main.py|main.py]]: ...

***

Run from the repository root with the project Python environment.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/evidence/main.py --quick
```

Allow a few seconds. All arithmetic uses integers and exact
fractions. The inputs are in the program.

## Prescribed denominators

The eleven schedules give the block length and weight $A,P$,
the main period $r$, and the slot periods $s_i$ of
[[theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/_proof|Sections 4 and 5 of the proof]].
Quick mode takes the first three schedules. For each one compute
$b$ by (5). Check the gcd of $F_1$ with $Q$, including shared
primes $5,7,13,17$ in full mode. Check every integer pair
$1\le v\le n$, $0\le u\le v$ in (1) using
$2^{10|Au-Pv|}\le b^A$ for the strip.

For every prefix tuple, compute the carry of the concatenation
and compare its fixed point with the sum from the word of default
slots and the separate slot contributions in (7). Check that $bx_0$
is integral and coprime to $Q$. Compare the count at exact
denominator $b$ with the finite counts in the schedule table.
For those tuples also iterate the scaled integer numerator until
its first return and require the indicated bits and least period.
There are 996 exact tuples out of 1765, or 62 out of 106 in quick
mode. These count marked choices before identifying rotations.
The small schedules include cancellations, even one case with
no exact tuple. They test finite identities and do not require
the asymptotic parameter choices.

## Short words

Enumerate all 4072 mixed binary words through length eleven, or
494 through length eight in quick mode. At each length and
weight check the number of marks from rotation classes and the
primitive fraction. For every divisor $d$ of $|D|$ choose one
representative for each class satisfying $d\mid G$.

For $p\le1/2$ search rotations with every past suffix of the
lap at density at most half, test the height bound, and seek
the first split satisfying (3) with $a=p$, $B=|D|/d$. If
$\mu=p^k(1-p)^{n-k}$ and $P_j$ is the Bernoulli probability
of the first $j$ bits, the test is
$$
 (2P_j)^n\ge 2^{n(t-j)}\mu^t.
$$
For $p>1/2$ choose a rotation with every prefix at density at
least $p$ and test the deleted carry against $d$. For either
choice require distinct retained strings and test the count
bound by raising to the $n$th power.

Finally compare the sum of $G^2$ over primitive marked words
with the sum obtained from the primitive rotation classes
passing the divisibility tests. For this second sum give each
class passing at $d$ weight $nJ_2(d)$, where the integers $J_2$
are computed recursively from $\sum_{e\mid d}J_2(e)=d^2$.
Thus all divisors together should contribute $nG^2$ per class.

These are finite tests of individual schedules and rows.
They do not establish the sieve error, the all-period estimate,
or the limiting exponents.
