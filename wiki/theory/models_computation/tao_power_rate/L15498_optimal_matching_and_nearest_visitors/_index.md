---
name: theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors
desc: |
  A single coupling attains the limiting distance profile
  between two mark classes. Without a prescribed marginal,
  the log distance to the next visitor scales as the square
  root of the log starting height. Neither law gives a new
  component.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L15498
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2, and 3. Use T(2n)=n and T(2n+1)=3n+2 on positive integers.
  Let f=1_A satisfy f(Tx)=f(x) outside a finite set and have
  natural mean p in (0,1). In the time-one partition of the line
  by standard Brownian motions coalescing at contact, let N(J)
  count cells meeting J. Color the cells independently with
  Bernoulli(p) variables independent of the motions.
  (a) For integer X couple uniform U on A through X and V on
  its complement through X. Uniformly in 0<=a<=1 the supremum
  of Pr(|U-V|<=X^a) tends to M_p(a), continuous with endpoints
  0,1. One sequence of couplings attains this limit uniformly.
  For 0<a<1 put r=sqrt(a/(1-a)), Q the N(0,r^2) mass of color
  one. Then M_p(a)=E min(Q/p,(1-Q)/(1-p)). The infimum of
  E ln(1+|U-V|)/ln X tends to 1-integral_0^1 M_p(a) da.
  (b) For a uniform integer x in [2^b,2^(b+1)) and positive
  integers L let D be the fraction in A of [x,x+2^L). Write
  theta=log_2 3, gamma=1-theta/2. For 0<=q<1/theta put
  z=(q-1/2)/(1-theta q), I(z)=(1-H_2(q))/(1-theta q) with
  binary entropy H_2. Fix 0<v<=1 and K_v={z:I(z)<=v}.
  As integer b tends to infinity with L/sqrt(b)->c in (0,infty),
  Pr(D<2^(-vL))->E (1-p)^N(2 sqrt(gamma)c K_v).
  For h=min{j>=0:x+j in A}, conditional on x outside A,
  Pr(log_2(1+h)>c sqrt(b)) tends to the same expectation
  at v=1 with the exponent N replaced by N-1.
  If L grows with L=o(sqrt(b)), Pr(x outside A,D>=2^(-vL))
  ~2p(1-p)sqrt(gamma/pi) |K_v| L/sqrt(b). If sqrt(b)=o(L)
  and L=o(b), -(L/b) ln D tends in law to half the squared
  distance from zero to the set of color one, with -ln 0=infty.
  (c) Let D_s be the fraction in that window differing from x
  in site or cumulative odd count at date s. At infinity count
  those never agreeing in both at a common date. For s/b->alpha
  in (0,infty], including s=infty, and L tending to infinity
  with L=O(sqrt(b)), Pr(D_s>=2^(-vL)) is asymptotic to
  erf(|K_v| L/sqrt(b min(alpha,1/gamma))). At v=1 this holds
  for all L tending to infinity.
  Further conclusions concern the limiting laws. As p tends
  to zero, integral_0^1 M_p(a) da ~ sqrt(2 pi) p sqrt(ln(1/p))
  and the conditional limit of log_2(1+h)/sqrt(b), multiplied
  by p, tends to an exponential of rate 2 sqrt(gamma/pi) |K_1|.
  On independent fair low bits, write M_h^+ and M_h^- for the
  limits as t tends to infinity of the expected maxima of
  J_t(x+i)-t/2 and t/2-J_t(x+i) over i=0,...,h,
  respectively, where J_t counts odd steps. As h tends to
  infinity, M_h^+ ~ (max K_1) log_2 h and M_h^- ~ (log_2 h)/2.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14132, L14135, L14138, L14401, L14502, L15032, L15313, L15323, L15326]
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_proof|_proof]]: Transfer sliding averages to aligned blocks by comparing
two nearby powers. Match all nested block capacities in a
single coupling and bound the mass near block boundaries.

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/evidence/_index|evidence/]]: Compare each aligned block capacity to the mass in a single
coupling. Check the word bijection, first contraction bounds,
reversed ternary offsets and the entropy signs by integers.

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/profile|profile]]: The Gaussian weights on coalescing intervals give an explicit
rare-mark equivalent. Poisson and normal limits describe the
transition near the largest distance scale.

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/relative|relative]]: Prefix conditioning gives a relative estimate below the
critical scale. The same count range fixes the leading
coefficient of the capped mean of one charge run.

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/windows|windows]]: Stopping each path at first contraction controls all offsets.
Repeated blocks with prescribed count give the reverse bound on
frequency. A finite set of dilations then tests the window.

***

**Choosing the nearest start with a different mark and coupling
the two uniform populations give different distance scales.**

## Statement

Use the positive shortcut $T(2n)=n$, $T(2n+1)=3n+2$. Assume the
finite-place rational Subspace Theorem at $\infty,2,3$. Let $A$ be a
set of positive integers of natural density $0<p<1$ whose indicator
$f$ changes under $T$ at only finitely many sites. Extend $f$
by zero at nonpositive integers.

