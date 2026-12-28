---
name: theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles
desc: |
  Reversal preserves the lap determinant but can exchange
  unequal delay denominators. On a nontrivial least positive
  integer cycle one input supplies over 99.34 percent of total squared
  response. An asymptotic gap in the overlap of row and column
  energies separates positive integer cycles from a rational family.
  It does not exclude larger spreads.
tags: []
sources: []
id: L16183
statement: |
  Use T(x)=x/2 on evens and (3x+1)/2 on odds, with reduced
  numerator parity for odd denominators. On a cyclic binary
  word of length S with p>0 ones put m_i=(3^(b_i))/2,
  R=3^p/2^S, s=sqrt(R), d=2^S-3^p. Take periodic
  D_(i+1)=1+m_i D_i, E_i=1+m_i E_(i+1). Let q and q' be their
  reduced denominators. For r=(m-1)/(m+1) put
  M_m(z)=((z,-zr),(-r,1))/sqrt(1-r^2).
  (a) Reversal preserves det(I-u M_(m_(S-1))(z)...M_(m_0)(z))
  but can exchange unequal q,q'. The reduced denominator of
  sum D_i is q q'/gcd(abs(d),q q'). Let K invert the operator
  taking f to (f_i-sqrt(m_(i-1)) f_(i-1))_i. The squared norms
  of row and column i are (1+s)/(1-s) times D_i and E_i.
  (b) For R<1 let delta=-ln R, A=sqrt(sum D_i sum(1/D_i))/S.
  Let W be the squared Frobenius norm of K, B the sum of products
  of corresponding row and column norms divided by W. Then
  max_(norm f=1) norm(Kf)^2/W >= tanh(delta/4)/(delta/4) and
  exp(-delta/2)<=A B<=exp(delta/2), with Euclidean norms.
  The normalized row and column energy profiles differ.
  On each least positive integer cycle other than {1,2} the
  fraction exceeds 9934/10000 and the largest row energy exceeds
  three times the smallest. Along such cycles with S tending to
  infinity, both A and sqrt(delta sum D_i)/S have liminf at least
  C+ln(2)/72000-3/(800 ln(3))^2 > C+1/200000, C=2/(sqrt(3) ln 3),
  and limsup B<=1/(C+1/200000).
  (c) On positive rational laps of odd denominator with S tending
  to infinity and delta tending to zero, liminf A>=C. Some sequence
  of least such laps has S=ceil(p log_2 3), q=d>1, largest row
  energy below three times the smallest, A tending to C and B
  to 1/C. [map: shortcut T]
status: proved
tier: 0
depends_on: [L16182]
created: 2026-12-27T10:46:24Z
updated: 2026-12-27T10:55:41Z
---

# theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/_proof|_proof]]: Factor the cyclic Green matrix into arc products. Compute the effect
of reversal on marked denominators and compare delay profiles using
separate parity blocks on integer cycles.

[[theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/evidence/_index|evidence/]]: Compare forward and reverse ring responses, affine and edited
laps, and exact bounds for the profile separation constants.

***

**On a nontrivial least positive integer cycle one unit
input accounts for over 99.34 percent of total squared response.
The row and column energy profiles still differ.**

## Statement

The shortcut $T$ halves evens and sends odd $x$ to $(3x+1)/2$.
Use numerator parity on reduced rationals of odd denominator.
Logs are natural unless marked. On a cyclic word of length $S$
with $p>0$ ones put
$$
 m_i=3^{b_i}/2,\qquad R=3^p/2^S,\qquad
 s=\sqrt R,\qquad d=2^S-3^p .
$$
Let $D_{i+1}=1+m_iD_i$ and $E_i=1+m_iE_{i+1}$ be the periodic
solutions. Their respective reduced denominators are $q,q'$.
Use $r=(m-1)/(m+1)$ and
$$
 M_m(z)=\frac{1}{\sqrt{1-r^2}}
 \begin{pmatrix}z&-zr\\-r&1\end{pmatrix}.
$$

