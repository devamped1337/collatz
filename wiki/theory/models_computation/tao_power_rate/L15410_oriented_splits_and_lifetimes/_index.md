---
name: theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes
desc: |
  Conditional on late disagreement, an integer family typically
  has two classes. Oriented cut weights give the higher class.
  A Brownian meander describes all count gaps and determines
  the limiting mass of infinite lifetime. Paths stop just before
  the descent scale. The integer law assumes the Subspace Theorem.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L15410
statement: |
  Use T(2u)=u, T(2u+1)=3u+2, binary logs, theta=log 3,
  gamma=1-theta/2. Let 0=k_1<...<k_r be integers, r>=2,
  I={1,...,r}, h=1+log(1+k_r). Write J_i(a) for odd
  departures before a from x+k_i, Z_i(a) for the site and
  count there, tau for the first a with all Z_i(a) equal,
  infinity if none. For each nonempty proper A in I let
  c_A=lim_a E_fair (min_A J_i(a)-max_(I minus A) J_i(a))_+
  on common fair low bits of x with the shifts held fixed.
  These limits exist and C=sum_A c_A is positive.
  As N tends to infinity take bounded r and h=o(N), or
  h<=N^(1-eta) and r<=N^(eta/100) for fixed 0<eta<1.
  On fair bits at t/N->s in (0,infinity) the survival mass
  Pr(tau>t) is asymptotic to 2C/sqrt(pi sN). Given survival,
  with probability tending to one there are exactly two
  classes at t with different counts. The higher class, the
  interpolated paths (J_i-J_j)/sqrt(N/2) at times a/N on
  each fixed compact interval, and tau/N have asymptotic law
  (A,((1_A(i)-1_A(j)) M_s)_ij,zeta). Here A has probabilities
  c_A/C, independent of a standard Brownian meander M_s to
  time s, continued by fresh standard Brownian motion until
  its first zero zeta after s and held there.
  For positive integers x uniform in [X,2X) assume the
  finite-place rational Subspace Theorem at infinity, two
  and three. Put B=log X, N=floor(B/gamma) and
  m=floor((B-B^0.90)/gamma). Take t/N->c in (0,infinity],
  s=min(c,1). The same survival asymptotic holds. The same
  conditional law holds with the cut at min(t,m), paths
  through m extended constantly to 1, and zeta replaced by
  zeta if zeta<=1 and infinity otherwise. Include the true
  infinity indicator, limiting to 1_{zeta>1}. One may use
  log site ratios divided by theta in place of count
  differences. Include all labels of L15409, one independent
  draw from nu for the whole family if zeta<=1 and two
  independent draws, one per side, otherwise. Infinite
  lifetime has mass asymptotic to 2C/sqrt(pi N) and the
  same conditional law with s=1 and cut at m.
  All joint comparisons are in bounded Lipschitz distance
  with discrete cuts, indicators and label vectors, uniform
  path norm over pairs, and arctangent distance on lifetimes.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14401, L15406, L15409]
created: 2026-12-26T08:18:26Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof|_proof]]: Exit from a small count gap separates the two possible signs.
Mixed count levels control the total error over cuts. A bound
for three distinct classes permits selection of just two rows.

[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/evidence/_index|evidence/]]: Check the finite cut inversion, conditional variation bound,
pair drift and adjacent-gap product on complete prefix trees.

[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/observations|observations]]: Counts and affine relations at spaced dates transfer to an
integer experiment at the last date, together with permanent
agreement, labels and bounded visits. This identifies the true
mass at infinite lifetime.

***

**A surviving family typically has two classes, and one signed
path describes which class leads and when they merge.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ and binary logarithms. Write
$\theta=\log 3$ and $\gamma=1-\theta/2$. Fix distinct integer
shifts $0=k_1<\cdots<k_r$, $r\ge2$, with $I=\{1,\ldots,r\}$.
Let $J_i(a)$ count odd sites of the path from $x+k_i$ at dates
$0,\ldots,a-1$. Define
$$
 Z_i(a)=(T^a(x+k_i),J_i(a)),\qquad
 \tau_I=\inf\{a:\text{all }Z_i(a)\text{ agree}\}
$$
with value infinity if there is no such date. Classes are defined
by equality of $Z_i(a)$. For each nonempty proper $A\subset I$
put
$$
 \Delta_A(a)=
   \left(\min_{i\in A}J_i(a)-\max_{j\notin A}J_j(a)\right)_+,
 \qquad c_A=\lim_{a\to\infty}\mathbb E_{\rm fair}\Delta_A(a).