Start standard Brownian motions at the rational points of the
line at time zero. They move independently until meeting and
together afterwards. Group initial points by their endpoint at
time one and extend these cells to half-open intervals. Write
$N(J)$ for the number of cells meeting $J$. Give them independent
Bernoulli colors of mean $p$, independent of the motions.
The [construction](profile.md) allows either convention at cell
boundaries for every fixed list of tests here.

**(a) Coupling.** For large integers $X$, couple $U$ uniform on
$A\cap[1,X]$ with $V$ uniform on $[1,X]\setminus A$ in the integers.
For $0<a<1$ put $r=\sqrt{a/(1-a)}$ and let $Q_r$ be the mass of
color one under the centered normal of variance $r^2$. Set
$$
 M_p(a)=\mathbb E b_p(Q_r),\qquad
 b_p(z)=\min\{z/p,(1-z)/(1-p)\}.
$$
Extend by $M_p(0)=0$ and $M_p(1)=1$. This function is continuous
and nondecreasing, strictly between zero and one inside. Then
$$
 \sup_{0\le a\le1}
 \left|\sup_{\rm couplings}\Pr(|U-V|\le X^a)-M_p(a)\right|
 \longrightarrow0.
$$
One sequence of couplings gives the same uniform limit. Consequently
$$
 \lim_{X\to\infty}\inf_{\rm couplings}
 \frac{\mathbb E\ln(1+|U-V|)}{\ln X}=1-\int_0^1 M_p(a)\,da .
$$

**(b) Finding a visitor.** Let $b,L$ be positive integers with
$b\to\infty$. Draw a uniform integer $x\in[2^b,2^{b+1})$ and put
$$
 W=[x,x+2^L)\cap\mathbb Z,\quad D=2^{-L}\#(A\cap W),\quad
 h=\min\{j\ge0:x+j\in A\}.
$$
Write $\theta=\log_2 3$, $\gamma=1-\theta/2$, and $H$ for binary
entropy in bits. For $0\le q<1/\theta$ and $0<v\le1$ set
$$
 z(q)=\frac{q-1/2}{1-\theta q},\qquad
 I(z(q))=\frac{1-H(q)}{1-\theta q},\qquad K_v=\{z:I(z)\le v\}.
$$
In particular $K_1=[-1/2,z_*]$, where $z_*=z(q_*)$ for the
root $q_*\in(1/2,1/\theta)$ of $H(q_*)=\theta q_*$.

If $L/\sqrt b\to c\in(0,\infty)$, put $E_v=2\sqrt\gamma\,c K_v$.
For each fixed $0<v\le1$,
$$
 \begin{aligned}
 \Pr(D<2^{-vL})&\longrightarrow \mathbb E(1-p)^{N(E_v)},\\
 \Pr(0<D<1)&\longrightarrow 1-\mathbb E[p^{N(E_1)}+(1-p)^{N(E_1)}],\\
 \Pr(\log_2(1+h)>c\sqrt b\mid x\notin A)
      &\longrightarrow\mathbb E(1-p)^{N(E_1)-1}.
 \end{aligned}
$$
The first limit holds jointly with the central color. At $v=1$
its left side counts windows with no member of $A$. If $L\to\infty$
and $L=o(\sqrt b)$, then
$$
 \Pr(x\notin A,\ D\ge 2^{-vL})
 \sim 2p(1-p)\sqrt{\gamma/\pi}\, |K_v| L/\sqrt b .
$$
If $\sqrt b=o(L)$ and $L=o(b)$, then $-(L/b)\ln D$ converges in
law to $R^2/2$, with $-\ln0=\infty$, where $R$ is the distance from
zero to the union of cells of color one.

**(c) Agreement without marks.** Write $J_s(y)$ for the odd
departures up to but excluding step $s$ and $Z_s(y)=(T^s y,J_s(y))$.
Use equality at infinity when these states agree at some common date.
Let $D_s$ be the fraction of $W$ with $Z_s(y)\ne Z_s(x)$. For
deterministic nonnegative integer dates with $s/b\to\alpha\in(0,\infty]$,
or $s=\infty$ and $\alpha=\infty$, put $\alpha_*=\min(\alpha,1/\gamma)$.
If $L\to\infty$ and $L=O(\sqrt b)$, then
$$
 \Pr(D_s\ge 2^{-vL})\sim\operatorname{erf}
       \left(\frac{|K_v|L}{\sqrt{\alpha_* b}}\right).
$$
For $v=1$ this holds for every $L\to\infty$.

## What it says

Take $A$ to be the visitors to five. Its density lies strictly between
zero and one. The paths from $5$ and $32$ reach one without visiting
each other. Their visitor sets are disjoint and both have positive
density by L14132. Only the step out of five can change the mark.

Alternatively suppose $m$ is the least positive start missing one.
Take as $A$ its entire component under eventual meeting (allowing
different dates), all misses, or the visitors to $Tm$. For any
fixed $0<\eta<\eta_0=1-H(1/\theta)$ each choice satisfies
$$
 \frac{c_0}{2m}\le p\ll_\eta m^{-\eta}
