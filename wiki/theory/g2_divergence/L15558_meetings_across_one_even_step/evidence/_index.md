---
name: theory/g2_divergence/L15558_meetings_across_one_even_step/evidence
desc: |
  Compare formal inverse layers with ordinary ones at simultaneous
  binary and ternary lifts. Enumerate smaller visitors without a
  coprimality filter and follow starts one below each doubling.
tags: []
sources: []
created: 2026-12-26T11:53:25Z
updated: 2026-12-26T11:55:17Z
---

# theory/g2_divergence/L15558_meetings_across_one_even_step/evidence

[[theory/g2_divergence/L15558_meetings_across_one_even_step/_index|..]]

[[theory/g2_divergence/L15558_meetings_across_one_even_step/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15558_meetings_across_one_even_step/evidence/main.py
~~~

Add the option `--quick` for smaller ranges. Both modes take a few
seconds or less with the repository tools. All arithmetic uses
integers and exact rationals.

## Formal and ordinary inverse layers

For $2\le r\le6$, take each formal target $T^jM$ for $0\le j\le11$.
Invert through depth $12$ by doubling or taking $(2X-1)/3$ when
the resulting constant is dyadic. These are all the parents, since
the two evaluations at $u$ are then integral at two and have the
required parity. Test integrality at two, positivity of the constant,
the comparison of slopes including equality, and the exclusion of
$2^kM-1$ at every power-of-two slope.

For each $r$ choose an ordinary $n$ congruent to $u$ modulo $2^{12}$
and to $1$ modulo $3^{12}$. Specialize the entire formal layer to
$n$ and compare the multiset of starts and odd counts with a separate
integer inverse enumeration from $T^j n$. There are $15588$ visits
counted with multiplicity over all layers and targets. The quick
run takes $r\le4$, $j\le7$, depth and congruence exponents $8$,
and checks $1636$ visits.

## Ordinary starts

Take every positive $n\equiv7\bmod12$ below $2400$. This combines
the first two odd departures with $n\equiv1\bmod3$. Use
$D=v_3(n-1)$ and all dates from zero through the site of the second
even departure, before taking that step. These choices include the
largest admissible $D,J$ for each start.

- Enumerate both integer parents whenever possible, through depth
  $12$ from each target. Of $277100$ visits, $1070$ start below
  $n$, including $351$ from multiples of three. Test the first
  inequality for each smaller visitor.
- Follow $2^k n-1$ forward for $0\le k\le12$ through date $96$.
  Check the absolute difference at all $198$ meetings found.

The quick version takes $n<240$, depth $10$, $k\le4$, and forward
dates through $64$. The counts in the same order are $14377$, $78$,
$19$, and $38$. Both modes require the visit from $27$ to $T^7(31)$
in ten steps, with two extra odd departures. They also require both
$13=T^4(7)$ and $T^{64}(27)=T^5(7)$, with odd-count differences
$-3$ and $36$.

These checks cover finite instances. The
[[theory/g2_divergence/L15558_meetings_across_one_even_step/_proof|proof]]
handles unbounded incoming lengths, runs, and exponents.
