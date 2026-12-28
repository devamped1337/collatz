---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/deadline
desc: |
  Separate the terminal partitions of groups using a single
  fair word by estimating conditional covariances on intervals
  of geometrically decreasing remaining duration.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/deadline

***

Here is the separate estimate needed for the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/simulation|single fair deadline]] in
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]].

At height $w$ take $d_1=0$, exponent spread $D=O(w^{.6})$,
one fresh fractional part and one common fair word in the
experiment of [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|the proof]]. Run $N$ dates
without restarting. Put $A=\sqrt w+D$ and suppose
$$
 0<K\le w,\qquad A=o(K),\qquad
 \max_{i,j}|c_i-c_j|\le2^{-K},\qquad
 \gamma N=w+o(K).                                        \tag{1}
$$
Separate the fixed number of rows into groups, with minimum
cross-group gap $d_0$ satisfying $d_0/\sqrt w\to\infty$.
Then the partition by equality of sites and adjusted counts
at $N$ differs in law by $o(1)$ in total variation from
the union of independent partitions with those groups'
own fair marginal laws at $N$.

A cross-group gap reaches zero with probability
$O(w/d_0^2)$ by the maximal inequality. To factor products
of within-group partition indicators it suffices to bound
the covariance for one group and the rest, then iterate.
Write $F^a$ for the terminal product on side $a=1,2$
and $U_t^a$ for its conditional expectation given the
common past. Reveal the fractional part with the first
bit so $U_0^a$ is constant.

## Removing a final interval

Fix $0<\epsilon<1/10$, $r_*=\lfloor\epsilon K\rfloor$,
$t_*=N-r_*$. Then
$\mathbb E|F^a-U_{t_*}^a|\ll\epsilon+o(1)$.
Indeed at $t_0=N-\lfloor K/(2\gamma)\rfloor$ the height
is $K/2+o(K)$, and all current exponents are $o(K)$ in
probability by the fair marginals. In the affine identity
on the simulation page the shift term is then at most
$2^{-K/2+o(K)}$. The remaining normalized intercept is
$O(w^4)$ off a negligible event by the offset and slope
means. The intercept is integral with an integral lift.

Compare conditional pair failure probabilities after
$\lfloor K/(2\gamma)\rfloor-r_*$ and
$\lfloor K/(2\gamma)\rfloor$ more steps. Their difference
is $O(\epsilon)+o(1)$ uniformly. For gaps bounded on the
$\sqrt K$ scale pass to subsequences with a limiting scaled
gap. Use the moving-gap conclusion of `eng_pair_lemma`
in `paper/parts/p07_machinery/two_paths_common_bits.tex`.
It gives a limiting error function with argument the
limit of the gap divided by the square root of the duration,
since $\ln w=o(K)$ and the intercept is integral.
Changing the duration by this fraction changes that value
by $O(\epsilon)$ uniformly by boundedness of
$x\exp(-x^2)$. For gaps diverging on this scale the maximal
inequality suffices, and the absorbed state costs zero.
Agreement persists. A union bound controls any change of
the partition between $t_*$ and $N$, giving the assertion
by conditional expectation.

## Pieces indexed by remaining time

Through $t_*$ split the remaining-time range $N-t$ into
dyadic bands, merging a short last band with its neighbor.
On a band of duration comparable to the remaining time
$R$ put $\lambda=R/A$ and split into
$\lceil\lambda^{1/5}\rceil$ comparable pieces. For an
actual length $h$ put
$$
 h\asymp R\lambda^{-1/5},\qquad
 a_0=\sqrt h\,\lambda^{.02}\asymp\sqrt R\,\lambda^{-.08}.
$$
At fixed $\epsilon$ all $\lambda$ tend to infinity,
$\lambda\ll A$ since $R\ll w$, $h\gg\lambda^{1.8}$
and $h\gg\sqrt w$. Stop at the first boundary of a
piece with any cross gap below $d_0/2$ in modulus,
at cost $O(w/d_0^2)$. At each active start $u$ join
rows within a side whose current absolute gap is at most
$a_0$. Choose the first representative in each connected
component. Distinct representatives are separated by at
least $a_0$ including across the sides.

For any fixed pair with move count $Q_t$, let $E_u$
denote the event that its absolute gap at $u$ is at
least $a_0$. We need
$$
 \mathbb E\!\left[\mathbf1_{E_u}
       \max_{s\le h}|Q_{u+s}-Q_u-s/2|/h\right]
   \ll h^{-.05}+\exp(-c\lambda^{.04})+w^{-10}
   \ll\lambda^{-.09}.                                    \tag{2}
$$
Here a starting gap could exceed $h^{.78}$. Use the
numerator argument in [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/covariance|the covariance proof]]
at dates counted from the start of the **full word**.
On $E_u$ a fall below $a_0/2$ during the piece costs
$O(\exp(-c\lambda^{.04}))$ by the conditional maximal
inequality. Ignore the first $\lceil h^{.85}\rceil$ steps
of the piece. Each remaining inspected date $l$ satisfies
$l\gg w^{.765}$ when $u<N/2$, since then $R\asymp w$
and $h\gg w^{.9}$. Otherwise $l\gg w$.

