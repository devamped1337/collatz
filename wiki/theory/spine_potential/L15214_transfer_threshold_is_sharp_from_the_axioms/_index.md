---
name: theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms
desc: |
  A funnel system with one chain that grows by a factor near 3/2 and
  floor(x/3) elsewhere has the profile 1 - lambda of 3x + 1, one-bit
  growth, zero-charge runs shorter than the bit length and no
  admissible slope. Its core count has exponent exactly 1 - tau when
  A/(1 - eps) > 1 or L > (1 - tau)/log2 3, so there no argument from
  these hypotheses gives a threshold above 1 - tau. Nothing for 3x + 1
  itself; L527 stays open.
tags: []
sources: []
id: L15214
statement: |
  Funnel systems, lists, admissible slopes, the count D_tau(h) and its
  upper exponent d_tau at a core slope A > 0, a margin 0 < eps < 1 and
  a horizon L > 0, N_D(v, H) and the profile Phi are those of L15213,
  and b is the bit length. A zero-charge run at x is a sequence x, S x,
  ..., S^(n-1) x of n >= 1 terms, each of charge 0. The chain model has
  Omega = Omega_0 = the positive integers, the chain z_0 = 17,
  z_(i+1) = z_i + floor(z_i/2) + 1 and Z = {z_0, z_1, ...}; S(z_i) =
  z_(i+1), S(1) = S(2) = 1 and S(x) = floor(x/3) for every other x;
  c(z_i) = 1 when i is a positive square, c(z_i) = 0 for the other i,
  and c(x) = 1 for x not in Z.
  (a) The chain model is a funnel system with (c_1, c_2, c_3) =
  (1, 2, 2), hence also with (1, 6, 2), and every zero-charge run at x
  has fewer than b(x) terms.
  (b) No real a >= 0 is admissible.
  (c) For every integer v >= 1 and real X >= 9 v, at least X/(9 v)
  integers 1 <= x < X have S^p(x) = v for some 0 <= p <= log2 X; and
  Phi(lambda) = 1 - lambda for 0 < lambda < 1.
  (d) For every A > 0, eps, L and 0 < tau < 1, d_tau >= 1 - tau.
  D_tau(h) < (9/2) 2^(h - floor(tau h)) for every h with A > 1 - eps
  and h > A/((A + eps - 1) L), and for every h >= 2/tau with
  (L log2 3 - 1 + tau) h > 1 + log2 3. So d_tau = 1 - tau when
  A > 1 - eps or L > (1 - tau)/log2 3.
  (e) Let A > 0, 0 < eps < 1 and L > 0, and let theta be a real
  function on (0, 1). Suppose that d_tau >= theta(tau) for every tau in
  (0, 1) in every funnel system in which (G) holds with c_1 = 1, every
  zero-charge run at every x has fewer than b(x) terms,
  Phi(lambda) >= 1 - lambda for 0 < lambda < 1, and some real
  a > A/(1 - eps) is not admissible. Then theta(tau) <= 1 - tau for
  every tau in (0, 1) with A > 1 - eps or L > (1 - tau)/log2 3; so for
  every tau in (0, 1) when A > 1 - eps or L >= 1/log2 3.
  [map: chain model S on the positive integers]
status: proved
tier: 0
depends_on: [L15213]
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/_proof|_proof]]: The preimages of the chain model and its three axioms, its zero-charge
runs shorter than the bit length, a chain list whose score grows
without bound, the predecessor input from base-3 intervals, and the
count: a list off the chain is short by the margin or by the horizon,
so a counted start divides by 3 down to a chain element above the
floor. The lower bound is the transfer of L15213, and the consequence
follows.

[[theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/evidence/_index|evidence/]]: Exact checks of the finite steps of the proof in the chain model: the
chain, the preimages and the axioms, the zero-charge runs, the chain
list, the predecessor input, the two sums of the count, the two
length bounds for lists off the chain, and the set of counted starts
on small shells. No exponent is tested.

***

**A funnel system with the predecessor profile of $3x+1$, one-bit
growth, zero-charge runs shorter than the bit length and every slope
failing has core count exponent exactly $1-\tau$ when
$A/(1-\varepsilon)>1$ or $L>(1-\tau)/\log_23$; so there the transfer of
L15213 cannot give more than $1-\tau$ from these hypotheses.**

## Statement

