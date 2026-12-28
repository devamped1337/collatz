---
name: theory/g0_cycles/L16027_extremal_heights_of_mechanical_words
desc: |
  The two normalized mechanical sums converge uniformly
  for bounded offsets from an irrational slope. In the cell
  3^K < 2^A < 3^(K+1) the minimum of a positive rational
  cycle is below 0.72385/(2^(A/K)-3) for K >= 10^6 and
  below 0.72139/(2^(A/K)-3) for K >= 10^10. The limiting
  constant is sharp for rational cycles.
tags: []
sources: []
id: L16027
statement: |
  Fix real alpha>1 and beta>0. For integers K>=1 and A put
  theta=A/K, lambda=log_alpha beta, delta=A-K lambda,
  D=alpha^A-beta^K and assume delta!=0. Put
  X_0=1/|alpha^theta-beta|. Over 0<=j<K write
  w_j=alpha^(j delta/K), W=sum_j w_j,
  N_L=sum_j beta^(K-1-j) alpha^floor(j theta),
  N_U=sum_j beta^(K-1-j) alpha^ceil(j theta),
  Q^-=N_L/(|D| X_0), Q^+=N_U/(|D| X_0).
  Put mu^-=(1-1/alpha)/ln alpha, mu^+=(alpha-1)/ln alpha,
  V^-=2(1-1/alpha), V^+=2(alpha-1).
  (a) With {x} the fractional part, W Q^-=sum_j w_j alpha^(-{j theta})
  and W Q^+=sum_j w_j alpha^({-j theta}). Hence
  1/alpha<Q^-<=1<=Q^+<alpha. Each equality holds iff K divides A.
  (b) For every reduced p/q with q>=1, take
  n_c=max(1,ceil(q^2 |theta-p/q|)). For either sign,
  |Q^±-mu^±| <= V^± (n_c/q+q max_j w_j/(2W))
  <= V^± (n_c/q+q alpha^|delta|/(2K)).
  If |lambda-p/q|<=1/q^2 and K>=q^2 |delta| then n_c<=2.
  (c) For irrational lambda and every C>0 the supremum of
  |Q^±-mu^±| over both signs and all A at given K with
  0<|delta|<=C (zero for an empty set) tends to zero as K grows.
  (d) Let alpha=2, beta=3. For 3^K<2^A<3^(K+1) and K>=10^6,
  N_L/D < 0.72385 X_0, improved to 0.72139 X_0 for K>=10^10.
  Every positive rational shortcut T-cycle with an A-step
  traversal having K odd steps, 3^K<2^A<3^(K+1), and K>=10^6
  has minimum at most N_L/D, hence below 0.72385/(2^(A/K)-3)
  and below 0.72139/(2^(A/K)-3) if also K>=10^10.
  In this cell the largest possible minimum divided by X_0
  tends uniformly to 1/(2 ln 2) as K grows.
  [map: mechanical word sums and shortcut T on rationals with
  odd denominator, T(x)=x/2 for even numerator and (3x+1)/2
  for odd numerator]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16027_extremal_heights_of_mechanical_words

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/_proof|_proof]]: Pair each phase in a block of q terms with a grid cell.
The variation on enlarged cells bounds every block error.
Sum over nested segments from the heavier end, then use
two rational approximations and a rotation of the odd gaps.

[[theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/evidence/_index|evidence/]]: Certify both numerical bounds by rational arithmetic.
Test weighted means and errors at six base pairs, enumerate
short rational cycles of both signs, and realize mechanical
traversals through more than ten billion odd steps by repetition.

***

**Among positive rational cycles with $K$ odd steps in $A$
steps, the largest possible minimum is asymptotic to
$1/(2\ln2\,(2^{A/K}-3))$ uniformly for bounded positive
$A-K\log_2 3$.**

## Statement

Fix real $\alpha>1$ and $\beta>0$. For a type $(K,A)$ with
integers $K\ge1$ and $A$, set
$$
 \theta=A/K,\qquad \lambda=\log_\alpha\beta,\qquad
 \delta=A-K\lambda,\qquad D=\alpha^A-\beta^K .