Outside probability $O(w^{-20})$ all inspected counts are
at least $l/4$, gaps are $O(w^{.6})$ and offsets are at
most $w^{50}$ by marginal tails and offset means. Hence
the current gap $g$ is below the upper count and
$2^{-l}\le3^{-g}$. Fix the initial fractional part.
At fixed counts and order there are $O(w^{50})$ choices
for the quotient of the ordered intercept by $3^g$ under
these bounds. Its joint mass with a specified remainder
and those counts is at most $2^{-l}+w^{50}3^{-g}$ by
the upper word numerator. Over each full run of $3^g$
consecutive intercepts the average probability of a move
fraction more than $h^{-.05}$ from $1/2$ on the next
$q=\lceil h^{1/4}\rceil$ steps is at most
$2\exp(-2qh^{-.1})+2^q3^{-g}$. For $g\ge h^{.3}$ these
errors absorb every polynomial in $w$. Sum over counts,
orders, quotients and deterministic full $q$-blocks,
allowing a last remainder for each prefix. This proves
(2) in first mean with the eligibility indicator inside.

## Conditional comparisons in the band

Write $X$ for the increments on a piece $[u,v]$ centered
by $h/2$ and normalized by $\sqrt h$. Repeat the
representative coordinates to obtain $\widetilde X$.
For functions $f_a$ chosen at $u$, vanishing at zero with
uniformly bounded Lipschitz constants,
$$
 \mathbb E\!\left[\mathbf1_{\rm active}
 \left|\operatorname{Cov}(f_1(\widetilde X_1),
          f_2(\widetilde X_2)\mid\mathcal F_u)\right|\right]
                          \ll\lambda^{-.0005}.            \tag{3}
$$
Indeed use the Taylor comparison there with
$\lceil\lambda^{.02}\rceil$ subpieces. The predictable
covariance error of each, normalized by $h$, has expected
absolute conditional error on active histories at most
$O(\lambda^{-.09})$ by (2) at both prefix endpoints.
The choices of representatives give finitely many pairs.
One can reveal the first fractional part just before the
first covariance calculation and average it back.
Third absolute moments per subpiece are
$O(\lambda^{-.03})$ by the fair marginals. Conditioning
first at each subpiece start and then taking the first
absolute mean at $u$ gives a smooth comparison error
$$
 \ll\lambda^{-.07}\|D^2 f\|_\infty+
                 \lambda^{-.01}\|D^3 f\|_\infty .
$$
Clip at $\ln\lambda$ and smooth at radius
$\lambda^{-.001}$. The derivative bounds for the two
functions and their product are
$O((1+\ln\lambda)^2\lambda^{.003})$. The clipping tails
are smaller than every inverse power and smoothing
costs $O((1+\ln\lambda)\lambda^{-.001})$ for the product.
The Gaussian groups are independent, proving (3).

At $v$ keep exponents bounded by $C A\lambda^{.02}$,
and offsets and multipliers $3^{J_v}2^{-v}$ bounded by
$w^{50}$. The exceptional probability is
$O(\exp(-c\lambda^{.04})+w^{-40})$ by marginal tails
and means. Compare two retained histories agreeing
through $u$. The unread quotient translation used for
(6) in the covariance proof, with the original full
block, cancels the real translation terms and leaves
an integral intercept of normalized size at most
$3^{O(A\lambda^{.02})}+O(w^{50})$. This uses the
minimum slope exponent over both versions of the
compared side. The remaining deadline is comparable to
$R$. Apply the pair bound directly to each row. Equality
of final sites and adjusted counts suffices, regardless
of any earlier meetings. Thus
$$
 |U_v^a-U_v^{a\prime}|
 \ll\frac{\|p_a(v)-p_a'(v)\|_1}{\sqrt R}
      +\sqrt{\frac{A\lambda^{.02}+\ln w}{R}}.
$$
The second term is $O(\lambda^{-.49})$. The infimum
and clipping argument gives
$U_v^a=c_a+\sqrt{h/R}\,f_a(X_a)+O(\lambda^{-.49})$
on these histories, with a bounded approximant everywhere
and the functions as in (3).

## Summation

In one band
$$
 \sum h\,\mathbb E[\mathbf1_{\rm active}
          \|X-\widetilde X\|_2^2]\ll R\lambda^{-.08}.
$$
A pair in a component starts within $k a_0$ and exits
distance $(k+1)a_0$ on its piece with probability at most
$O(\exp(-c\lambda^{.04}))$. As in (8) of the covariance
proof, enlarge to all pairs and count their moves at the
$O(\sqrt R\lambda^{-.08})$ levels in this range. There
are $O(\sqrt R)$ expected moves per level over this band
by the absolute-distance identity, uniformly in the
entering state.

For $Y^a=c_a+\sqrt{h/R}\,f_a(\widetilde X_a)$ the
summed expected conditional variances in the band are
$O(1)$ since $\sum h/R=O(1)$. The summed active second
moments of $U_v^a-Y^a$ are at most
$$
 O\!\left(\lambda^{-.08}+
 \lambda^{1/5}(\lambda^{-.98}+\exp(-c\lambda^{.04})
                          +w^{-40})\right)
     =O(\lambda^{-.08}).
$$
Cauchy–Schwarz for the remainders and (3) times $h/R$
for the approximants give $O(\lambda^{-.0005})$ summed
expected absolute conditional covariance. Summing over
the geometric bands costs
$O((\epsilon K/A)^{-.0005})=o(1)$ for fixed $\epsilon$.
Telescope the product of the two stopped martingales and
include the final interval and cross-gap costs. The total
covariance is $O(\epsilon)+o(1)$. Let $\epsilon$ tend
to zero.