Funnel systems, lists, admissible slopes, the count $D_\tau(h)$ and its
upper exponent $d_\tau$ at a core slope $A>0$, a margin
$0<\varepsilon<1$ and a horizon $L>0$, the number $N_D(v,H)$ and the
profile $\Phi$ are those of
[[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/_index|L15213]],
and $b$ is the bit length. A *zero-charge run* at $x$ is a sequence
$x,Sx,\ldots,S^{n-1}x$ of $n\ge1$ terms, each of charge 0.

**The chain model.** $\Omega=\Omega_0$ is the set of positive
integers. The chain is
$$
 z_0=17,\qquad z_{i+1}=z_i+\lfloor z_i/2\rfloor+1,\qquad
 Z=\{z_0,z_1,\ldots\}.
$$
Put $S(z_i)=z_{i+1}$, $S(1)=S(2)=1$, and $S(x)=\lfloor x/3\rfloor$ for
every other $x$. The charge is $c(z_i)=1$ when $i$ is a positive square
($i=1,4,9,\ldots$), $c(z_i)=0$ for the other $i$, and $c(x)=1$ for
$x\notin Z$.

**Claim.**

- **(a) The axioms.** The chain model is a funnel system with
  $(c_1,c_2,c_3)=(1,2,2)$, hence also with $(1,6,2)$, and every
  zero-charge run at $x$ has fewer than $b(x)$ terms.
- **(b) The slopes.** No real $a\ge0$ is admissible.
- **(c) The input.** For every integer $v\ge1$ and real $X\ge9v$, at
  least $X/(9v)$ integers $1\le x<X$ have $S^p(x)=v$ for some
  $0\le p\le\log_2X$; and $\Phi(\lambda)=1-\lambda$ for $0<\lambda<1$.
- **(d) The count.** For every $A>0$, $\varepsilon$, $L$ and
  $0<\tau<1$, $d_\tau\ge1-\tau$. Also
  $D_\tau(h)<\tfrac92\,2^{h-\lfloor\tau h\rfloor}$ for every $h$ with
  $A>1-\varepsilon$ and $h>A/((A+\varepsilon-1)L)$, and for every
  $h\ge2/\tau$ with $(L\log_23-1+\tau)\,h>1+\log_23$. So
  $d_\tau=1-\tau$ when $A>1-\varepsilon$ or $L>(1-\tau)/\log_23$.
- **(e) The consequence.** Let $A>0$, $0<\varepsilon<1$ and $L>0$, and
  let $\theta$ be a real function on $(0,1)$. Suppose that
  $d_\tau\ge\theta(\tau)$ for every $\tau$ in $(0,1)$ in every funnel
  system in which (G) holds with $c_1=1$, every zero-charge run at
  every $x$ has fewer than $b(x)$ terms, $\Phi(\lambda)\ge1-\lambda$
  for $0<\lambda<1$, and some real $a>A/(1-\varepsilon)$ is not
  admissible. Then $\theta(\tau)\le1-\tau$ for every $\tau$ in $(0,1)$
  with $A>1-\varepsilon$ or $L>(1-\tau)/\log_23$; so for every $\tau$
  in $(0,1)$ when $A>1-\varepsilon$ or $L\ge1/\log_23$.

The proof is on the [proof page](_proof.md).

## What it says

Clause (a) of L15213 turns a failing slope into a lower bound for the
core count: $d_\tau\ge\Phi(\lambda)$ for every $\lambda>\tau$. With the
profile $1-\lambda$, which clause (b) of L15213 gives for $3x+1$, the
threshold is $1-\tau$, and so $d_{1/2}<1/2$ is what that route to
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] asks for.
This claim shows that, whenever $A/(1-\varepsilon)>1$ or the horizon
$L$ is at least $1/\log_23=0.6309...$, the threshold cannot be raised
by any argument that uses only those hypotheses, together with one-bit
growth and zero-charge runs shorter than the bit length. The chain
model has all of them, and in it the count has exactly the exponent
$1-\tau$, whatever argument is used to bound it from below.

The model matches $3x+1$ in the hypotheses of the transfer. It
satisfies the axioms with the constants $(1,6,2)$ that L15213 gives for
$3x+1$, it grows by at most one bit a step, its zero-charge runs are
shorter than the bit length, as those of $3x+1$ are (section 8 of the
proof page), and its profile is $1-\lambda$ on $(0,1)$, so every lower
bound on the profile there that holds for $3x+1$ holds in it. Its bad
orbit is the chain, which tends to infinity with charges at the squares,
of density zero, so that every slope fails. Every other orbit falls by
division by 3, to the fixed point 1 or into the chain. A counted start
must enter the chain at an element above the floor, because a list off
the chain is short: by the margin when $A+\varepsilon>1$, and because
division by 3 soon takes it below the floor when $L>(1-\tau)/\log_23$.
Few starts enter the chain above the floor: that is the upper bound in
(d).