$$
Assume $\delta\ne0$ and put $X_0=1/|\alpha^\theta-\beta|$.
All sums below run over $0\le j<K$. Write
$w_j=\alpha^{j\delta/K}$ and $W=\sum_j w_j$. Define
$$
 \begin{aligned}
 N_L&=\sum_j\beta^{K-1-j}\alpha^{\lfloor j\theta\rfloor},
 &Q^-&=\frac{N_L}{|D|X_0},\\
 N_U&=\sum_j\beta^{K-1-j}\alpha^{\lceil j\theta\rceil},
 &Q^+&=\frac{N_U}{|D|X_0}.
 \end{aligned}
$$
Put
$$
 \mu^-=\frac{1-\alpha^{-1}}{\ln\alpha},\quad
 \mu^+=\frac{\alpha-1}{\ln\alpha},\quad
 V^-=2(1-\alpha^{-1}),\quad V^+=2(\alpha-1).
$$

**(a) Means.** With $\{x\}=x-\lfloor x\rfloor$,
$$
 WQ^-=\sum_j w_j\alpha^{-\{j\theta\}},\qquad
 WQ^+=\sum_j w_j\alpha^{\{-j\theta\}} .
$$
Hence $1/\alpha<Q^-\le1\le Q^+<\alpha$.
Either equality holds exactly when $K\mid A$.

**(b) Error.** For every reduced fraction $p/q$, $q\ge1$, take
$c=q^2|\theta-p/q|$ and $n_c=\max(1,\lceil c\rceil)$.
For each sign,
$$
 |Q^\pm-\mu^\pm|
 \le V^\pm\left(\frac{n_c}q+\frac{q\max_j w_j}{2W}\right)
 \le V^\pm\left(\frac{n_c}q+\frac{q\alpha^{|\delta|}}{2K}\right).
$$
If $|\lambda-p/q|\le1/q^2$ and $K\ge q^2|\delta|$, then $n_c\le2$.

**(c) Limit.** Suppose $\lambda$ is irrational. For every $C>0$
the supremum of $|Q^\pm-\mu^\pm|$ over both signs and all $A$
with $0<|\delta|\le C$ at given $K$ tends to zero as $K\to\infty$.
Take an empty supremum here to be zero.

**(d) Cycles.** Take $\alpha=2$ and $\beta=3$. On rationals
with odd denominator let $T(x)=x/2$ for even numerator and
$T(x)=(3x+1)/2$ for odd numerator. For $3^K<2^A<3^{K+1}$
and $K\ge10^6$,
$$
 N_L/D<0.72385\,X_0,\qquad
 N_L/D<0.72139\,X_0\quad\text{if also }K\ge10^{10}.
$$
For every positive rational $T$-cycle with an $A$-step
traversal having $K$ odd steps, $3^K<2^A<3^{K+1}$, and
$K\ge10^6$, the minimum is at most $N_L/D$. Thus it is
below $0.72385/(2^{A/K}-3)$, and below $0.72139/(2^{A/K}-3)$
when also $K\ge10^{10}$. The largest possible minimum in
units of $X_0$ tends uniformly to $1/(2\ln2)$ over this
cell as $K\to\infty$.

## What it says

A traversal may repeat a shorter cycle. For $(2,3)$ with
$0<K<A$ and $D>0$, $N_L/D$ is the greatest minimum, and
$N_U/D$ is the least possible maximum **among odd sites**.
The same mechanical word attains both. Part (c) gives their
limits in units of $X_0$ as $1/(2\ln2)$ and $1/\ln2$,
respectively, throughout every fixed range $0<\delta\le C$.

The phases need not be distinct. Also the ratio of the last
weight to the first need not approach one. For example, for
$A=\lceil K\lambda\rceil+1$ with irrational $\lambda$ the
offset stays between one and two. Part (b) compares every
contiguous block against a grid, then averages such blocks
starting at the end with the larger weights.

For an application to positive **integer** cycles other than
$\{1,2\}$, take the least period. The tier 0 results
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628(1a) on the ceiling of $K\log_2 3$]]
and
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485 on the odd count]]
give $A=\lceil K\log_2 3\rceil$ and $K\ge10\,781\,274$.
Together they put such a cycle in the first range of (d).
This application uses their finite descent computations.
It does not put all such cycles in the second range.