$$
by L14132 and L15326(a). In fact $m$ is odd by minimality, so
$Tm\le2m$ is prime to three. Its visitors
belong to all three sets. Every miss stays at or above $m$.
Apply L14132 at $Tm$ and L15326(a) at offset one when
$m\ge1/(\eta_0-\eta)$, absorbing the remaining bounded $m$ into
the constant. The visitors to one give the complement positive
density by L14132. With the extra inputs of L15323 at offset one
the upper exponent can be taken as $0.093689$ with an ineffective
constant. These bounds apply to the same $m$ whether its path
escapes or reaches a cycle.

At fixed $p$, even an optimal coupling has vanishing probability of
meeting a subpower distance cutoff. Conditional on
$x\notin A$ the distance to the next member of $A$ has a nontrivial
limit law for $\log_2(1+h)/\sqrt b$. For rare marks,
[the profile estimates](profile.md) place the transition of $M_p$
at $1-a$ of order $p^2$ and give a Poisson integral there. They
give $\int_0^1 M_p(a)\,da\sim\sqrt{2\pi}\,p\sqrt{\ln(1/p)}$.
The [window proof](windows.md) shows that multiplying the
conditional limit of $\log_2(1+h)/\sqrt b$ by $p$ gives an
exponential limit of rate $2\sqrt{\gamma/\pi}\,|K_1|$. Both
rare-mark limits are taken **after** the integer limit.

On independent fair low bits, consider the expected maximum
and minimum of $J_t(x+i)-t/2$ for $0\le i\le h$. First let
$t\to\infty$, then $h\to\infty$. The
[count argument](relative.md) gives equivalents $z_*\log_2 h$
and $-(\log_2 h)/2$, respectively, and hence the coefficient
for the capped mean of a run of one charge.

## What it does not give

There is no uniform error here as $m$ changes with the cutoff.
The profile does not decide which components exist. A counted
disagreement can persist even when both starts reach one.

## What was on file and what is new

The whole-window estimate `short_intervals_window` in
`paper/parts/p02_two_starts/short_intervals.tex` gives the order
of the chance of any permanent disagreement up to a cutoff.
Its `short_intervals_law` measures the exceptional fraction when
$\sqrt b=o(L)$ and $L=o(b)$. Here the entropy interval $K_v$
gives the critical law and a relative equivalent below it. The
same threshold $q_*$ occurs in
[[theory/models_computation/tao_power_rate/L14178_optimal_fraction_of_odd_inverse_moves/_index|L14178]]
for prescribed inverse moves. Its presence here comes from
counting placements before contraction. L14502 gives logarithmic
order for the capped mean of a run of one charge. The
[count argument](relative.md) gives the coefficient. Optimizing
over all couplings imposes a different constraint from studying
a particular pair of translates.

**The search behind “new”.** On 2026-12-26 the search of
`wiki/lemmas.md`, theory, research, and library Markdown covered
nearest visitor, optimal coupling, prescribed marginals, matching
mass, short intervals, counted disagreement, run lengths,
3.151466, and 0.609089. The comparisons above are local.
There was no external literature search.

## Standing

Proved at tier 0 relative to the stated inputs. The statements
and arguments came from research notes by an Astra writer. A
separate Astra reader independent of that writer and the card
author read the argument from the coupling through the capped
means. The Astra card author read that entire portion and
derived the proofs here, taking the manuscript estimates and
cited claims at their stated scope.
Neither reading independently verified their proofs or the
large arithmetic checks behind L15323. No verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives the visitor lower bound.
[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326(a)]]
gives the upper bound below $\eta_0$ using the record cells and
residue estimate T1. The optional stronger exponent uses
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]]
with all its inputs, including the three integer vector checks of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
gives the natural mark law. Part (a) also uses the manuscript's
weighted multivariable theorem in [the proof](_proof.md).
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the error of matching a grid point.
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
supplies a density for repeated blocks.
[[theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles/_index|L15313]]
provides the transfer argument for a finite list of dilations,
with initial positions changed in [the grid argument](windows.md).
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives relative survival and labels for pairs.
[[theory/models_computation/tao_power_rate/L14502_runs_of_one_charge/_index|L14502]]
identifies the capped mean in the count corollary.
The [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
is assumed over the rationals at $\infty,2,3$ for fixed systems
of forms. It enters the sampling estimates of (a) and (b) by
sparse separation, in particular `eng_separation` (b) and (d)
in `paper/parts/p07_machinery/separation_lemmas.tex`. In (b)
and (c) it enters the small-input entropy estimate behind L15032.
The library checked the statement against the printed theorem.
Its proof remains unverified here.

## How to verify

Read the [coupling argument](_proof.md) and its
[profile estimates](profile.md).
Then check the two inclusions in [the window proof](windows.md) and
the conditioning costs in [the relative estimates](relative.md).
Run both modes of the [[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/evidence/_index|finite checks]].

## Roadmap

The estimates leave the density of the component of one undetermined.
The fixed population constraint is essential when using the bounds
to compare different components.
