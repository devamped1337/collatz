---
name: theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers
desc: |
  Repeating a floor cycle turns each open supplier L8833, L8843,
  L8859 and L8864 into an inequality on floor cycles. With cutoffs
  and constants existential, each of the four is equivalent to one
  open statement: some cutoff admits no floor cycle. Such a cutoff is
  at least 117. Floor cycles at every cutoff would refute these four
  and L3789 at once. It proves none of them and says nothing about
  their path content.
tags: []
sources: []
id: L15212
statement: |
  All logarithms are base two and a=log2(3). For an integer k>=1, a
  floor cycle at cutoff k is a period t>=1 with positive integer banks
  m_0,...,m_(t-1) and tolls C_0,...,C_(t-1), all prime to six, and
  integers D_i,K_i>=k, such that 2^K_i m_(i+1 mod t)=3^D_i m_i+C_i and
  C_i^1000<=2^(951K_i) for 0<=i<t. F_k is the set of floor cycles at
  cutoff k, so F_(k+1) is contained in F_k. For a cycle put N=sum K_i,
  E=sum D_i, L=sum log2 C_i and mean clock kappa=N/t. MC_h says that
  kappa is bounded on F_h. The repetition shadows are:
  S8833: for some integer h>=2 and real A_h>=0, every cycle of F_h has
  (99/100)N-L<=A_h sum_i(1+log2(K_i+1));
  S8843: for some integer k0>=2, every cycle of F_k0 has
  (97/100)N-L<=0;
  S8859: for some integer h>=2 and reals A>=0 and
  0<=epsilon<49/1000-a/100, every cycle of F_h has
  (99/100-epsilon)N-L<=A sum_i(1+log2(D_i+K_i));
  S8864: for some integers h,k_star>=2, every cycle of F_h with all
  K_i>=k_star has (99/100)N-L<=0.
  (a) If L8833, L8843, L8859 or L8864 holds with given cutoffs and
  constants, the inequality of its shadow holds with the same cutoffs
  and constants. If L3789 holds with (h,A), then kappa<=1000A/39 on F_h.
  (b) The following are equivalent: (i) F_k is empty for some k>=1;
  (ii) MC_h holds for some h>=1; (iii) S8833; (iv) S8843; (v) S8859;
  (vi) S8864.
  (c) If F_k is nonempty for every k>=1, then L3789, L8833, L8843,
  L8859 and L8864 are all false; L10771 implies this hypothesis.
  If F_k is empty for some k, put k'=max(k,2). Then the four shadows
  hold with every cutoff equal to k' and A_h=A=epsilon=0, and every
  finite path 2^K_i m_(i+1)=3^D_i m_i+C_i with positive integer banks
  and tolls prime to six, D_i,K_i>=k' and C_i^1000<=2^(951K_i) has
  pairwise distinct banks; no such path is a cycle or contains one.
  (d) Let G be any set of floor cycles at cutoff 1. Let g be concave
  and nondecreasing on [1,infinity), with g>=1 and g(x)/x->0, and take
  either w_i=g(K_i) and gamma=1, or w_i=g(D_i+K_i) and gamma=1+1/a.
  For reals theta_t,theta_N,theta_E,theta_L put
  Q=theta_t t+theta_N N+theta_E E+theta_L L and
  mu=theta_N+min(0,theta_E/a)+min(0,951theta_L/1000). Every floor
  cycle has Q>=theta_t t+mu N. If mu>0, A>=0 and Q<=A sum_i w_i on
  every cycle of G, then every cycle of G has
  mu kappa<=-theta_t+A g(gamma kappa); so kappa is bounded on G, and G
  is empty when A=0 and theta_t>=0. Conversely, if kappa is bounded on
  G, then for every theta_t,theta_N,theta_E,theta_L there is a finite
  A>=0 with Q<=A t<=A sum_i w_i on every cycle of G.
  (e) Start at m_0=1 and take the sixteen edges
  (D_i,K_i)=(118,131),(179,329),(120,179),(154,196),(135,232),
  (119,175),(179,288),(211,357),(202,283),(119,211),(139,230),
  (120,138),(118,237),(150,264),(122,201),(116,196), with
  m_(i+1)=ceil(3^D_i m_i/2^K_i) and C_i=2^K_i m_(i+1)-3^D_i m_i. Then
  m_16=1, and this is a floor cycle with min D_i=116 and min K_i=131.
  So F_116 is nonempty and every k in (i) is at least 117. L8843 can
  hold only with k0>=117, and L8864 only with h>=117 or k_star>=132.
  [map: generalized positive integer reset paths]
