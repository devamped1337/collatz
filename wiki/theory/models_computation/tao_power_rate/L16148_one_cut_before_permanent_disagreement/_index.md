---
name: theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement
desc: |
  Condition a growing window on failure of counted agreement.
  A single cut in the earlier odd counts is asymptotically
  uniform. Its location determines the log mass on the far
  side. For permanent disagreement the two tilted minimum
  times have an explicit joint density independent of the cut.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L16148
statement: |
  Use T(2x)=x, T(2x+1)=3x+2. Draw a uniform integer x in
  [2^b,2^(b+1)) and take the 2^L consecutive starts from x,
  with b,L integers, L tending to infinity and L=o(sqrt b).
  Use binary logs, theta=log 3, gamma=1-theta/2, H binary
  entropy, p_* in (1/2,1/theta) solving H(p_*)=theta p_*.
  For 0<=p<=p_* put z=(p-1/2)/(1-theta p),
  I(z)=(1-H(p))/(1-theta p), w=z(p_*)+1/2.
  Group by (T^s,J_s) where J_s counts odd departures
  through s steps. At infinity group by eventual agreement.
  For s/b tending to alpha in (0,infinity], including s=infinity,
  the probability of more than one class is asymptotic to
  2w L/sqrt(pi b min(alpha,1/gamma)). Given this event, order
  groups at t=ceil(L^(3/2)) by J_t then least offset. With
  probability tending to one there is a single change of s class.
  The two bordering (J_t-t/2)/L and minus log fraction outside
  the s class of x divided by L converge jointly to (V,V,I(V))
  with V uniform from -1/2 to z(p_*). The largest outside
  class gives the same exponent.
  For s=infinity the earliest times h minimizing 2^(h/16) T^h
  and their sites agree within each side with high conditional
  probability. Center times by b/gamma and divide by
  theta sqrt(b)/(2 gamma^(3/2)). In side order they tend to
  density sqrt(pi)(v-u) phi(u) phi(v) for u<v, zero elsewhere,
  phi standard normal, independently of V.
  Assume the finite-place rational Subspace Theorem at infinity,
  2,3 for labels. For fixed finite target F and countable mark f
  invariant off a fixed finite set, attach independent copies of
  the natural joint law of minimum site, first site in F (miss
  allowed) and mark, independent of times and cut. First hits
  use the side time in the limit. Actual records agree within
  sides with high conditional probability. For mark masses p_i
  the probability of variation is 2w sqrt(gamma/pi) L/sqrt(b)
  times (1-sum p_i^2+o(1)). If the coefficient is positive,
  given variation the same limits hold with the joint labels
  conditioned on unequal marks. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14131, L14135, L14401, L15498, L16096]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/_proof|_proof]]: Compare changes between neighboring counts with a change
between the two extremes. Expand a reflected transition
after a short initial portion of the surviving paths. A
delayed restart keeps the time and site errors below the
probability of disagreement.

[[theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/evidence/_index|evidence/]]: Check prefix choices and conditional pair laws on complete
octaves. Recover two records from first entry. Compare
integer walk counts with reflection at the diagonal.

***

**When a short window still has distinct classes at a late date,
a single cut in the earlier odd counts usually separates them.
The two times of the tilted minima have a joint limit on permanent
disagreement.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let $J_s$
count odd departures at dates $0,\ldots,s-1$. Classes at date
$s$ group equal pairs $Z_s=(T^s,J_s)$. At $s=\infty$ use
agreement at some finite common date. This persists once achieved.

Take positive integers $b,L$ with $L\to\infty$ and $L=o(\sqrt b)$.
Choose $x$ uniformly among the integers in $[2^b,2^{b+1})$.
Take the full window $\mathcal W=\{x,\ldots,x+2^L-1\}$.
Use binary logs, $\theta=\log 3$, $\gamma=1-\theta/2$ and
$H(p)=-p\log p-(1-p)\log(1-p)$ with $0\log0=0$. Let $p_*$
be the unique root of $H(p)=\theta p$ in $(1/2,1/\theta)$.
For $0\le p\le p_*$ put
$$
 z(p)=\frac{p-1/2}{1-\theta p},\qquad
 I(z(p))=\frac{1-H(p)}{1-\theta p},\qquad
 z_-=-1/2,\quad z_+=z(p_*),\quad w=z_+-z_- .
$$

**(a) Cut and mass.** Take deterministic dates $s$, finite or
infinite, with $s/b\to\alpha\in(0,\infty]$. Put
$a=\min(\alpha,1/\gamma)$. Let $E_s$ denote at least two
classes at date $s$. Then
$$
                  \Pr(E_s)\sim\frac{2wL}{\sqrt{\pi a b}}.          \tag{1}
$$
Order the classes at $t=\lceil L^{3/2}\rceil$ by increasing $J_t$,
breaking ties by least offset from $x$. Eventually $s>t$ and
each entry has one $s$-class. Given $E_s$, with probability
tending to one the list has exactly one change of $s$-class.
Write $V_b^-,V_b^+$ for the coordinates $(J_t-t/2)/L$
immediately before and after the change. Let $D_s$ be the
fraction of starts outside the $s$-class of $x$ and $G_s$
the largest fraction in any one such outside class. With
$K(q)=-(\log q)/L$, conditionally on $E_s$,
$$
 (V_b^-,V_b^+,K(D_s),K(G_s))
      \ \Longrightarrow\ (V,V,I(V),I(V)),\qquad
                  V\sim{\rm Unif}[z_-,z_+].                        \tag{2}
