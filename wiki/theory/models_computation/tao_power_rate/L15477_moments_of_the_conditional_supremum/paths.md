---
name: theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/paths
desc: |
  The entropy of the Fourier paths pays for phase energy
  after charging the total deficit on disjoint marked
  intervals. The chosen list costs an arbitrarily small
  fraction of the label divergence to describe.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/paths

***

For [[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_index|L15477]].
This page uses intermediate results in
`paper/parts/p04_backward_tree/prescribed_histories.tex`, the manuscript
proof of [[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
with the changes in `ph_chosen_sets` for
[[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]].
The square moment conclusion alone does not give the estimates
below. Logs and entropies are in nats unless another base is shown.

## 1. Lifts and weights

Take a single word family with $\mathbb E_\Pi\ln R_D<0$.
Allow $\Pi$ to vary in a compact family as on the card.
Set $P=2^t$ and $a(D)=t-r_D\log_2 3$. Since $N_D\le2^t$,
the mean of $a$ has a uniform positive lower bound $a_0$.
Use constants $0<\epsilon<1$ and $\beta>0$ such that

$$
 d(D)=-\ln\left(3^{r_D}((1-\epsilon)/N_D+\epsilon)\right),
 \qquad \sup_\Pi\mathbb E_\Pi e^{-\beta d}<1.                       \tag{1}
$$

Such constants exist by differentiation at zero on this finite
alphabet, then continuity in $\epsilon$. When a specified power
of $R_D$ already has mean strictly below one uniformly, one
can choose $\beta$ slightly larger than that power.

Let $e$ be the least ternary valuation of a nonzero difference of
two numerators $C(w)$ within one label, minimized over all labels.
Some label has more than one word. The numerator distinguishes
words at fixed count since its valuation at two gives $t$ minus
the last one position, after which one can subtract and repeat.
Subtract a fixed numerator at each label and divide by $3^e$
to get digits $C'_D(w)$. At fixed labels the original offset
is a translation of $3^e$ times the new offset. Fix a label
$D_*$ with a pair of new digits differing by $M$ prime to three.

On the circle set

$$
 w_D(y)=\left|\frac1{N_D}\sum_w e^{2\pi i C'_D(w)y}\right|^2,
 \quad v_D=(1-\epsilon)w_D+\epsilon,\quad c_D=-\ln v_D.
$$

The two ordered terms of that pair give
$1-w_{D_*}(y)\ge16\|My\|^2/N_{D_*}^2$ with distance to the
nearest integer. Since $v_D-w_D=\epsilon(1-w_D)$ and $v_D\le1$,
for some $\eta>0$

$$
 w_D(y)\le v_D(y)\exp(-\eta\mathbf1_{D=D_*}\|My\|^2).
$$

Write $n$ labels **in reverse order** as $D_0,\ldots,D_{n-1}$.
Use paths and a sum including the zero path,

$$
 \begin{gathered}
 y_0=0,\qquad 3^{r_{D_i}}y_{i+1}=P y_i\pmod1,\qquad
 x_i=My_i\bmod1\quad\text{in }[-1/2,1/2),\\
 e_i=3^{r_{D_i}}x_{i+1}-P x_i\in\mathbb Z,\\
 Z_n=\sum_{\rm paths}\exp\left(-\sum_{i<n}
    (c_{D_i}(y_{i+1})+\eta\mathbf1_{D_i=D_*}|x_{i+1}|^2)\right).
 \end{gathered}
$$

Given $y_i,D_i$, the carry $e_i$ distinguishes the lifts since
$3\nmid M$. For the rescaled offset the sum of squared Fourier
coefficients through order $3^{\sum r_{D_i}}$ is bounded by $Z_n$.
Indeed for a character $h/3^u$ in this range, word $j$ in the
original order, numbered from one, sees the phase
$h3^{s}P^{-j}/3^u$, where $s$ counts ones before the word and
the inverse is taken modulo $3^u$. The phase after the last
word would be zero. Reversing gives exactly the displayed
recursion with factor $w_{D_i}(y_{i+1})$ in the squared modulus.
The final lift recovers the character as $P y_n$, and the
number of paths equals the number of characters.

## 2. Intervals and their description

Use the marks of `ph_count_marks` on the reversed sequence,
extending the labels independently with law $\Pi$ on each side.
For each sufficiently large dyadic $m$, mark as in that lemma,
using $d$ in (1) and the terminal boundary $n$. A length-$m$
interval $J$ is eligible if its deficit
$w(J)=-\sum_{i\in J}d(D_i)$ is positive and its start is within
$m$ of a mark for that length. Only the length must be dyadic.

Fix a large dyadic cutoff $s$. Let $W_s$ be the largest sum of
deficits on disjoint eligible intervals of lengths at least $s$
contained in $[0,n)$. The empty list costs zero. Choose a
maximizing list $\mathcal L$ deterministically using the
extended labels, and let $T$ be its total length. Write $K$ for
the divergence of a changed label law from $\Pi^n$. Keep the
independent extensions, which do not change $K$.

For any $0<\beta'<\beta$ and $\zeta>0$, taking $s$ large gives

$$
 \mathbb E W_s\le (K+O(1))/\beta',\quad
 \mathbb E T\ll K+1,\quad
 H(\mathcal L)\le\zeta K+O(1).                                    \tag{2}
$$

Here and below expectations without subscript use the changed
law. The first estimate follows from the exponential moment in
`ph_count_marks`. We spell out the description estimate to
track the coefficient in the last inequality.

Use the forest in the proof of that lemma. Its leaves are the
chosen intervals. At each length $m$ and stage $j$, put
$A_0=c'm$, $A_{j+1}=A_j^{5/4}$, and let $n_{mj}$ be the number
of selected centers. The lemma uses a small $c'>0$ and gives
disjoint membership windows at each fixed $(m,j)$, each with
membership probability at most $e^{-A_j}$ under the reference
law. Its construction uses bounded increments, positive drift
and exponential rarity of a deficit. All hold uniformly by
(1) and $a_0>0$. For each fixed description its probability
is bounded by $e^{-V}$ with

$$
 V=\max\left(\beta\sum_{J\in\mathcal L}\lfloor w(J)\rfloor+c_1T,\ \sup_{m,j} A_j n_{mj}\right),
 \qquad c_1=-\ln\sup_\Pi\mathbb E_\Pi e^{-\beta d}>0,
$$

where the description includes the integer parts of the deficits.
The leaf bound follows by (1) and independence on disjoint intervals,
and the other bounds follow separately at each fixed length
and stage. The maximum needs no independence across stages.
For $s\ge2\beta/c_1$ this still gives $V\ge\beta W_s+c_1T/2$.

Describe a forest by traversing its trees with end symbols,
using the known position $n$ and the integer fields in
`ph_count_marks`. The resulting prefix code in nats has length

$$
 O(1)+O\left(\sum_{m,j} A_j^{1/3} n_{mj}
              +\sum_{J\in\mathcal L}|J|^{1/3}\right)
 \le O(1)+\xi V
$$

for arbitrarily small $\xi>0$ on increasing $s$. In fact
$\sum_{m\ge s,j} A_j^{-2/3}=o_s(1)$ over dyadic $m$ and the leaf
sum is at most $s^{-2/3}T$. Use a fixed choice among witnesses
of shortest description. For $v\le V<v+1$ there are at most
$\exp(O(1)+\xi(v+1))$ descriptions. Hence
$\mathbb E_\Pi e^{V/2}\ll1$ for $\xi<1/4$. By the relative
entropy inequality $\mathbb E V\le2K+O(1)$. The expected code
length bounds the entropy of the list. Take $2\xi\le\zeta$.
Taking also $\xi<1-\beta'/\beta$ recovers the first bound in
(2) by summing the moment of $e^{\beta' W_s}$.

## 3. A charge for marked intervals

For any joint law of the finite labels and paths, write $S$ for
the entropy of all carries given all labels. The marginal label
divergence is $K$ as before. Put

$$
 B=\mathbb E\sum_{i<n}|x_{i+1}|^2,\quad
 B_*=\mathbb E\sum_{i<n}\mathbf1_{D_i=D_*}|x_{i+1}|^2,\quad
 C=\mathbb E\sum_{i<n}c_{D_i}(y_{i+1}).
$$

For each fixed $\tau>0$ and sufficiently large fixed cutoff $s$
there are $C_s<\infty$ and $\delta>0$ such that

$$
       S-C-\eta B_*-\tau K-\mathbb E W_s\le C_s-\delta B          \tag{3}
$$

uniformly in $\Pi$, the length, and the joint law. The argument
modifies `ph_entropy_accounts` and `ph_cost_components`.
It does not require (1) at exponent $1/\tau$.

Suppose (3) fails. Choose laws with the left side greater than
$j-B/j$ as $j\to\infty$. In the order revealing each label then
its carry let $K'$ be the sum of expected one-step divergences
of predicted labels from $\Pi$, and $S'$ the corresponding sum
of carry entropies. By the chain rule,

$$
 S-K=S'-K',\quad K\le K',\quad
 K'\le \max(1,1/\tau)(S'+B/j).
$$

The last inequality uses $S-\tau K>-B/j$. The expected number
of nonzero carries is $O_t(B)$ since each has an adjacent phase
of absolute value at least $1/(P+3^t)$. By `ph_zero_carries`,

$$
 S'\le O_X(1+B)+o_{X\to\infty}(1)(1+B+K').
$$

Indeed outside its small inputs and the last $X$ dates the
present projection has magnitude at least $1/(4P^X)$ and the
carry alphabet is bounded. Fix $X$ large to absorb $K'$.
Thus $S'+K'=O(1+B)$ and $B\to\infty$. Also
$C+\mathbb E W_s=O(B)$. Pass to a subsequence on which $\Pi$
converges inside the compact family and all normalized totals
converge. Write $\vartheta,k,w$ for the limits of $B_*/B$,
$K/B$, and $\mathbb E W_s/B$.

**Occupation limits.** Use `ph_limit_costs` with the labels
of `ph_chosen_sets`. In its notation $\Lambda$ is the invariant
limit of sums of the $n$ translated path laws divided by $B$,
on the complement of paths with identically zero projection.
The finite measure $\rho$ is the corresponding limit weighted
at each date by minus the log probability of the observed carry
given all labels and past carries. Write $\mathcal E$ for labels
and marks, $h$ for the conditional entropy of the next lift
given $\mathcal E$ and lifts through the current one, and $K_0$
for divergence of the current label law from the limiting reference
law given only past labels and lifts through the current one.
We obtain

$$
 \begin{aligned}
 \rho(\Omega)&\ge\int_{x_0\ne0}c_{D_0}(y_1)\,d\Lambda
              +\eta\vartheta+\tau k+w,\\
 \rho_{\mathcal E}&\le(\mathbf1_{x_0\ne0}h\Lambda)_{\mathcal E},
 & \int_{x_0\ne0}K_0\,d\Lambda&<\infty .
 \end{aligned}                                                      \tag{4}
$$

To check this use of the manuscript, its $K_D$ is $K$ here,
its sequential $K$ is $K'$ here, and its $K_r$ vanishes. Only
the lower bound on $S$ changes. Dividing the failed inequality
by $B$ loses at most $1/j$ and gives the first line after
restricting the cost by compact cutoffs. The small-input
bound keeps $\rho$ on $x_0\ne0$. The other two bounds use
the same finite partitions there, coarsening the conditioning
of entropy and divergence before taking limits. The marks
use only labels and the fixed final boundary. The exterior
labels are independent of both the finite labels and the path.

For uniformity, the estimates at small inputs use the common
drift bound $a_0$ in the growth tests, the bounded increments,
and the fixed finite carry alphabet. The many-carries argument
there uses the rational Subspace Theorem with a fixed number
of coordinates for each fixed number of subintervals. The
coordinate forms at two and three and the replacement of one
coordinate by the sum at infinity have an exponent bounded
away from zero at fixed $a_0,t$. No common bound in growing
dimension is required. In (4), replacing $\Pi$ by its limit
in a **one-step** divergence changes it by at most
$\max_D|\ln(\Pi(D)/\Pi_{\lim}(D))|=o(1)$ on each history.
The restricted measures have bounded mass away from zero.
This argument never replaces a product of growing length.

**Finite mean components.** The first assertion of
`ph_count_marks` and the argument before `ph_cost_components`
give a full-$\rho$ invariant event $\mathcal A$ of labels and
marks. On this event, if the forward average $\bar d$ exists
and is negative then a fixed translate of zero is marked at all
sufficiently large lengths of some common dyadic subsequence.
Indeed the $\rho$-mass of unmarked starts with a deficit tends
to zero by that argument, so choose a summable subsequence.
It uses no bound on total deficits.

For each fixed dyadic $m\ge s$ put

$$
 G_m=\mathbf1_{\{\text{a mark of length }m\text{ within }m\}}
        \left(-\frac1m\sum_{i=0}^{m-1}d(D_i)\right)_+ .
$$

On finite paths, sum over the $n$ translated starts. Each of
the $m$ residue classes of internal starts gives disjoint
eligible intervals for its nonzero terms, so contributes at
most $W_s/m$. The other starts cost $O(m)$ in total. Divide
by $B$ and pass through compact cutoffs to get
$\int G_m\,d\Lambda\le w$. Fatou along the chosen subsequence
gives

$$
 \int_{\mathcal A\cap\{\bar d\ {\rm exists}\}}(-\bar d)_+
            \,d\Lambda\le w.                                        \tag{5}
$$

The return decomposition following `ph_cost_components` depends
on finite energy, the carry equation, and the finite prediction
divergence in (4). Only recurrent components of nonzero carries
contribute entropy to its second line. They have nonzero
projection almost everywhere, and their components are known
from the past. On those with finite mean return time, restricted
to $\mathcal A$, `ph_stationary_counts` bounds the integrated
excess of $h$ over the cost by (5). For this use,
`ph_chosen_sets` gives the same bound with the rescaled
digits. Indeed $v_D$ has nonnegative Fourier coefficients.
The mixture with a random extra atom has sum of squared word
weights $(1-\epsilon)/N_D+\epsilon$. A collision of rescaled
digits summed to a fixed depth implies the original collision
at that depth. Hence
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|the order-two estimate in L14301]]
applies as in that proof, with the grouping length fixed
before passing to the limit.