$$
The expectation uses independent fair low bits of a common $x$
with this family held fixed. The limits exist, and
$$
 C_I=\sum_A c_A=
 \lim_{a\to\infty}\mathbb E_{\rm fair}
    \left(\max_i J_i(a)-\min_i J_i(a)\right)>0 .
$$
For a pair $C_I=L(k_2)$ in the notation of L15409 and each sign
has half the weight. The
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof|proof]]
also gives inversion from expected maxima over subfamilies.

Allow the shifts and size to vary with $N\to\infty$ in either
of two ranges, writing $h=1+\log(1+k_r)$.

* $r$ bounded and $h=o(N)$.
* $h\le N^{1-\eta}$ and $r\le N^{\eta/100}$ for fixed $0<\eta<1$.

Use a standard Brownian meander $M_s$ of duration $s>0$,
continued by independent standard Brownian increments from its
endpoint until the first subsequent zero $\zeta$, then held at
zero. Its endpoint $M_s(s)/\sqrt s$ has Rayleigh density
$z e^{-z^2/2}$ on $z>0$, and $\Pr(\zeta>u)=\sqrt{s/u}$ for
$u\ge s$. Draw $A$ with probabilities $c_A/C_I$ independently
of this process. Write
$$
 Y_{ij}(a/N)=(J_i(a)-J_j(a))/\sqrt{N/2},\qquad
 Y^*_{ij}=(\mathbf1_A(i)-\mathbf1_A(j))M_s .
$$
Interpolate the paths linearly. At the specified cut date let
$A_X$ be the class with the larger count if there are exactly
two classes with distinct counts, with any fixed default otherwise.

**Fair bits.** For $t/N\to s\in(0,\infty)$,
$$
 \Pr_{\rm fair}(\tau_I>t)\sim\frac{2C_I}{\sqrt{\pi sN}} .
$$
Conditionally on this event, at the cut date $t$ the two distinct
classes with different counts occur with probability tending to
one. On each compact time interval starting at zero,
$$
 (A_X,(Y_{ij})_{ij},\tau_I/N)
 \ \simeq\ (A,(Y^*_{ij})_{ij},\zeta).
$$

**Positive integers.** Assume the finite-place rational Subspace
Theorem at infinity, two and three. Sample $x$ uniformly on the
integers of $[X,2X)$, and put
$$
 B=\log X,\quad N=\lfloor B/\gamma\rfloor,\quad
 m=\lfloor(B-B^{0.90})/\gamma\rfloor .
$$
For integer $t$ with $t/N\to c\in(0,\infty]$ use $s=\min(c,1)$.
Then
$$
 \Pr(\tau_I>t)\sim\frac{2C_I}{\sqrt{\pi sN}},
 \qquad\Pr(\tau_I=\infty)\sim\frac{2C_I}{\sqrt{\pi N}} .
$$
Given $\tau_I>t$, with probability tending to one there are
exactly two classes with different counts at $\min(t,m)$.
Use this cut date and observe the paths only through $m$,
extending them constantly to time one. Put $\zeta_*=\zeta$
if $\zeta\le1$ and $\zeta_*=\infty$ otherwise. Then
$$
 (A_X,(Y_{ij})_{ij},\tau_I/N,\mathbf1_{\{\tau_I=\infty\}})
 \ \simeq\
 (A,(Y^*_{ij})_{ij},\zeta_*,\mathbf1_{\{\zeta>1\}}).
$$
One may replace each vertex count difference by
$\log(T^a(x+k_i)/T^a(x+k_j))/\theta$ before scaling.
Append the whole label vector of
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]], including finite clock readings.
If $\zeta\le1$, give all rows one independent label of law
$\nu$. Otherwise give each side of the cut its own independent
label of law $\nu$. Conditioning instead on $\tau_I=\infty$
gives the same assertion with $s=1$ and cut at $m$.

In both experiments $\simeq$ means error tending to zero uniformly
over tests bounded by one with Lipschitz constant at most one.
Use the sum of the discrete metrics for cuts, indicators and
label vectors, the uniform norm over all pairs and times of
observation, and $|\arctan u-\arctan v|$ on lifetimes with
$\arctan\infty=\pi/2$. This compares laws for the same family
on the two sides, even as its size changes.

## What it says

