---
name: theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads
desc: |
  At each odd count strict arrivals have limiting reciprocal
  weights in small odd residue classes. They normalize at
  the first tilted minimum, even after one arrow is changed.
  Incoming gaps between such minima have an exponential
  moment. The total delay to one is not bounded here.
tags: []
sources: []
id: L16020
statement: |
  On positive integers let S be shortcut T (halve evens, send
  odd x to (3x+1)/2) or F differing only at 1201, sent to 1819.
  Uniformly for 1/16<=a<=53/256 put kappa=ln(4/3)/2, J_l the
  number of odd departures before l, Lambda(x) the site at the
  first minimum over integer t>=0 of 2^(at) S^t x, H the fixed
  points of Lambda. A strict arrival at v>=1 has S^l x=v,
  S^t x>2^(a(l-t))v for 0<=t<l, allowing l=0. For nonnegative
  integers l,k sum v/x on strict arrivals of length l and count
  J_l=k to get R_l(k;v). Set E_l=R_l-P*R_(l-1) with R_(-1)=0
  and P the fair bit in the count. For each B>0 uniformly in v,
  sum_k abs(E_l(k;v))=O_B((1+l)^(-B)). Put r(v)=sum_(l,k)
  E_l(k;v), comparable to 1 on units modulo 3, zero on multiples
  of 3. For odd v let A_i(v) sum 1/x on strict odd starts
  arriving with count i and A_i(v;r,q) restrict x to r mod q.
  For some delta_B>0 uniformly in i>=0, odd v, odd
  1<=q<=2^(delta_B i), and all r, q A_i(v;r,q)=r(v)/v
  +O_B((1+i)^(-B)/v). For fixed eta>0 the part of A_i(v)
  with abs(l-2i)>eta i is O_(B,eta)((1+i)^(-B)/v).
  H consists of odd sites with sum_(v in H,v>Y) 1/v=O(Y^(-c))
  for some c>0. For v in H write w_v=r(v)/v. The sum over H
  of w_v is kappa. For every subset V of H, as real s decreases
  to zero, s sum_(Lambda(x) in V) x^(-1-s) tends to
  sum_(v in V) w_v/kappa. For v in H let z(v) be the next
  head, at positive shortcut time ell(v). It is a unit modulo 3.
  For some c'>0, sum_(v in H,z(v)=z) exp(c' ell(v))/v=O(1/z).
  For u in H let tau_u be the odd count to first visit to u,
  infinite on misses, B_j(u) the sum of 1/x over odd starts
  with tau_u=j, W_j(u)=sum_(v in H,tau_u(v)<=j) w_v.
  Then B_j(u)=sum_(v in H,tau_u(v)<=j) A_(j-tau_u(v))(v),
  and sum_(j>=0) abs(B_j(u)-W_j(u))=O(1) uniformly in u.
  The latter bound also holds for each fixed odd q when
  restricting B_j to any one starting class mod q and multiplying
  by q, with constant depending on q. The limit b of B_j(1)
  is positive and at most kappa, with kappa-b at least an absolute
  positive constant divided by the least miss if there is one.
  [map: shortcut T and its change at 1201]
status: proved
tier: 0
depends_on: [L13897]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_proof|_proof]]: Separate the starting residue on a short block. Prepending a step
then gives a fair bit up to summable errors. Sum by odd count,
average inverse words for positivity, and normalize the weights by
a Dirichlet series.

[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/evidence/_index|evidence/]]: Compare strict inverse trees with forward record minima,
test the column and normalization identities at a finite
boundary, and check head visits under both rules.

***

**The same total weight reaches the first tilted minimum for
both rules. Only the part on heads that reach one contributes
to the limiting first visits at one.**

## Statement

On positive integers take $S=T$ or $S=F$, where $T$ halves
evens and sends odd $x$ to $(3x+1)/2$. The only change for
$F$ is $F(1201)=(3\cdot1201+35)/2=1819$. A unit means a
positive integer prime to three. Let $U$ be the next odd
site from an odd site under $S$. Write $J_l$ for the number
of odd departures in $l$ shortcut steps. Take
$$
          1/16\le a\le53/256,\qquad \kappa=\tfrac12\ln(4/3).
