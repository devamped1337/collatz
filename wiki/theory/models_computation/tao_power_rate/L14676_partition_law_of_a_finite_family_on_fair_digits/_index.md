---
name: theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits
desc: |
  For a finite family of affine starts on fair digits, the
  probability of a given partition into j >= 3 classes at
  date n, multiplied by n^(j(j-1)/4), has a limit. This
  limit can vanish. The result concerns the classes at
  date n. Permanent classes of integers are in L14720.
tags: []
sources:
  - "u/lean_assurance_lab, The first counted merger in a family of Collatz trajectories, rStation 372, version 1, C1410"
id: L14676
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on the integers and let J_n(x)
  count the odd T^i x with 0<=i<n. Let S be a finite set of
  maps alpha(x)=3^a x+b with integers a>=0 and b. Take u
  uniform modulo 2^n. At date n put two maps of S in one
  class if T^n alpha(u) and a+J_n(alpha(u)) agree for them.
  This gives a partition pi_n of S that depends on u modulo
  2^n only. Let Q be a partition of S into j>=3 blocks. Put
  p=j(j-1)/2, Y_alpha(n)=2(a+J_n(alpha(u)))-n and, when
  pi_n=Q, let Y^Q(n) be the vector of the j values of
  Y_alpha(n) on the blocks in increasing order. Let V be the
  Vandermonde product, phi the standard normal density,
  W={z_1<...<z_j}, and for bounded continuous F on the closure
  of W let I_j(F) be the integral over W of F V times the
  product of the phi(z_i), divided by the product of i! from
  i=0 to j-1. Put c_j=I_j(1).
  (a) For a residue r modulo 2^t with pi_t=Q let L(r) be the
  constant L of L14181 for the family 3^P U+c with one
  alpha from each block, P=a+J_t(alpha(r)),
  c=T^t alpha(r). Let Lambda_t(Q) be 2^(-t) times the sum
  of L(r) over these r. Then Lambda_t(Q) is nondecreasing
  in t and has a finite limit Lambda(Q)>=0, and
  Lambda(Q)-Lambda_t(Q)=O(t^(-j/2+e)) for every e>0, with a
  constant depending on S and e.
  (b) n^(p/2) E[1_{pi_n=Q} F(Y^Q(n)/sqrt(n))] tends to
  Lambda(Q) I_j(F) for every such F. In particular
  n^(p/2) Pr(pi_n=Q) tends to c_j Lambda(Q). Here
  c_j=E|V(Z)|/(j! times the product of i! from i=0 to j-1)
  for a standard normal vector Z of length j, and
  c_3=1/(4 sqrt(pi)).
  (c) Lambda(Q) is also the limit of
  E[1_{pi_n=Q} |V(Y^Q(n))|]. If S has exactly j elements
  and Q separates all of them, Lambda_t(Q)=Lambda(Q) for
  every t>=0, and this is the constant L of L14181 for S.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14181, L14552, L14558]
created: 2026-12-24T10:32:24Z
updated: 2026-12-26T11:06:05Z
---

# theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_proof|_proof]]: Restart each digit prefix whose partition is the given one and
apply the limit law for a family with no coalesced pair. A finer
partition at the restart needs more classes, which costs a
higher power of the restart date.

[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/evidence/_index|evidence/]]: Enumerates all residues to a finite date for a family of five
maps. Checks that partitions coarsen, that each restarted
family reproduces the original paths, and that the count behind
the constant grows with the restart date. The printed scaled
probabilities are observations and prove nothing.

***

**For a finite family of affine starts on common fair digits, the
law of the partition into coalesced classes has one constant for
each partition with at least three classes.**

## Statement

On the integers let $T(2x)=x$, $T(2x+1)=3x+2$ and let $J_n(x)$
count the odd sites $T^ix$ with $0\le i<n$. Let $S$ be a finite
set of maps $\alpha(x)=3^ax+b$ with integers $a\ge0$ and $b$.
Take $u$ uniform modulo $2^n$. The *state* of $\alpha$ at date
$n$ is the pair
$(T^n\alpha(u),\ a+J_n(\alpha(u)))$. Let $\pi_n$ be the partition
of $S$ into the classes of maps with equal states. It depends on
$u$ modulo $2^n$ only.

Let $Q$ be a partition of $S$ into $j\ge3$ blocks and put
$p=\binom j2$. Write
$Y_\alpha(n)=2(a+J_n(\alpha(u)))-n$. On $\{\pi_n=Q\}$ this is
constant on each block of $Q$. Let $Y^Q(n)$ be the vector of the
$j$ values in increasing order. Put
$\Delta(z)=\prod_{i<i'}(z_{i'}-z_i)$,
$W=\{z\in\mathbb R^j:z_1<\cdots<z_j\}$, let $\varphi$ be the
standard normal density and, for bounded continuous $F$ on
$\overline W$,
$$
 I_j(F)=\frac1{\prod_{i=0}^{j-1}i!}
        \int_WF(z)\,\Delta(z)\prod_{i=1}^j\varphi(z_i)\,dz,
 \qquad c_j=I_j(1).                                             \tag{1}
