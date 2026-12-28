---
name: theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence
desc: |
  Build the cycles for k = 1 to 8 exactly and check the word, the
  cell starts, the denominator and its bound, every state and the
  lap carry. Check the binomial bound on lcm(1,...,k), the rational
  certificates behind the constants, samples of the remarks on a
  fixed addend, and cycles of the words of L13061 and L725.
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence

[[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/_index|..]]

[[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence/main.py
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence/main.py --quick
~~~

Each run takes a few seconds. Both use the standard library and the
repository harness, with Python integers and `fractions.Fraction` only.
All inputs are in the program.

**What is checked, for each k.** The default covers $1\le k\le8$
(periods $N=8$ to $53760$); `--quick` covers $1\le k\le6$. For each
$k$ the program builds the sequence $f$ and checks that its classes
are disjoint and that its least period is $J=k\operatorname{lcm}(1,
\dots,k)$, and that the word of $8J$ letters is not a power of a
shorter word. It computes the first cell start from the closed formula
(3.1) of the proof, runs the cell recursion (1.1) around the lap and
checks that it closes, and compares the closed formula with the
recursion at about fifty cells. From the reduced denominator $d$ it
checks that $d>1$ is odd, prime to 3, a divisor of
$\operatorname{lcm}_lD_{kl}$, and below $2^{4k^2(k+1)}$. It then
follows $T_d$ for one lap from the numerator and checks that the
parities are the letters of the word, that every cell start agrees with
the recursion, that the lap returns, that the $N$ states are distinct
with $5J$ odd, and that every state is positive, prime to $d$ and below
$81(4k+17)d/13$. For $k\le6$ ($k\le4$ with `--quick`) it checks the
lap identity $\prod(1+d/(3z))=2^N/3^K$ exactly, as
$\prod(3z+d)=2^N\prod z$ over the odd states.

**What is checked once.** For $k\le300$: that
$\binom k{\lfloor k/2\rfloor}$ divides $\operatorname{lcm}(1,\dots,k)$,
that it is at least $2^k/(k+1)$, and that $J\ge2^{k-1}$. The rational
certificates of Section 8 of the proof: $u-u^2/2>0.052$ for
$u=13/243$; a partial sum of $\ln2$ above $0.693$; Taylor lower
bounds for $e^{0.7}>2$, $e^{2.96}>1/0.052$ and $e^5>131$;
$81\cdot21\le131\cdot13$; $1.41^3>2.8$; the inequality
$2.8(k+1)(2k+1)\ge k+5$ for $k\le10^4$; and that
$0.693(k-1)-2.96>0.47(k+1)$ holds from $k=19$ on and fails at $k=18$.

**The remarks of Section 9.** For $d\in\{1,5,7,9,11,25,101\}$ and
$k\le11$ ($k\le8$ with `--quick`) the program checks, over all starts
$1\le z\le2^k$, that the $2^k$ parity words of $T_d$ are distinct, that
$T_d^k(z)\le3^a+d((3/2)^a-1)$ with $a$ the number of odd states, and
that the words with $a>3k/5$ number $E_k<2^{39k/40}$. It checks the
integer certificates $5^{40}<2^{55}3^{24}$, $3^{24}<2^{39}$,
$3^{40}<2^{79}$ and $2\cdot59^{40}>60^{40}$. For the maps with
$(3z-d)/2$, $d\in\{1,5,7,17\}$, and the same $k$ and starts, it
checks that the parity words are distinct and that the $k$-th image is
at most $3^a$ whenever all $k$ images are positive.

**The [page on cited families](../cited_families.md).** For
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061, whose cycles that page reads as segments]],
it checks that both macros have 140 odd steps and 222 divisions, and
follows the cycle of 30 macros with two classes of periods 6 and 10
(6660 states): the parities, the return, that 4200 states are odd, and
that the states are distinct, positive and below $5296\,q$ with a
denominator $q$ prime to 6. The carry of this lap then follows from
(0.1) of the proof. It also checks $\ln(2^{222}/3^{140})>0.07$,
$(3/2)^4\cdot1046<5296<28\cdot192$ and $\ln28<4$. For the words of
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725, whose cycles that page reads as segments]]
at $m=8$ and $12$ ($m=8$ with `--quick`) it follows the cycle, checks
that the $10m(m+1)$ states are distinct and below $22q_w$ and that
$H<2^{10(2m+1)}$, and checks the lap identity; it also checks
$\ln(32/27)>0.16$ and $224m(m+1)>49(2m+1)^2$ for $8\le m\le10^4$.

**What is not checked.** No finite run reaches the statement for every
$k$: the bounds for all $k$, and in particular
$C>\exp((\ln H)^{1/3}/3)$ for $k\ge19$, rest on the proof. The
smallest $k$ with $J\ln(256/243)>\exp((\ln H)^{1/3}/3)$ for the actual
height is not determined, and the program does not search other
cycles of any $T_d$.

The checks can fail: lowering the factor 81 in the state bound to 80,
changing a letter of a cell, changing a cell's offset, dropping the
addend $d$ from the size bound of Section 9, or exchanging the two
periods in the words of L725 for equal ones each makes the run exit 1.