$$
Dates and counts are nonnegative integers, with zero included
unless stated otherwise. All objects below refer to the
chosen map and tilt. The bounds are uniform in both.

### 1. Heads and first visits

Cut a path from $x$ at the first minimum of $2^{at}S^t x$
over $t\ge0$. Let $\Lambda(x)$ be that site. The cut is
the first visit to a **head**, a site $v$ with $\Lambda(v)=v$.
The set $\mathcal H$ of heads consists of odd sites and,
for some $c>0$ and all $Y\ge1$,
$$
             \sum_{v\in\mathcal H,\ v>Y}1/v\ll Y^{-c}.
$$
For $v\in\mathcal H$ let $A_i(v)$ sum $1/x$ over all positive
odd starts cut at $v$ after $i$ odd departures. There are
weights $w_v\asymp1/v$ on unit heads and $w_v=0$ on the
other heads such that for every $B>0$
$$
 A_i(v)=w_v+O_B((1+i)^{-B}/v),\qquad
 \sum_{v\in\mathcal H}w_v=\kappa .                             \tag{1}
$$
The error is uniform in $v$. For any $V\subseteq\mathcal H$
we have, summing over **all** positive starts,
$$
 \lim_{s\downarrow0}s\sum_{\Lambda(x)\in V} x^{-1-s}
           =\frac1\kappa\sum_{v\in V}w_v .                    \tag{2}
$$
Thus for any set $E$ with $x\in E\iff Sx\in E$ for all
$x\ge1$, the sum of weights on $E\cap\mathcal H$ is
independent of the tilt.

For any head $u$ let $\tau_u(x)$ be the first $j\ge0$
with $U^j x=u$ for odd $x$, infinite on a miss. Using sums
over heads $v$ and odd starts $x$, set
$$
 W_j(u)=\sum_{\tau_u(v)\le j}w_v,\qquad
 B_j(u)=\sum_{\tau_u(x)=j}1/x,\qquad
 b_u=\sum_{\tau_u(v)<\infty}w_v .
$$
There is no size cutoff. Then
$$
 \begin{aligned}
 B_j(u)&=\sum_{\tau_u(v)\le j}A_{j-\tau_u(v)}(v)
                  \longrightarrow b_u,\\
 \sum_{j\ge0}|B_j(u)-W_j(u)|&\ll1 .
 \end{aligned}                                                \tag{3}
$$
The bound is uniform in $u$. It still holds with constant
depending on fixed odd $q\ge1$ if we keep only $x\equiv r\bmod q$
in $B_j(u)$ and multiply that sum by $q$. In particular,
with $C_u=\sum_{j\ge0}(B_j(u)-W_j(u))$, for fixed $u$,
$$
 \sum_{j=0}^n B_j(u)=(n+1)\kappa-
 \sum_{v\in\mathcal H} w_v\min(n+1,\tau_u(v))+C_u+o(1).
$$
At $u=1$ write $\tau,B_j,b$ for $\tau_1,B_j(1),b_1$.
Then $0<b\le\kappa$. If a least positive start $m$ missing
one exists, $\kappa-b\gg1/m$. Thus $b=\kappa$ exactly when
every positive start reaches one.

### 2. Strict arrivals and head gaps

At any positive integer $v$ a strict arrival from $x$ at
length $l$ means
$$
     S^l x=v,\qquad S^t x>2^{a(l-t)}v\quad(0\le t<l).
$$
Use all positive starts for
$$
 R_l(k;v)=\sum_{x\ \mathrm{strict\ at}\ l,\ J_l(x)=k}v/x,
 \qquad E_l=R_l-P*R_{l-1},
$$
where $R_{-1}=0$ and $P$ puts half its mass at each of
$0,1$, acting by convolution in the count. For every $B>0$
uniformly in $v$,
$$
 \sum_k|E_l(k;v)|\ll_B(1+l)^{-B},\qquad
 r(v)=\sum_{l,k}E_l(k;v)=\lim_{l\to\infty}\sum_k R_l(k;v).
 \tag{4}
