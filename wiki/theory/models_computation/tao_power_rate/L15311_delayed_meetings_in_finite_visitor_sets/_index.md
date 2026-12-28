---
name: theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets
desc: |
  Finite sets of odd visitors to a moving target have
  exponentially small relative boundary. Neighboring pairs
  that disagree on membership carry positive relative weight
  and meet late. All the nearby starts reach one.
tags: []
sources: []
id: L15311
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, odd return S, odd
  departure count J_t before t, and first visit time H to 1.
  On positive odds write w(x)=x^(-8/7), W(A)=sum_A w(x),
  B(A)=sum_x w(x)|1_A(x)-1_A(Sx)| and
  D(A)={x in A: x=5 mod 6, x-2 outside A}.
  For each sufficiently small fixed delta>0 and all large
  integers k put X=2^k, n=floor(delta k), G=1000n,
  R=X 2^(-2n), p=2 floor(k/6). At least X/4^n odd y in
  [X,2X) are -1 mod 3^n, have H(y)<128(k+1), and have
  the following properties. Every positive integer visiting
  y exceeds R. For every odd x with T^g x=y, 0<=g<=G,
  and every integer |h|<=2^G, x+h is positive,
  (T^(g+p)(x+h),J_(g+p)(x+h))=(T^p y,J_g(x)+J_p(y))
  and H(x+h)=g+H(y)>g+p. Take A to consist of those odd
  visitors with g<=G and J_g(x)>floor(n/2). Then A is a
  nonempty subset of (R,2^G y], B(A)<=2^(-n/10)W(A) and
  W(D(A))>0.0088 W(A). For every x in D(A) and all t>=0,
  T^t(x-2) avoids every T^j x for 0<=j<=g.
  For some absolute lambda>0 put d=floor(lambda n).
  For this same y in every odd class modulo 6^d there are
  >>2^(6n)/(n^2 6^d) centers in A with 2^(6n)y<x<=2^(6n+1)y first
  hitting y at common g<900n with equal J_g, both allowed
  to vary by class. Families x_u=x+u 2^(900n)3^d for integers
  |u|<=2^(70n) are disjoint. All members lie in the prescribed
  starting class, reach one, and agree in site and count at
  g+p within that class.
  Within each family only x_0 visits y and no site through
  shortcut date 900n inclusive on one path ever occurs on another.
  [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L13804, L13814]
created: 2026-12-25T05:53:09Z
updated: 2026-12-25T05:53:16Z
---

# theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/_proof|_proof]]: Synchronize all short inverse paths and their shifts.
Remove long arrivals and shallow odd histories. Compare
the three residue weights before truncating.

[[theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/evidence/_index|evidence/]]: Check the rational weight margin and the tail inequalities.
Replay simultaneous meetings and early avoidance on two
finite examples.

***

**A finite set can have exponentially small relative boundary
and still give many disagreements between neighbors whose paths
meet late on the way to one.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let
$J_t(x)$ count odd departures before shortcut date $t$, let
$H(x)$ be the first shortcut date at one, and let $S$ take an
odd input to the odd part of $3x+1$. On the positive odds write
$$
 \begin{aligned}
 s&=8/7,\qquad w(x)=x^{-s},\qquad W(A)=\sum_{x\in A}w(x),\\
 B(A)&=\sum_{x\ {\rm odd}} w(x)|1_A(x)-1_A(Sx)|,\\
 D(A)&=\{x\in A:x\equiv5\bmod6,\ x-2\notin A\}.
 \end{aligned}
$$

For every sufficiently small fixed $\delta>0$ and all sufficiently
large integers $k$ put
$$
 X=2^k,\quad n=\lfloor\delta k\rfloor,\quad G=1000n,\quad
 R=X2^{-2n},\quad p=2\lfloor k/6\rfloor .
$$
There are at least $X/4^n$ odd targets $y\in[X,2X)$ with
$y\equiv-1\bmod 3^n$ and $H(y)<128(k+1)$ having all the
following properties.

