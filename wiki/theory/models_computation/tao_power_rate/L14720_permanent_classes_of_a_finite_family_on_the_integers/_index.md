---
name: theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers
desc: |
  Under the Subspace Theorem, a finite family of affine starts
  falls into a given j >= 3 permanent classes for a proportion
  c_j Lambda(Q) (gamma/log_2 X)^(j(j-1)/4) of the integers up
  to X, with the constants of the fair partition law, and the
  classes carry independent labels. For the map of 3x+1 only.
tags: []
sources: []
id: L14720
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  T(2x)=x, T(2x+1)=3x+2 on the integers and let J_t(x) count
  the odd T^i x with 0<=i<t. Let S be a finite set of maps
  alpha(x)=3^a x+b with integers a>=0 and b. For an integer n
  with every alpha(n) positive, two maps of S are in one
  permanent class if T^t alpha(n) and a+J_t(alpha(n)) agree
  for them at some date t. Let pi_inf(n) be the resulting
  partition of S. Fix a finite set F of positive integers,
  possibly empty. The label of x>=1 is the first site of F
  on its orbit, time zero included, or its component if
  there is none; starts are in one component if their
  orbits meet at possibly different times. Let varpi_F be
  the limit law of the label of a uniform integer in [1,X].
  Let Q be a partition of S into j>=3 blocks with one map
  alpha_P chosen in each block P, p=j(j-1)/2, and c_j,
  Lambda(Q) as in L14676. Put gamma=1-(log_2 3)/2 and
  B=log_2 X, and take n uniform on the integers of [1,X]
  with every alpha(n) positive.
  (a) As X tends to infinity, uniformly in sets A_P of
  labels, the probability that pi_inf(n)=Q and the label of
  alpha_P(n) is in A_P for every P is
  c_j Lambda(Q) (gamma/B)^(p/2) prod_P varpi_F(A_P)
  +o(B^(-p/2)). On pi_inf(n)=Q the maps of one block have
  one label except with probability o(B^(-p/2)).
  (b) Let L tend to infinity, W=log_2 L, 0<=y_0<=L, and take
  integers g_1=0<=g_i with 2 sqrt(gamma/W) g_i tending to
  distinct reals x_i, and integers I_1=0, I_i with
  |I_i|<=3^g_i W^A for a fixed A, such that every
  Y_i=3^g_i y+I_i is positive on [y_0,y_0+L). For y uniform
  on the integers there, with classes defined by T^t Y_i and
  g_i+J_t(Y_i), the joint law of the partition of the
  indices into permanent classes and of the labels of the
  Y_i tends in total variation to that of the clusters at
  time 1 of coalescing standard Brownian motions from the
  x_i with independent labels of law varpi_F on the clusters.
  (c) Let f be bounded real on the positive integers with
  f(Tx)=f(x) outside a finite set, zero on nonpositive
  arguments, with natural law nu, and let Psi be bounded on
  R^S and zero at every vector with fewer than j distinct
  coordinates. Then the mean over n<=X of Psi at the vector
  of the f(alpha(n)) is c_j (gamma/B)^(p/2) times the sum
  over the partitions Q of S into j blocks of
  Lambda(Q) E Psi(V_Q), plus o(B^(-p/2)), where V_Q is
  constant on each block with independent draws from nu. If
  S has j elements, the mean of the product over pairs of
  (f(alpha(n))-f(beta(n)))^2 is
  c_j L (gamma/B)^(p/2) j! det(m_(u+v))_(0<=u,v<j)
  +o(B^(-p/2)), with m_k the k-th moment of nu and L the
  constant of L14181 for S.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14006, L14125, L14130, L14131, L14135, L14181, L14401, L14552, L14676]
created: 2026-12-26T10:34:20Z
updated: 2026-12-26T10:34:20Z
---

# theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/_proof|_proof]]: Expose a fair prefix whose length is a fixed fraction of
log_2 X and restart the classes present at its end. On the
remaining window the restarted tracks follow coalescing
Brownian motions, with independent labels on the clusters.
A reflection identity gives the constant of the window.

[[theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/evidence/_index|evidence/]]: Exact checks of the restart, of the intercepts of the count
experiment, of the reflection and moment identities and of two
controls. Seeded samples compare three permanent classes on
integers with fair digits at the date (log_2 X)/gamma. The
samples are far from the limit and prove nothing.

***