**Beside L15000.** The card of
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0)]]
lists this gap: "Clause (c) is about inputs of the form $P$ only. It
does not say that $d_\tau\ge1-\tau$ is the best consequence of a
failing slope." At its parameters $(9/4,1/64,16)$ both conditions of
(e) hold. Clause (e) says that, at fixed $A,\varepsilon,L$ with
$A/(1-\varepsilon)>1$ or $L\ge1/\log_23$, $1-\tau$ is the best lower
bound for $d_\tau$, as a function of $\tau$, that follows from a
failing slope together with the three axioms of L15213, one-bit
growth, zero-charge runs shorter than the bit length and the profile
$1-\lambda$. So the gap is answered at the level of these hypotheses
only; for $3x+1$ itself it stays open (see below). The Roadmap of
L15000 asks whether starts taken from many failing lists can raise the
threshold. In the chain model every slope fails and still
$d_\tau=1-\tau$, so no such argument from these hypotheses can. An
argument that raises it for $3x+1$ must use more of its arithmetic.

## What it does not give

- **L527 is not proved, and no count of $3x+1$ is bounded.** At the
  half floor and every horizon $L\ge16$ the best bound on file with no
  hypothesis is $d_{1/2}\le0.96446$, from
  [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (tier 0)]],
  as L15213 explains; the route asks for less than $0.5$. This claim
  shows that at these horizons the $0.5$ cannot be relaxed by an
  argument from the hypotheses of (e). So at the half floor the route
  still needs an upper bound for $d_{1/2}$ that saves $0.5$ where
  $0.03554$ is proved, a factor of $14.06...$, or an argument that uses
  the arithmetic of $3x+1$. At a general floor the saving asked for is
  $\tau$.
- **Nothing about $3x+1$ itself.** For $3x+1$ no slope is known to
  fail, and an implication "a failing slope gives $d_\tau\ge\theta(\tau)$"
  with $\theta(\tau)>1-\tau$ may hold there for reasons of its
  arithmetic. The chain model has none of that arithmetic: which rule
  applies at $x$ depends on whether $x$ is in the inserted chain $Z$,
  not on a residue class of $x$ to a fixed modulus; off the chain it
  divides by 3. It has a single bad orbit. For one orbit of $3x+1$,
  [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528, clause (e) (tier 0)]],
  bounds the starts that reach it above the floor by
  $2^{(1-\tau/40)h}$ up to a factor $O(h^2)$, a cap above $1-\tau$.
- **Nothing for $A/(1-\varepsilon)\le1$ with a short horizon.** The
  upper bound in (d) needs a list off the chain to be short. The margin
  forces this when $A+\varepsilon>1$, and the horizon when
  $L>(1-\tau)/\log_23$. When $A+\varepsilon\le1$ and
  $L\le(1-\tau)/\log_23$ neither does, and the card gives only
  $d_\tau\ge1-\tau$. There the model need not show the threshold sharp:
  at $(A,\varepsilon,L,\tau)=(1/2,1/4,1/4,1/2)$ every start of 12 bits
  is counted (item 8 of the evidence). For $3x+1$, clause (c) of
  L15213 gives $d_\tau\ge1-L$, so such parameters with $L\le\tau$ are
  of no use to the route anyway; those with
  $\tau<L\le(1-\tau)/\log_23$, which exist only for
  $\tau<1/(1+\log_23)=0.3868...$, are not covered.
- **Other hypotheses an argument might add are not covered.** Clause
  (e) extends to any further hypothesis that the chain model satisfies
  (section 7 of the proof page). It says nothing about an argument that
  also assumes a property the model lacks. A model with the same
  exponent whose map is given by one affine rule on each residue class
  of a fixed modulus is not built here.
- **The model is not a control map.** It is not of the form
  $mx+d$. Like $3x-1$ and $5x+1$, on which clause (a) of L15213 also
  holds, it is a system where the analogue of the conjecture fails: its
  chain is an orbit that tends to infinity.

## What was on file and what is new

