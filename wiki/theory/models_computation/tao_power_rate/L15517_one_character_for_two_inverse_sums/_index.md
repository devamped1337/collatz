---
name: theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums
desc: |
  One sign, negative at three and positive at the other
  primes, attains the leading supremum of two inverse sums.
  Two finite rational evaluations distinguish extra cycles
  from escape in the limit.
tags: []
sources:
  - "Matomäki and Radziwiłł, Multiplicative functions in short intervals, Annals of Mathematics 183 (2016), Theorem 1"
id: L15517
statement: |
  Use positive shortcut T(2x)=x, T(2x+1)=3x+2, its odd return
  S and H_m(x) the shortcut duration to S^m x. Use the two
  lists and constants of L15516. Namely, odd sites with period
  <=n under S form list 2 and the rest list 1. Omit endpoint
  one, or keep it. Put kappa=ln(4/3)/2, D_2=sum d_C^2/k_C
  over cyclic components with odd period k_C (omit the
  component of one exactly when omitting that endpoint),
  D_1=sum d_C^2 over escapes, d_C the natural density among
  all starts of a component under meetings at arbitrary dates.
  For X,l>=1 possibly infinite sum over positive odd x<=X
  with all prime factors <=exp(l). Set M_n(y)=sum_(S^n x=y)1/x.
  For each unit-modulus character U of the positive rationals
  put V_n(U;y)=sum_(e=0,1) (-1)^e sum_(S^(n+e)x=y)
  U(3^e x 2^(-H_(n+e)(x)))/x. Put G_j(U)=sum_y |V_n(U;y)|^2
  on list j, chi(v)=(-1)^v_3(v), F_j(t)=G_j(v->v^(it)).
  As h=min(b,l) tends to infinity, b=min(n,ln X/(2 kappa)),
  each of sum_y M_n(y)^2 on list j, G_j(chi), sup_U G_j(U),
  sup over real t of F_j(t), and sup over integer a of
  F_j(2 pi a/ln 2) equals (D_j+o(1)) R_j(b,l) of L15516.
  Only the case l<2 kappa b assumes Matomaki and Radziwill's
  Theorem 1 in Multiplicative functions in short intervals.
  Otherwise R_j=kappa^2 b^j. Cutting inputs further at
  2^(20(n+1)) costs exponentially little in n in absolute
  value for all these quantities. At l=infinity the height
  (4/3)^n preserves both full leading terms. For D_j>0 this
  requires ln X>=(2 kappa-o(1))n. [map: positive odd return S]
status: proved
tier: 0
depends_on: [L14135, L15516]
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_proof|_proof]]: Remove a reference duration on each label. Multiplication
by three acts on the resulting vectors by a weighted
shift outside a set of density zero. The shift also
determines the sharp character bound.

[[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/evidence/_index|evidence/]]: Compute rational endpoint rows using shortcuts and odd
returns. Check the direction of the sign at three and
the equality of durations after a balanced meeting.

***

**The sign $(-1)^{v_3(x)}$ gives a finite rational test for
each of two kinds of failure of convergence.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. For odd
$x$ let $Sx$ be the odd part of $3x+1$ and
$H_m(x)=\sum_{i<m}v_2(3S^ix+1)$. Use
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|the endpoint lists and conventions of L15516]].
List two consists of odd $y$ with $S^i y=y$ for some
$1\le i\le n$. List one consists of the remaining odd sites.
Omit endpoint one by default, with the option of keeping it.

Take $n\ge1$ integral, $1\le X,\ell\le\infty$. Use all
positive odd inputs $x\le X$ with prime factors at most
$e^\ell$, including multiples of three when allowed. For a
multiplicative character $U$ of the positive rationals with
values on the unit circle put
$$
 \begin{aligned}
 M_n(y)&=\sum_{S^n x=y}\frac1x,\\
 V_n(U;y)&=\sum_{e=0}^1(-1)^e\sum_{S^{n+e}x=y}
             \frac{U(3^ex\,2^{-H_{n+e}(x)})}x,\\
 G_j(U)&=\sum_{y\in\mathcal Y_j(n)}|V_n(U;y)|^2,\qquad
 F_j(t)=G_j(U_t),\qquad U_t(v)=v^{\mathrm i t}.
 \end{aligned}
$$
Write $\chi(v)=(-1)^{v_3(v)}$. Components $C$ are defined by
meeting at possibly different dates. Use their natural
densities $d_C$ among all starts and least odd periods $k_C$
on cycles. Put
$$
 \begin{aligned}
 D_2&=\sum_{C\ {\rm cyclic}}d_C^2/k_C,\qquad
 D_1=\sum_{C\ {\rm escaping}}d_C^2,\qquad
 \kappa=\tfrac12\ln(4/3),\\
 b&=\min(n,\ln X/(2\kappa)),\qquad h=\min(b,\ell).
 \end{aligned}
