---
name: theory/models_computation/tao_power_rate/L15456_splits_of_growing_families
desc: |
  For a growing array of affine starts, one ordered cut
  controls a surviving disagreement. Its weight also gives
  the two-block laws of permanent labels and ordinary
  parity words.
tags: []
sources: []
id: L15456
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, J_s the odd count. For
  2<=N<=2^k distinct rows 3^j_i n+c_i, 0<=j_i<=k,
  0<=c_i<=2^(2k) integral, use common fair low bits.
  At s group by site and C_i=j_i+J_s, with N_s classes
  and range W_s. Let c_D be the limiting expected width
  (min_D C-max_(outside D) C)_+ for each proper nonempty
  D, ell their sum, K=min(k,W_0+sqrt(k ln(2kN))). These
  limits exist, ell-W_0=O(sqrt(k ln(2N))). For s>=Ck
  the summed absolute width error and E(N_s-1) are
  O(ell/sqrt s), E W_s^2=O(ell(K+sqrt s)), and
  E(N_s-1)^2=O(ell(K/s+1/sqrt s)).
  For k=o(U), K=o(sqrt U), fair survival at U has mass
  asymptotic to 2ell/sqrt(pi U). Two classes with higher
  side D and W_U>x sqrt U have mass 2c_D exp(-x^2)/
  sqrt(pi U) with summed sup errors o(ell/sqrt U), x>=0.
  For integer n uniform on octave U permanent survival
  has mass asymptotic to 2ell sqrt((1-log_2(3)/2)/(pi U)).
  Given survival sample the unordered split from c_D/ell
  and independent natural adjusted labels of L15455 per
  block, with o(1) variation error. Unequal labels on
  full merger cost o(ell/sqrt U).
  For ordinary odd step 3x+1 and even step x/2, observe
  parity words of length w=o(sqrt U) at dates U-j_i
  with U+w fair bits. The split mixture (5) holds with
  variation error o(ell/sqrt U). For pairs k=o(U) alone
  suffices with split mass erf(ell/sqrt(2U/3)) and error
  little-oh of that mass. The length range is sharp for
  bounded normalized gaps. Two reference parities in
  lifts classify separated count bands simultaneously.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14131, L14401, L15318, L15455]
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15456_splits_of_growing_families

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|_proof]]: Control an entire vector of oriented cut widths by counting
descents at later thresholds. Compare the sum of adjacent
survival probabilities with endpoint survival.

[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/evidence/_index|evidence/]]: Check integrated cut errors, the endpoint comparison
and the ordinary time at a stopping date using integer
arithmetic on complete binary periods.

[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/recovery|recovery]]: Two designated parity observations select one experiment
that classifies separated count bands simultaneously.
Projected statistics of geometric lists follow in mean
square.

[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/words|words]]: Observe ordinary parity on a common date. A surviving
split gives two independent stationary words at lengths
below the square root scale. The scale is sharp for a
pair with bounded normalized count gap.

***

**A single random cut describes a rare disagreement across
a growing family. Its location has a distribution given
by expected widths between adjusted odd counts.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$, with
$J_s(y)=\sum_{r<s}(T^ry\bmod2)$. For an integer $k\ge1$
take any finite nonempty deterministic family
$$
 y_i=3^{j_i}n+c_i,\qquad
 0\le j_i\le k,\quad 0\le c_i\le 2^{2k}
$$
with integer parameters and $N\le2^k$ distinct rows.
Identify duplicates and
restore them in observations. Use common fair low bits
of $n$. At $s$ group by equality of both $T^s y_i$ and
$C_i(s)=j_i+J_s(y_i)$. Let $N_s$ be the number of
classes and put $W_s=\max C_i(s)-\min C_i(s)$. For each
proper nonempty set of indices $D$ define
$$
 \delta_D(s)=
   \left(\min_{i\in D} C_i(s)-\max_{i\notin D} C_i(s)\right)_+,
 \qquad c_D=\lim_{s\to\infty}\mathbb E\delta_D(s).
$$
For an unordered split $A=\{D,D^c\}$ use
$w_A=c_D+c_{D^c}$. Put
$$
 \ell=\lim_s\mathbb E W_s,\qquad
 K=\min\{k,W_0+\sqrt{k\ln(2kN)}\}.