$$

* **(a)** Let $r$ be a residue modulo $2^t$ on which $\pi_t=Q$.
  Choose one $\alpha$ from each block and let $L(r)$ be the constant
  $L$ of
  [[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
  for the family $3^{P_\alpha}V+c_\alpha$, where
  $P_\alpha=a+J_t(\alpha(r))$ and $c_\alpha=T^t\alpha(r)$. Put
  $\Lambda_t(Q)=2^{-t}\sum_rL(r)$ over these $r$. Then
  $\Lambda_t(Q)$ is nondecreasing in $t$, it has a finite limit
  $\Lambda(Q)\ge0$, and
  $\Lambda(Q)-\Lambda_t(Q)=O_{S,\epsilon}(t^{-j/2+\epsilon})$ for
  every $\epsilon>0$.
* **(b)** For every bounded continuous $F$ on $\overline W$,
  $$
   n^{p/2}\,\mathbb E\bigl[\mathbf1_{\{\pi_n=Q\}}
       F(Y^Q(n)/\sqrt n)\bigr]\longrightarrow\Lambda(Q)\,I_j(F).  \tag{2}
  $$
  In particular $n^{p/2}\Pr(\pi_n=Q)\to c_j\Lambda(Q)$. Here
  $c_j=\mathbb E|\Delta(Z)|/(j!\prod_{i=0}^{j-1}i!)$ for a
  standard normal vector $Z$ in $\mathbb R^j$, and
  $c_3=1/(4\sqrt\pi)$.
* **(c)** Also
  $\Lambda(Q)=\lim_n\mathbb E[\mathbf1_{\{\pi_n=Q\}}|\Delta(Y^Q(n))|]$.
  If $|S|=j$ and $Q$ separates all the maps, then
  $\Lambda_t(Q)=\Lambda(Q)$ for every $t\ge0$, and this number is
  the constant $L$ of L14181 for the family $S$.

## What it says

Once two maps have equal states they keep them, so $\pi_n$ only
coarsens. If $\Lambda(Q)>0$, the probability of partition $Q$ at
date $n$ has order $n^{-p/2}$, with one factor $n^{-1/2}$ for
each pair of classes. If $\Lambda(Q)=0$, the probability is
$o(n^{-p/2})$. The factor $c_j$ and the limiting
shape of the ordered counts depend on $j$ alone. The whole
influence of the family and of $Q$ is in the single number
$\Lambda(Q)$. Given $\pi_n=Q$ with $\Lambda(Q)>0$, the scaled
counts $Y^Q(n)/\sqrt n$ have the limiting density proportional to
$\Delta\prod\varphi$ on $W$, the same for every family.

Summing (2) over the finitely many partitions with $j$ blocks gives
$n^{p/2}\Pr(|\pi_n|=j)\to c_j\sum_{|Q|=j}\Lambda(Q)$. For four
consecutive starts $u,u+1,u+2,u+3$ the six partitions into three
classes together have a probability of order at most $n^{-3/2}$, and
the four-class partition has order at most $n^{-3}$.

The exponent and the limiting shape are those of L14181 for $j$
starts. The constant is an average of the constants of L14181 over
the restarted families of (a).

## What it does not give

The constant $\Lambda(Q)$ can be zero, and then (2) says only that
the probability is $o(n^{-p/2})$. Among nine consecutive starts there
is always a pair $8v+4,8v+5$, which coalesces within three steps, so
the partition into nine single maps has $\Lambda=0$. The statement
does not say which partitions have $\Lambda(Q)>0$, and it computes
no value of $\Lambda(Q)$. The family $S$ is fixed; nothing is
uniform in $S$.

The digits are fair digits read up to date $n$. Among the
integers $u\le X$ this describes dates up to about
$\log_2X$. It does not count the integers whose family is sorted into
$Q$ *for ever*, and it does not give the law of the components, or
of any invariant function, on the classes. For three or more classes
both are in
[[theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/_index|L14720]],
under the Subspace Theorem, and for pairs in
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]].
For a family of any finite size, the law of the values of a mark
when two values occur is the test formula of
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]],
under the Subspace Theorem; the same claim bounds the probability of
three or more values among the integers up to $X$ by
$O((\log X)^{-3/2})$.
For three or more classes, L14720 compares the paths on integers with
coalescing Brownian motions beyond a fair prefix and counts the
classes that join late; neither step is part of the present claim. Changing
the sign in $3x\pm1$ and negating all $b$ gives the same law, so the
statement does not separate the two maps.

