---
name: theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer
desc: |
  The transfer behind L15000 for any map with three properties: bounded
  growth, two bounded parents, few parents below a bound. A failing
  slope gives a core count of upper exponent at least the predecessor
  profile. For 3x + 1 an exponent below 1 - tau gives L527 for every
  core slope and margin with A/(1 - eps) < 7/3 and every horizon L; the
  hypothesis fails for L <= tau. The threshold 1 - tau is not raised,
  no count is bounded, and L527 stays open.
tags: []
sources: []
id: L15213
statement: |
  b(x) is the bit length of a positive integer x. A funnel system is an
  infinite set Omega of positive integers, a subset Omega_0, a map S
  from Omega to Omega_0 and a charge c from Omega to [0, 1], for which
  there are integers c_1, c_2, c_3 >= 1 with: (G) b(S x) <= b(x) + c_1
  for every x in Omega; (Br) every u in Omega_0 has two distinct
  preimages in Omega_0, each at least u and of at most b(u) + c_2 bits;
  (M) for every u in Omega_0 and every integer H >= 1, at most c_3 H
  elements x < 2^H of Omega have S x = u. A list of length j >= 1 at y
  in Omega is (y_0, ..., y_(j-1)) with y_i = S^i(y), when these terms
  are distinct. For 0 <= i < j let g(i, j) be the sum of c(y_k) over
  i <= k < j - 1, and let s_a(i, j) = (j - i) - a g(i, j). The list
  passes at a when s_a(i, j) > 0 for every 0 <= i < j. A real a >= 0 is
  admissible when s_a(0, j) <= Lambda b(y) + B for real constants
  Lambda, B, every y in Omega and every list at y. For real A > 0,
  0 < eps < 1, L > 0 and 0 < tau < 1, D_tau(h) is the number of y in
  Omega of h bits that have a list of some length j >= L h that passes
  at A, has s_A(0, j) >= eps j and has every term at least
  2^(floor(tau h)); and d_tau = limsup log2(1 + D_tau(h)) / h. For v in
  Omega_0, real D > 0 and an integer H >= 1, N_D(v, H) is the number of
  x < 2^H in Omega with S^p(x) = v for some 0 <= p <= D H. The profile
  Phi(lambda), for real lambda > 0, is the supremum over D > 0 of the
  lower limit, as H -> infinity through the integers, of 1/H times the
  least log2 N_D(v, H) over the v in Omega_0 with b(v) <= lambda H,
  where log2 0 = -infinity.
  (a) In every funnel system, if some real a > A/(1 - eps) is not
  admissible, then d_tau >= Phi(lambda) for every 0 < tau < 1 and every
  lambda > tau.
  (b) The odd positive integers, with Omega_0 those prime to 3, S(x) the
  odd part of 3x + 1, and c(x) = 1 if v_2(3x + 1) > 1 and 0 otherwise,
  are a funnel system with (c_1, c_2, c_3) = (1, 6, 2). There a slope is
  admissible exactly when it is admissible in the sense of L13523, and
  Phi(lambda) = 1 - lambda for 0 < lambda < 1, where the lower bound is
  that of L13795. So if A/(1 - eps) < 7/3, L > 0 and d_tau < 1 - tau for
  one tau in (0, 1), then L527 holds.
  (c) In every funnel system D_tau(h) does not increase when A, eps or L
  increases. In the system of (b), d_tau >= 1 - L for 0 < L < 1 and
  every A, eps, tau. So the hypothesis d_tau < 1 - tau of (b) can hold
  only for L > tau. [map: odd Syracuse and shortcut T]
status: proved
tier: 0
depends_on: [L13523, L13795]
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/_proof|_proof]]: Long passing lists at high heads, a side branch that no small element
reaches, a root moved down to a least term, and the count with any
predecessor profile, from three axioms on the map. Then the odd map
3x + 1 as an instance, its exact profile, the order of the counts in
their parameters, and the same axioms for 3x - 1 and 5x + 1.

[[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/evidence/_index|evidence/]]: Exact checks of the finite steps of the proof: the axioms for three odd
maps, the lemma of the earliest maximum, the dictionary with L13523,
the construction in a model system and on planted lists, and the core
count of 3x + 1 on small shells. No upper exponent is tested.

***

**For any map with bounded growth, two bounded parents and few parents
below a bound, a failing slope gives at least as many long cores above
a floor as the map's uniform count of predecessors allows; for $3x+1$
this gives the threshold $1-\tau$ for every horizon $L$.**