$$
Use arbitrary fixed values for undefined observations throughout.

**(b) Ordered times.** For $y\ge1$ take the earliest integer
$h=h(y)\ge0$ minimizing $2^{h/16}T^hy$ and write $\Lambda(y)=T^hy$.
Given $E_\infty$, with probability tending to one all starts
on each side of the cut have exactly the same $h,\Lambda$.
Normalize any finite date $j$ by
$$
             U_b(j)=\frac{j-b/\gamma}{\sigma_b},\qquad
             \sigma_b=\frac{\theta\sqrt b}{2\gamma^{3/2}} .
$$
Jointly with (2) for $s=\infty$, the two normalized $h$ in
left and right order converge to a pair independent of $V$
with density
$$
              \sqrt\pi (v-u)\phi(u)\phi(v)\mathbf 1_{\{u<v\}},
              \qquad \phi(u)=\frac{e^{-u^2/2}}{\sqrt{2\pi}} .       \tag{3}
$$
The limiting gap exceeds $r$ with probability $e^{-r^2/4}$
for $r\ge0$.

**(c) Sites and marks.** Assume the finite-place rational
Subspace Theorem at $\infty,2,3$. Fix a finite set $F$ of
positive integers, possibly empty. Take the first visit to $F$
from date zero, recording the site and date or a separate
miss symbol. Fix any countable-valued $f$ on the positive
integers with $f(y)=f(Ty)$ off a finite set. Let $\nu$ be the
limiting joint law of $\Lambda$, first site in $F$ including
a miss, and $f$, for a uniform positive integer through $X$
as $X\to\infty$. This law exists. Write $p_i$ for the mark
masses.

Under the conditioning in (b), the exact first-visit records and
marks also agree within each side with probability tending to one.
In the joint limit assign the sides two independent labels of law
$\nu$, independently of (2) and (3). On a hit use that side's
coordinate in (3) for the normalized first-visit date. Keep a miss
separate. Labels have the discrete topology.

Unconditionally,
$$
 \Pr(f\text{ varies on }\mathcal W)
   =2w\sqrt{\gamma/\pi}\,\frac L{\sqrt b}
               \left(1-\sum_i p_i^2+o(1)\right).                    \tag{4}
$$
If $1-\sum_i p_i^2>0$, conditioning instead on variation gives
$E_\infty$ with probability tending to one and preserves the laws
in (b) and (c), conditioning the pair of labels on unequal marks.

## What it says

For a cut to the right of zero, the small class lies to its
right. For a negative cut it lies to its left, with vanishing
conditional error away from zero. The law of the gap alone
would leave the common displacement of the two dates undetermined.
Density (3) gives their midpoint variance $1/2$ independently
of the gap.

## What it does not give

The order uses a prefix of the trajectories. The two sides
need not be intervals of offsets. The two labels may agree.
There is no conclusion that a given finite target is hit
almost surely.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index|L15498(b,c)]]
gives the separation and threshold probabilities, including
(1) and the marginal for $D_s$ under its stated inputs.
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]]
gives weights of two-block splits, the fair count gap and
permanent labels for growing families.
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
and [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412, §3]]
give the meander gap and independent Gaussian count sum in
their range of deterministic lists, which allows polynomially
many shifts. The full $2^L$ window here can exceed every fixed
power of $b$. Its bordering coordinates in the prescribed order
have a common uniform limit.
We locate the outside mass relative to that cut and obtain both
landing times jointly with it and the sites. The comparison
is confined to the named results.

## Standing

The GPT-6 card author read the working argument on a single
cut, derived the [proof](_proof.md) and checked finite examples.
This is an author record. The following inputs are used at
their stated scope.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_index|L16096(e)]]
supplies support and mass estimates before the sorting date.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failure of agreement and gives its limit at moving gaps.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
supplies the relative fair tail, the delayed comparison and
permanent disagreement. We use only the uncolored estimate
in (10) of [[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/relative|L15498, relative estimates §1]],
also derived below from these pair inputs.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the two marginal site laws and
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
the one-point time concentration.

In Sections 3–5 we use the coalescing rows and separated
scales results of `several_tracks.tex` and `shifts_and_residues.tex` in
`paper/parts/p02_two_starts`. The latter uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1) of Evertse and Ferretti]]
through `eng_separation` (a) for the low-frequency bound, with
(b) excluding fixed relations.
We assume it over $\mathbb Q$ for each fixed dimension at least
two and a fixed system of independent rational forms at each
of $\infty,2,3$. The library checked the printed statement.
Its proof is an input to (c) only.

## How to verify

Check the neighboring corrections and the conditioning on rare
events in Sections 1–2 of the [proof](_proof.md). In §3 check which
errors multiply survival to the intermediate time. In Sections 4–5
check the delayed observation, the sparse set of stopping sites
and the centered contribution of the entire prefix. Run both
modes of the [finite checks](evidence/_index.md).

## Roadmap

The joint laws are proved under the stated inputs. The variation
formula leaves the order below $L/\sqrt b$ open when the mark
has a single atom of full natural mass.