$$
We have $r(v)\asymp1$ on units and $r(v)=0$ otherwise.

For any odd $v$, let $A_i(v)$ sum $1/x$ over **odd**
strict starts at count $i$, so for heads this is the
same sum as in (1) and $w_v=r(v)/v$. Denote the part
from $x\equiv r\bmod q$ by $A_i(v;r,q)$. For every $B>0$
there is $\delta_B>0$ such that uniformly in $i,v$, odd
$1\le q\le2^{\delta_B i}$, and $r\bmod q$,
$$
       q A_i(v;r,q)=r(v)/v+O_B((1+i)^{-B}/v).                 \tag{5}
$$
For any fixed $\eta>0$ the part of $A_i(v)$ with
$|l-2i|>\eta i$ is $O_{B,\eta}((1+i)^{-B}/v)$.

For a head $v$ let $\ell(v)$ be the first positive shortcut
date at a head, $z(v)=S^{\ell(v)}v$, and $h(v)=J_{\ell(v)}(v)$.
A return to $v$ counts. We have $3\nmid z(v)$ and for some
absolute $c'>0$, uniformly in $z\in\mathcal H$,
$$
   \sum_{v\in\mathcal H,\ z(v)=z}\frac{e^{c' h(v)}}v
    \le\sum_{v\in\mathcal H,\ z(v)=z}\frac{e^{c'\ell(v)}}v
    \ll 1/z .                                                  \tag{6}
$$

## What it says

The rapid comparison (5) holds before adding any time
spent after the cut. In (3) that time is the actual delay
of the head. The sum of the errors stays bounded even
when those delays have infinite mean. Equation (6) lets
one pass from all heads to unit heads while controlling
the cost of a single gap.

## What it does not give

There is no estimate here for the total delay through
many heads or the mass of infinite delays on the ordinary
map. The class comparison is for strict arrivals. A
first visit to an arbitrary target can have a nonempty
suffix after the cut.

## Comparison

At $a=1/16$ for $T$,
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the natural law of the first minimum. Its heads are
the unit heads here.
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
gives first-visit limits with a correction mark for every
fixed odd unit target. The paper's `odd_strict_columns` and
`odd_unit_sources` in
`paper/parts/p04_backward_tree/odd_first_visits.tex`
sum by odd count and compare unit starts.
The row and class estimates for $T$ at this tilt are
related to `strict_bands_variation` and `strict_bands_residue`
in `paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
The lemma `arrival_head_rows` in
`paper/parts/p01_one_random_start/arrival_time.tex` bounds
the gap from a nonunit head by every inverse power in
reciprocal mass. Here (6) treats all incoming heads with
an exponential weight. The proof derives the normalization
directly and covers a range of tilts and the changed arrow.
These comparisons concern the recorded arguments only.
No outside priority claim is made.

## Standing

Proved, tier 0. The working arguments on first-visit
mass, marked visits, and gaps between heads supplied the
strict comparison, the unit construction, and the change
at $1201$. A separate reader (GPT-6) checked the strict
rows in the working argument independently of its writers
and the card author, using L13897, and suggested the
normalization at zero. The card author (GPT-6) read the
arguments and derived the proof here, including uniformity
in tilt, the individual classes, and the exponential
estimate in shortcut time. The reader contributed to
the argument here. No independent verification record
is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)–(2)]]
at tier 0 supplies the single-class and joint estimates on
ordinary blocks in Section 2 of the proof. The single-class
estimate suffices throughout, at modulus three for the
recurrence. No visitor density theorem is assumed.

## How to verify

In the [proof](_proof.md) check the incomplete blocks in
the selected class, the even extensions in (8), the
uniform target class in Section 5, and the signed
interchange in Section 6. The
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/evidence/_index|finite checks]]
compare strict rows, first cuts, and successor heads by
exact integer and rational arithmetic.

## Roadmap

The strict estimates and normalization are proved for
both rules. An upper bound excluding positive mass on
heads missing one would still be needed for convergence
of all ordinary orbits.