## Statement

$b(x)=\lfloor\log_2x\rfloor+1$ is the bit length.

**The map.** A *funnel system* is an infinite set $\Omega$ of positive
integers, a subset $\Omega_0$, a map $S:\Omega\to\Omega_0$ and a charge
$c:\Omega\to[0,1]$, for which there are integers $c_1,c_2,c_3\ge1$ with
these properties.

- **(G) Bounded growth.** $b(Sx)\le b(x)+c_1$ for every $x\in\Omega$.
- **(Br) Two bounded parents.** Every $u\in\Omega_0$ has two distinct
  preimages in $\Omega_0$, each at least $u$ and of at most $b(u)+c_2$
  bits.
- **(M) Few parents below a bound.** For $u\in\Omega_0$ and every
  integer $H\ge1$, at most $c_3H$ elements $x<2^H$ of $\Omega$ have
  $Sx=u$.

**Lists and slopes.** A *list* of length $j\ge1$ at $y\in\Omega$ is
$(y_0,\ldots,y_{j-1})$ with $y_i=S^i(y)$, when these terms are distinct.
For $0\le i<j$ put
$$
 g(i,j)=\sum_{i\le k<j-1}c(y_k),\qquad
 \sigma_a(i,j)=(j-i)-a\,g(i,j).
$$
The list *passes at $a$* when $\sigma_a(i,j)>0$ for every $0\le i<j$. A
real $a\ge0$ is *admissible* when, for some real $\Lambda,B$,
$\sigma_a(0,j)\le\Lambda\,b(y)+B$ for every $y\in\Omega$ and every list
at $y$.

**The count.** Fix a core slope $A>0$, a margin $0<\varepsilon<1$, a
horizon $L>0$ and a floor $0<\tau<1$, all real. $D_\tau(h)$ is the
number of $y\in\Omega$ of $h$ bits that have a list of some length
$j\ge Lh$ that passes at $A$, has $\sigma_A(0,j)\ge\varepsilon j$, and
has every term at least $2^{\lfloor\tau h\rfloor}$. Put
$d_\tau=\limsup_h\log_2(1+D_\tau(h))/h$.

**The predecessor profile.** For $v\in\Omega_0$, real $D>0$ and an
integer $H\ge1$, $N_D(v,H)$ is the number of $x<2^H$ in $\Omega$ with
$S^p(x)=v$ for some $0\le p\le DH$. With $\log_20=-\infty$ and real
$\lambda>0$, and with $H$ tending to infinity through the integers, put
$$
 \Phi(\lambda)=\sup_{D>0}\ \liminf_{H\to\infty}\ \frac1H\,
 \min\{\log_2N_D(v,H):v\in\Omega_0,\ b(v)\le\lambda H\}.
$$

**Claim.**

- **(a) The transfer.** In every funnel system, if some real
  $a>A/(1-\varepsilon)$ is not admissible, then $d_\tau\ge\Phi(\lambda)$
  for every $0<\tau<1$ and every $\lambda>\tau$.
- **(b) The map $3x+1$.** The odd positive integers, with $\Omega_0$
  those prime to 3, $S(x)$ the odd part of $3x+1$, and $c(x)=1$ if
  $v_2(3x+1)>1$ and $0$ otherwise, are a funnel system with
  $(c_1,c_2,c_3)=(1,6,2)$. There a slope is admissible exactly when it
  is admissible in the sense of
  [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]],
  and $\Phi(\lambda)=1-\lambda$ for $0<\lambda<1$, where the lower bound
  is that of
  [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]].
  So if $A/(1-\varepsilon)<7/3$, $L>0$ and $d_\tau<1-\tau$ for one
  $\tau$ in $(0,1)$, then
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] holds.
- **(c) The parameters.** In every funnel system $D_\tau(h)$ does not
  increase when $A$, $\varepsilon$ or $L$ increases. In the system of
  (b), $d_\tau\ge1-L$ for $0<L<1$ and every $A,\varepsilon,\tau$. So the
  hypothesis $d_\tau<1-\tau$ of (b) can hold only for $L>\tau$.

The proof is on the [proof page](_proof.md).

## What it says

A slope that fails gives some element $y$ a long list whose surplus over
its charges is large compared with the bits of $y$. Elements that run
into $y$ through a small side branch, and stay above a fraction of their
own bits on the way, inherit the list. Clause (a) says that this
argument uses three properties of the map and one input: how many
elements below $2^H$ reach every target of at most $\lambda H$ bits
within a linear number of steps.