Every positive integer visiting $y$ exceeds $R$. For every
odd $x$ visiting $y$ at date $g\le G$ and every integer
$|h|\le2^G$, the start $x+h$ is positive and
$$
 \begin{aligned}
 T^{g+p}(x+h)&=T^p y,\\
 J_{g+p}(x+h)&=J_g(x)+J_p(y),\\
 H(x+h)&=g+H(y)>g+p .
 \end{aligned}                                                     \tag{1}
$$
In particular, for each fixed $x$ the first visits to one agree
in both date and odd count over this whole interval of starts.

The date $g$ of a visit to $y$ is unique. Take
$$
 A=\{x\ {\rm odd}: T^g x=y,\ 0\le g\le G,\ J_g(x)>\lfloor n/2\rfloor\}.
$$
This is a nonempty finite subset of $(R,2^G y]$ with
$$
 B(A)\le 2^{-n/10}W(A),\qquad W(D(A))>0.0088\,W(A).
$$
For every $x\in D(A)$,
$$
 T^t(x-2)\ne T^j x\qquad(t\ge0,\ 0\le j\le g).
$$
This excludes even meetings at unequal dates through the visit
to $y$, including at the first $\lfloor n/2\rfloor+1$ odd sites
from $x$.

The same $y$ works in **every odd residue class** modulo
$6^d$, where $d=\lfloor\lambda n\rfloor$ for an absolute
$\lambda>0$. In each class there are
$\gg 2^{6n}/(n^2 6^d)$ centers in $A$ with $2^{6n}y<x\le2^{6n+1}y$
first hitting $y$ at a common date $g<900n$ with the same
$i=J_g(x)$. The pair $(g,i)$ may depend on the class.
Form a family for each center by taking
$$
 x_u=x+u2^{900n}3^d,\qquad u\in\mathbb Z,\quad |u|\le2^{70n}.
$$
These families are disjoint. All members belong to the prescribed
starting class, reach one, and have the same site and odd count
at $g+p$ within the class. Within each family only $x_0$ visits
$y$, and no site through shortcut date $900n$ inclusive on
one path ever occurs on another.

## What it says

The delay holds for every disagreement of the stated orientation.
The same target works for all shifts in (1) and all its odd
visitors up to the time limit, including those outside $A$.

## What it does not give

The disagreement concerns membership in $A$. Both starting
integers reach one. The families in prescribed classes use
growing shifts. They give no weight fraction in each class.
The target and the visitors vary with $k$.

## What was on file and what is new

A search of the ledger, theory, research, and library pages on
2026-12-25 used `delayed merger`, `odd visitor set`,
`weighted boundary`, `small boundary`, `outward disagreement`,
and `consecutive shifts`. L14135 treats two affine starts.
L14561 treats disagreement on a fixed list of affine starts.
L13804 gives a common image with adjusted counts on a growing
family. Here each inverse path to a moving target contributes
a whole interval to that family. Removing visitors with short
odd histories delays every disagreement while preserving the
weight bound. L14213 counts simultaneous arrivals in prescribed
classes. Here only the center of each family visits the target.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the construction
from two estimates on residue classes. It bounds the disagreement
weight directly by the three masses modulo three.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|The lower bound in L13804 (2) merges the affine starts with adjusted counts]].
At targets one and $y$,
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) supplies strict arrivals in each retained class]]
with a uniform bound on the first visit time.

## How to verify

Check the exponent of three after the first step beyond each
visit and cancel the initial counts separately for each path.
For the discarded visitors check the multiplicity across targets.
The [finite checks](evidence/_index.md) cover numerical
inequalities and examples of the two counts. For the delay,
use the first visit time at one to rule out a visit at
another date. In the families of prescribed starts check
that the common site cannot recur.

## Roadmap

The construction rules out using these boundary and delay
conditions alone to force a smaller disagreement fraction.
It leaves the case of exact invariance with a fixed positive
member separate.
