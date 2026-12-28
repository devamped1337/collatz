---
name: theory/g2_divergence/L15470_two_scales_for_first_repetitions
desc: |
  On every shortcut orbit without repeated sites,
  even for signed rationals of odd denominator, the lengths
  n without a repeated word through start floor(6.02n)
  have positive lower natural density. The finite bound
  allows varying starts. It assumes the rational Subspace
  Theorem and does not exclude escape.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
id: L15470
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  For an odd integer Q>=1 and any integer m put x_0=m,
  x_(i+1)=x_i/2 for x_i even and (3x_i+Q)/2 for x_i odd.
  Write B(n) for the first zero-based start of a length-n
  parity word of the x_i with an earlier occurrence, allowing
  overlap. Put C=301/50. There exist an integer M>=2 and a
  real delta>0 such that for every sufficiently large integer
  N, every Q<=N, and every |m|<=Q*2^N, if the first
  floor((1+C)MN) inputs are pairwise distinct, some integer n
  in [N,MN] satisfies B(n)>(C+delta)n. For every fixed Q and
  m with all the x_i distinct, limsup B(n)/n>=C+delta.
  For each 0<c<C+delta the lengths n>=1 with B(n)>cn
  have lower natural density at least
  (C+delta-c)/((C+delta)M). [map: shortcut T on m/Q]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/L15470_two_scales_for_first_repetitions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/_proof|_proof]]: Compare the profile at a shortest normalized repeat date
with one of least covered fraction. Charge coverage to the
end of the preceding mark. Two projections onto the same
pair of lower limits cannot both hold.

[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/evidence/_index|evidence/]]: Exact tests of the inequalities on 93 intervals and
374 boxes for the first repetition bound. Finite signed
prefixes test the affine identity and parity coding.

***

**On any positive integer escape, the widths $n$ with pairwise
distinct residues modulo $2^n$ at dates $0$ through
$\lfloor6.02n\rfloor$ have positive lower natural density.**

## Statement

Assume the rational Subspace Theorem at infinity, 2, and 3.
Fix an odd integer $Q\ge1$ and an integer $m$ of either sign.
Keep the denominator $Q$ throughout the shortcut orbit from
$m/Q$. The numerators are $x_0=m$ and
$$
 x_{i+1}=
 \begin{cases}
 x_i/2 & x_i\text{ even},\\
 (3x_i+Q)/2 & x_i\text{ odd}.
 \end{cases}
$$
Reducing the fraction does not affect parity since $Q$ is odd.
For $n\ge1$ let $B(n)$ be the least $j$ with some $0\le i<j$
such that $x_{i+h}$ and $x_{j+h}$ agree in parity for all
$0\le h<n$. Overlapping copies count.

Put $C=301/50=6.02$. There are an integer $M\ge2$ and
a real $\delta>0$ with the following properties.

**Finite prefixes.** For all sufficiently large integers $N$,
allow $Q\le N$ and $|m|\le Q2^N$ to vary. If the $x_i$ with
$0\le i<\lfloor(1+C)MN\rfloor$ are distinct, then for some
integer $n\in[N,MN]$,
$$
                         B(n)>(C+\delta)n .
$$

**One infinite orbit.** For every fixed $Q,m$ with pairwise
distinct $x_i$, we have $\limsup_{n\to\infty}B(n)/n\ge C+\delta$.
For each $0<c<C+\delta$,
$$
 \liminf_{X\to\infty}
 \frac{\#\{1\le n\le X:B(n)>cn\}}{X}
             \ge\frac{C+\delta-c}{(C+\delta)M}.
$$

## What it says

The density bound is uniform in the orbit. At $c=6$ it exceeds
$1/(600M)$ and at $c=6.02$ it is still positive. Equality of
length-$n$ parity words is equivalent to equality of starting
numerators modulo $2^n$. Taking $Q=1$ gives the assertion for
ordinary positive integers, including a least exception if
it escapes. No lower growth speed is assumed.

The argument compares two choices of width. The first attains the
lower limit of the repeat date divided by width. The second
comes from intervals just before the covered fraction of the
prefix attains its own lower limit. The limiting paths need
not agree. Both must satisfy the same two lower limits.

## What it does not give

There is no effective $M$ or $\delta$ here. No orbit entering a
cycle satisfies the infinite distinctness hypothesis. The proof
gives no matching upper bound for the first repeat date and
does not rule out a divergent orbit.

High complexity is possible for a binary word even when its
frequency of ones tends to one. Concatenate $1^j0$ for
$j=1,2,\ldots$. The zero count through date $h$ is
$O(\sqrt h)$. For any fixed $K>0$, runs through date
$(K+1)n$ have length $O_K(\sqrt n)$. For large $n$ every
length-$n$ word starting by $Kn$ therefore contains successive
zeros. Their distance occurs only once among consecutive zeros,
so their offsets in the word determine its start. Thus
$B(n)/n\to\infty$ in this symbolic example. No realization by
a rational orbit is claimed.

## What was on file and what is new

[[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/_index|L15100]]
gives $\limsup B(n)/n>5.93$ without a speed
condition for positive integer escapes. Its finite assertion
also allows varying positive starts. With positive lower log
speed, the single-step case of
[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_index|L14546]]
gives the stronger threshold $8.723411$. L14545 uses convergence
of the odd frequency. L14402 bounds factor counts in finite
words. For signed rationals L15201 bounds the complexity of the
whole word and L15202 relates each match to the initial height
and start date.
Here the two scale choices and the coverage bound at the end of
the preceding mark give the density estimate for the first repeat
even with oscillating growth.

**The search behind "new".** The search on 2026-12-26 covered
the ledger, theory, research, and library pages. Terms included
`first repetition`, `first repeat date`, `first later start`,
`B(n)/n`, `initial non-repetitive`, `8.723411`, `5.93n`,
`6.02n`, `593/100`, `301/50`, L14546, and L15100. No outside
literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. An Astra author supplied
the two choices of scale, the finite argument for positive
integers, the rational test, and a density estimate at 6.
A separate Astra reader independent of that writer and the card
author read the whole argument, tested the exclusions also before
division by the preceding width, and checked the extensions
to signed numerators and a uniform margin.
The card author read the whole argument, derived the proof and
the rational test, extended the argument to signed numerators
with varying odd denominators, and obtained the uniform margin
and density at 6.02. These are author checks. No verification
record is filed.

**Dependency roles.** Proposition T3 on repeated summands
(`prop_repeated_summands`) in
`paper/parts/p07_machinery/separation_lemmas.tex`
charges each cell once in Section 2 of the [proof](_proof.md).
It uses the rational
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem at infinity, 2, and 3]],
held at statement level. The card takes T3 from the paper
and does not rederive it. L15100 supplies the method. The
proof derives the inequalities needed here directly.

## How to verify

Read Sections 1–2 for the varying denominator, the fixed sign on
a compact positive interval, and the order of the mesh limits.
Check the two subsequences in Section 3 separately. In Sections
4–6 keep the width and start of each preceding mark distinct.
The [rational checks](evidence/_index.md) cover the strict
comparisons in Section 5 and every closed box in Section 7.
Section 8 uses monotonicity along a single fixed history.

## Roadmap

To exclude escape it would suffice to show that on any escaping
positive integer orbit the set of $n$ with $B(n)>6.02n$ has
lower natural density zero. This requires an upper bound on
the frequency of such widths.
