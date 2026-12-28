---
name: theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections
desc: |
  For a zero-sum combination of affine sections, the first surviving
  power of z-1 in the polynomial of their degrees gives the leading
  squared norm after averaging. The result holds at every fixed
  order. The interpretation by marks assumes the Subspace Theorem.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L15545
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 and let J_h count odd departures
  before h. Give E(j,v), the label of x -> 3^j x+v for integers
  j>=0 and v, squared pair distances d/L with d from L14558 and
  L=L(0,1). Norms are on zero-sum combinations. Write A_j(H) for
  the mean of E(j,v) over 0<=v<3^j H and R(j,r,H) for the mean
  of E(j,3^j l+r) over 0<=l<H. For t=ln H, j=o(t), 0<=r<3^j,
  the norm of R(j,r,H)-A_j(H) is O_B(t^-B) for every B>0.
  Set gamma=1-(log_2 3)/2, kappa=gamma ln 2, C_1=sqrt(kappa/pi)/L,
  C_(k+1)=4 kappa (k-1/2) C_k. For any fixed finite zero-sum
  complex combination of R(j,r,H) with integral r, or of A_j(H),
  put P(z)=sum b_i z^j_i using its coefficients and degrees.
  If p_k(z-1)^k is its first nonzero Taylor term at 1 the squared
  norm is asymptotic to |p_k|^2 C_k t^(1/2-k). For P=0 the square
  is O_B(t^-B) for all B>0.
  Assume the finite-place rational Subspace Theorem for marks.
  For bounded real f invariant off a finite set of positive
  integers, zero on nonpositive arguments, of positive natural
  variance V, evaluate each label by f(3^j x+v). The squared
  norm equals the limit as X tends to infinity of the sum of
  squares of moduli through X divided by
  4 L V sqrt(gamma/pi) X/sqrt(log_2 X), at each fixed H.
  For fixed complex zero-mean weights a of period p=q d, q=2^h,
  d odd, average a_v f(q x+v) over 0<=v<pH or a_n f(n) over
  x<=n<x+pH. The same law holds with P the mean of a_v z^J_h(v)
  over one period. For the sliding average take both upper and
  lower limits in X, a limit for d=1 or for a single character.
  For p=q>=2 and 0<b<q let U_b be the sliding average with
  a_n=exp(-2 pi i b n/q). The ratio of the sum through X of
  U_b times the conjugate of U_(q/2) to the sum of |U_(q/2)|^2
  tends, first X then H, to -2 times the nonzero normalized
  Fourier coefficient of J_h at b with negative sign in the phase.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14558, L14562, L14665, L14667]
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/_proof|_proof]]: Split a block by parity and estimate its ternary class error
on threshold indicators. The variance of a translation block
starts the recurrence. Integrating on relative intervals and
comparing long averages with shorter ones gives each order.

[[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/evidence/_index|evidence/]]: Compare the block variance and midpoint identities with exact
fair counts. Keep the class and endpoint corrections at each
finite date.

***

**Every additional order of cancellation in the degrees divides
the leading scale of the squared norm by another factor of
$\ln H$.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ and let $J_h(x)$ count odd
departures before step $h$. Write $E(j,v)$ for the label of
$x\mapsto 3^j x+v$, for integers $j\ge0$ and $v$. Let $d$ be
the coalescence metric of
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
and $L=L(0,1)$. Thus $\|E(i,v)-E(j,w)\|_*^2$ is the distance
$d((i,v),(j,w))$ divided by $L$. For finite complex combinations
with $\sum_i b_i=0$ use
$$
 \left\|\sum_i b_i E(j_i,v_i)\right\|_*^2
   =-\frac1{2L}\sum_{i,l} b_i\overline{b_l}\,
                  d((j_i,v_i),(j_l,v_l)).
$$
Inner products are linear in the first variable. Only differences
of averages need a norm. For positive integer $H$ put
$$
 A_j(H)=\frac1{3^j H}\sum_{0\le v<3^j H} E(j,v),\qquad
 R(j,r,H)=\frac1H\sum_{0\le l<H}E(j,3^j l+r).
$$
Set $t=\ln H$, $\gamma=1-\tfrac12\log_2 3$, and
$\kappa=\gamma\ln 2$. Define
$$
 C_1=\frac{\sqrt{\kappa/\pi}}L,\qquad
 C_{k+1}=4\kappa(k-\tfrac12)C_k\quad(k\ge1).
$$

**Averages.** For $j=o(t)$ and $0\le r<3^j$,
$$
       \|R(j,r,H)-A_j(H)\|_*\ll_B t^{-B}                       \tag{1}
$$
for every $B>0$, uniformly in $r$. Take any fixed finite list of
degrees $j_i$, integral shifts $r_i$, and complex coefficients $b_i$
of sum zero. Let $Y_H$ be their combination of $R(j_i,r_i,H)$,
allowing any terms to use $A_{j_i}(H)$ instead. Put
$P(z)=\sum_i b_i z^{j_i}$. If the first nonzero term at one is
$p_k(z-1)^k$, then $k\ge1$ and
$$
        \|Y_H\|_*^2\sim |p_k|^2 C_k\,t^{1/2-k}.                 \tag{2}
$$
For $P=0$ the square is $O_B(t^{-B})$ for every $B>0$.
Constants may depend on the fixed list.