**Under the Subspace Theorem, the partition of a finite family of
affine starts into permanent classes on the integers up to $X$ has
the constants of the fair partition law, read at the date
$(\log_2X)/\gamma$, and its classes carry independent labels.**

## Statement

Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
On the integers let $T(2x)=x$, $T(2x+1)=3x+2$ and let $J_t(x)$ count
the odd sites $T^ix$ with $0\le i<t$. Let $S$ be a finite set of maps
$\alpha(x)=3^ax+b$ with integers $a\ge0$ and $b$. For an integer $n$
with every $\alpha(n)$ positive, two maps $\alpha,\beta\in S$ are in
one *permanent class* if their states
$(T^t\alpha(n),\ a+J_t(\alpha(n)))$ are equal at some date $t$; they
are then equal at every later date. Let $\pi_\infty(n)$ be the
partition of $S$ into permanent classes.

Fix a finite set $F$ of positive integers, possibly empty. The
*label* $\lambda_F(x)$ of $x\ge1$ is the first site of $F$ on the
orbit of $x$, time zero included, or the component of $x$ if the
orbit misses $F$. Two starts are in one component if their orbits
meet, at possibly different times. Let $\varpi_F$ be the limit law of
$\lambda_F(x)$ for $x$ uniform on the integers of $[1,X]$; it exists
in total variation by `tracks_label_densities`,
`paper/parts/p02_two_starts/several_tracks.tex`, and by
[[theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_index|L14165]].

Let $Q$ be a partition of $S$ into $j\ge3$ blocks, choose one map
$\alpha_P$ in each block $P$, and put $p=\binom j2$. Let $c_j$ and
$\Lambda(Q)$ be the constants of
[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|L14676]],
$\gamma=1-(\log_23)/2$ and $B=\log_2X$. Take $n$ uniform on the
integers of $[1,X]$ with every $\alpha(n)$ positive.

* **(a)** As $X\to\infty$, uniformly in sets $A_P$ of labels,
  $$
   \Pr\bigl(\pi_\infty(n)=Q,\ \lambda_F(\alpha_P(n))\in A_P
       \text{ for every }P\bigr)
    =c_j\,\Lambda(Q)\Bigl(\frac\gamma B\Bigr)^{p/2}
      \prod_P\varpi_F(A_P)+o\bigl(B^{-p/2}\bigr).               \tag{1}
  $$
  On $\{\pi_\infty(n)=Q\}$ all maps of one block have the same label
  except on an event of probability $o(B^{-p/2})$.
* **(b)** Fix $A>0$. Let $L\to\infty$ through the integers,
  $W=\log_2L$, and let $y_0$ be integers with $0\le y_0\le L$. Let
  $g_1=0\le g_i$, $1\le i\le j$, be integers with
  $2\sqrt{\gamma/W}\,g_i\to x_i$, the $x_i$ pairwise distinct, and
  $I_i$ integers with $I_1=0$ and $|I_i|\le3^{g_i}W^A$, such that every
  $Y_i=3^{g_i}y+I_i$ is positive for $y_0\le y<y_0+L$. Call $i,k$
  permanently joined if $T^tY_i=T^tY_k$ and
  $g_i+J_t(Y_i)=g_k+J_t(Y_k)$ at some date $t$. For $y$ uniform on the
  integers of $[y_0,y_0+L)$, the joint law of the partition of the
  indices into permanently joined classes and of the labels
  $\lambda_F(Y_i)$ tends in total variation to the following law. Run
  coalescing standard Brownian motions from the points $x_i$, take
  their clusters at time $1$ as the partition, and give the clusters
  independent labels of law $\varpi_F$. Here $j\ge1$ is arbitrary.