status: proved
tier: 0
depends_on: [L3789, L8833, L8843, L8859, L8864, L10771]
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/_proof|_proof]]: Repeat a cycle from its own bank and divide by the number of
repetitions. On a floor cycle the toll exponent is at most .951 and
the depth total is below N/log2 3, so the linear part dominates the
entropy and caps the mean clock. A capped mean clock empties every
higher cutoff, and an empty cutoff makes every shadow vacuous.

[[theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/evidence/_index|evidence/]]: Check the constants exactly, rebuild eight explicit floor cycles
and check on each the facts the proof uses, and certify pinned
mean-clock caps against the witnesses above them.

***

**With cutoffs and constants existential, the inequality that
repeating a cycle forces from each of the open pointwise-slack
suppliers L8833, L8843, L8859 and L8864 is equivalent to one open
statement: some cutoff admits no floor cycle.**

## Statement

All logarithms are base two and $a=\log_23$. For an integer $k\ge1$,
a *floor cycle at cutoff $k$* is a period $t\ge1$ with positive
integer banks $m_0,\dots,m_{t-1}$ and tolls $C_0,\dots,C_{t-1}$, all
prime to six, and integers $D_i,K_i\ge k$, such that
$$
 2^{K_i}m_{i+1\bmod t}=3^{D_i}m_i+C_i,\qquad
 C_i^{1000}\le2^{951K_i}\qquad(0\le i<t).
$$
$\mathcal F_k$ is the set of floor cycles at cutoff $k$, so
$\mathcal F_{k+1}\subseteq\mathcal F_k$. For a cycle put
$N=\sum K_i$, $E=\sum D_i$, $L=\sum\log C_i$ and the *mean clock*
$\kappa=N/t$. $\mathrm{MC}_h$ says that $\kappa$ is bounded on
$\mathcal F_h$. The *repetition shadows* are:

- S8833: for some integer $h\ge2$ and real $A_h\ge0$, every cycle of
  $\mathcal F_h$ has
  $\tfrac{99}{100}N-L\le A_h\sum_i(1+\log(K_i+1))$;

- S8843: for some integer $k_0\ge2$, every cycle of
  $\mathcal F_{k_0}$ has $\tfrac{97}{100}N-L\le0$;

- S8859: for some integer $h\ge2$ and reals $A\ge0$ and
  $0\le\varepsilon<\tfrac{49}{1000}-\tfrac a{100}$, every cycle of
  $\mathcal F_h$ has
  $(\tfrac{99}{100}-\varepsilon)N-L\le A\sum_i(1+\log(D_i+K_i))$;

- S8864: for some integers $h,k_\star\ge2$, every cycle of
  $\mathcal F_h$ with all $K_i\ge k_\star$ has
  $\tfrac{99}{100}N-L\le0$.

(a) If L8833, L8843, L8859 or L8864 holds with given cutoffs and
constants, the inequality of its shadow holds with the same cutoffs
and constants. If L3789 holds with $(h,A)$, then
$\kappa\le1000A/39$ on $\mathcal F_h$.

(b) The following are equivalent: (i) $\mathcal F_k=\emptyset$ for
some $k\ge1$; (ii) $\mathrm{MC}_h$ for some $h\ge1$; (iii) S8833;
(iv) S8843; (v) S8859; (vi) S8864.

(c) If $\mathcal F_k\ne\emptyset$ for every $k\ge1$, then L3789,
L8833, L8843, L8859 and L8864 are all false; L10771 implies this
hypothesis. If $\mathcal F_k=\emptyset$ for some $k$, put
$k'=\max(k,2)$. Then the four shadows hold with every cutoff equal to
$k'$ and $A_h=A=\varepsilon=0$, and every finite path
$2^{K_i}m_{i+1}=3^{D_i}m_i+C_i$ with positive integer banks and tolls
prime to six, $D_i,K_i\ge k'$ and $C_i^{1000}\le2^{951K_i}$ has
pairwise distinct banks; no such path is a cycle or contains one.

(d) Let $\mathcal G$ be any set of floor cycles at cutoff 1. Let $g$
be concave and nondecreasing on $[1,\infty)$, with $g\ge1$ and
$g(x)/x\to0$, and take either $w_i=g(K_i)$ and $\gamma=1$, or
$w_i=g(D_i+K_i)$ and $\gamma=1+1/a$. For reals
$\theta=(\theta_t,\theta_N,\theta_E,\theta_L)$ put
$$
 Q=\theta_tt+\theta_NN+\theta_EE+\theta_LL,\qquad
 \mu=\theta_N+\min(0,\theta_E/a)+\min(0,\tfrac{951}{1000}\theta_L).
