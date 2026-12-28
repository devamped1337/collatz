---
name: theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers
desc: |
  For a dyadic center of depth below half the word length,
  the fixed-center formula holds in mean absolute error
  exactly at sublinear depth. Comparison with the finite
  origin gives a sharp square root error on growing grids.
tags: []
sources: []
id: L15525
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on integers. Let J_t count
  odd departures in t steps and d_1 be the natural density
  of positive starts reaching one. For positive even n=2k
  take x uniform mod 2^n given J_n(x)=k. Put
  H_n(z)=(pi/n) E(1/abs(sin(pi(x/2^n-z)))),
  lambda=ln(4/3), b_t=2^(-t) binom(t,floor(t/2)).
  At depth 1<=i<k take a uniform on odd residues mod 2^i
  or on all residues. Let M be half the sum over s=1,2 and
  0<=l<=i of [J_i(s+a3^(k-l))=l], rho=i/n and
  D=H_n(a/2^i)-ln3-M(H_n(0)-ln3).
  Then E M=1 and E abs(D)=O(sqrt(rho)) uniformly. For i
  tending to infinity with i=o(n), E abs(D) is asymptotic
  to lambda d_1 sqrt(rho). For rho bounded below by any
  fixed positive constant, E abs(D) has positive lower limit.
  Thus as n tends to infinity E abs(H_n(a/2^i)-ln3-lambda d_1 M)
  tends to zero iff i=o(n). With r=2 floor(i/2),
  E H_n(a/2^i)=H_n(0)+lambda rho
  -r b_r (H_r(0)-ln3)/(n b_n)+O(n^(-1/2)) uniformly,
  omitting the term with r=0. If rho tends to u>0 then
  E D tends to lambda(u-d_1 sqrt(u)).
  [map: shortcut T on integers]
status: proved
tier: 0
depends_on: [L13897, L15059, L15521, L15523]
created: 2026-12-26T11:25:05Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/_proof|_proof]]: Split the harmonic kernel at even shifts. Group sources
by the excess at first arrival and evaluate a walk occupation
difference. A projection onto fewer binary digits gives
the lower bound at every positive depth ratio.

[[theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/evidence/_index|evidence/]]: Test every coefficient in the shifted expansion on small
cubes, the occupation formula and its mean, the label
projection, and the excess at first visits.

***

**Below half the word length, the fixed-center formula holds
in mean absolute error exactly when the grid depth is sublinear
in the word length.**

## Statement

Take the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ on integers and
let $J_t(x)$ count the odd departures in $t$ steps. Let $d_1$
be the natural density of positive starts reaching one. Put
$$
 \lambda=\ln(4/3),\qquad p_t(l)=2^{-t}\binom tl,\qquad
 b_t=p_t(\lfloor t/2\rfloor),
$$
using zero masses off the range $0\le l\le t$.
For $n=2k>0$ take $x$ uniform modulo $2^n$ given $J_n(x)=k$.
Set
$$
 H_n(z)=\frac\pi n\,\mathbb E_x\frac1{|\sin\pi(x/2^n-z)|}.
$$
At integer depth $1\le i<k$ take $a$ uniform on the odd
residues modulo $2^i$ or on all residues. All expectations
below are over $a$. Put
$$
 \begin{aligned}
 \rho&=i/n,\qquad B_l(y)=[J_i(y+a3^{k-l})=l],\\
 M&=\tfrac12\sum_{s=1,2}\sum_{l=0}^i B_l(s),\\
 D&=H_n(a/2^i)-\ln3-M\big(H_n(0)-\ln3\big).
 \end{aligned}
$$
Both sampling rules have $\mathbb E M=1$.