* **(c)** Let $f$ be a bounded real function on the positive integers
  with $f(Tx)=f(x)$ outside a finite set, extended by zero to the
  nonpositive integers, and let $\nu$ be its natural law. Let $\Psi$
  be a bounded function on $\mathbb R^S$ that is zero at every vector
  with fewer than $j$ distinct coordinates. For $n$ uniform on the
  integers of $[1,X]$,
  $$
   \mathbb E\,\Psi\bigl((f(\alpha(n)))_{\alpha\in S}\bigr)
     =c_j\Bigl(\frac\gamma B\Bigr)^{p/2}\sum_{|Q|=j}\Lambda(Q)\,
        \mathbb E\,\Psi(V_Q)+o\bigl(B^{-p/2}\bigr),             \tag{2}
  $$
  where the sum is over the partitions of $S$ into $j$ blocks and
  $V_Q$ is the vector that is constant on each block of $Q$, with
  independent draws from $\nu$ on the blocks. If $|S|=j$, then
  $$
   \mathbb E\prod_{\{\alpha,\beta\}\subseteq S}
       \bigl(f(\alpha(n))-f(\beta(n))\bigr)^2
     =c_j\,L(S)\Bigl(\frac\gamma B\Bigr)^{p/2}
       j!\,\det\bigl(m_{u+v}\bigr)_{0\le u,v<j}
       +o\bigl(B^{-p/2}\bigr),                                  \tag{3}
  $$
  with $m_k$ the $k$-th moment of $\nu$ and $L(S)$ the constant $L$ of
  [[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
  for the family $S$.

## What it says

On fair digits the partition $Q$ has probability about
$c_j\Lambda(Q)\,m^{-p/2}$ at date $m$, by L14676. Clause (a) says
that among the integers up to $X$ the proportion that keep the
partition $Q$ for ever is the same expression at the date
$m=B/\gamma$. This is the typical number of steps in which a start
of size $X$ comes down to bounded size. Summing (1) over the
partitions with $j$ blocks, the probability that $\pi_\infty(n)$ has
exactly $j$ blocks, or at least $j$ blocks, is
$(c_j\sum_{|Q|=j}\Lambda(Q)+o(1))(\gamma/B)^{p/2}$. For the three
starts $n,n+1,n+2$ the proportion with three permanent classes is
asymptotic to $L\,(\gamma/B)^{3/2}/(4\sqrt\pi)$ with the positive
constant $L$ of L14181 for three translates.

Given the partition, the labels of the classes are asymptotically
independent draws from the natural law. With $F$ empty the labels
are the components. With $F=[1,R]$ they are the sites of first entry
into $[1,R]$.

Clause (b) is the step behind (a) that concerns integers. After a
fair prefix the classes still present are tracks whose counts differ
by amounts of order $\sqrt W$ on a window of $2^W$ integers. Clause
(b) says that their later merging follows coalescing Brownian motions
run for one unit of time, started at the scaled counts.

Clause (c) is the form for a mark $f$. A statistic that needs $j$
different values among the $f(\alpha(n))$ has a mean of order
$B^{-p/2}$, and (2) gives its constant. In (3) the statistic is the
squared product of the differences, and the natural law enters
through the determinant of its moments $m_0,\dots,m_{2j-2}$ only.

For two blocks the same formula is on file. With $c_2=1/\sqrt\pi$ and
with $\Lambda(Q)$ read as the limit of the mean of the difference of
the two values of $Y$ on $\{\pi_n=Q\}$, which is twice the weight
$w_A$ of
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]],
the right side of (1) is $2\sqrt{\gamma/\pi}\,w_A\,B^{-1/2}$ times
the product of the label masses. This is the test formula of L14561.
It is cited here and not proved again.

## What it does not give

The statement is for the map of $3x+1$ only. For the shortcut map of
$3x-1$ the constants $c_j$ and $\Lambda(Q)$ are the same after
negating all $b$, since they are read on fair digits, and the
densities of invariant sets are on file in
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]].
The proof also uses statements about integers that are on file for
$3x+1$ only: the pair statement of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
on integers, the law of the first site in a finite set in
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and `tracks_label_densities`, with
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
behind the total mass of the components, the landing statements
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
and
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006]],
the comparison
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]],
and `tracks_normal_averages`, `tracks_restart_labels`,
`lem_shifts_normal_counts` and `prop_real_interval_restart` of the
paper. Until these are proved for $3x-1$ there is no statement for
that map.

