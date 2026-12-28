---
name: theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal
desc: |
  A distribution on the terminal of a decreasing map holds in
  first norm at every subexponential cutoff. Each nonperiodic
  root has a uniform local estimate. A log average removes the
  phase. Two ranges of odd terminals separate additional cycles
  from escape without deciding whether either exists.
tags: []
sources: []
id: L15634
statement: |
  On positive integers let T(2u)=u, T(2u+1)=3u+2. P fixes odd
  x and takes even x to (3x+2^(v_2(x)))/4. Write p(x) for its
  eventual fixed point, F(v)=p(2v) on fixed points. Components C
  of T are defined by paths meeting at possibly unequal dates.
  Let d_C be their natural densities. Choose a representative
  o_C in each, using the least odd cycle site when periodic.
  Use binary logs except ln. Put d=log(4/3), B=log X, N=2B/d,
  f(u)=sqrt(2/pi) u exp(-u^2/2) for u>=0, c=sqrt(2/pi) and
  r_C(j)=p(2^j o_C) for integers j>=0. In the component of one
  and on escape use the product q and unnormalized component
  law mu_C of L14316. Put Q(x)=x/q(x) and
  Psi_C(s)=4 ln(4/3) integral 2^(-{s-log(Q(o_C)q)}_d) dmu_C(q)
  with {t}_d=t-d floor(t/d). On every additional cycle component
  take Psi_C constant d_C. Each coefficient is continuous and
  d-periodic of mean d_C. For X tending to infinity and any
  Y>=1 with log Y=o(B), on terminals through Y the counts
  A_v(X)=#(x<=X:p(x)=v) times sqrt(N)/X differ in l1 by o(1)
  from the sum over C,j at r_C(j) of
  f(j/sqrt(N)) Psi_C(B-j)/sqrt(N). Averaging the counts
  sqrt(N) A_v(2^b)/2^b in b over [B,B+d] replaces Psi_C by
  d_C. In the component of one and on escape the lists are
  injective. Uniformly there N A_(r_C(j))(X)/X equals
  f(j/sqrt(N)) Psi_C(B-j)+o(1). On all other nonperiodic
  points of F this normalized count is uniformly o(1).
  Each extra cycle of length P_C with q_C odd sites contributes
  ell_C=2q_C-P_C>0 periodic points of F, its recurring list
  sites, each of limiting sqrt(N)/X mass c d_C/ell_C. These
  exhaust the periodic points. For Y=2^(N^(2/3)), with or
  without averaging, the total scaled mass tends to c. The
  masses on powers of two, odd v in (1,N^alpha] and odd v above
  N^alpha through Y tend respectively to c times the density
  of visits to one, of other periodic basins and of escape,
  for each fixed 0<alpha<1/2. [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13778, L13856, L14316]
created: 2026-12-26T23:00:50Z
updated: 2026-12-26T23:00:50Z
---

# theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/_proof|_proof]]: Transfer one terminal and then the total separately to a walk
killed at minus one. Its last steps give an overshoot factor.
A product on each component fixes the phase of a moving record.

[[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/evidence/_index|evidence/]]: Compare exact records and products against direct descent.
Count live first stops by forward paths and by reversed
suffixes, retaining ties at the size cutoff.

***

**The odd terminal values in two finite ranges recover the
densities of escape and of additional cycles separately.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Let $P$ fix odd $x$ and take even $x$ to
$(3x+2^{v_2(x)})/4$. Let $p(x)$ be its eventual fixed
point, or terminal, and $F(v)=p(2v)$ on terminals. Put
$A_v(X)=\#\{x\le X:p(x)=v\}$. Group starts into components
$C$ when their $T$ paths meet at possibly unequal dates.
Write $d_C$ for the natural density of $C$. Fix one
representative $o_C$ in each, choosing the least odd cycle
site for periodic components. Use binary logs except $\ln$.
Put
$$
 \begin{aligned}
 B&=\log X,\qquad d=\log(4/3),\qquad N=2B/d,\qquad c_0=\sqrt{2/\pi},\\
 f(u)&=c_0u e^{-u^2/2}\quad(u\ge0),\qquad
 r_C(j)=p(2^j o_C)\quad(j=0,1,\ldots).
 \end{aligned}
$$