$$
Every floor cycle has $Q\ge\theta_tt+\mu N$. If $\mu>0$, $A\ge0$ and
$Q\le A\sum_iw_i$ on every cycle of $\mathcal G$, then every cycle of
$\mathcal G$ has $\mu\kappa\le-\theta_t+A\,g(\gamma\kappa)$; so
$\kappa$ is bounded on $\mathcal G$, and $\mathcal G$ is empty when
$A=0$ and $\theta_t\ge0$. Conversely, if $\kappa$ is bounded on
$\mathcal G$, then for every $\theta$ there is a finite $A\ge0$ with
$Q\le At\le A\sum_iw_i$ on every cycle of $\mathcal G$.

(e) Start at $m_0=1$ and take the sixteen edges
$$
\begin{aligned}
 (D_i,K_i)={}&(118,131),(179,329),(120,179),(154,196),\\
 &(135,232),(119,175),(179,288),(211,357),\\
 &(202,283),(119,211),(139,230),(120,138),\\
 &(118,237),(150,264),(122,201),(116,196),
\end{aligned}
$$
with $m_{i+1}=\lceil3^{D_i}m_i/2^{K_i}\rceil$ and
$C_i=2^{K_i}m_{i+1}-3^{D_i}m_i$. Then $m_{16}=1$, and this is a floor
cycle with $\min D_i=116$ and $\min K_i=131$. So
$\mathcal F_{116}\ne\emptyset$ and every $k$ in (i) is at least 117.
L8843 can hold only with $k_0\ge117$, and L8864 only with $h\ge117$
or $k_\star\ge132$.

## What it says

Each of the four suppliers is a bound, uniform over a class of finite
paths, that is linear in $N$, $E$, $L$ and the logarithms of the end
banks, plus an entropy term (none in L8843) and a constant (for L8833
one that depends on the source and the envelope constant). A cycle of
the supplier's class can be repeated from its own bank: the end banks
stay fixed, every total grows linearly, and dividing by the number of
repetitions leaves the shadow inequality. Part (a) records this for each
supplier. The shadows of L8833 and L8843 are the repetition
consequences that the
[[research/spine_potential/pointwise_slack/profiles|scope analysis]]
derives for T and U; those of L8859 and L8864 are the inequalities
behind the floor-cycle clauses of
[[theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_index|L8862]]
and
[[theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_index|L8865]].

Part (d) is the reason they all reduce to one statement. On a floor
cycle $0\le L\le\tfrac{951}{1000}N$ by the floor, and
$0<E<N/a$ because $2^N>3^E$. So a linear form whose coefficients
survive the worst toll exponent and depth ratio, $\mu>0$, grows like
$\mu N$, while the entropy grows only like $t\,g(\gamma\kappa)$. A
shadow therefore caps the mean clock of its family. The four
suppliers have $\mu=\tfrac{39}{1000}$, $\tfrac{19}{1000}$,
$\tfrac{39}{1000}-\varepsilon$ and $\tfrac{39}{1000}$; the shadows of
L8843 and L8864 have $A=0$, so their families are empty. For example,
S8859 with $A=2$ and $\varepsilon=0$ keeps the mean clock below 556,
and S8833 with $A_h=2$ keeps it below 515; the
[evidence page](evidence/_index.md) certifies these and ten other
caps from inequality (1) of the proof. The
[[research/spine_potential/pointwise_slack/spans|small-source analysis]]
gives the root of the S8859 bound at $A=2$, $\varepsilon=0$ as about
554.97..., below the cap 556.

A cap on the mean clock at cutoff $h$ empties every cutoff above it,
because a cycle of $\mathcal F_k$ has $\kappa\ge\min_iK_i\ge k$.
Conversely an empty cutoff makes every shadow vacuous. Since every
cutoff and constant in the shadows is existential, the four shadows
are all equivalent to (i), and so is $\mathrm{MC}_h$ for some $h$.
The converse half of (d) adds that at a fixed cutoff a bounded mean
clock is all that such inequalities can say: once $\kappa$ is
bounded, every linear form in $(t,N,E,L)$ is admissible with some
finite coefficient $A$.

