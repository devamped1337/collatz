---
name: theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses
desc: |
  One term per odd site in a growing band suffices to recover
  the largest completed-height masses of escaping components,
  or their total. The terms may all come from one binary loss.
  The bound that would rule out escape is missing.
tags: []
sources: []
id: L15860
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, J_p counting odd departures
  before p, Z_p(x)=2^p T^p(x)/3^J_p(x), Q=lim Z_p, c=ln(4/3)/2,
  theta=log_2 3. Group starts by meeting at possibly unequal dates.
  For each component E of paths tending to infinity, the limit
  kappa_E=lim_(X->infinity) #{x in E:Q(x)<=X}/X
  exists and is positive. The sum over E equals the corresponding
  limit on all starts. Order the masses decreasingly with zero
  padding. Fix epsilon>0, delta,xi>=0, beta=79/19 and
  beta(epsilon+xi)+(beta+1)delta<nu<=1. For each large integer N
  take d>=0 integral, 2^d<=N^delta, a any power of three modulo
  2^d, and an interval I in [0,1/3) of length >=b N^(-xi)
  with b>0 fixed. For every odd y in [N^epsilon,2 N^epsilon)
  choose one integer pair j,m with m>=1, 3^j=a mod 2^d,
  3^j/2^m in y+I. Use either N<=j<=N+N^nu and p=2j, or
  nu<=1/2, N-N^nu<=j<=N and p=2N. Such pairs always exist
  eventually. In place of the strict lower bound on nu one may
  use epsilon<1/2, epsilon+xi+2delta<nu on the sequence
  N=ceil(q^(1/s)) for fixed epsilon+xi+delta<s<nu-delta
  and odd convergent denominators q of theta tending to infinity,
  retaining all other restrictions and conclusions.
  Exclude y returning to y within p positive steps and put
  U_y=2^(m-p) #{x>=1:T^p x=y,J_p(x)=j}. Alternatively keep all
  y and count only first visits at p, testing from date zero.
  For each fixed positive integer k or k=infinity maximize the
  sum of U_y 2^p/binom(p,j) over at most k allowed sites with
  pairwise disjoint forward segments from date zero through 4N.
  The limit equals c times the sum of the first k masses, also
  for greedy selection by decreasing weight. The reciprocal
  binomial probability may be replaced by sqrt(pi j) when p=2j
  or sqrt(pi N) in the single-date case with nu<1/2.
  No orbit escapes iff max_y U_y=o(N^(-1/2)) over the allowed
  sites along some common unbounded subsequence in the given
  regime. Empty extrema and sums are zero. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14316, L14700]
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/_proof|_proof]]: Express each first-visit count as a binomial convolution.
Sum the errors over disjoint sites before removing a cutoff
on the starting values. Each remaining escaping component
can contribute at only one selected site.

[[theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/evidence/_index|evidence/]]: Compare first visits with the signed convolution, including
the least-return correction. Match forward binary crossings
with inverse counts at central and displaced odd counts.

***

**One binary loss suffices to recover the ordered masses of
escaping components. Take one term per odd site in a growing
band and sum over sites with disjoint forward segments.**

## Statement

On positive integers use $T(2u)=u$, $T(2u+1)=3u+2$. Write
$J_p(x)$ for the number of odd departures before date $p$ and put
$$
 Z_p(x)=2^p3^{-J_p(x)}T^p x,\qquad Q(x)=\lim_p Z_p(x),\qquad
 c=\tfrac12\ln(4/3),\qquad \theta=\log_2 3.