**Beside L15000.** At $(A,\varepsilon,L)=(9/4,1/64,16)$, where
$A/(1-\varepsilon)=16/7$, clause (a) and the profile in clause (b) give
what clause (b) of
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0)]]
says of slopes: a slope above $16/7$ that fails forces
$d_\tau\ge1-\tau$ for every $\tau$, so $d_\tau<1-\tau$ for one $\tau$
makes every slope above $16/7$ admissible and gives L527. The threshold
$1-\tau$ is the same. What changes is the count it is asked of.

- **The horizon is free.** One may ask for $d_\tau<1-\tau$ at any fixed
  $L$, however large. By (c) this asks no more than $L=16$ does when
  $L\ge16$.
- **The slope and the margin are free below $7/3$.** At $A=9/4$ every
  $\varepsilon<1/28$ serves, in place of $1/64$.
- **A short horizon cannot work.** For $L\le\tau$ the odd starts
  $2^mk-1$ with $m=\lceil Lh\rceil$ are already too many. For
  $\tau\ge1-(\log_25)/5=0.5356...$ a family on file excludes every
  $L<4/5$ too; the section on what was on file describes it.

Clause (a) of L15000 is clause (a) here at the same parameters, for an
input with a power loss; the end of section 8 of the proof page has the
line. Its clause (c) is the case of inputs of the form $P(\alpha,\beta)$
of the upper bound $\Phi(\lambda)\le1-\lambda$ in clause (b), which
assumes nothing on the shape of the profile.

## What it does not give

- **L527 is not proved, and no count is bounded.** At the half floor and
  every horizon $L\ge16$ the best bound on file with no hypothesis is
  $d_{1/2}\le48223/50000=0.96446$: the counted starts are among those
  that
  [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (tier 0)]]
  counts, whose first $16h$ odd terms stay at or above
  $2^{\lfloor h/2\rfloor}$. Clause (b) needs less than $0.5$, so the
  distance is $0.46446$, as for L15000. The saving asked for is $0.5$
  and the saving proved is $0.03554$, a factor of $14.06...$. Since
  $d_\tau$ does not increase with $\tau$, the same bound holds for every
  $\tau\ge1/2$, where the saving asked for is $\tau$.
- **Below the half floor the factor is larger.** For $\tau<1/2$ and
  $L\ge16$, clause (d) of
  [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528 (tier 0)]]
  gives $d_\tau\le1-I\tau$ with $I=0.0290494...$, and $\tau$ is
  $34.42...$ times the saving $I\tau$ of that clause.
- **Smaller exponents on file are conditional, and not small enough.**
  [[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708, clause (b) (tier 0), has $d_{1/2}\le0.958747$ and $d_\tau\le1-0.082506\,\tau$ under a local head bound that is not proved]].
  L15000 names one more, for the half floor, that rests on an unproved
  estimate.
- **A longer horizon has gained nothing yet.** These bounds read the
  first $16h$ odd terms only. That a horizon $L>16$ makes $d_\tau$
  smaller than $L=16$ does is not proved. For starts whose whole orbit
  stays above the floor,
  [[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708, clause (a)(iii) (tier 0), gives the exponent $1-0.0781\,\tau$]],
  which is $0.96095$ at the half floor. Its statement does not cover
  $D_\tau$, whose lists are finite at every fixed $L$, and the exponent
  is still $0.46095$ above the threshold.
- **The threshold is not raised.** For $3x+1$ the profile is exactly
  $1-\lambda$, so (a) gives $1-\tau$ and no more, at every choice of
  the parameters.
  [[theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/_index|L15214 (tier 0) has a funnel system with the same profile, no admissible slope and $d_\tau=1-\tau$ when $A/(1-\varepsilon)>1$ or $L>(1-\tau)/\log_23$]].
  So for those parameters no argument from these hypotheses alone gives
  more.
- **Clause (a) does not separate $3x+1$ from its controls.** Section 10
  of the proof page checks the axioms for $3x-1$ and $5x+1$, where the
  conjecture's analogue is false: they have the cycles $5,7$ and
  $13,33,83$. So (a) holds for both, with their own profiles, which are
  not computed here. The two inputs of (b), the count of L13795 and the
  passage from a slope to L527 in L13523, are stated for $3x+1$ only.
  Whether they have analogues for the controls is not examined here.