Part (c) is the usable form. Floor cycles with all $D_i,K_i\ge k$ for
every $k$, with any tolls under the floor, any depths and any banks,
would refute the five suppliers L3789, L8833, L8843, L8859 and L8864
together. This hypothesis is implied by
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]],
whose unit-toll cycles of constant depth are floor cycles. In the
other direction, if some cutoff admits no floor cycle, then at that
cutoff no path of any of the four classes ever returns to a bank, and
no repeated cycle can test the suppliers there.

Part (e) bounds that cutoff from below. A cycle of
$\mathcal F_{k_0}$ violates S8843 at $k_0$, and a cycle of
$\mathcal F_h$ with all $K_i\ge k_\star$ violates S8864 at
$(h,k_\star)$. So by part (a) one floor cycle excludes every cutoff
of L8843 and L8864 up to its own minima. The sixteen-edge
cycle was found by a best-first search from bank one over depths 115
to 295 in which every bank is the least bank
$\lceil3^{D_i}m_i/2^{K_i}\rceil$. The
[evidence page](evidence/_index.md) rebuilds it from its edge list
and checks it exactly.

## What it does not give

It proves none of L3789, L8833, L8843, L8859, L8864 and L10771, and
it decides neither (i) nor its negation. All six statements stay open.
It does not touch the target
[[theory/g1_tower/L3797_pointwise_growing_path_exclusion/_index|L3797]],
for which the five suppliers are sufficient with no converse
established, nor L527. The only cycle consequence of L3797 on file is
that of
[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|L8851]]
(proved, tier 0, unreviewed): at its cutoff, floor cycles through
each fixed bank have bounded minimum clock. No page shows that L3797
or L527 implies (i), so refuting all five suppliers through (c)
would leave L3797 and L527 open. No repeated cycle can contradict
L3797 itself, since a repeated cycle has bounded clocks.

Part (e) refutes neither L8843 nor L8864: their cutoffs are
existential, and the card does not decide whether $\mathcal F_{117}$
is empty. For $h\le99$ its threshold on L8864 is not the strongest
one on file. The seven-edge cycle of
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005(b)]]
(proved, tier 0, unreviewed), of minimum depth 99 and minimum clock
183, gives $k_\star\ge184$ there, which the proof of L8865 records.
One-edge floor cycles are excluded above clock 73:
[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_index|L15004]]
(proved, tier 0, unreviewed) shows that every one-edge floor cycle
with $D,K\ge2$, at any bank, has $K\le73$. Longer floor cycles are
restricted by bounds on file that empty no $\mathcal F_k$.
[[theory/g1_tower/L3802_fixed_length_floor_cycle_bound/_index|L3802]]
(proved, tier 0, unreviewed) bounds the total clock $N$ of the floor
cycles through a fixed bank with a fixed number $t$ of edges, by a
constant that depends on $t$. So floor cycles through one bank at
arbitrarily large cutoffs must have unbounded periods.
[[theory/g1_tower/L3803_uniform_floor_return_price/_index|L3803]]
(proved, tier 0, unreviewed) gives
$\tfrac{49}{1000}\min_iK_i<14.3\log N-\log h+1.19$ for every floor
cycle at a cutoff $h\ge2$, whatever its period and banks. So the least
total clock on $\mathcal F_k$ grows at least exponentially in $k$ if
no $\mathcal F_k$ is empty. No page excludes floor cycles of every
period at any cutoff.

The shadows record only what one repeated cycle extracts. The card
says nothing about the path content of the suppliers or about their
transient or potential-growth part, and other cycle consequences are
not examined here. At its own cutoffs each shadow gives more than
(i): $\mathrm{MC}_h$ for L8833 and L8859, $\mathcal F_{k_0}=\emptyset$
for L8843, and for L8864 no cycle of $\mathcal F_h$ with all
$K_i\ge k_\star$. Part (b) discards these finer statements by
quantifying the cutoffs and constants. At fixed cutoffs and constants
some of the shadows still coincide: S8843 at $k_0$ and S8864 at
$h=k_\star=k_0$ both say exactly that $\mathcal F_{k_0}$ is empty, and
so do S8833 and S8859 at $h=k_0$ when $A_h=0$ and $A=0$. For positive
$A_h$ or $A$, part (d) draws from S8833 and S8859 only a bound on the
mean clock on $\mathcal F_h$.