$$
Allow $Q=\infty$. Two starts belong to the same component if
their paths meet at possibly unequal dates. A component escapes
if its paths tend to infinity. For each escaping component $E$
we have
$$
 \kappa_E=\lim_{X\to\infty}\frac{\#\{x\in E:Q(x)\le X\}}X>0,
 \qquad
 \kappa=\lim_{X\to\infty}\frac{\#\{x\ge1:Q(x)\le X\}}X
       =\sum_E\kappa_E.                                        \tag{1}
$$
Write $\kappa_{(1)},\kappa_{(2)},\ldots$ for the masses in
decreasing order, appending zeros as needed.

### The choices at each site

Fix $\epsilon>0$, $\delta,\xi\ge0$, $\beta=79/19$, and
$$
              \beta(\epsilon+\xi)+(\beta+1)\delta<\nu\le1.     \tag{2}
$$
For each large integer $N$ put $Y=N^\epsilon$. Take any integer
$d\ge0$ with $2^d\le N^\delta$, any residue $a$ attained by
a power of three modulo $2^d$, and any interval
$I\subset[0,1/3)$ of length at least $bN^{-\xi}$ with a fixed
$b>0$. For each odd integer $Y\le y<2Y$ select one pair of
integers $j=j_y$, $m=m_y$ satisfying
$$
  m\ge1,\qquad 3^j\equiv a\pmod{2^d},\qquad
  t_y=3^j/2^m\in y+I.                                         \tag{3}
$$
Use one of the following conventions throughout, with $p=p_y$.
For each convention such a pair exists at every site for all
sufficiently large $N$.

* **Varying dates.** Take $N\le j\le N+N^\nu$ and $p=2j$.
* **One date.** Require $\nu\le1/2$. Take $N-N^\nu\le j\le N$
  and $p=2N$.

**A subsequence.** Instead of (2) one may use
$$
        \epsilon<1/2,\qquad \epsilon+\xi+2\delta<\nu\le1,     \tag{4}
$$
still requiring $\nu\le1/2$ for one date. Fix
$\epsilon+\xi+\delta<s<\nu-\delta$ and use only
$N=\lceil q^{1/s}\rceil$ along odd convergent denominators
$q\to\infty$ of $\theta$. Existence and all the limits below
hold on this sequence.

### The weights and the limit

Exclude $y$ if $T^i y=y$ for some $1\le i\le p$. Put
$$
 \begin{aligned}
 b_p(j)&=2^{-p}\binom pj,\\
 U_y&=2^{m-p}\#\{x\ge1:T^p x=y,\ J_p(x)=j\},\qquad
 A_N(y)=U_y/b_p(j).
 \end{aligned}                                                \tag{5}
$$
Alternatively keep every site and count only starts whose
**first** visit to $y$ occurs at $p$, testing from date zero.
In either version call a set $S$ of allowed sites disjoint if
the sets $\{T^i y:0\le i\le4N\}$ for $y\in S$ are pairwise
disjoint. Use zero for empty sums and maxima. For each fixed
positive integer $k$ and for $k=\infty$,
$$
 \boxed{\displaystyle
 \lim_{N\to\infty}\max_{\substack{S\ \mathrm{disjoint}\\|S|\le k}}
                  \sum_{y\in S} A_N(y)
                    = c\sum_{i\le k}\kappa_{(i)}.}             \tag{6}
$$
The same limit holds if one scans the sites in decreasing
weight, breaking ties arbitrarily, and takes each that remains
disjoint until $k$ are taken or the list ends. In both rules
one may replace $1/b_p(j)$ by $\sqrt{\pi j}$ for varying dates
or $\sqrt{\pi N}$ for one date with $\nu<1/2$. At $\nu=1/2$
for one date keep the exact factor.

For any of the allowed choices, absence of escape is equivalent
to $\max_y U_y=o(N^{-1/2})$ along some unbounded subsequence of
the indicated $N$. This maximum is over all allowed sites at
each $N$, with no disjointness test.

## What it says

Define the binary loss at phase zero by
$$
 L_p(0)=\sum_{x\ge1}\sum_{h\in\mathbb Z}
         2^{-h}[Z_p(x)\le2^h<Z_{p+1}(x)] .
$$
For the exclusion rule, $U_y$ is precisely the term grouped by
endpoint $y$, count $j$, and power $h=p-m$. With first visits
it can be part of that term. The one-date convention uses just
$L_{2N}(0)$. The counts in (5) then come from integers through
$2^{2N}$ and can be chosen even with prescribed low bits of
$3^j$. For example $(\epsilon,\delta,\xi,\nu)=(.07,.02,.02,1/2)$
works at one date, and $(.10,.05,.05,.90)$ works at varying dates.
At $k=\infty$ the limit divided by $\ln2$ is
$(1-\theta/2)\kappa$ by (1).

## What it does not give

The bound $\max_y U_y=o(N^{-1/2})$ is unproved here. The
selection result gives neither convergence of the full loss
at phase zero nor an exclusion of extra cycles. The greedy
assertion concerns the limit only.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_index|L15433]]
shifts both indices along a specified orbit.
[[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/_index|L15553]]
recovers the product mean along an escaping orbit by summing
first visits over counts.
[[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/_index|L15575]]
uses powers and signed sums of ternary rows. Here each site uses
one nonnegative count at a binary crossing. The error estimate
is summed over disjoint sites, so even the unrestricted sum in
(6) is recovered without specifying any escaping orbit.

**The search behind "new".** On 2026-12-27 the ledger, theory,
research, and library cards were searched for binary losses and
thresholds, completed heights, component masses, disjoint orbit
segments, and shifting both indices. This is a comparison within
the corpus. No external literature search was made.

## Standing

Proved, tier 0. The statement and argument come from working
notes on sampling the binary loss. The card author (GPT-6)
derived the component identity, the two counts of admissible
powers, the first-visit recurrence, and the joint error and limit
arguments. A second reader (GPT-6), independent of the writer
and the card author, read the source argument, this statement,
the proof, and the evidence. The reader checked the return
correction and the two parameter ranges and ran both evidence
modes. No verification record is filed.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
bounds the imbalance modulo three on groups with the same
endpoint and count.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
gives the weak product law on escaping components and their
union, and positive mass near one on each such component.
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700 (a)]]
bounds the rotation error from below in the all-$N$ range.
These statements are used as inputs. Their proofs are not
rederived here.

## How to verify

Read the [proof](_proof.md), in particular the single subtraction
at the least return, the sum of absolute errors over sites, and
the sign of the displacement at one date. The
[[theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/evidence/_index|finite checks]]
compare first visits with the signed recurrence and test the
identification of the binary terms.

## Roadmap

To rule out escape it would suffice to bound the individual
terms uniformly over the band on one common subsequence. A
bound for each fixed site would miss the growing band.
