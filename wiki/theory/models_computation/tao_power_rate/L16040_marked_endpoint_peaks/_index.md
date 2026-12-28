---
name: theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks
desc: |
  Differences at adjacent ranks of a marked visit polynomial
  measure the total and largest escaping component weights.
  An unscaled peak measures cycles. A least miss forces a
  peak after a logarithmic time. No peak is excluded here.
tags: []
sources: []
id: L16040
statement: |
  On positive integers use shortcut T, or F differing only by
  F(1201)=1819, with odd return U. Use heads and weights w_v
  of L16020. For odd x<=2^(12n), mark visits to U^i x
  independently with site probabilities h. Let G_(n,r)(h) be
  the row by U^n x of the sum of 1/x times the probability
  that date n gives mark number r, counting from date zero.
  For n,r>=1 and 0<=h<=19/20 supported on heads at any one
  tilt in [1/16,53/256], this differs in sum norm by
  O(r^(-1/2)+exp(-cn)) from the w-weighted law from those
  heads of the site of mark r by n. For the difference
  between ranks r and r+1 with the same h the error is
  O(1/r+exp(-cn)). Here c>0 is absolute.
  At tilt a=1/16 set h(1)=1/2, h=p=1/8 on other heads,
  zero elsewhere. Put q=1-p, theta=log_2 3, C=log_2(10/3).
  For every fixed 0<s<a theta/(8(C-1+a)) and 1<=r<=sn,
  G differs in sum norm by O_(s,D)(n^(-D)) for every D>0
  from the w-weighted law of the site of mark r without a
  deadline. Write B_r for G with endpoint one deleted.
  Group paths meeting at possibly unequal dates into
  components of weight W=sum w_v, writing E for escapes,
  K for basins of other cycles with d_K heads on the cycle.
  Put j=floor(n/512), l=floor(j^(2/3)), P=p/sqrt(2 pi q),
  V=B_j-B_(j+1). Empty suprema are zero. Then
  ||B_j||_infty -> sup_K W_K/d_K and sqrt(j)||B_j||_infty
  tends to infinity if any K exists, else to P sup_E W_E.
  Also sqrt(j)||(B_j-B_(j+l))_+||_infty -> P sup_E W_E,
  sqrt(j)||V_+||_1 and sqrt(j)||V_-||_1 both tend to
  sum_E W_E/sqrt(2 pi q), and j||V_+||_infty tends to
  p sup_E W_E/(q sqrt(2 pi exp(1))).
  For a least positive miss m of one, every epsilon>0 and
  all n>=n_0(epsilon) with log_2 m <=
  (12-63(2-theta)/64-epsilon)n, sqrt(j)||B_j||_infty
  is at least an absolute positive constant divided by m.
  [map: positive shortcut T and its change at 1201]
status: proved
tier: 0
depends_on: [L16020]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/_proof|_proof]]: Cut at the first tilted head and retain the endpoint when
changing the mark rank. Bound only one sign on a periodic
tail. For a least miss use strict arrivals of controlled
duration without replacing the row by a limit.

[[theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/evidence/_index|evidence/]]: Check the strict incoming paths to an altered cycle and
the two signs in the progression estimate using geometric
waiting times modulo the period.

***

**Keeping the terminal site separates a cyclic peak from a
moving peak, even at two consecutive ranks.**

## Statement

Let $S$ be the positive shortcut $T$ halving evens and sending
odd $x$ to $(3x+1)/2$, or $F$ with just $F(1201)=1819$
in place of $T(1201)$. Let $U$ return to the odds, $x_i=U^i x$,
with the loop at one. At tilt $a$ the first minimum of
$2^{at}S^t x$ over integers $t\ge0$ is the cut. Sites cut at
date zero are heads. Use the limiting reciprocal weights $w_v$
at these heads from L16020, of sum $\kappa=\ln(4/3)/2$.

### 1. A comparison retaining the site

For integers $n,r\ge1$ and site probabilities $h$, put
$$
 G_{n,r}(h)(y)=[z^{r-1}]
 \sum_{\substack{1\le x\le2^{12n},\ x\ {\rm odd}\\ x_n=y}}
 \frac{h(y)}x\prod_{i<n}(1-h(x_i)+zh(x_i)).
$$
Mark each visit independently with its site's probability.
Let $T_r$ be the date of mark $r$, infinite if absent. Put
$$
 L_{n,r}(h)=\sum_v w_v\Pr_v(T_r\le n,\ x_{T_r}\in\cdot).
$$
The subscript $v$ starts the odd path at $v$. Uniformly for
$1/16\le a\le53/256$ and $0\le h\le19/20$ supported on its
heads, writing $R_r=G_{n,r}(h)-L_{n,r}(h)$, for some $c>0$
$$
 \|R_r\|_1\ll r^{-1/2}+e^{-cn},\qquad
 \|R_r-R_{r+1}\|_1\ll r^{-1}+e^{-cn}.                         \tag{1}