- **No converse.** An admissible slope says nothing here about
  $D_\tau$.
- **Nothing at the slope $A/(1-\varepsilon)$ itself**, and nothing for
  $A/(1-\varepsilon)\ge7/3$ in (b).
- **Nothing without a linear clock.** The profile counts predecessors
  within $DH$ steps, and the proof uses this. A count with no clock is
  not an input.

## What was on file and what is new

- **On file: the case of $3x+1$ at $(9/4,1/64,16)$.** L15000 has the
  transfer there, with a general predecessor input $P(\alpha,\beta)$.
  Its clause (b) takes $P(1,1)$ from L13795, which is the lower bound
  $\Phi(\lambda)\ge1-\lambda$ in a sharper form. Its clause (c) bounds
  every such input by $1-\tau$ with the double count used here for
  $\Phi(\lambda)\le1-\lambda$. The construction in clause (a) is that of
  its proof, which follows
  [[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529]].
- **On file: the horizon.** L13529 has the horizon 16 and the test
  $16\,G\le7j$, with the slope $16/7$. The test goes with the slope, as
  $\varepsilon$ goes with $A/(1-\varepsilon)$ here. The horizon does
  not: clause (b) here holds at any $L>0$, and in the proof of clause
  (a) of L13529 the horizon enters only the constants $\Lambda$ and
  $B_0$. L13523 has a free slope and a free horizon for another count,
  which has no floor and asks for a power saving. A condition with a free horizon that gives
  L527 is reported on
  [[research/g1_tower/starts_above_floor_l13528/_index|the research page on starts above a floor]]:
  there the floor is the head itself, and the condition is that, for
  infinitely many $h$, no head in the lower half of the $h$-bit integers
  has such a core. The family $2^dk-1$ is used on that page for another
  purpose.
- **On file: many starts at a short horizon.** The same research page
  has, with an outline of the proof, at least
  $5^{\lfloor(h-21)/5\rfloor}$ odd starts of $h$ bits for every large
  $h$, each with a core of at least $4(h-1)/5$ terms, all at or above
  the start, and of score at least $\tfrac7{16}j$ at the slope $9/4$ for
  its length $j$. So at $A=9/4$ and $\varepsilon\le7/16$,
  $d_\tau\ge(\log_25)/5=0.4643...$ for every $L<4/5$ and every $\tau$.
  In that outline every suffix of the word has at least four odd letters
  for each even one, so a suffix of $m$ terms of the core has at most
  $m/4$ charged terms before its last. Its score at $A$ is then at least
  $(1-A/4)\,m$, and the same starts serve whenever
  $A/(1-\varepsilon)\le4$, which covers clause (b). For
  $0.5356...<L<4/5$ this is more than the bound $1-L$ of clause (c). It
  makes the hypothesis of (b) fail for every $L<4/5$ when
  $\tau\ge1-(\log_25)/5=0.5356...$. No clause here uses it.
- **On file: axioms for abstract maps.** The parity systems of
  [[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32 are abstract maps with axioms on counts, branches and parity words]],
  and
  [[theory/g2_divergence/bx/L95_level2_phase_engine/_index|L95]],
  [[theory/g2_divergence/bx/L103_level3_phase_engine/_index|L103]] and
  [[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130 prove lower counts of predecessors for those that satisfy a further package of axioms]].
  None of the four speaks of cores or of slopes, or passes from a count
  of long lists to a statement on every orbit.
- **On file: other counts that decide every start.** For $3x+1$,
  [[theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_index|L15017 (tier 0) passes from a power saving for the late arrivals at 1 in one progression at each scale to a logarithmic time for every start]],
  with a published Subspace theorem as a hypothesis, and
  [[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538, clause (a) (tier 0), from a count of starts with many odd terms that is $o(2^h)$ to every orbit reaching 1]].
  Two more count climbers, the starts below $R$ whose orbit reaches
  height $R^\kappa$, against the predecessor exponent $21/32$:
  [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|L5440 (tier 0) turns a count $o(R^{21/32})$ along a sequence of dyadic $R$, for one fixed $\kappa>1$, into boundedness of every orbit]],
  and
  [[theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer/_index|L5448 (tier 0) makes the existence of a power saving below that exponent, for some $\kappa$, equivalent to a polynomial bound on records]].
  All four use the arithmetic of $3x+1$. None of the counts has a core
  or a floor, and none of the claims treats an abstract map.
