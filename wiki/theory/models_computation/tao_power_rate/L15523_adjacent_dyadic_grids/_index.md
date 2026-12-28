---
name: theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids
desc: |
  Averaging the balanced sine sum over a dyadic grid gives
  a uniform profile. At depth one quarter of the word length
  a single scaled difference tends to ln(4/3) times the
  density missing one. Its vanishing is undecided.
tags: []
sources: []
id: L15523
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on integers and J_t the number
  of odd departures in t steps. Put lambda=ln(4/3), d_1 the
  natural density of positive starts reaching 1, p_t(r)=
  2^(-t) binom(t,r) extended by zero, b_t=max p_t. For
  n=2k>0 take x uniform mod 2^n given J_n(x)=k and p=p_n(k).
  Put P(t)=pi/abs(sin(pi t)) with zero on integers, and
  G_n(i)=E P(x/2^n-a/2^i)/n with independent uniform a mod
  2^i, 0<=i<=n. Let K(t) be the limit as integer R tends
  to infinity of sum 1/abs(h+t) over integers h with
  0<abs(h+t)<=R minus 2 sum_(h=1..R) 1/h. Write F_n for
  G_n using K. For i<n put j=n-1-i and
  w(y)=3[2y=1 mod 3]/abs(y-1/2)-1/abs(y) for y nonzero.
  Then 2p(n(F_n(i)-F_n(i+1))+lambda) equals the sum
  of w(y) p_i(k-1-J_j(y)) in order of absolute y.
  For B=2^j and 3u=2r-1 mod 2B, the sum of w(y) over
  y=r mod B is (K(u/(2B))-K(r/B)-2 ln 3)/B.
  As n grows, G_n(i)=ln 3+lambda(i/n+d_1(1-sqrt(i/n)))+o(1)
  uniformly, and every minimizing depth divided by n tends
  to d_1^2/4. For i tending to infinity with i<n,
  2 sqrt(ni)(G_n(i)-G_n(i+1)+lambda/n) tends to lambda d_1
  if j/sqrt(i) tends to infinity, and to 2 lambda if
  j=o(sqrt(i)). In particular 4i(G_(4i)(i+1)-G_(4i)(i))
  tends to lambda(1-d_1). This limit is zero iff every
  positive start reaches 1. [map: shortcut T on integers]
status: proved
tier: 0
depends_on: [L13778, L15521]
created: 2026-12-26T11:19:58Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_proof|_proof]]: Fold the signed weights over one period, split the first
parity, and telescope the resulting count tests with
uniform control near both endpoints.

[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/evidence/_index|evidence/]]: Test the prefix counts at every grid depth, the pole
convention, and two finite harmonic identities exactly.

***

**Doubling a grid of size $2^i$ on words of length $4i$ measures
the density of positive starts that miss one.**

## Statement

On the integers put $T(2x)=x$, $T(2x+1)=3x+2$. Let $J_t(x)$ count
the odd sites among $x,\ldots,T^{t-1}x$. Set
$$
 \lambda=\ln(4/3),\qquad p_t(l)=2^{-t}\binom tl,\qquad
 b_t=\max_l p_t(l),
$$
with zero masses off the integer range $0\le l\le t$. Let $d_1$
be the natural density of positive starts reaching one.

For $n=2k>0$ take $x$ uniform modulo $2^n$ given $J_n(x)=k$.
This samples the balanced parity words uniformly. Put $p=p_n(k)$.
On the circle take $P(t)=\pi/|\sin\pi t|$ off zero, $P(0)=0$.
For $0\le i\le n$ form the averages
$$
 H_n(z)=\frac1n\mathbb E P(x/2^n-z),\qquad
 G_n(i)=2^{-i}\sum_{a=0}^{2^i-1}H_n(a/2^i).
$$
The convention omits the summand at an exact pole and keeps
the same denominator.

Uniformly in $i$, as even $n\to\infty$,
$$
 G_n(i)=\ln3+\lambda\left(\frac in+d_1(1-\sqrt{i/n})\right)+o(1).
                                                               \tag{1}