$$
These limits exist and
$\sum_D c_D=\sum_A w_A=\ell$. Restriction to a subfamily
pushes the weights forward, dropping trivial sides.
If $N=1$ every width is zero. Otherwise $\ell\ge1$.
With absolute constants we have
$$
 \begin{aligned}
 0\le\ell-W_0&\ll\sqrt{k\ln(2N)},\\
 \mathbb E(N_s-1)+\sum_D|\mathbb E\delta_D(s)-c_D|
             &\ll\ell/\sqrt s,\\
 \mathbb E W_s^2&\ll\ell(K+\sqrt s),\\
 \mathbb E (N_s-1)^2&\ll\ell(K/s+1/\sqrt s)
 \end{aligned}                                             \tag{1}
$$
for $s\ge Ck$. Write $L$ for $\ell$ on a pair.

### A surviving split

For $N\ge2$ take a horizon $U\to\infty$ with
$$
              k=o(U),\qquad K=o(\sqrt U).                 \tag{2}
$$
All laws below are uniform along such sequences, including
growing lists. For fair bits at $u=U$, let $E_D$ be the
event of exactly two classes with $D$ the one of strictly
higher count. Then
$$
 \begin{aligned}
 \Pr(N_u>1)&\sim \frac{2\ell}{\sqrt{\pi u}},\\
 \sum_D\sup_{x\ge0}\left|
 \Pr(E_D,\ W_u>x\sqrt u)
    -\frac{2c_D e^{-x^2}}{\sqrt{\pi u}}\right|
                          &=o(\ell/\sqrt u).
 \end{aligned}                                             \tag{3}
$$
The probability of three or more classes or a surviving
tie is $o(\ell/\sqrt u)$.

For $n$ uniform on the integers of $[2^B,2^{B+1})$ with
integer $B=U$, let $N_\infty$ and $\mathcal P_\infty$
denote the number and partition of classes under eventual
agreement of site and adjusted count. With
$\gamma=1-\frac12\log_2 3$,
$$
        \Pr(N_\infty>1)\sim2\sqrt{\gamma/(\pi B)}\,\ell.   \tag{4}
$$
Use the labels of [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]], with initial
$(0,j_i)$ added to the clock reading. These give the
first site visited in a fixed finite set or the meeting
component otherwise, optionally with fixed finite
quotients of the time and count clocks as specified there.
Conditional on $N_\infty>1$, the joint law of the
partition and labels is within $o(1)$ in total variation
of a split $A$ chosen with probability $w_A/\ell$ and
independent natural draws on the two sides, constant within
each side. On $N_\infty=1$ the **unconditional** probability
of unequal adjusted labels together with this event is
$o(\ell/\sqrt B)$.

### Ordinary parity words

Use $S(x)=x/2$ for even $x$ and $3x+1$ for odd $x$.
For $t=U$, $1\le w=o(\sqrt t)$ take $n$ uniform
through $t+w$ low bits and observe
$$
 B_i=(S^{t-j_i+r}(y_i)\bmod2)_{0\le r<w}.
$$
Put $c_0=2/3$. Let $\mu_w$ be the stationary word law
of the chain with transitions $0\to0,1$ equally likely
and $1\to0$ surely. Let $\mathcal D_w$ use a single
draw on all rows and $\mathcal D_{w,A}$ independent
draws on the two sides of $A$. The array law has total
variation error $o(\ell/\sqrt t)$ against
$$
 \left(1-\frac{2\ell}{\sqrt{\pi c_0 t}}\right)\mathcal D_w
     +\frac2{\sqrt{\pi c_0t}}\sum_A w_A\mathcal D_{w,A}.
                                                               \tag{5}
$$

For two distinct rows the [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/words|pair comparison]]
uses just $k=o(t)$ and replaces the split mass by
$P=\operatorname{erf}(L/\sqrt{c_0t})$ with error $o(P)$.
For arbitrary $w$ let $\mathcal E$ be the variation
error against that two-row mixture and
$d=|j_1-j_2|$. For fixed $c,C_1>0$, if
$w\ge c\sqrt t$ and $d\le C_1\sqrt t$ then
$\mathcal E\gg_{c,C_1}P$. If $w/(\sqrt t+d)\to\infty$
then $\mathcal E=P+o(P)$.