$$
Use one table for both ranks. Norms count odd sites.

### 2. Low ranks

Now fix $a=1/16$, with $h(1)=1/2$, $h=p=1/8$ at every other
head, and zero elsewhere. Use base-two logs, $q=1-p$,
$\theta=\log 3$, and $C=\log(10/3)$. For every $D>0$ and fixed
$$
      0<s<\frac{a\theta}{8(C-1+a)}
$$
uniformly for $1\le r\le sn$,
$$
 \left\|G_{n,r}(h)-\sum_v w_v\Pr_v(x_{T_r}\in\cdot)\right\|_1
      \ll_{s,D} n^{-D}.                                      \tag{2}
$$
All these marks occur almost surely. In particular the sum over
sites equals $\kappa$ up to this error, including at $s=3/200$.

### 3. Peaks and adjacent differences

Let $B_r$ be $G_{n,r}(h)$ off one. Two odd sites are in the same
component if their paths meet at any pair of dates. Write $W_D$
for the sum of $w_v$ in component $D$. Denote by $E$ the escaping
components and by $K$ those entering a cycle other than one.
Let $d_K$ count the heads on that cycle. Empty suprema mean zero.
With
$$
 j=\lfloor n/512\rfloor,\qquad l=\lfloor j^{2/3}\rfloor,\qquad
 P=\frac p{\sqrt{2\pi q}},\qquad V=B_j-B_{j+1},
$$
we have
$$
 \begin{aligned}
 \|B_j\|_\infty&\to\sup_K W_K/d_K,\\
 \sqrt j\,\|B_j\|_\infty&\to
 \begin{cases}
 +\infty &\text{if any }K\text{ exists},\\
 P\sup_E W_E &\text{otherwise},
 \end{cases}\\
 \sqrt j\,\|(B_j-B_{j+l})_+\|_\infty&\to P\sup_E W_E,\\
 \sqrt j\,\|V_\pm\|_1&\to\frac{\sum_E W_E}{\sqrt{2\pi q}},
       \qquad j\,\|V_+\|_\infty\to\frac{p\sup_E W_E}{q\sqrt{2\pi e}} .
 \end{aligned}                                                \tag{3}
$$
Here $V_\pm$ means either pointwise part, both taken nonnegative,
and $e=\exp(1)$.

If $m$ is the least positive start missing one, then for every
$\epsilon>0$ and all $n\ge n_0(\epsilon)$,
$$
 \log m\le\left(12-\frac{63}{64}(2-\theta)-\epsilon\right)n
   \quad\Longrightarrow\quad
 \sqrt j\,\|B_j\|_\infty\gg 1/m                              \tag{4}
$$
with an absolute implied constant.

## What it says

All positive starts reach one exactly when
$\liminf_n\sqrt j\,\|B_j\|_\infty=0$. Absence of escape alone
is equivalent to $\liminf_n\sqrt j\,\|V_+\|_1=0$. Each component
has positive weight by cutting from an odd successor, since every
later odd site is prime to three. The adjacent difference of the
scalar totals in (2) can be small even when positive and negative
changes occur at different sites.

## What it does not give

There is no upper bound here excluding either kind of miss.
The threshold in (4) is asymptotic. A bound for each fixed
endpoint does not control the supremum over moving endpoints.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]]
uses two windows of unmarked odd dates.
[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_index|L15482]]
detects a delayed path by positive changes in shortcut rows.
[[theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/_index|L15859]]
takes maxima over dyadic cutoffs at one odd count. Here one date
and cutoff suffice. The differences are in the rank of a random
mark, with constants for both the total and largest escaping
weights. The comparison is internal. No literature search or
claim of priority is made.

## Standing

Author-recorded proof. The statement and arguments come from
working notes on marked endpoints and tilted heads. The card
author (GPT-6) derived the row estimates, the kernel extrema,
the one-sided bounds on cycles, and the restriction to the
least miss. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
supplies the uniform strict-arrival estimates, including the
duration restriction, the lower bound on heads prime to three,
and the reciprocal tail and normalization. Its proof is not
rederived here.

## How to verify

Read the [proof](_proof.md), checking the order of subtraction
on cyclic progressions and the cutoff for the single incoming
row. The
[[theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/evidence/_index|finite checks]]
test the kernels, late cycle entry, and strict arrivals.

## Roadmap

An upper estimate $o(j^{-1/2})$ for the peak along a subsequence
for $T$ would settle convergence. The same estimate on the
positive sum of the adjacent difference would settle boundedness.