For the shortcut map of $3x+5$ the statement is false in this form.
Along a path of that map the residue of $2^tT^tx\cdot3^{-J_t(x)}$
modulo $5$ does not change. So two maps $3^ax+b$ and $3^{a'}x+b'$
with $3^{-a}b\not\equiv3^{-a'}b'$ modulo $5$ are never in one class,
and $n,n+1,n+2$ form three permanent classes for every $n$.

There is no rate for the error term in (1) and no error term in (2)
beyond $o(B^{-p/2})$. The family $S$, the partition $Q$ and the set
$F$ are fixed; nothing is uniform in them. If $\Lambda(Q)=0$, clause
(a) says only that the probability is $o(B^{-p/2})$. The claim does
not decide which partitions have $\Lambda(Q)>0$ and computes no value
of $\Lambda(Q)$; a criterion by a finite prefix is
[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_index|L15334]] (c).

The constants $c_j\Lambda(Q)$ and the exponent are quantities of fair
digits and are the same for both signs. The law $\varpi_F$ enters as
given. The claim says nothing about it, in particular nothing about
the number of components or their masses, so it has no bearing on the
conjecture itself.

Clause (b) needs distinct limits $x_i$ and intercepts of size at most
$3^{g_i}W^A$. It is not stated for the map on a residue class; in the
proof the class is removed first, by L14125. The description of the
functions $\Psi$ on the values of a mark that vanish for all but
$o(X/\sqrt{\log X})$ integers is not part of this claim; it concerns
two blocks and belongs with
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]].

## What was on file and what is new

* L14676 gives the limit law of the partition at a date on fair
  digits, with the constants $c_j$ and $\Lambda(Q)$ used here. Its
  card names the count of integers with a permanent partition, and
  the labels of the classes, as not done.
* L14561, which is `tracks_last_split` in
  `paper/parts/p02_two_starts/several_tracks.tex`, has the case of two
  blocks on the integers with independent values of a mark, and the
  bound $O((\log X)^{-3/2})$ for three or more values. Clause (c) with
  $j=3$ turns that bound into a limit with its constant.
* L14401 has the case of two maps: the probability that they never
  agree, on fair digits and on integers, and the independence of
  their labels. It is an input here for every pair of tracks.