- **On file: what a slope gives beside L527.**
  [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|Clause (b) of L13535 (tier 0) turns an admissible slope $a$ into a linear lower bound for the even steps, with the constant $\min(1/(1+a),1-\log_32)$]].
  [[research/consequences_of_joined_claims|The page on joined claims applies it at the slope $23/10$, to the power saving of L13523]].
  Under the hypothesis of clause (b) here the slope $7/3$ is
  admissible, and the same clause gives the constant $3/10$.
- **New here.** The three axioms (G), (Br), (M) and the transfer from
  them with a profile of any shape and a charge with values in $[0,1]$;
  the threshold $1-\tau$ for $3x+1$ at every $L>0$ and every
  $A,\varepsilon$ with $A/(1-\varepsilon)<7/3$; the two bounds of L15000
  on its inputs, stated as the exact value of one profile with no
  assumption on its form; and the bound $d_\tau\ge1-L$ for $0<L<1$ and
  every $A,\varepsilon,\tau$, which rules out $L\le\tau$ in (b). Where
  the family on file above applies, $1-L$ is the larger of the two
  bounds for $L<0.5356...$ only.

**The search behind "new".** On 2026-12-24 (UTC) the ledger, the theory
and research pages and the library cards were searched for `funnel`,
`predecessor profile`, `core slope`, `axiomatic`, `abstract transfer`,
`free parameters`, `any horizon`, `longer horizon`, `horizon L`,
`d_tau`, `d_(1/2)`, `long core`, `side branch`, `half floor`,
`above the floor`, `parity system`, `power saving`, `late arrivals` and
`one progression`, and for every page that cites L15000. Apart from this
claim and the pages that cite it, no page states the transfer for a map
other than $3x+1$, or for a core count above a floor at parameters other
than $(9/4,1/64,16)$. No literature search was made.

## Standing

Proved at tier 0. The card's author derived the argument from the cited
claims; the construction of clause (a) is that of L15000 and L13529. No
review under `docs/verification.md` is filed, and no Lean declaration
covers the claim.

Clause (a) and clause (c) rest on no other claim. **Clause (b) rests on
an unreviewed count**: L13795 is at tier 0, with a long proof and no
independent review. If it were withdrawn, the lower bound for the
profile, and with it the threshold, would follow from
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782 (tier 0)]],
which has the same count with a larger constant; section 8 of the proof
page says how. L13795 takes ideas and comparisons from L13782, so the
two do not stand as independent confirmations. The axioms, the
equivalence of the two notions of an admissible slope and the bound
$\Phi(\lambda)\le1-\lambda$ use neither.

**Dependency roles.**

- [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 supplies the lower bound for the profile]]:
  the count in its statement for a general target $z$, at $e=0$, with
  the bound on Syracuse steps. The prescribed classes and the bound on
  ordinary steps are not used. It enters (b) only. Tier 0.
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 supplies the definition of an admissible slope for $3x+1$, and its clause (a)]]:
  an admissible slope at most $7/3$ gives L527. Both enter (b) only.
  Tier 0, with a Lean check of that clause outside the corpus's Lean
  tree.

## How to verify

Read the [proof page](_proof.md). The steps to press are these.

- $K$ depends on $A,\varepsilon,L,\tau,\eta,a$ and $D$ only, and is
  chosen before $Y$ and the head (sections 2 and 4).
- A root that moves down is again a root, and the total clock back to
  $y$ is a geometric sum (section 4).
- Every suffix of the lengthened list passes at $A$ and the margin
  survives, for a charge that may take any value in $[0,1]$ (section 5).
- The profile is a minimum over all targets of at most $\lambda H$
  bits, and the root satisfies $b(v)\le\lambda(H-c_1)$ (section 4).

Then rerun the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/evidence/main.py

It tests the finite steps of the proof, not the upper exponents.

## Roadmap

- Towards
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]: prove
  $d_\tau<1-\tau$ for one $\tau$ and one choice of
  $A,\varepsilon,L$ with $A/(1-\varepsilon)<7/3$. Increasing
  any one parameter with the others fixed can only reduce the
  count by (c). The ratio sets the allowed margin, while the
  test on each proper suffix uses $A$ itself. This gives L527
  without using it as an input.
- Whether $d_\tau$ tends to 0 as $L\to\infty$ for $3x+1$ is not settled
  here. It would be enough, at any one $\tau$.
- An independent review of L13795 would remove the main uncertainty of
  clause (b).