**Integer marks.** For this interpretation and its consequences
assume the finite-place rational Subspace Theorem. Let $f$ be
bounded and real, zero at nonpositive arguments, with
$f(Tx)=f(x)$ outside a finite set of positive integers. Require
positive natural variance $V$. Evaluate $E(j,v)$ at $x$ by
$f(3^j x+v)$. Write
$$
 \mathcal E_X(g)=
 \frac{\sqrt{\log_2 X}}{4 L V\sqrt{\gamma/\pi}\,X}
       \sum_{1\le x\le X}|g(x)|^2.
$$
For each fixed $H$, every zero-sum combination $Y$ of labels
has $\lim_{X\to\infty}\mathcal E_X(Y)=\|Y\|_*^2$.

**Periodic weights.** Fix $p=q d_0$ with $q=2^h$, $h\ge0$,
and $d_0$ positive odd. For complex weights $a$ of period $p$
and mean zero put
$$
 \begin{aligned}
 B_a(x)&=\frac1{pH}\sum_{0\le v<pH}a_v f(qx+v),\\
 U_a(x)&=\frac1{pH}\sum_{x\le n<x+pH}a_n f(n),\\
 P_a(z)&=\frac1p\sum_{0\le v<p}a_v z^{J_h(v)} .
 \end{aligned}
$$
The law (2), including its zero-polynomial case, holds with
$P=P_a$ for $\lim_X\mathcal E_X(B_a)$ and for both
$\liminf_X\mathcal E_X(U_a)$ and $\limsup_X\mathcal E_X(U_a)$.
The latter two limits agree at each fixed $H$ when $d_0=1$
or $a$ is a single character.

For $p=q\ge2$ write $U_b$ for $U_a$ at
$a_n=\exp(-2\pi i b n/q)$. For $0<b<q$,
$$
 \lim_{H\to\infty}\lim_{X\to\infty}
 \frac{\sum_{1\le x\le X}U_b(x)\overline{U_{q/2}(x)}}
      {\sum_{1\le x\le X}|U_{q/2}(x)|^2}
 =-2\widehat J_h(b),\qquad
 \widehat J_h(b)=\frac1q\sum_{0\le r<q}J_h(r)e^{-2\pi i b r/q}.
                                                                    \tag{3}
$$
Each such coefficient is nonzero.

## What it says

The weights $1,-2,1$ on three consecutive degrees give order
two. The leading square is $2\kappa C_1 t^{-3/2}$. A difference
of two fixed shifts at one degree has zero polynomial, even
when the sections themselves differ.

A character of non-dyadic rational frequency has zero polynomial,
by summing over each fixed binary residue. At dyadic frequencies
(3) retains the phases. With $\widehat J_h(0)=h/2$, inversion
gives $J_h(m)$ for any prescribed integer $m$. Subtraction at
successive depths gives the parity of $T^h m$.

## What it does not give

The order in (2) is fixed. The limits in the mark version are
ordered, with $X$ first. The formula gives no rate for replacing
an inner limit by a finite sum. It forces no upper bound on
$J_h(m)$ beyond the information already in those coefficients.

## What was on file and what is new

The [[research/basin_section_rigidity/kernel_geometry|geometry of affine sections]]
identifies the quadratic form for a fixed combination.
[[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/_index|L14677]]
averages the disagreements of individual pairs over a window.
Here the signed average is taken before squaring. Formula (2)
determines its size even when several powers cancel.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for coalescence metric,
affine sections, translation length, $L(0,k)$, $L_{0,k}$, forward
differences, order at one, $3^j H$, and $A_j(H)$. The comparison
also covered the sections on pairs in the paper and pending
changes. It concerns the corpus. No outside literature search
was made.

## Standing

Proved at tier 0. An Astra writer gave the order law, the
reduction of periodic weights, and the phase calculation in a
working proof. An Astra reader independent of the writer and
the card's author examined that proof. The Astra author of
this card read the whole argument and derived the [proof](_proof.md)
from the inputs below. The variance identity at order zero and
the passage from integrals to values by dividing an interval
into blocks are derived here. The reading of the working proof
did not cover these substitutions. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (a), (b), and (d)]]
give the metric, right invariance, and its expression by fair
counts.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
compares one residue with the full interval, at slope one.
[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_index|L14665 (b)]]
bounds each shift and
[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667 (d)]]
gives the mean for the variance identity.
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
gives the second moment for fixed real coefficients, only for
the mark interpretation. These inputs are taken at tier 0.
Their proofs are not rederived here.

The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
enters through L14562 only. In the formulation on p. 741 of
Corvaja and Zannier, fix $r\ge2$, a finite set $S$ of places
of $\mathbb Q$ containing infinity, $r$ independent rational
forms $L_{i,v}$ in $r$ variables at each $v\in S$, and
$\delta>0$. The nonzero integer vectors satisfying
$$
  \prod_{v\in S}\prod_{i=1}^r |L_{i,v}(x)|_v
                  \le\|x\|_\infty^{-\delta}
$$
lie in finitely many proper rational subspaces. Here
$|p|_p=p^{-1}$ and the height is the maximum absolute
coordinate. The library records **claims checked**. The proof
of the Subspace Theorem is not supplied here.

## How to verify

Check the order of the fair date and block limits, the variance
of the three ternary classes, the signs of the two boundary
intervals after integration, and the use of the absolute phase
in (3). The [[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/evidence/_index|finite checks]]
keep both the class errors and the endpoint errors.

## Roadmap

[[theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/_index|L15546]]
uses every fixed order of (2) to determine the correlation
when the degrees are separated by order $\sqrt{\ln H}$.
