---
name: theory/g2_divergence/L15440_weighted_projections_of_parity_windows
desc: |
  Every interval of 2^m integers has at most 2^(sm) final
  pairs after Km shortcut steps, for some s below 0.905947.
  The same estimate holds on a class of any odd offset with
  sparse corrections. It bounds visits by distinct states and
  gives a saving of 0.094053 in the high-orbit estimates.
  A single exceptional path may still escape.
tags: []
sources: []
id: L15440
statement: |
  Let T_q halve evens and take (3x+q)/2 on odds, T=T_1,
  q any signed odd integer, Q=|q|, J_i the odd departures
  through i steps. Put a=0.905947, g=1-a=0.094053.
  There are absolute K>=1 integral, 1/2<s0<s<a and eta>0.
  For all large integers m, any interval I of 2^m integers,
  integer r, and any family of <=2^(eta m) integer schedules
  c of length N=Km and support <=eta m, take y_0=r+qt,
  y_(i+1)=T_q(y_i)+c_i for (t,c) in I times the family.
  With M(j,y) the multiplicity of (J_N,y_N)=(j,y) and
  mu=min_(0<=i<=N) 3^J_i/2^i, sum M^s0 + sum mu^(1-s0)
  <=2^(sm), summing respectively over pairs and paths.
  Thus <=2^(sm) pairs occur. Any simple orbit segment or
  set injective under all iterates of T_q meets D consecutive
  integers in O(min(Q,D)^(1-s) D^s) points, and r+qI in
  O(|I|^s) points. If m_* is the least positive miss of 1
  under T, x_i=T^i m_*, up to but excluding the first repeat
  or forever without one, sum x_i^(-a) << m_*^(s-a),
  sum 1/x_i << m_*^(s-1) and ln(2^n x_n/(3^J_n m_*))
  << m_*^(s-1) through n departures on these states.
  For S the next odd site under T, group positive odds b,b'
  into classes D by S^j b=S^j b' for some common j>=0.
  Then sum_D (sum_(b in D) b^(-2))^0.4529735 is finite.
  For each fixed 0<u<1 there exist A,lambda>0 such that
  O_u(V^(1-gu)) positive starts x<=V admit positive paths
  from x with y_i>=x^u through n=ceil(A log2 x), q=1,
  sum_(i<n) log2(1+|c_i|)<=lambda log2 x.
  For q prime to 3, L15324(a-c) hold with saving g uniformly
  in q. In particular W(x_i)<<m_*^(-g) for m_*>=c at q=1,
  even after repeats. The saving 0.093689
  needs no factor of Q at heights >=Q^(94053/364), retaining
  the least visitor threshold. Use the finite-place rational
  Subspace Theorem and L14098's three integer inequalities,
  and for L15324 the record cell, residue and walk bounds.
  Constants are ineffective. [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L13886, L14035, L14043, L14098, L15072, L15322, L15324]
created: 2026-12-26T08:09:19Z
updated: 2026-12-26T08:37:50Z
---

# theory/g2_divergence/L15440_weighted_projections_of_parity_windows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_proof|_proof]]: Weight the shifts of rounded increments conditionally on
residue shifts. One zero suffices to sum the weights through
the rest of a side. Three four-point counts use the penalties
for gains on successive parts of the same list of windows.

[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence/_index|evidence/]]: Rational enclosures for the gain and elimination bounds.
Finite examples compare weighted and ordinary shift counts,
separate the two directions of the four-point projection,
and test translation with corrections and signed odd offsets.

***

**For some $s<0.905947$, every interval of $2^m$ integers
produces at most $2^{sm}$ final pairs after $Km$ shortcut
steps for all large $m$. A single path without repeats can
therefore visit any interval of $D$ integers only $O(D^s)$
times.**

## Statement

Write $T_q(x)=x/2$ on even integers and $(3x+q)/2$ on odds,
for any odd integer $q$ of either sign. Put $T=T_1$, $Q=|q|$,
$a=0.905947$ and $g=1-a=0.094053$. Let $J_i$ count the odd
departures in the first $i$ steps. Logs are binary except $\ln$.