* [[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
  gives the order of the probability of at least $k$ permanent
  classes among the starts of a window, with constants that are not
  identified, also for windows that grow. For a fixed window clause
  (a) gives the constant: it is $\gamma^{p/2}$ times the fair constant
  that the card of L14552 quotes from L14676.
* L14181 gives the constant $L(S)$ of the partition into single maps
  on fair digits. It appears in (3).
* In `paper/parts/p02_two_starts/polynomial_samples.tex` the
  statements `prop_label_polynomial_law` and `cor_translates` give the
  joint law of labels at polynomial arguments as a partition from
  coalescing Brownian motions with independent labels on its blocks.
  There the coefficients of the polynomials are fixed and the
  partition has a limit law with positive masses. Clause (b) is the
  analogue for linear forms whose slopes $3^{g_i}$ grow with the
  window, and it gives the partition into permanent classes jointly
  with the labels. The statement `tracks_coalescing_rows` of
  `several_tracks.tex` gives the coalescing motions for counts on fair
  digits and is an input.
* L14165 gives independent labels at three translates whose distances
  are of the order of $X$. Here the maps are fixed and the event has
  probability tending to zero.
* L14562 and
  [[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
  concern two blocks: relations between sections of a mark at the
  scale $X/\sqrt{\log X}$ and the weights on the affine group.

New here are the limit (1) for three or more permanent classes on the
integers with its constant, the independence of the labels on the
classes, the window statement (b), and the formulas (2) and (3). The
constants themselves are those of L14676, and the case of two blocks
is L14561.

**The search behind "new".** Run on 2026-12-26 over the ledger
`wiki/lemmas.md`, the theory pages, the research pages, the library
cards and the paper sources under `paper/`, by fixed strings:
`permanent class`, `permanent partition`, `coalescence partition`,
`three or more classes`, `three or more values`, `Lambda(Q)`,
`coalescing Brownian`, `independent colo`, `Karlin`, `Heine`,
`Hankel`, `moment determinant`, `squared Vandermonde`, `Vandermonde`,
`Weyl chamber` and `Arratia`. Every theory, research or paper page of
this subject that matched was read at the matching lines. The cards
of L14676, L14561, L14401, L14552, L14562 and L14563 were read, with
the proofs of L14676, L14401 and L14561 and Section 4 of the proof of
L14552. `permanent class` occurs only on the card of L14676, in the
index row of that card and in a section title of the proof of L14552.
`Lambda(Q)` occurs only in L14676 and on the card of L14552.
`coalescing Brownian` occurs in the paper, in the part on polynomial
samples, the related work and the index of notation, on the card of
L14676 and in four claims on other questions (L14424, L14502, L15060
and L15313). The matches for
`Heine`, `Hankel`, `moment determinant` and `squared Vandermonde` are
on other subjects, and `Karlin` matches no page of this subject. No
page or ledger row gives a count of integers with three or more
permanent classes, or a law of labels on such classes. The comparison
with the ledger covers the claims through L15359; of the later ones,
L15334 concerns fair digits only. No search of the literature outside
the repository was run.

## Standing

Proved at tier 0, under the finite-place rational Subspace Theorem.
Claude Fable wrote the argument and the [proof page](_proof.md). A
second pass of Claude Fable, in a separate context and with the
charge to refute, read an earlier text of the argument, and the proof
page takes its corrections into account. A third pass of Claude Fable
read the proof page line by line against the cited statements and
found no gap. Neither reading is a review under `docs/verification.md`
and neither confers a tier. All three are passes of one model. No
human has read the proof, and no independent verification record is
filed.

All the claims the proof rests on are at tier 0. They and the
statements of the paper were read for the clause used and were not
derived again.

*Used through their statements.* L14676 (b) and (c); L14125; L14135;
L14401; L14130. From the paper: `tracks_labels_and_marks`,
`tracks_avoiding_finite_sets`, `tracks_label_densities`,
`tracks_coalescing_rows` and `tracks_normal_averages` in
`paper/parts/p02_two_starts/several_tracks.tex`; the definition of
the averages, the count experiment and `lem_shifts_normal_counts` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`; `eng_pair_chain`
(iv) and (v) in `paper/parts/p07_machinery/two_paths_common_bits.tex`;
`lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex`; and the
paragraph on coalescing Brownian motions after `def_staged_partition`
in `paper/parts/p02_two_starts/polynomial_samples.tex`, which cites
Arratia and Fontes, Isopi, Newman and Ravishankar.

*Used through a step of a proof.* The second and third paragraphs of
Section 4 of the proof of L14552: the largest mass of a site of first
entry into $[1,R]$ tends to zero. That passage uses the statement of
L14131 and the displays (4) and (8) of the proof of L14006. It was
read and not derived again.

The proof uses two classical facts with their proofs written out:
the reflection identity for independent Brownian motions up to their
first meeting, and the moment determinant of a squared Vandermonde
product.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|L14676]]
supplies the law of the partition and of the scaled counts at the
end of the fair prefix, and the constants.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes the residue class modulo a power of $3$ in which the least
site lies after the prefix.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives the probability that two rows of the count experiment agree by
the end of a block, and attaches the proxies of the tracks.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives, for each pair of tracks on the window, the probability of
never agreeing and the equality of labels when they agree.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
bounds the mass of the orbits that miss $[1,R]$.
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552, proof, Section 4]]
bounds the largest mass of a site of first entry into $[1,R]$.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
and the
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|proof of L14006]]
enter through that passage only.
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
defines the constant $L(S)$ of (3); it equals $\Lambda$ of the
partition into single maps by L14676 (c).

## How to verify

Read the [proof](_proof.md) in this order. First Section 8: check
that the event with more than $j$ blocks at the end of the prefix is
negligible by L14676 alone, that the restarted tracks have the stated
form, and that L14125 is applied with a modulus $3^{e_1}$ whose
logarithm is a fixed fraction below one of that of the interval.
Then Lemma 2, which turns the window into the factor
$(\gamma\eta)^{p/2}$. Then Theorem 7, where the labels of rows, the
pair statement of L14401 and the small collision mass of the labels
of $[1,R]$ identify the partition. The longest chain of inputs is
Proposition 6 with Lemmas 3 to 5: check there that the block
experiment is the one of `lem_shifts_normal_counts` with zero shifts,
and the order of the limits, the height first, then the fraction
$\delta$ of the height that is left, then the separation $M$. The one
input used through a proof is (L5) of Section 1.

The
[[theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/evidence/_index|evidence program]]
checks the finite identities exactly and compares seeded samples of
integers with fair digits.

## Roadmap

Carry the inputs named above to the shortcut map of $3x-1$; the
formula would then hold for that map with $\Lambda(Q)$ of the family
with all $b$ negated and with the label law of that map. Decide which
partitions have $\Lambda(Q)>0$ for families of more than five maps;
L15334 (c) decides it through five. Give a rate in (1). Let the family
grow with $X$, as the windows of L14552 do. Extend clause (b) to
limits $x_i$ that coincide, and the claim to the maps $3^au+I$ with
$a\in\mathbb Z$ and $I\in\mathbb Z[1/3]$ of L14563.