The block-arithmetic supplier
[[theory/g1_tower/pointwise_slack/L8845_block_arithmetic_conversion/_index|L8845]]
is not treated in the statement: its path inequality carries the
complete residual of
[[theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_index|L8842]],
and on a repeated cycle that residual keeps a carry term. The roadmap
of L8845 and the
[[research/spine_potential/pointwise_slack/profiles|scope analysis]]
derive, by repetition and the residual bound of L8842 (proved, tier
0, unreviewed), that L8845 at cutoff $h$ forces
$(\tfrac{39}{1000}-\tfrac a{59})\kappa\le A_h(1+\log(\kappa+1))+g_h$
on floor cycles of $\mathcal F_h$, with $g_h=-\log(1-2^{-49h/1000})$.
The coefficient is positive, so L8845 bounds the mean clock on
$\mathcal F_h$. That derivation is author-recorded there and is not
proved here. With (b) it makes L8845 imply (i) as well, so floor
cycles at every cutoff would refute L8845 too.

Nothing in the argument separates $3x+1$ from $3x-1$ or $5x+1$. Section
7 of the [proof](_proof.md) carries both. For tolls of either sign with
$|C_i|^{1000}\le2^{951K_i}$ and $L=\sum_i\log|C_i|$, each edge gives
$3^{D_i}m_i<2^{K_i+1}m_{i+1}$, so $aE<N+t\le2N$. The concavity bound
(F4) of the proof then holds with $\gamma=1+2/a$, that is
$\sum_ig(D_i+K_i)\le t\,g((1+2/a)\kappa)$. Since $\theta_E=0$ in all
four shadows, the margins $\tfrac{39}{1000}$, $\tfrac{19}{1000}$,
$\tfrac{39}{1000}-\varepsilon$ and $\tfrac{39}{1000}$ do not change. So
(b) and (c) hold for the signed analogues, which cover $3x-1$. With
$\log_25$ in place of $a$ and banks and tolls prime to ten, the same
proof gives (b) and (c) for the multiplier-five analogues.

## What was on file and what is new

The repetition step is on file one supplier at a time. The
[[research/spine_potential/pointwise_slack/profiles|scope analysis]]
derives the shadow of L8833 and the mean-clock bound it implies, and
the shadow of L8843 and the exclusion of every floor cycle at its
cutoff; the roadmap of
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|L8843]]
repeats the second. The scope analysis and the roadmap of L8845 also
derive a mean-clock bound on floor cycles for L8845. The
[[research/spine_potential/pointwise_slack/spans|small-source analysis]]
and
[[theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_index|L8862]]
(proved, tier 0, unreviewed) derive the mean-clock bound for L8859;
the small-source analysis alone gives about 554.97... for its root at
$A=2$, $\varepsilon=0$. For L8864,
[[theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_index|L8865]]
(proved, tier 0, unreviewed) derives the exclusion of floor cycles at
its joint cutoffs. The proof of L8865 and the
[[research/spine_potential/pointwise_slack/thresholds|threshold analysis]]
also record what three explicit cycles through bank one force on
L8864: $k_\star\ge184$ when $h\le99$, from the seven-edge cycle, and
$k_\star\ge236$ when $h\le5$ and $k_\star\ge242$ when $h\le4$, from
two longer ones. For unit tolls, L15005(a) proves that L10771
contradicts L8833 and L8843, and
[[theory/g1_tower/L8489_unit_toll_cycle_inclusion/_index|L8489]]
(proved, tier 0, unreviewed) that it contradicts L3789. L15005 notes,
outside its statement, that L8489 with L8862 and L8865 gives the same
incompatibility for L8859 and L8864. It also reads a lower bound on
the constant of L8833 off the repeated seven-edge cycle:
$A_h>1.10$ for $2\le h\le99$. The roadmap of L3789 already says
that an unbounded cycle-mean family for each $h$ would refute it.

Outside the supplier computations above, one earlier computation is an
instance of the class form (d). The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/source_tests|center-renewal source tests]]
derive by repetition that an entropy estimate with an arbitrary
coefficient would bound the mean clock of floor cycles uniformly at
every period. The following claims and research pages use the same
repetition step with an entropy of the totals, of the form
$t\,g(N/t)$ or $t\,g((N+E)/t)$, in place of a sum over edges, and are
not instances of (d).
[[theory/g1_tower/L3809_entropy_cycle_implication/_index|L3809]]
(proved, tier 0, unreviewed) derives the conclusion of L3789 on all
positive cycles, with no floor, from an open entropy path estimate;
its proof page adds that on floor cycles the same estimate bounds the
mean clock uniformly over all banks. The last clause of
[[theory/g1_tower/L8485_uniform_path_cycle_equivalence/_index|L8485]]
(proved, tier 0, unreviewed) derives a uniform bound on the same cycle
means from another such path estimate, again with no floor; the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/conditional_bounds|conditional-bounds page]]
gives the same derivation from that estimate, which it calls P5. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/excursions|excursion analysis]]
derives the conclusion of L3789 from a third open path estimate, whose
entropy is $j\log(eN_j/j)$ on $j$ edges, also with no floor. The
equivalences of
[[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|L3787]]
and L8485 compare path bounds with cycle-mean bounds for the class of
L3789, which has no floor; they do not concern the four path
suppliers.

