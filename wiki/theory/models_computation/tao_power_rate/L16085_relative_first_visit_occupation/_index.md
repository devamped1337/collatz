---
name: theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation
desc: |
  For odd targets prime to three, keep the displacement of
  each tilted minimum. Two corrections reduce the error
  in reciprocal occupation from order density times square
  root of maximal occupation to order density. Both
  intermediate orders occur. No rate for a single common
  displacement follows.
tags: []
sources: []
id: L16085
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2. At a first visit
  from x to y including time zero let v(x)=(j,e) count
  odd and even departures, D(x)=x 3^j/(y 2^(j+e)).
  Write d(y) for the natural density of visitors. Cut at
  the first minimum of 2^(t/16) T^t x through the visit,
  stopping the search instead at the last site outside
  the cycle if y is periodic, cutting cycle starts at zero.
  For each cut site z let F_z(l,h) sum G(D(x))/x from
  visitors cut there after l steps with h odd departures
  before the cut. Use zero for missing indices and set
  b_z(l,h)=F_z(l,h)-(F_z(l-1,h)+F_z(l-1,h-1))/2.
  Write c_r(z) for the sum of b_z times the rth of
  1,l-2h,((l-2h)^2-l)/2, indexed from r=0. On Q of
  pairs of nonnegative integers let U(u) be expected visits
  to A in Q from u including time zero for independent
  steps (1,g-1), g>=1 with mass 2^(-g). Put M=sup U
  and let D_2 be forward difference in coordinate two.
  Uniformly in odd y prime to three, real tests G on
  [0,1] with sup norm plus variation at most one, u in Q
  and 1<=M<infinity, the sum of G(D(x))/x over odd
  visitors with u+v(x) in A equals the sum over z and
  0<=r<=s of c_r(z) D_2^r U(u+v(z)), up to
  O(d(y) R_s(M)) for s=0,1,2 respectively, where
  R_0=sqrt M, R_1=ln(2+M), R_2=1. All sums converge
  absolutely. For G=1 the c_0 sum is ln(4/3)d(y)/2.
  For each s=0,1 there are arbitrarily large fixed y
  giving absolute errors at least a common positive
  constant times d(y) R_s(N) for all sufficiently
  large N, at G=1, u=0 and A={(j,e): j<N,
  e>=j+floor(sqrt j)}, M=N. Use the strict arrival
  estimates of the paper at tilt 1/16. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_proof|_proof]]: Bound the reciprocal mass of all cuts by the visitor
density. Expand the occupation separately at each cut.
Average the corrections outside a sparse set and test
them at a curved boundary.

[[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/evidence/_index|evidence/]]: Compute the second sign by an exact survivor recurrence.
Compare strict cuts and the walk convolution with
first visits at small targets.

***

**The occupation error can be bounded in units of the
target's visitor density, even when the target varies.**

## Statement

Use $T(2a)=a$, $T(2a+1)=3a+2$ on positive integers. Fix an
odd target $y$ prime to three. Its visitors include $y$
itself and have natural density $d(y)$. Count departures
before the first visit, writing
$$
 v(x)=(j,e)=(\#\text{odd},\#\text{even}),\qquad
 D(x)=\frac{3^j x}{2^{j+e}y}.
$$
For nonperiodic $y$ cut the path at the earliest minimum
of $2^{t/16}T^t x$ up to and including the visit. For
periodic $y$ take this minimum through the last site
outside the cycle. Cut starts on the cycle at time zero.
Use $z$ for the site at the cut, $l$ for the cut date,
$h$ for the count of odd departures before that date.

For a real test $G$ on $[0,1]$ with
$\|G\|_\infty+\operatorname{var}G\le1$ let $F_z(l,h)$ sum
$G(D(x))/x$ on these visitors, including even starts, with
the specified cut data. Set missing entries to zero. Put
$$
 \begin{aligned}
 b_z(l,h)&=F_z(l,h)-\tfrac12 F_z(l-1,h)-\tfrac12 F_z(l-1,h-1),\\
 (P_0,P_1,P_2)(l,h)&=(1,l-2h,((l-2h)^2-l)/2),\\
 c_r(z)&=\sum_{l\ge h\ge0}P_r(l,h)b_z(l,h).
 \end{aligned}
$$
The sums converge absolutely even after summing over $z$.
For $G=1$ we have $\sum_z c_0(z)=\kappa d(y)$ where
$\kappa=\tfrac12\ln(4/3)$.

In $Q=\mathbb Z_{\ge0}^2$ let $U(u)$ be the expected number
of visits to $A\subseteq Q$ starting at $u$, including time
zero, with independent steps $(1,g-1)$ of probabilities
$2^{-g}$ for $g\ge1$. Assume $1\le M=\sup_Q U<\infty$.
Let $D_2$ denote forward difference in coordinate two.
Uniformly in all these data, for $s=0,1,2$,
$$
 \sum_{\substack{x\text{ odd visitor}\\ u+v(x)\in A}}
     \frac{G(D(x))}{x}
 =\sum_z\sum_{r=0}^s c_r(z)D_2^r U(u+v(z))
       +O(d(y)R_s(M)),                                       \tag{1}
$$
where $R_0(M)=\sqrt M$, $R_1(M)=\ln(2+M)$, $R_2(M)=1$.
Both sides use absolutely convergent sums.

For $s=0$ and for $s=1$ there are arbitrarily large
nonperiodic odd targets prime to three at which the absolute
error in (1) is at least a fixed positive multiple of
$d(y)R_s(N)$ for all sufficiently large integers $N$
depending on $y$. Take $G=1$, $u=0$ and
$$
 A_N=\{(j,e)\in Q:j<N,\ e\ge j+\lfloor\sqrt j\rfloor\}.
$$
Here $M=N$. The targets may differ between the two tests.

## What it says

A portion of the visitor mass can take a long time to
reach the target after its minimum. Formula (1) retains
that portion at its own displacement. The dependence on
the earlier segment through the cut enters through three
summable coefficients. In particular the absolute sum
over the selected odd visitors is $O(d(y)M)$.

## What it does not give

There is no relative error estimate here for replacing
all shifts by that of the least visitor. The sharpness
statements take $N$ to infinity at a fixed target. They
give no uniform starting value of $N$.

## What was on file and what is new

L14522 gives a uniform absolute $o(M)$ at a common
displacement. L15552 compensates a row at a single date
with a power weight. The separate shifts, two differences
and examples of both error orders in (1) concern arbitrary
sets of count pairs. This comparison is within the corpus.

## Standing

The card author (GPT-6) derived the expansion and sharpness
examples from working arguments on relative occupation.
The sign computation uses the finite recurrence in the
proof. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** In
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
`first_visit_minima` gives the cut partition,
`strict_bands_measure` and `strict_size_law` give the
strict offset mass and density, `first_visit_series`
identifies the visitor density, and `strict_bands_variation`
bounds the signed strict rows. The proof uses these results
at tilt $1/16$. The walk and the estimates for the examples
are derived here.

## How to verify

Read the [proof](_proof.md), in particular the treatment of
nonunit cuts and the order of limits in the examples.
The [[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/evidence/_index|finite checks]]
include the integer recurrence deciding the second sign.

## Roadmap

The three bounds and the first two sharpness claims are
proved with the stated paper inputs.