**Comparison to the finite origin.** Uniformly in the
stated range, $\mathbb E|D|\ll\sqrt\rho$. As even $n\to\infty$,
$$
 \begin{aligned}
 \mathbb E|D|&\sim\lambda d_1\sqrt\rho
                   &&(i\to\infty,\ i=o(n)),\\
 \liminf\mathbb E|D|&>0
                   &&(\rho\ge\rho_*>0\text{ for fixed }\rho_*).
 \end{aligned}                                                   \tag{1}
$$
In particular for any sequence in this range,
$$
 \mathbb E\big|H_n(a/2^i)-\ln3-\lambda d_1 M\big|\to0
                         \quad\Longleftrightarrow\quad i=o(n). \tag{2}
$$

**Signed mean.** Put $i'=2\lfloor i/2\rfloor$. Uniformly,
$$
 \mathbb E H_n(a/2^i)
 =H_n(0)+\lambda\rho-
       \frac{i'b_{i'}}{nb_n}\big(H_{i'}(0)-\ln3\big)
         +O(n^{-1/2}),                                         \tag{3}
$$
omitting the term in $i'$ when $i'=0$. Thus when $\rho\to u>0$,
$$
           \mathbb E D\longrightarrow\lambda(u-d_1\sqrt u).
$$

## What it says

The signed mean could cancel at $u=d_1^2$ if that ratio is
in range. The obstruction in (1) survives even there. It
comes from positive harmonic mass on centers whose low bits
exclude most of the contribution to $M$.

## What it does not give

The sharp equivalent in (1) compares with $H_n(0)$ at the
**same** word length. Using its limit instead would require
an additional rate estimate to deduce the same equivalent.
The result controls an average, with no uniform approximation
at each numerator. It only treats grids without poles. A pole
would require $n-i$ initial zeros, impossible for $i<k$.
Already at $i=k$, $a=2^k-1$ gives $k$ zeros followed by $k$
ones, since $-1$ is fixed under $T$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14383_common_edits_of_balanced_counts/_index|L14383]]
tests uniformity over edits of a binary block in a different
count with fixed end words.
[[theory/models_computation/tao_power_rate/L15060_gaps_between_occupied_residues/_index|L15060]]
studies gaps around an occupied label.
[[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_index|L15522 (3) and (4)]]
give the fixed-depth coefficient and its distribution in
successive limits. Here the depth moves with the word length,
and the absolute error detects a failure that the signed
average alone may miss.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for moving
and dyadic centers, sine sums, balanced counts, occupied
labels and residues, $J_i(y-3^{-l}v)$, and $d_1\sqrt{i/n}$.
The comparison concerns this corpus. No outside literature
search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. An Astra writer gave
the argument using shifted counts, walk occupations, and
projection of the occupied labels. An Astra reader independent
of that writer and the card's author checked the full dyadic
argument and suggested a finite parity split for its harmonic
part. The card's author (Astra) read the full argument and
derived (1)–(3), using that split, a direct estimate before
the first visit to one, and a separate average for the whole
grid. Only the inputs below are used without rederiving
their proofs. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_index|L15523 (1) and (5)]]
give the limit at zero and the exact residue weights used in
the finite split. Its proof gives $d_1>0$ and bounds $P-K$.
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (2) and (3)]]
at offset one bound the signed weights grouped by site and
count and give their total on visits to one.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at step one and modulus three handles translated count tests
and the odd image of an interval.
Only the lower bound at positive ratios uses
[[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059 at power zero]]
for residue labels with shifts $3^l s$, $s=1,2$.
All four inputs are used at tier 0.

## How to verify

In the [proof](_proof.md) check the exponent in the moving
shift, the grouping before averaging early errors, and the
margin between the two projection scales. The
[[theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/evidence/_index|finite checks]]
cover the shifted counts, the walk formulas, and the projected
labels. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/evidence/main.py
```

Add `--quick` for smaller ranges.

## Roadmap

Formula (2) needs no rate at the origin. To replace the
finite origin in the first line of (1) by its limit, it would
suffice to bound its error by $o(\sqrt{i/n})$ on the desired
sequences.