**(a) Pairs on a progression.** There exist an integer $K\ge1$
and reals $1/2<s_0<s<a$ and $\eta>0$ with the following
property for all sufficiently large integers $m$. Set $N=Km$.
Let $I$ be any interval of $2^m$ consecutive integers, $r$
any integer and $\mathcal F$ any family of at most $2^{\eta m}$
integer schedules of length $N$, each with at most $\eta m$
nonzero entries. Take all paths
$$
 y_0=r+qt,\qquad y_{i+1}=T_q(y_i)+c_i,\qquad
                   (t,c)\in I\times\mathcal F .
$$
Let $M(j,y)$ count paths with $(J_N,y_N)=(j,y)$ and put
$\mu(t,c)=\min_{0\le i\le N}3^{J_i}2^{-i}$. Then
$$
 \sum_{j,y} M(j,y)^{s_0}+
 \sum_{t,c}\mu(t,c)^{1-s_0}\le2^{sm}.                            \tag{A}
$$
In particular at most $2^{sm}$ distinct pairs occur. The
constants and threshold are absolute. There is no bound on
the magnitudes of the corrections. Taking $q=1$, $r=0$ and
the single zero schedule gives the opening assertion for
$(T^{Km}x,J_{Km}(x))$. The same count holds for the positive
paths of any one schedule of cost at most $\eta m$, with
cost defined below.

**(b) Distinct visits.** For the uncorrected map $T_q$, take
a segment of an orbit with distinct states, or any set on
which each iterate is injective. For every interval $I$ of
$D\ge1$ consecutive integers the number of its states in
$r+qI$ is $O(D^s)$ and the number in $I$ itself is
$$
                       O(\min(D,Q)^{1-s}D^s).
$$
All constants are absolute. If $m_*$ is the least positive
start never reaching 1 under $T$, write $x_i=T^i m_*$. On
its orbit up to but excluding the first repeated state, or
on the whole orbit if there is no repeat,
$$
 \sum_i x_i^{-a}\ll m_*^{s-a},\qquad
 \sum_i x_i^{-1}\ll m_*^{s-1},\qquad
 0\le\ln\frac{2^n x_n}{3^{J_n}m_*}\ll m_*^{s-1}
$$
for each prefix of $n$ departures from these states.

For $T$ let $S$ take a positive odd integer to the next odd
site. Group positive odds $b,b'$ in a class $\mathcal D$ if
$S^jb=S^jb'$ for some common $j\ge0$. Including classes
entering cycles,
$$
         \sum_{\mathcal D}\left(\sum_{b\in\mathcal D}b^{-2}
                        \right)^{0.4529735}<\infty .
$$

**(c) Adaptive descent.** Fix $0<u<1$. There exist $A,\lambda>0$
such that at most $O_u(V^{1-gu})$ positive integers $x\le V$
admit a path of positive integers from $y_0=x$ with
$$
 n=\lceil A\log x\rceil,\qquad
 \min_{0\le i\le n}y_i\ge x^u,\qquad
 \sum_{i<n}\log(1+|y_{i+1}-T(y_i)|)\le\lambda\log x.
$$
Choices may depend on the path. The constants here may
depend on $u$.