## What was on file and what is new

* L14181 gives the limit law and the constant for the event that *no*
  pair of the family has coalesced. This is the case in (c). Its text
  credits *The first counted merger in a family of Collatz
  trajectories* with the earlier bound for the exponent.
* [[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
  gives the order of the probability of at least $k$ classes for all
  starts in a window, with constants that are not identified, and a
  bound $O((D/\sqrt m)^p)$ for a specified family, used here.
* [[theory/models_computation/tao_power_rate/L14502_runs_of_one_charge/_index|L14502]]
  has the constants of a partition into two blocks when $S$ is a
  fixed window of translates: the limits $H^\pm(S\mid R)$ of the means
  of the positive and negative parts of the count gap on the event that
  the partition is $\{S,R\}$. In
  `charge_pattern`, `paper/parts/p02_two_starts/short_intervals.tex`,
  they give the probability of a pattern of charges on the window. That
  proof also exposes a prefix and discards the prefixes with three or
  more classes, by their probability $O(k^{-3/2})$. The present proof
  carries this step to $j\ge3$ blocks and to maps of different degrees.
* [[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
  uses the partition at a date to write the pair constants on a finite
  set as a sum of cuts. It concerns the scale $n^{-1/2}$ of two
  classes.
* [[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
  has the constants of two blocks for a general family; it is
  `tracks_last_split` in
  `paper/parts/p02_two_starts/several_tracks.tex`. For a split of the
  family into two blocks $A,A^c$ its weight $w_A$ is the limit of a
  nondecreasing sequence in $m$: $2^{-m}$ times the sum, over the
  prefixes of length $m$ whose partition is $\{A,A^c\}$, of the pair
  distance of the restarted maps.
  The weight is positive exactly when some prefix has that partition,
  and the distance of L14558 between two maps is the sum of the weights
  of the splits that separate them. So $\Lambda_t(Q)$ in (a) is the
  analogue for $j\ge3$ blocks of the weight at date $m$, built by the
  same restart. For two blocks positivity is decided there. For
  $j\ge3$ blocks a prefix with partition $Q$ is necessary for
  $\Lambda(Q)>0$, since $\Lambda_t(Q)$ is a sum over such prefixes, and
  it is not sufficient: for the nine consecutive starts above, the
  partition into single maps is present at date $0$ and has
  $\Lambda=0$.
  [[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
  shows that some split with a single map on one side has positive
  weight, and
  [[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
  carries the weights to the maps $3^au+I$ with $a\in\mathbb Z$ and
  $I\in\mathbb Z[1/3]$. All three concern two blocks.
* The exponent $3/2$ of L14561 is $p/2$ at $j=3$. Its proof bounds the
  fair probability of three or more classes at date $m$ by
  $O(m^{-3/2})$, from L14181 and a union bound over triples, and this
  gives its bound $O((\log X)^{-3/2})$ for three or more values among
  the integers up to $X$. Clause (b) at $j=3$, with the bound (10) of
  the proof for four or more classes, turns the fair bound into the
  limit $m^{3/2}\Pr(|\pi_m|\ge3)\to c_3\sum_Q\Lambda(Q)$ over the
  partitions $Q$ of the family into three blocks. L14561 has no
  constant and no limit law for a partition with three or more blocks.
  The present claim has no statement on the integers up to $X$ or on
  the values of a function. L14720 (c) builds on it and gives the
  limit of $(\log_2X)^{3/2}$ times the probability of three or more
  values, under the Subspace Theorem.
* In `paper/parts/p02_two_starts/polynomial_samples.tex` a random
  partition from coalescing Brownian motions gives the joint law of
  marks at polynomial arguments. There the gaps of the starts are of
  polynomial size and the partition has a limit law with positive
  masses. Here the family is fixed and all partitions with two or
  more classes have probability tending to zero.
* [[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059]] and [[theory/models_computation/tao_power_rate/L15060_gaps_between_occupied_residues/_index|L15060]] concern a family that grows with the date. Their
  proofs follow one track $3^du+h_d$ for every integer $d$, where $u$ is
  a uniform 2-adic integer and the intercepts $h_d$ satisfy a
  compatibility condition. L15059 bounds
  the probability that fewer than $s$ tracks agree with the track $d=0$
  at date $n$ by a multiple of $(s/\sqrt n)^a$, for each $a<3$. For fixed
  $s$ the exponent $a/2$ comes close to the exponent $3/2$ of three
  classes, and there is no constant. L15060 gives the limit law of the
  distances to the nearest occupied labels on both sides, at the scale
  $\sqrt n$. Both distances exceed a fixed multiple of $\sqrt n$ with
  positive limiting probability. Neither claim has a constant for a fixed
  family.

New here are the constant of an arbitrary partition with $j\ge3$
blocks, its approximation from below by finite dates with a rate, and
the limit law (2) for it. The constants of two blocks are on file, in
L14561 for a general family and in L14502 for a window of translates,
and so is the case of (c) in which $Q$ separates all the maps, in
L14181.

**The search behind "new".** Run on 2026-12-24 over the ledger
`wiki/lemmas.md`, the theory pages, the research pages and the library
cards, by fixed strings: `Vandermonde`, `counted merger`,
`coalescence class`, `attainable split`, `partition law`,
`last two groups`, `three or more classes`, `at least three classes`,
`three or more groups`, `synchronized classes`,
`first pair to coalesce`, `p=k(k-1)/2`, `j(j-1)/4`, `n^(-3/2)`,
`n^{-3/2}`, `m^{-3/2}`, `n^(p/2)`, `n^{-p/2}`, `4 sqrt(pi)`,
`Lambda(Q)`, `three or more blocks`, `random partition` and
`coalescing Brownian`. The
paper's part on two starts was searched for the same strings. Every
theory or research page of this subject that matched was read at the
matching lines. The cards and proof pages of L14181, L14561 and
L14562 were read in full, with the cards of L14552, L14558 and L14563
and the first section of the proof of L14552. No page or ledger row
gives a constant or a limit law for a partition of a fixed family with
three or more blocks, apart from the partition into single maps in
L14181. The comparison with the ledger covers the claims through L15093
(2026-12-25). No search of the literature was run.

## Standing

Proved at tier 0. The statement and its argument come from a working
text written with Claude Opus (versions 5.5 and 5.6), the model
and versions of each reading and derivation below as well. A
second reader, Claude Opus in a separate fresh context with the charge
to refute the text, read it. The card's author, Claude Opus in a further
separate context that took no part in the working text or in its
reading, derived the proof on the [proof page](_proof.md). The rate in
(a) and clause (c) go beyond the text that the second reader read: the
card's author derived them. Before the card was filed, Claude Opus in one more separate fresh
context derived each step of the proof page again, the rate and
clause (c) included, and ran the evidence program. That reading is
not a review under `docs/verification.md` and confers no tier. Every
reader is a language model in its own context, and none is a human
reader. The writer, the card's author and the readers are one model
family in separate contexts. No independent verification record is
filed.

All the claims it rests on are at tier 0. They were read for the
clause used and were not derived again; the heaviest are L14181, with
the lemma `tracks_product_stability` of
`paper/parts/p02_two_starts/several_tracks.tex` behind it, and the
bounds (3) and (5) of L14552. No published theorem is
assumed beyond those used in the inputs, and the Subspace Theorem is
not used: the parts of L14552 that are used, the bounds (3) and (5) of
its proof, are in the section on fair digits that does not assume it.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
supplies the constant $L$ and the limit law for each restarted family
of $j$ maps, one from each block.
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552, proof (3) and (5)]]
bounds, uniformly in the parameters of a family, the probability that no
pair has coalesced and the mean product of the count differences. This
is used for the $j$ representatives after date $t$ and, at date zero,
for every $j+1$ maps of $S$.
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
supplies that agreement at a date is an equivalence relation, persists
and is read on the low digits.
The proof also uses the drift bound for the normalized intercept in
`eng_pair_chain` (v),
`paper/parts/p07_machinery/two_paths_common_bits.tex`.

## How to verify

In the [proof](_proof.md) check first that the restarted family at
date $t$ is an instance of L14181, with the common shift by $t$ in
the counts. Then check that the event left over at date $t$ needs at
least $j+1$ classes, that the bound of L14552 is used once for each
of the two factors, and the exponent in the Hölder inequality. The
[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/evidence/_index|evidence program]]
checks the steps at finite dates by complete enumeration.

## Roadmap

[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_index|L15334(c), tier 0]]
characterizes $\Lambda(Q)>0$ by a finite prefix and proves
exponential decay in the zero case. It decides the test through
five maps. Decide the test at arbitrary list size, including
the case where no such prefix exists.
L14181 settles three distinct translates with $Q$ the partition
into single maps.

The law for the partition into permanent classes on the positive
integers when three or more classes remain, with independent labels
on its classes, is L14720, under the Subspace Theorem; for the last
two classes it is the test formula of L14561. Carry L14720 to the
shortcut map of $3x-1$. For two
blocks the constants are on file: the weights of L14561 for a general
family, which write the distance of L14558 as a sum over the splits,
and the constants of L14502 for a window of translates. The limit law
(2) for two blocks of a general family is not carried out here.