**(a) Reversal.** Reversal preserves the polynomial
$\det(I-uM_{m_{S-1}}(z)\cdots M_{m_0}(z))$ but can exchange
unequal $q,q'$. The reduced denominator of $\sum_i D_i$ is
$$
 \frac{qq'}{\gcd(|d|,qq')}.
$$
Let $K$ be the inverse of the cyclic operator taking $f$ to
$(f_i-\sqrt{m_{i-1}}f_{i-1})_i$. Write $u_i,v_i$ for the
Euclidean norms of row and column $i$ of $K$. Then
$$
 (u_i^2,v_i^2)=\frac{1+s}{1-s}(D_i,E_i).
$$

**(b) Response.** For $R<1$ put $\delta=-\ln R$ and
$$
 A=\frac{\sqrt{(\sum_i D_i)(\sum_i 1/D_i)}}{S},
 \qquad W=\sum_{i,j}|K_{ij}|^2,\qquad
 \mathcal B=\frac{\sum_i u_i v_i}{W}.
$$
With Euclidean norms,
$$
 \frac{\max_{\|f\|=1}\|Kf\|^2}{W}\ge
 \frac{\tanh(\delta/4)}{\delta/4},\qquad
 e^{-\delta/2}\le A\mathcal B\le e^{\delta/2}.
$$
The profiles $(u_i^2/W)_i$ and $(v_i^2/W)_i$ differ.
On any least positive integer cycle other than $\{1,2\}$,
the fraction exceeds $9934/10000$ and $\max u_i^2>3\min u_i^2$.
Along any sequence of these cycles with $S\to\infty$, put
$C_*=2/(\sqrt3\ln3)$. Then
$$
 \min\left(\liminf A,\liminf\frac{\sqrt{\delta\sum_i D_i}}S\right)
 \ge C_*+\frac{\ln2}{72000}-\frac{3}{(800\ln3)^2}
 >C_*+\frac1{200000},
 \qquad \limsup\mathcal B\le\frac1{C_*+1/200000}.
$$

**(c) Rational comparison.** Along positive rational laps of odd
denominator with $S\to\infty$ and $\delta\to0$, $\liminf A\ge C_*$.
There exists such a sequence of least laps with
$S=\lceil p\log_2 3\rceil$, $q=d>1$, and $\max u_i^2<3\min u_i^2$
for which $A\to C_*$ and $\mathcal B\to1/C_*$.

## What it says

The response fraction tests a single input. The overlap
$\mathcal B$ compares normalized output and input energies
at corresponding sites. Reversal interchanges their roles.
The word $10111001000$ gives denominators $95,19$ and delay
sum $82$. The sum alone misses both denominators.

## What it does not give

The ambiguity is which direction carries which denominator.
Reversal preserves the sign of $d$. The asymptotic gap makes
no assertion that arbitrarily long integer laps exist or that
all rational ceiling sequences attain the baseline.

## What was on file and what is new

[[theory/g0_cycles/L11663_balanced_minimum_maximum/_index|L11663]]
minimizes the largest rational label at fixed coprime totals
using the word of odd-return durations. Here all shortcut sites
enter the two energy profiles. The separation uses distinct
short parity blocks and a weighted sum over integer translates
of the logarithmic delays.

## Standing

Proved, tier 0. The source is a working argument on Green
matrices for acoustic rings. The card author derived the
trace congruence, two-arc identity, response estimate, logarithm
bound, weighted count, and rational limiting comparison. The
finite polynomial subdivision and rational log checks use
[local evidence](evidence/_index.md). A GPT-6.3 Astra reader
examined the source independently of its writer and the card
author. The card author did not independently tabulate the
interval bounds or replay the finite examples. The reading
carries no formal verification standing.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_index|L16182]]
supplies the delay law, common denominator, cost estimate,
integer contrast, and denominator of the coprime floor words.

## How to verify

In the [proof](_proof.md), check the prime powers in the trace
congruence, the wraparound in the autocorrelation integral,
and where the distinct integer representatives enter the count.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/evidence/main.py
~~~

The full checks cover the 510 nonempty words through length
eight and bound the polynomial on 6000 subintervals. The limiting assertions use the phase averages.

## Roadmap

The bounds leave integer laps with larger spread possible.
Ruling them out remains part of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
