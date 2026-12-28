---
name: theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes
desc: |
  Many odd starts reach any prescribed unit at one
  short common depth even after changes along finitely
  many growth sequences. Two separated targets give
  a variance lower bound. For the ordinary map a single
  miss forces a linear sum of squared deviations.
tags: []
sources: []
id: L15769
statement: |
  Let a=3 or 5, c odd, a+c>0, a not dividing c. On positive
  odds write Sx for the odd part of ax+c. Let E be contained
  in a finite set together with finitely many positive integer
  sequences satisfying u_(i+1)>=4u_i/3 and 2u_(i+1)-3u_i=O(1).
  Let F map positive odds to positive odds and equal S off E.
  Set (alpha,r)=(38/63,32/63) for a=3 or (27/105,16/105)
  for a=5. Uniformly for positive odd y prime to a and X/y
  sufficiently large, at some integer k=r log_2(X/y)+O(1),
  at least a constant times (X/y)^alpha distinct positive odd
  starts n<=X satisfy F^k n=y without any departure in E.
  Constants may depend on a,c,E. Define
  b_t(n)=sum_(j>=0) 2^(-j-1)/F^(t+j)(n), and V_m as
  the sum of squared deviations from the mean of b_(64m)
  on positive odd starts through X=2^m for integers m>=1.
  If two fixed positive odd targets prime to a have
  b_t values in respective sets at positive distance for
  all sufficiently large t, then V_m >> X^alpha.
  For a=3,c=1,F=S, any miss of one gives V_m >> X,
  and if every start hits one then V_m=o(X).
  In this ordinary case V_m=O(X^(1-epsilon)) for some
  epsilon>0 implies all starts hit one in O(log(2n))
  steps of T(2u)=u, T(2u+1)=3u+2.
  [map: odd return of ax+c and positive shortcut T]
status: proved
tier: 0
depends_on: [L13795, L14131]
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/_proof|_proof]]: Two inverse steps give many seeds uniformly in the
starting unit. Count short blocks on residue classes
and pay for deleted paths only over the range of
possible heights at each generation.

[[theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence/_index|evidence/]]: Verify both block counts by doubling and by the full
gap sum. Test short paths against an independent affine
formula and the actual forward odd returns.

***

**A sparse set of changed departures can leave a large
family of paths to every unit at one common date, uniformly
in the target.**

## Statement

Fix $a\in\{3,5\}$ and odd $c$ with $a+c>0$ and $a\nmid c$.
On positive odd integers let $Sx$ be the odd part of $ax+c$.
A unit is an odd positive integer prime to $a$. Let $E$ be
a set of odd integers contained in a finite set together
with finitely many sequences of positive integers satisfying
$$
 u_{i+1}\ge4u_i/3,\qquad 2u_{i+1}-3u_i=O(1).
$$
Let $F$ map positive odds to positive odds, agreeing with
$S$ outside $E$. Use
$$
 (\alpha,r)=
 \begin{cases}
 (38/63,32/63)&a=3,\\
 (27/105,16/105)&a=5 .
 \end{cases}
$$

**(a) Arrivals.** Uniformly for units $y$ and $X/y$
sufficiently large, there exists an integer
$k=r\log_2(X/y)+O(1)$ for which
$$
 \#\{n\le X:\ n\text{ positive odd},\ F^k n=y,\
       F^i n\notin E\ (0\le i<k)\}\gg (X/y)^\alpha .           \tag{1}
$$
Constants here can depend on $a,c,E$. The final site
may itself belong to $E$.

**(b) Squared deviations.** For integer $m\ge1$, put
$X=2^m$. For nonnegative integer $t$ set
$$
 b_t(n)=\sum_{j\ge0}\frac{2^{-j-1}}{F^{t+j}n},
 \qquad V_m=\min_{b\in\mathbb R}
 \sum_{n\le X,\ n\ {\rm odd}}(b_{64m}(n)-b)^2 .
$$
If two fixed units $y_1,y_2$ have $b_t(y_i)\in A_i$
for all sufficiently large $t$ with
$\inf_{u\in A_1,v\in A_2}|u-v|>0$, then
$V_m\gg X^\alpha$. The constant can also depend on
the two targets and the separation.

**(c) Ordinary map.** With $F=S$ and $(a,c)=(3,1)$,
if any start misses one then $V_m\gg X$. If every
start reaches one, $V_m=o(X)$. If $V_m=O(X^{1-\epsilon})$
for some $\epsilon>0$, every positive start $n$ reaches
one in $O(\log(2n))$ steps of the shortcut map that
halves even numbers and takes odd $x$ to $(3x+1)/2$.

## What it says

The common date in (1) is much earlier than the
observation in (b). The latter uses the discounted
reciprocals on the entire future of each observed site.
Separation is required even for different elapsed times
at the two targets. In (c) the lower limit of $V_m/X$
is zero exactly when all starts reach one.

## What it does not give

The paths in (1) need not be first visits. Count
sparsity alone cannot replace the hypothesis on $E$.
For $3x+1$, changing every odd predecessor of one
other than one to a fixed point at itself uses only
$O(\log X)$ changes through $X$, yet leaves only one
visitor. There is no unconditional lower bound of
positive order on $V_m$ asserted for the ordinary map.
No upper estimate excluding a miss is proved.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives at least a constant times $X/y$ odd starts first
visiting $y$ within a longer time window for the unchanged
$3x+1$ map. In (1) the depth is common and the paths must
avoid prescribed departures.
The smaller count applies also at multiplier five.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
counts ordinary visitors in each dyadic interval, with
unrestricted time.

**The search behind "new".** On 2026-12-26 the comparison
covered the claim ledger, theory, research and library
Markdown on inverse counts, sparse changes
and discounted values. No outside
literature search or priority claim is made.

## Standing

Proved at tier 0, recorded by Plasma AI. The working
text *Finite Syracuse transfer, dense Mellin poles and a
resolvent test for exceptional orbits* supplied the
block sizes, the count recurrence, the fixed-target
argument and the squared-deviation test. The source
writer used GPT-6.3 Astra. A separate reader using
Gemini Neon, independent of the source writer and
the card author, checked the blocks, fixed-target
pruning and separation argument. The card author
derived the proof here, including uniformity under
changes by using a lower height bound at every
generation, and (c) at the two inputs below. The
source report does not cover those extensions. A separate
GPT-6.3 Astra reader checked all three parts here,
including uniformity and the conditional variance bound.
No formal proof or independent verification record is filed.

**Dependency roles.** Part (c) uses
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at modulus one for the linear count with the time
bound and
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
for the late visitor estimate at one. Both are
tier 0 inputs used without rederivation.
Parts (a) and (b) use neither.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/_proof|proof]]
check the uniform seed count and the height interval
charged for a discarded path. Reproduce the
[[theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence/_index|two finite block bounds]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence/main.py
~~~

## Roadmap

Can one increase the exponent in (1) while retaining
the common depth and avoiding all the changed departures?