- **On file: the transfer and the profile.** Clause (a) of L15213 gives
  $d_\tau\ge\Phi(\lambda)$ from a failing slope in every funnel system,
  and its clause (b) gives $\Phi(\lambda)=1-\lambda$ for $3x+1$, so the
  threshold $1-\tau$. Its card says that the threshold is not raised
  for $3x+1$, at any choice of the parameters.
- **On file: bounds on inputs and on single targets.** Clause (c) of
  L15000 shows that no predecessor input of its form $P$ gives more
  than $1-\tau$. Clauses (b) and (c) of L13528 make $1-\tau$ the exact
  exponent of the starts that reach one well chosen target above the
  floor within $2^{o(h)}$ odd steps, for $3x+1$. These bound one kind
  of input or one target; they do not bound what a failing slope can
  give.
- **On file: models with an inserted divergent orbit.**
  [[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34 (tier 1) adjoins to the shortcut map a ray with sizes $\lceil3d/2\rceil$]],
  which is the rule of the chain here on odd elements, and shows that
  nothing derived from the axioms of L32 excludes a divergent orbit.
  [[theory/g2_divergence/b2/L49_two_track_witness/_index|L49 (tier 0) runs two conjugated copies of the map to show that those axioms bound no density of the bad set]],
  and
  [[research/spine_potential/no_divergent_orbit_l529/leads/ghost_model_strength_ladder/_index|the lead on ghost models proposes the method as a test of what a body of proved facts can give]].
  The method of a model that satisfies the hypotheses and fails the
  conclusion is theirs. Their axioms are counts of sizes, branch
  geometry and equidistribution of itineraries, with no charges,
  slopes or predecessor profile, and the ray of L34 has no preimages
  outside itself, while the chain here receives the starts that divide
  down to it. Their models show that axioms do not exclude a divergent
  orbit, or do not bound the density of the bad set; the model here
  bounds the number of starts with long lists above a floor.
  [[theory/models_computation/pair_trace/L6069_changing_label_forest/_index|L6069 (tier 0) adds the missing predecessors to a ray of this kind]],
  and does not claim the counting axioms of L32 for the result.
- **On file: changed forms of the shortcut map.**
  [[theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_index|L14086]]
  and
  [[theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape/_index|L14416 (both tier 0) change the shortcut map at few inputs, keep stated local properties of it, and send a set of starts of positive density to infinity]].
  They show that those properties do not exclude divergence. Neither
  speaks of slopes, lists or a floor.
- **On file: synthetic models that cap a count.** The axioms (i) to
  (vii) of the congruence counting class of
  [[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15 (tier 0) give lower counts of the predecessors of a target]].
  [[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88 (tier 0) builds a synthetic model of these axioms at level 1 with $\Theta((\log x)^2)$ elements up to $x$]],
  and
  [[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89 (tier 0) one at level 2 with counting exponent at most $\log_2(191/125)<0.6118$]].
  So no derivation from those axioms at level 1 certifies a power of
  $x$, and none at level 2 certifies a larger exponent than that.
  [[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113 (tier 0) does the same at level 3]],
  and
  [[theory/g2_divergence/c2/L164_level4_barrier_bracket/_index|L164 (tier 0) at level 4]],
  with the model of L432. This is the method used here: the small count
  of one model caps what the axioms can give. The axioms are others,
  on classes modulo powers of 3, and the count is that of the whole
  model. It has no charges, slopes, floor or predecessor profile.
- **On file: other limits of axioms.**
  [[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16 (tier 0)]],
  and
  [[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57 (tier 0), which extends it]],
  use counter-models to show that a completeness statement is not
  derivable at a given level from the axioms of L15. L4411, L4412 and
  L4413 (all tier 0) build sequences of integers that tend to infinity
  and are not orbits, to show that bounds on a polynomial attached to
  an orbit do not follow from properties of its sizes and depths, or
  from a count of the departures from the map. They concern other
  objects and other hypotheses.
- **On file: a report on the other half of the route.** The way from the
  count to L527 has two steps: from the count to an admissible slope,
  and from a slope of at most $7/3$ to L527, by clause (a) of
  [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0)]].
  [[research/g1_tower/power_saving_count_l13523/_index|The research page on that claim, under "Sharpness of 7/3 and other weights", reports a limit of the second step]]:
  a parity word, not known to belong to an integer, that has the
  property which L527 excludes on divergent orbits, and along which the
  bound of every slope above $7/3$ holds. So a slope above $7/3$ cannot
  give L527 from the positions of the runs alone. The report has no
  tier and concerns no count of starts; the claim here concerns the
  first step only.