## What it does not give

The bounds concern specified traversals. Repeating $\{1,2\}$
gives $A=2K$ and minimum $X_0=1$, outside the cell in (d)
for large $K$. The sharp limiting constant concerns rational
cycles. The extremizing word need not have integral sites,
and the estimate does not exclude another positive integer
cycle. It gives no upper bound on the largest site.

The sign of the offset does not enter (b). On
$3^{K-1}<2^A<3^K$ the same two bounds, with their respective
thresholds and $X_0=1/(3-2^{A/K})$, hold for the minimum of
a positive rational cycle with such a traversal, odd rule $(3x-1)/2$ and even
rule $x/2$ by Section 7 of the [proof](_proof.md).
At $\alpha=4$, $\beta=2$, $K$ odd, and $A=(K+1)/2$,
the limit of $Q^-$ is $(3/4)\ln2<\mu^-$.
Thus bounded offsets alone do not suffice for (c).

## What was on file and what is new

**Mechanical extrema.** For $(2,3)$, $0<K<A$, and $D>0$,
[[theory/models_computation/L12780_balanced_word_height_stability/_index|L12780]]
identifies the two sums as $\rho_-,\rho_+$ with $(p,k)=(A,K)$.
Its maximum refers to the whole cycle and equals
$(3N_U/D+1)/2$ on the balanced word. The maximum occurs
after the largest odd site since an even step decreases.
[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|L15011(a,b)]]
gives the rotation bound on the minimum carry for both signs
and compares the integer parts of $N_L/|D|$ and $X_0$.

**The phase factors.** Section 4 of the
[[theory/models_computation/L15205_two_sided_rotation_stability/_proof|proof of L15205]]
already factors both summands into a common scale, $w_j$, and
the floor or ceiling phase function, for these real bases and
either sign. Its geometric sums bound the two unweighted means
within a factor $\alpha^{1/k}$ of $\mu^\pm$ for
$k=K/\gcd(K,A)$. Its comparison with the weighted sums
therefore gives the limits when $\delta\to0$ and $k\to\infty$.
Indeed the weights and $W/K$ are then uniformly $1+o(1)$.
For irrational $\lambda$ and bounded $\delta$, $k\to\infty$
follows from $A/K\to\lambda$.

At $(2,3)$ and $D>0$, the
[[theory/g0_cycles/L2983_fractional_position_depth_mass/_proof|identity of L2983]]
writes the first odd value of an arbitrary positive gap word as
$$
 \frac{3^K}{3D}\sum_{t=0}^{K-1}2^{-n_t-r_t/K}T_*^{t/K},
 \quad r_t=At\bmod K,\quad n_t=\lfloor At/K\rfloor-E_t,
 \quad T_*=2^A/3^K ,
$$
where $E_t$ is the prefix sum of the gaps. Taking the floor
and ceiling paths gives $N_L/D$ and $N_U/D$ respectively
since $T_*^{t/K}=w_t$. With $k$ equal bins the phases
$r_t/K$ are the grid $j/k$ with equal multiplicities.
The bin bounds have ratio $2^{\delta+1/k}$, so already yield
the limits as $\delta\to0$, including repeated words.
The [[theory/g0_cycles/L2976_closed_product_depth_mass_height/_proof|depth calculation of L2976]]
has the same factorization for coprime counts under its
minimum-rooted, nonnegative-depth hypothesis, with a coarser
height bound.

**Earlier limits.** [[theory/g0_cycles/L86_rung_word_octave_law/_index|L86(v)]]
treats the positive ladder, including the other odd sites.
[[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363, Proposition L]]
treats the extrema over all rotations at convergents with $D<0$.
Section 3 of the
[[research/g0_cycles/necklace_gcd_package_l337/routes/critical_hecke_mahler_cocycle/phase_law_and_asymptotic|standard-word phase calculation]]
uses a weighted grid at convergents on either side.
Proposition 4 of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|exact stopping price argument]]
gives the lower bound $X_0/2$ at $A=\lceil K\log_2 3\rceil$
and derives $K^2e^{-\ln2/K^2}/(6\ln2)$ at upper convergents.