New here: the equivalence (b) of the four shadows with each other, with
(i) and with $\mathrm{MC}_h$ for some $h$; the joint refutation
criterion (c), whose hypothesis asks only for floor cycles at every
cutoff and is implied by L10771; the statement that an empty cutoff
leaves no repeated cycle in the four classes; and (d), the class form
of the repetition computations with the converse. Each step is short;
the content is the observation that the existential cutoffs and
constants erase every difference between the four cycle
consequences. Part (e) is also new. For L8843 it raises the cutoff on
file, $k_0\ge100$ from L15005(b), to $k_0\ge117$: the sixteen-edge
cycle is a floor cycle with minimum depth 116 and minimum clock 131.
For L8864 it adds $k_\star\ge132$ for $100\le h\le116$; for
$h\le99$ the thresholds on file are stronger.

**The search behind "new".** On 2026-12-24 the ledger `wiki/lemmas.md`,
`wiki/theory`, `wiki/research` and the library cards were searched for
"repetition shadow", "floor cycle", "mean clock", "mean dyadic clock",
"cycle mean K", "cycle-mean", "every cutoff", "cycle-free", "joint
cutoff", "single repeated cycle", "repeated cycle", "uniform cycle
theorem", "would bound the mean clock", for L8845 and L8851, for L8859
and L8864 together with L10771, and for the edge list and total clock of
the sixteen-edge cycle. The closest hits were the cards of L3789, L3802,
L3803, L3809, L8485, L8833, L8843, L8845, L8851, L8859, L8862, L8864,
L8865, L15004 and L15005, the profiles, spans, thresholds and segments
pages of the pointwise-slack research, the endpoint-directions page, the
excursions page and the center-renewal source tests. Each concerns the
cycle consequence of one supplier or path estimate, a restriction on
floor cycles that empties no cutoff, the incompatibility with L10771, or
the explicit cycles on file; apart from what they cite from this card,
none states the equivalence of the four or the criterion of part (c),
and none holds the sixteen-edge cycle. No literature search was made:
the statements concern suppliers defined in this corpus.

## Standing

Proved at tier 0. The card's author derived the argument from the
statements of the cited claims; no review under `docs/verification.md`
is filed. The proof uses no proved claim: the facts about floor
cycles it needs are derived on the proof page. The implications hold
whatever the truth of the open statements they relate.

**Dependency roles.** The open
[[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|L8833]],
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|L8843]],
[[theory/g1_tower/pointwise_slack/L8859_finite_small_source_supplier/_index|L8859]]
and
[[theory/g1_tower/pointwise_slack/L8864_uniform_clock_threshold/_index|L8864]]
enter as hypotheses in part (a), where their path inequalities are
applied to repeated cycles, and their statements define the four
shadows. Part (e) bounds the cutoffs of L8843 and L8864. The open
[[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|L3789]]
enters as a hypothesis in part (a), where its cycle-mean bound is
restricted to floor cycles. The open
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]]
enters as the hypothesis of one sentence of part (c), at $h=D=k$.
Each of these six claims enters as a hypothesis, so the result rests
on no unreviewed proved claim. Part (e) rests on the finite
computation of the evidence, not on L15005. The other claims cited on
this card are context and carry no edge.

## How to verify

Read the [proof](_proof.md). From the repository root run

    nice -n 19 uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/evidence/main.py

with optional `--quick`. The [evidence page](evidence/_index.md) says
what the program checks. It verifies the cycle of part (e) exactly;
the implications are checked on paper.

## Roadmap

Nothing is open in this implication. It names the one cycle
statement to which all four repetition shadows reduce: either
construct floor cycles with all $D_i,K_i\ge k$ for every $k$, which
would refute L3789, L8833, L8843, L8859 and L8864 together, and by
the recorded derivation L8845, and close those supplier routes to
L3797; or prove that some cutoff admits no floor cycle, which every
one of these suppliers needs. A floor cycle with all
$D_i,K_i\ge117$ would raise the least possible cutoff in (i).