At finite $c>0$ the conditional probabilities of surviving through
$\lfloor yt\rfloor$ for fixed $y\ge1$ and of surviving forever are
respectively
$$
 \sqrt{\frac{\min(c,1)}{\min(yc,1)}}+o(1),
 \qquad \sqrt{\min(c,1)}+o(1).
$$
Thus among integer families still apart halfway to the typical
descent time the fraction surviving forever tends to $1/\sqrt2$.
For $0<c<1$ the limiting gap path records a return to zero
by time one exactly on finite lifetime. For $c\ge1$ the limiting
integer lifetime is constant at infinity. The higher class is
independent of the scalar limiting path.

## What it does not give

The integer path ends at $m$. No approximation of the later
positive site ratios is asserted. The result gives no limiting
constant for three or more permanent classes and does not decide
whether any orbit avoids one. A single meeting component can
contain paths with infinite counted lifetime.

## What was on file and what is new

For fixed translates, the coefficients $c_A$ are the
$H^+(A\mid I\setminus A)$ of
[[theory/models_computation/tao_power_rate/L14502_runs_of_one_charge/_index|L14502]]
by the estimate discarding three classes in the proof.
The sum for complementary cuts gives the unoriented remaining
distance weight of
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]].
The lemmas `charge_pair_counts` and `charge_pattern` in
`paper/parts/p02_two_starts/short_intervals.tex` already use
signed endpoints and fixed patterns.
[[theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_index|L14548]]
gives signed pair lag tests. The permanent pair mass for short
shifts follows from
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
and `pair_law_fixed_shift` in
`paper/parts/p02_two_starts/pair_law.tex`.

[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
gives a sharper fixed-triple tail and
[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|L14676]]
gives fair fixed-family laws for partitions into at least three
classes. [[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
estimates probabilities of at least three classes for entire
growing windows. The three-class estimate here controls a different
error, the surviving mass from arbitrary moving triples after a
short initial prefix.

David Leen,
[*Late synchronization and the geometry of Collatz families*](https://doi.org/10.5281/zenodo.23268753),
Sections 6–10, gives the fixed-family fair cut law for absolute
gaps, including the continuation and lifetime. The integer results
there treat neighbors at sublogarithmic horizons and give compact
paths and capped lifetimes on logarithmic horizons with
$2^H=o(X)$ for the required observation length $H$.
Here the sign and whole array of gaps are retained with moving
shifts and in the stated growing range. The integer comparison
reaches the descent scale from below, gives the true probability
of infinite lifetime and includes finite clock readings.

[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_index|L15798]]
weights a fixed oriented pair by its remaining split mass.
The two centered count paths then have a Brownian motion
between them, read at fixed dates by testing powers of three.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library pages were searched for coalescence, late
synchronization, oriented cuts, signed gaps, meanders, Rayleigh
laws, surviving classes and lifetimes. The comparison included
the indicated manuscript sections and Leen's statements in the
sections above. No outside priority is asserted.

## Standing

Recorded at tier 0. An Astra writer supplied the statements and
arguments in a working text. Separate Astra readers independent
of the writer and the card author examined the signed fair path
and growing-family estimates and the integer observation and
label arguments, taking their listed pair and arithmetic inputs
as premises. The Astra card author read that work and derived
the signed exit calculation, cut estimates, selection, grid
comparison and joint limiting laws here. The extension recording
all bounded visits uses the same delayed observation argument.
Leen's statements were read for comparison. Their proofs are
not used. No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the fair relative survival estimate for integral moving
pairs. [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
gives the pair martingales, intercept drift, waits and move clock.
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
supplies the fair exit and translation bounds and, for integer
observations, fixed-list residue erasure, the large-gap estimate
and the label law with clock readings. These inputs were read
in their stated ranges. For the integer claims this uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem, Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, two and three, for fixed dimension
and $\epsilon=1/12$, as in L15409. The library reading is at
statement level. The theorem was not rederived.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof|fair proof]]
check the two signed exit masses before normalizing, the sum
of errors over cuts and the union over surviving pairs. In
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/observations|integer observations]]
check that the record precedes removal of the prescribed class
and that the remaining delay does not pass the next record.
The [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/evidence/_index|finite check]]
enumerates prefixes, both next bits and all cuts in each sample.

## Roadmap

A law at the smaller probability scale of three permanent
classes would need a comparison retaining more representatives.
The present selection discards those histories on the two-class
scale.