**(d) High orbits and arrivals.** Assume further that $q$ is
prime to three. For $y$ a positive integer write $P(y)$ for
the positive integer starts visiting $y$ under $T_q$, $t_y(x)$
for the first arrival date, possibly zero, and $m_y=\min P(y)$.
Define
$$
 W(y)=\sup_{X\ge1}\frac{\#(P(y)\cap[1,X])}X
       +\sup_{j\ge0}\sum_{x\in P(y),\ t_y(x)=j}\frac1x .
$$
The following bounds hold with absolute constants for
$X,h\ge1$.
$$
 \begin{aligned}
 \#\{1\le |x|\le X:\ |T_q^i x|\ge h\text{ for all }i\ge0\}
                   &\ll X(Q/h)^g,\\
 W(y)&\ll (Q/m_y)^g\qquad(m_y\ge cQ),\\
 \#\{1\le x\le h:\ T_q^ix\ge x\text{ for all }i\ge0\}
                   &\ll h(Q/h)^g .
 \end{aligned}
$$
The last bound also holds for the number of cycles with a
nonzero member in $[-h,h]$. In each bound one may replace
$(Q/h)^g$ by $h^{-0.093689}$ for $h\ge Q^{94053/364}$,
using $h=m_y$ in the second and retaining $m_y\ge cQ$.

In the positive integers under $T$, put two starts in one
component when their forward orbits meet. The fraction of
starts up to any $X\ge1$ whose component minimum is at least
$h$ is $O(h^{-g})$. There are $O(h^a)$ components of minimum
at most $h$. Also $W(x_i)\ll m_*^{-g}$ when $m_*\ge c$,
including after any number of repeats. All these estimates
have ineffective constants.

## What it says

At each window on a path the starting residue determines a
rounded increment after the odd counts are fixed. A difference
of residues can allow several differences of increments.
Weight these possibilities by their conditional frequencies
before applying Hölder. After a signed difference vanishes,
the next residue difference is fixed by the current integer,
so the remaining increments can be summed with total weight
at most one at each step. Only a small rounding loss remains.

This permits different projection frequencies on different
parts of a single list. The count of pairs gives a stronger
penalty for gains on the later groups. Three counts of
parallelograms use that penalty by matching selected early
windows. The horizontal shifts retain the full increments
even when summing out the vertical increments.

## What it does not give

A small exceptional set can still contain a particular orbit.
The sum in (b) stops after visiting each periodic site once.
Following a cycle indefinitely would make the sum diverge.
The uniform estimate in (a) uses the progression of step $q$
for the map with offset $q$. On consecutive integers a
dependence on $Q$ is necessary in general. For instance, with
$Q$ prime to three a final pair determines the starting class
modulo $Q$.

## What was on file and what is new

L14098 bounds the common positive schedule exponent by a
number below $0.906311$ and gives the class sum at power
$0.4531555$. L15072 gives the image threshold $0.906311$
for translated intervals. L15322 transfers it to each fixed
offset prime to six. L14043 gives both moments and arbitrary
sparse corrections for $T$ at power $0.90679804$ with a
positive exponent loss. L15324 permits every saving below
one minus the translated exponent, in particular $0.093689$.

The weighted projections and the three matchings give the
threshold $0.905947$ for both image problems. The transfer
in (A) combines the two translations for the two moments,
even for offsets divisible by three. Part (d) is a parameter
substitution in L15324. It also gives an explicit sufficient
power of $Q$ for its saving $0.093689$ without an offset
factor.

**The search behind "new".** On 2026-12-26 the ledger and
the Markdown in theory, research and the library were searched
for L14098, L15072, L15322, translated images, translated
intervals, pair order, terminal matching, inner projection,
29/32, 9062 followed by two digits, 90631, 093689, 093750,
0.90594, 0.90595, 0.09405, 4531555, L14035 and equal odd
return classes. No external literature search
or claim of priority is made.

## Standing

Proved at tier 0 relative to the inputs below. Astra authors
developed the asymmetric projection, its conditional weighting
and the applications in working notes. An Astra reader,
independent of the writers and of this card's author, read
the arguments and checked the scalar intervals, including
the stricter threshold and the class transfer. The Astra
author of this card read the source arguments, rederived the
estimates and wrote the proof and finite checks. The inputs
listed below are used as stated or at the indicated steps
of their proofs. Neither this author nor the reader rebuilt
the three large vectors. These readings give no independent
verification tier. There is no Lean declaration.

**Dependency roles.**
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
supplies the extraction on translated intervals.
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
supplies the separation and schedule arguments. Separation
uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
(library status “claims checked”) with fixed dimension at
infinity, two and three.
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
supplies its local estimates (1) through the integer vector
inequalities (2) at pair orders ten and eleven and four-point
order six. The local checks here do not regenerate those vectors.

[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|L14035]]
supplies the summation by first tilted minimum in (b),
derived here using the moment in (a).
[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]]
supplies the moment argument and the translation for corrections.
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]]
supplies the class translation, proved in combination with
the other one in (15).
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324]]
supplies the proof of (d), including the record cell estimates
using L15323, the residue estimate T1 and the walk estimate
specified in Section 8. The other parts do not use them.

## How to verify

In the [[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_proof|proof]]
check the zero after an earlier zero in Section 1. In (6)
hold the projected increments fixed before choosing a reference.
Check the horizontal shifts in (8), the 110 choices in
Section 3, and the position of the zero relative to every
matched position in Section 4. For (A) keep the exact rational
shift at the final date. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence/main.py
~~~

The [[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence/_index|evidence]]
checks the rational intervals in Section 6 and finite instances
of the shifts and the transfer.

## Roadmap

The estimates leave open whether a single infinite simple
orbit can meet the resulting bounds while avoiding 1.