### Observing lifts

For $1\le a\le2^k$, $T^k(2^k n+a)$ gives the row with
$j_a=J_k(a)$ and $c_a=T^ka$. For $k\to\infty$,
$k=o(\sqrt t)$ use one parity $b_a$ of $2^k n+a$ at
ordinary time $k+t$, and references
$$
 j_-=\lfloor.52k\rfloor,\quad j_+=\lfloor.55k\rfloor,
 \qquad a_\pm=2^k-2^{k-j_\pm}.
$$
Retain the trial when $b_{a_-}\ne b_{a_+}$, with
probability asymptotic to
$8(j_+-j_-)/(9\sqrt{\pi c_0t})$.
For some absolute $\eta>0$ the following hold together
with conditional probability $1-o(1)$ for all
$a\le2^{\eta k}$. Those reaching one by date $k$
with $j_a\le.51k$ agree with the lower reference. Those
avoiding one through $k$ agree with the upper one.
The [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/recovery|recovery argument]] gives general
margins, a version for indicator marks, and a mean-square
transfer to geometric lists with one retained trial.

## What it says

The error in (3) is summed over the entire set of cuts.
There is no loss proportional to its cardinality. For
example, all $2^k$ offsets in a lift can be included when
$k=o(\sqrt U)$. In a list of translates with zero
initial count range one can allow $k\le U^{1-\xi}$ for
any fixed $\xi>0$ and $\ln N=o(U/k)$.

## What it does not give

The scale condition on $K$ is essential to the proof
for growing arrays. The summed error need not be small
relative to the mass of each rare split individually.
The Rayleigh assertion concerns the gap, leaving the
center and the full paths unspecified. The retained
trial does not classify every late visitor or imply
that all starts reach one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
and [[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
give fixed-family split distances. The unordered weights
here agree with their common specialization.
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
treats class counts on growing consecutive windows.
[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|L14676]]
treats specified partitions with at least three blocks
for fixed lists. The new estimates here are uniform in
a growing affine family, identify the upper side and
remaining gap, and give complete two-block comparison
laws for permanent labels and ordinary parity words.
The geometric energy limit itself is the one already
on file in L15318.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for
oriented cuts, split weights, last two classes,
coalescence metrics, permanent disagreement, synchronized
classes, surviving gaps, Rayleigh laws and ordinary parity
words. The closest results and their roadmaps were checked.
No outside literature search or priority claim is made.

## Standing

Proved, tier 0, recorded by Plasma AI. The family and
word arguments and trial construction come from a Plasma AI
working text by an Astra writer. A second Astra reader,
independent of the writer and of this card's author,
examined the arguments, checked the signed-cut repair
and supplied the backwards iteration for the additional
second moment. For that iteration this card's Astra
author was a second reader independent of its writer.
The card author derived the proofs here including the
signed threshold estimate, the wider clock buffer and
the use of separated exponents for the retained label
comparison. The separate reading does not constitute an
independent verification record.

**Dependency roles.** The following inputs were read and
used at tier 0 without rederiving the underlying theorems.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the fair relative tail, delayed comparison and
integer persistence, with its label argument used only
up to the separated pair. The input estimates include
`pair_absolute_gap` and `pair_tie_remainder` in
`paper/parts/p02_two_starts/pair_law.tex` and the
upper bound `eng_pair_lemma` and drift
`two_paths_common_bits_drift` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
The family drift from `short_intervals_family` in
`paper/parts/p02_two_starts/short_intervals.tex` is
derived in the proof.
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]] gives the natural clock law and
independence at the separated terminal scales. This
replaces the use of the finite-place Subspace Theorem
for labels. Only the geometric application uses
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
for tightness of the tilted site and fluctuations of
its date, and
[[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_index|L15318]]
for the original projected covariance and energy limits.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|the proof]]. Check the treatment of
descents when the old order is no longer the current
one. In (7) there compare the number of failed edges
with endpoint failure before replacing the pair labels.
In the [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/words|ordinary observation]] expose the
leading word only after the stopping date. The
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/evidence/_index|exact checks]] cover finite
ordered cuts and stopping comparisons.

## Roadmap

Find a joint law for the center and the remaining gap
in the growing-family regime, and determine which
families have a critical scale smaller than $K^2$.