**Positive remaining entropy.** The observed energy argument
`ph_seen_energy` gives $\vartheta+k>0$. Here are the checks
on its use. At the distinguished label
$\|P x_i\|^2\le3^{2t}|x_{i+1}|^2$. Its probability has a
uniform positive lower bound under the reference laws.
Thus $B\ll1+B_*+K'$ by the prediction and Bézout estimates
there. If $\vartheta=k=0$, our bound on $K'$ would still
give positive limiting $S'/B$. In the limit for this sequential
entropy, recurrent paths would use only labels outside $D_*$
by the zero observed energy.

Such a component has zero mass if the complement of $D_*$
is empty. Otherwise each prediction there costs at least
$-\ln(1-\Pi_{\lim}(D_*))>0$, so that part has finite mass.
As in `ph_seen_energy` this forces positive sequential entropy
on histories with positive backward mean energy and all past
labels in the complement. The contradiction by
`ph_causal_counts` applies since $K'=O(B)$, $K=o(B)$,
and the probability of a run avoiding $D_*$ decreases
exponentially at a uniform rate. Those bounds and the common
drift suffice in the prediction proof.

Subtract the finite mean contribution from (4). By (5) the
remaining recurrent components with infinite mean return time
have integrated entropy at least $\eta\vartheta+\tau k>0$.
Precisely the contradiction from `ph_infinite_properties`
through `ph_paired_pressure` now applies. In detail, the
infinite mean part is recognized by infinitely many past
nonzero carries of frequency zero. Keeping that whole part
preserves the prediction bound. Forgetting marks and projecting
to $x$ only decrease prediction divergence and increase
conditional carry entropy. Normalize the mass of a nonzero
carry at zero to one. This gives the excluded invariant measure
with recurrent nonzero carries of zero frequency, finite
integrated prediction divergence, and positive integrated
carry entropy given all labels and past projections through
the present one. The real summand argument from that point
uses the fixed limiting label law and these properties, with
the same projected recurrence and positive drift. This proves
(3).