In the component of one and on escape let $q(x)$ be the
product of $3u/(3u+1)$ over odd departure sites on the path
from $x$ before its first visit to one or forever on escape.
Let $\mu_C$ be the weak limit of the sum of atoms at $q(x)$
for $x\le X$ in $C$ divided by $X$, of mass $d_C$. Define
$Q(x)=x/q(x)$ and $\{s\}_d=s-d\lfloor s/d\rfloor$. Use
$$
 \Psi_C(s)=4\ln(4/3)\int
      2^{-\{s-\log(Q(o_C)q)\}_d}\,d\mu_C(q).
$$
The integral is over $q>0$ of full measure. On extra cycle
components set $\Psi_C=d_C$. Each coefficient is continuous,
$d$-periodic, of mean $d_C$, and lies between
$3\ln(4/3)d_C$ and $4\ln(4/3)d_C$.

For every $Y\ge1$ with $\log Y=o(B)$, as $X\to\infty$,
$$
 \sum_{v\le Y}\left|
 \frac{\sqrt N}{X}A_v(X)-
 \sum_{C,j:\ r_C(j)=v}\frac{f(j/\sqrt N)}{\sqrt N}\Psi_C(B-j)
                    \right|\longrightarrow0.                  \tag{1}
$$
The sum is over terminals. Replacing the first term by
$$
          \frac{\sqrt N}{d}\int_B^{B+d}2^{-b}A_v(2^b)\,db
$$
gives (1) with $\Psi_C$ replaced by $d_C$.

In the component of one and on escape the lists are injective.
Uniformly on them, without any terminal cutoff,
$$
       \frac{N}{X}A_{r_C(j)}(X)
             =f(j/\sqrt N)\Psi_C(B-j)+o(1).                   \tag{2}
$$
At other nonperiodic points of $F$ the left side with that
terminal is uniformly $o(1)$. A cycle other than that of one,
with length $P_C$ and $q_C$ odd sites, has $\ell_C=2q_C-P_C>0$
recurring list sites forming an $F$ cycle. These sets exhaust
the periodic points of $F$. Each such site has limiting
$\sqrt N A_v(X)/X$ equal to $c_0d_C/\ell_C$.

For $Y=2^{N^{2/3}}$ the total scaled mass tends to $c_0$.
For any fixed $0<\alpha<1/2$, the parts on powers of two,
odd terminals in $(1,N^\alpha]$ and odd terminals in
$(N^\alpha,Y]$ tend respectively to $c_0$ times the
density of visits to one, of additional periodic basins
and of escape. This holds with and without the average.

## What it says

The moving-site estimate (2) resolves the order $X/N$ of
individual counts. The first-norm estimate also controls
the mass on arbitrary moving subsets below the cutoff.
At the log average the record lists alone suffice once the
component densities are given.

## What it does not give

No estimate here proves that the limiting mass on either
odd range vanishes. The first-norm assertion requires a
subexponential cutoff in $B$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
identifies the mean exponent at the terminal.
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857]]
gives the reciprocal mass of a prescribed power of two.
[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]]
fixes the duration and height of a parity word. Here ordinary
counts resolve individual terminal sites including odd ones.
The different record sites in
[[theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/_index|L14718]]
use a tilted size constraint.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library cards were searched for
decreasing map, terminal valuation, terminal exponent,
record sites and roots, $p(2^j o)$, odd excess and maximum,
$M_t$ with $D_t$, weak ballot and Dyck words. The
comparison concerns the corpus. No outside search was made.

## Standing

Proved, tier 0. Codex (GPT-6) working arguments gave the
averaged law and the phase coefficients. The Codex (GPT-6)
card author read the source arguments and derived the
distribution here using a direct uniform comparison at one
root. A separate Codex (GPT-6) reader, independent of the
source writers and card author, checked those arguments
and the proof here, including the phase, both transfer
bounds and the first-norm exhaustion. This uses no local
arrival estimate at a marked tilted minimum. No independent
verification record is filed.

**Dependency roles.** All inputs are tier 0.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives tightness of the tilted minima and the positive
component densities.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
removes one residue weight with the endpoint and barrier
retained.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
gives weak convergence and absence of atoms for the product
law. The author checked these inputs at the scopes used
without deriving their underlying estimates.

## How to verify

In the [proof](_proof.md) check the two different choices of
stopping level in (2), the parity factor in (5), the unique
height in (9) and the cutoff boundary in (8).
The [[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/evidence/_index|finite checks]]
compare records with direct descent and count first stops
in both directions.

## Roadmap

The terminal estimates give
[[theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/_index|a test using only the shape of the finite forest]].
The missing bound for escape is a vanishing upper estimate
for the large odd part of (1).