**Integer minima.** For nontrivial positive integer cycles
[[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|L13765(c1)]]
gives $(A+K)/(9\ln2\,\delta)$ as an upper bound, with leading
factor $(1+\log_2 3)/3$ relative to $X_0$ as $\delta/K\to0$.
For such cycles of odd spread below four and $K\ge128$, the
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_proof|rank average in the proof of L13714(c)]]
gives $0.73(\lfloor K/(3\ln2\,\delta)\rfloor+1)$.
The proof of
[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_proof|L13745(b)]]
also compares a block to a translated grid, for reciprocal
heights on a cycle.
[[theory/g1_tower/L14384_even_departures_above_a_floor/_index|L14384]]
obtains the coefficient $1/(6\ln2)$ in a different average,
that of scaled reciprocal heights at even departures per
odd departure on integer segments.

**Literature.** In
[[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Halbeisen and Hungerbühler]],
Lemma 5 (author copy, p. 5) gives the largest least carry
$M_{A,K}=N_L$. For $A>160$ their proof of Theorem 3, just
after (11) on p. 10, with Lemma 6 on p. 8, gives the factor
$0.9$ relative to $X_0$ for $K=\lfloor A\log_3 2\rfloor$.
Remark 2 discusses $0.842...$ for large lengths.
[[../library/knight_2026_high_cycles/_index|Knight]],
Theorem 4.9 (printed p. 7), quotes bounds in units of
$K3^K/D$ at $A=\lceil K\log_2 3\rceil$.
[[../library/lopez_stoll_2021_divergent_rational_orbits/_index|López and Stoll]],
Lemma 41 (p. 36), give the mean $1/(6\ln2)$ for the terms
$2^{\lfloor i\log_2 3\rfloor}/3^{i+1}$ starting at $i=0$.
Lemma 49 (p. 41) bounds the error by $1/6$ for their
odd-index Christoffel sums with index greater than one.
The paragraph below it states the same absolute bound for
even indices and gives signed error intervals $(0,1/6)$
for odd indices and $(1/12,1/4)$ for even indices, without
proof. The latter interval alone does not imply the absolute
bound. These are comparisons of statements on the cited
pages. No proof from those papers is used or certified here.

**Contribution.** Normalizing by the exact sum $|D|X_0$ gives
a mean with positive weights. Part (b) estimates its error
without first replacing the weights by one. This gives the
uniform limit even when the bounded offsets stay away from
zero, and the effective bounds for all rational cycles in
(d) without a spread assumption.

**The search behind "new".** The comparison covered the
ledger, theory, research, and library pages for mechanical and
balanced extrema, weighted phases, Denjoy–Koksma, the strings
`floor(At/K)`, `r_t/K`, `T^(t/K)`, `rho_minus`, and `N_L/D`,
the constants $1/(2\ln2)$ and $1/(6\ln2)$, and the two
decimal bounds in (d). The comparison is internal. There
was no literature search beyond the library.

## Standing

Author-recorded at tier 0. A research writer supplied a
working argument for a phase estimate and its application
to cycle minima. A separate GPT-6 reader, independent of the writer
and the card author, examined that argument, identified the
interval and scope qualifications, and gave the estimate
by summing from the heavier end. The GPT-6 card author
read the full working argument and derived the proof here,
including the stronger numerical bounds from that estimate.
The reading concerned the working argument. No independent
verification record is filed for this claim.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** The proof is self-contained. The
rotation and realization steps in Section 7 include the
inequalities needed for the cycle conclusion. The other
claims and published results above provide comparisons.
Only the separate application to every nontrivial positive
integer cycle uses L13628 and L14485. Their finite descent
computations were not repeated here.

## How to verify

In the [proof](_proof.md), check the common normalization
for either sign, the cell multiplicities in Section 3,
the weighted segment sum in Section 4, and the order of
limits in Section 5. Check both odd rotations and the
parity of the constructed points in Section 7. The
[executable checks](evidence/_index.md) include exact
logarithm bounds and actual rational traversals.

## Roadmap

The estimate is complete at author standing. The
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|integer cycle exclusion in L526]]
would require further restrictions on which rational
traversals can have integer sites.