$$
Include the component of one in $D_2$ exactly when keeping
endpoint one. Its other odd sites remain eligible inputs
and endpoints in either convention.

Each of the five quantities
$$
 \sum_{y\in\mathcal Y_j(n)}M_n(y)^2,\qquad
 G_j(\chi),\qquad
 \sup_U G_j(U),\qquad
 \sup_{t\in\mathbb R}F_j(t),\qquad
 \sup_{a\in\mathbb Z} F_j(2\pi a/\ln2)
$$
equals
$$
 (D_j+o(1))R_j(b,\ell)\qquad(h\to\infty).
$$
With $\rho$ the Dickman function of L15516, the factors are
$$
 R_2=\frac14\left(\int_0^{2\kappa b}\rho(t/\ell)\,dt\right)^2,
 \qquad
 R_1=\frac\kappa2\int_0^{2\kappa b}\rho(t/\ell)^2\,dt .
$$
Only $\ell<2\kappa b$ uses the short average hypothesis of
L15516. Otherwise $R_j(b,\ell)=\kappa^2 b^j$ for
each $j$. The error is additive at this scale, also when
$D_j=0$.

Imposing the further input cutoff $x\le2^{20(n+1)}$ costs
$O(e^{-c n})$ in each quantity with some absolute $c>0$.
Without a smoothness restriction, the shorter height
$X=(4/3)^n$ preserves the leading terms for $X=\infty$.
For $D_j>0$ preservation of the full leading term on list
$j$ requires $\ln X\ge(2\kappa-o(1))n$.

## What it says

For $\ell=\infty$ use either the positive evaluation or the
one at $\chi$, truncated at either stated height. These are
rational calculations. The signed evaluation before squaring
adds $\chi(x)/x$ at **both** dates. Computing the two endpoints
and testing their lists uses at most $2n+1$ odd returns per
input. Divide the resulting squares by $\kappa^2 n^j$.

With one omitted, limit zero on list two is equivalent to
absence of additional cycles. Limit zero on list one is
equivalent to absence of escape, even if additional cycles
exist. Indeed each component has positive density. Keeping
one instead, $D_2\le1$ with equality exactly when every
positive start reaches one. In fact the densities sum to one,
and the squares of two or more positive densities have sum
strictly below one.

## What it does not give

Only the truncated tests are claimed to be finite rational
calculations.
The size of the asymptotic error at the shorter cutoff is
not specified. There is no assertion that $\chi$ attains the supremum
at a finite depth, and no finite decision threshold is
obtained.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_index|L13902]] divides endpoint powers by a
return factor in shortcut time.
[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]] separates the two types of miss
by comparing windows, and [[theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass/_index|L15021]] gives
the cutoff transition for those windows.
[[theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments/_index|L14523]] and [[theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_index|L14536]]
recover related density powers. In fact the untruncated
positive calculation alone follows by summing the sources
in [[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|the proof of L14170]] at zero frequency.
Here the same character attains the leading constants for
the differences, on both lists, including the variable
height and smooth input versions.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for inverse sums,
inverse frequencies, $M_n(y)$, mass at one date, odd
levels, phase at three, consecutive odd returns, L14170,
and L15020. The comparisons concern the corpus. No outside
literature search was made.

## Standing

Recorded at tier 0. An Astra working text supplied the two
tests and the character argument. Two other Astra readers
read the text independently of its writer and the card
author. The card author read the entire argument and derived
the comparison of phases, the sharp norm bound, attainment
to leading order, and both frequency approximations. The
label and pair estimates are inputs. No independent
verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|L15516]] supplies
the two lists, the common terms and stabilized grouping,
the positive profiles, and the truncation bounds in its
proof. [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] with zero count offset
and shift one gives the balanced meeting used for $3x$.
Only the smooth profile for $\ell<2\kappa b$ uses
[[../library/matomaki_2016_multiplicative_functions_short_intervals/theorem_1|Matomäki and Radziwiłł, Theorem 1]]
through L15516, on real smooth indicators for fixed short
length before taking it to infinity. The library records
claims checked. The theorem is assumed at that scope.

## How to verify

In the [proof](_proof.md) check the direction of the label
shift, the duration difference for the second date, and
the factor $3/2$ at the sign character. The
[[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/evidence/_index|finite check]] compares rational
correction products with the signed evaluation and tests
duration alignment after balanced meetings.

## Roadmap

A vanishing normalized upper bound on a subsequence for
one of the two omitted-endpoint tests would eliminate
the corresponding kind of miss. Neither bound follows
from the character calculation.