- **New here.** The chain model, with the properties (a) to (d),
  and the consequence (e): the threshold $1-\tau$ of the transfer is
  sharp for every argument from its hypotheses with the profile of
  $3x+1$, one-bit growth and zero-charge runs shorter than the bit
  length, whenever $A/(1-\varepsilon)>1$ or $L>(1-\tau)/\log_23$.

**The search behind "new".** On 2026-12-24 (UTC) the ledger, the
theory and research pages and the library cards were searched for
`sharpness`, `cannot be raised`, `best consequence`, `chain model`,
`floor(x/3)`, `funnel system`, `from the axioms`, `axioms alone`,
`one bad orbit`, `toy model`, `model system`, `counter-model`,
`countermodel`, `every slope fails`, `failing slope`,
`predecessor profile`, `many failing lists`, `divergent orbit`,
`divergent model`, `abstract map`, `modified map`, `ghost`,
`ghost ray`, `ceil(3`, `witness system`, `two-track`, `synthetic`,
`shunt`, `consistent with a`, `no argument valid` and
`no argument whose`, and for every page that cites L15000. Of the maps
found that satisfy a list of axioms, or keep a list of properties, and
fail a conclusion, the nearest are named above. Claims of the area
g2_divergence build on them, such as L71, L98, L99 and L437 for the
axioms of L32 and their extensions. Other claims beside L14086 and
L14416, such as L13873 and L14372, change the shortcut map. The word
`countermodel` also marks many examples against one estimate, one step
of an argument or one fragment of arithmetic. L4411 to L4413 are named
above; others are the coefficient arrays of L1163, the functions of
L1164 and the two-element cycle described on the card of L159. No page
found builds a map that satisfies the hypotheses of the transfer and
has core count exponent $1-\tau$. No literature search was made.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claim. No review under `docs/verification.md` is filed, and no
Lean declaration covers the claim.

Clauses (a), (b), (c) and (e), and the upper bound in (d), use only the
definitions of L15213. **The lower bound $d_\tau\ge1-\tau$ in (d) rests
on an unreviewed claim**: clause (a) of L15213, at tier 0. The
consequence (e) does not use that lower bound.

**Dependency roles.**

- [[theory/spine_potential/L15213_axiomatic_count_to_orbit_transfer/_index|L15213 supplies the definitions and the transfer]]:
  the funnel system, lists, admissible slopes, $D_\tau$, $d_\tau$,
  $N_D$ and $\Phi$, in whose terms the claim is stated, and its clause
  (a), which gives the lower bound in (d). Its clause (b) is cited for
  comparison only. Tier 0.

## How to verify

Read the [proof page](_proof.md). The steps to press are these.

- At most one of $3u,3u+1,3u+2$ is a chain element, and the list (2)
  of preimages is complete (section 2).
- A zero-charge run between two squares is shorter than the bit
  length, because $((n-2)^2+5)/2>0$; the two differ by more than this
  amount (section 3).
- The losses in the interval argument, for $v\ge2$ and for $v=1$
  (section 5).
- A list off the chain is short, by the margin when
  $A+\varepsilon>1$ and by $3^{j-1}2^t<2^h$ for a long horizon, and a
  counted start divides by 3 down to the first chain element it meets
  (section 6).

Then rerun the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L15214_transfer_threshold_is_sharp_from_the_axioms/evidence/main.py

It tests the finite steps of the proof, not the exponents.

## Roadmap

- Towards
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]: prove
  $d_\tau<1-\tau$ for $3x+1$ at one $\tau$ and one choice of
  $A,\varepsilon,L$ with $A/(1-\varepsilon)<7/3$, as clause (b) of
  L15213 asks. By this claim, when $A/(1-\varepsilon)>1$ or
  $L>(1-\tau)/\log_23$, no argument from the hypotheses of (e) puts a
  larger number in the place of $1-\tau$. The claim does not use L527.
- Whether an argument that uses the arithmetic of $3x+1$, for instance
  starts drawn from many failing lists, can raise the threshold above
  $1-\tau$ is open.
- A direct proof of $d_\tau\ge1-\tau$ in the chain model, by starts
  that divide down to a chain element just above the floor and then run
  along the chain, would make the exact exponent in (d) independent of
  clause (a) of L15213.
- A model with the same exponent whose map is given by one affine rule
  on each residue class of a fixed modulus would extend (e) to
  arguments that assume that property.