$$
For any depth $i_n$ minimizing $G_n$, we have
$i_n/n\to d_1^2/4$. If $i<n$ and $i\to\infty$, write $j=n-1-i$.
Then
$$
 2\sqrt{ni}\left(G_n(i)-G_n(i+1)+\frac\lambda n\right)
 \longrightarrow
 \begin{cases}
  \lambda d_1& j/\sqrt i\to\infty,\\
  2\lambda& j/\sqrt i\to0 .
 \end{cases}                                                    \tag{2}
$$
In particular
$$
     4i\big(G_{4i}(i+1)-G_{4i}(i)\big)
                   \longrightarrow\lambda(1-d_1).             \tag{3}
$$
The limit in (3) vanishes exactly when all positive starts
reach one. Equivalently, $i_n/n\to1/4$. Neither grid in (3)
has a pole for $i\ge2$.

**Exact difference.** Define the periodic harmonic kernel
$$
 K(t)=\lim_{\substack{R\to\infty\\R\in\mathbb N}}
 \left(\sum_{\substack{h\in\mathbb Z\\0<|h+t|\le R}}\frac1{|h+t|}
              -2\sum_{h=1}^R\frac1h\right).
$$
Let $F_n$ be the grid average with $K$ in place of $P$. Put
$$
 w(y)=\frac{3[2y\equiv1\bmod3]}{|y-1/2|}-\frac1{|y|}
 \qquad (y\in\mathbb Z,\ y\ne0).
$$
Sum in order of increasing absolute value throughout. At
$0\le i<n$ with $j=n-1-i$,
$$
 2p\big(n(F_n(i)-F_n(i+1))+\lambda\big)
       =\sum_{y\ne0}w(y)\,p_i(k-1-J_j(y)).                     \tag{4}
$$
For $B=2^j$, take $r$ modulo $B$ and solve
$3u\equiv2r-1\bmod 2B$. The full weight for that residue is
$$
 W_j(r)=\sum_{\substack{y\ne0\\y\equiv r\bmod B}}w(y)
    =\frac{K(u/(2B))-K(r/B)-2\ln3}{B}.                         \tag{5}
$$

## What it says

Only the count after $j$ steps enters (4). The finite sum over
$r$ using (5) keeps its dependence on the half-unit displacement
in $w$. This gives a single comparison at fixed word length,
with precision beyond the uniform error in (1).

## What it does not give

A nonpositive lower limit in (3) would suffice. The formula
does not supply that bound or a rate for (1). The two cases
of (2) leave open what an individual comparison does at
$j$ comparable to $\sqrt i$.

## What was on file and what is new

[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
uses the parity after a prescribed count to distinguish kinds
of failure. [[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]]
isolates $d_1$ with a positive reciprocal sum in a short
logarithmic interval.
[[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_index|L14363]]
uses the last two bits for signs and also tests translations
by a quarter period. Here the centers run over two complete
grids on the same row. Their difference singles out one date
in a sum over earlier counts.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for balanced counts,
signed and balanced rows, dyadic grids and centers, sine sums,
cosecants, $G_{4i}$, and $1-\sqrt{i/n}$. The comparison concerns
this corpus. No outside literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. An Astra writer gave
the grid comparison and the harmonic expansion in working
notes. An Astra reader independent of the writer and the
card's author checked the whole grid argument, including
the pole convention and the two limits, and gave the direct
split by the first bit. The card's author (Astra) read the
whole argument and derived (1)–(5) using that split. Only
the inputs below are used without rederiving their proofs.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (2) and (3)]]
at offset one give the uniform tail for count tests and the
invariant harmonic mean with both signs normalized by $X$.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the density and the mass of each fertile head, used for
the equivalence in (3). Both inputs are used at tier 0.

## How to verify

In the [proof](_proof.md) check the radii in (5), the factor
$p$ in the parity split, and the cancellation of the common
integral before taking a difference.
The [[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/evidence/_index|finite checks]]
compare grid and prefix coefficients and the two inverse sums
at finite cutoffs. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/evidence/main.py
```

Add `--quick` for smaller ranges.

## Roadmap

It remains to bound (3) from above. A proof of vanishing
would exclude both additional cycles and escape.
