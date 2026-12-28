---
name: theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/recovery
desc: |
  Recover the clearing density from the sum of changes.
  Keep the actual cycle at discovery to recover all the
  basin densities at once. A rate on most windows also
  tests a polynomial peak bound on clearing starts.
tags: []
sources: []
created: 2026-12-26T07:09:33Z
updated: 2026-12-26T07:09:33Z
---

# theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/recovery

***

## Which cycles are counted

Keep the notation of the [proof](_proof.md) and of
[the adjacent comparison](changes.md). Fix any decidable
family $\mathcal F$ of cycles of the positive odd map
$S$. Present a cycle by its least lap starting from its
least site. Use bit zero exactly when the component contains
a cycle in $\mathcal F$. Clearing means eventually entering
one of its cycles. The two earlier tests take all cycles
or just the loop at one.

The proofs apply unchanged. Every nonclearing start has bit
one in every graph at its odd readout. For a clearing unit
the finite list of arrows to and around its cycle suffices
and is necessary for bit zero. A shortcut cycle and its
odd lap determine each other. The loop at one corresponds
to the shortcut cycle through one and two. The density
argument uses the invariant union of the basins. These
facts give the height bounds, disjoint arrivals and changes
for this choice too. No test needs to decide which possible
cycles actually exist.

Use superscripts $\mathrm{all},1,*$ for all cycles, the
loop at one, and all other cycles. At each graph and unit
$$
       u_i^*=1-u_i^1+u_i^{\rm all}.
$$
On an escaping path all bits are one. On any other path
exactly one of the last two families $1,*$ contains its
cycle. The test for that family reproduces $u_i^{\rm all}$
and the other bit stays one. Thus for the same selection,
$$
 A_N^{\rm all}=A_N^1+A_N^*,\quad
 U_N^{\rm all}=U_N^1+U_N^*,\quad
 W_N^{\rm all}=W_N^1+W_N^*.
$$
For the same choice of graph $V_N^1-V_N^{\rm all}$ counts
agreement and a visible cycle other than the loop at one.
The limit is exactly the natural density entering other
cycles. A zero limit is equivalent to absence of any such
cycle by positivity for nonempty invariant sets.

## Recovering the density

Use the chosen family $\mathcal F$ throughout this section.
For each unit $v$ put
$$
       s_R(v)=\max_{i\ge R}u_i(v),\qquad
       Q_R=\sum_z\pi(z)(1-s_R(z)),\qquad
       T_R=1-\rho-Q_R ,
$$
where $z$ ranges over fertile heads and $\rho$ denotes the
density of nonclearing starts. The maximum is a finite test.
If $u_R(v)=1$, nothing further is needed. Otherwise $H(v)\le
CMR$, so $u_i(v)=0$ for all $i>CR$. The bound works already
at $R=1$ since $X_{2R-1}+1<32MR$. Thus $Q_R$ is a uniformly
computable real by [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]. Only the vertices of $G_R$ can
contribute. It increases to $1-\rho$.

Let $K$ be the absolute bound on changes. For a clearing
head with $s_R(z)=1$ the bit changes at least once and at
most $K$ times at indices $N\ge R$. All other heads have
zero changes there. With $a_N$ from (B) this gives
$$
       T_R\le\sum_{N\ge R} a_N\le K T_R .
$$
Sum (B) on the shells beginning at $2^jR$, $j\ge0$.
The supremum of the relative errors over these shells
tends to zero. The additive errors form a geometric sum.
Hence
$$
 (1-o(1))T_R-O(R^{-e})\le \sum_{N\ge R} A_N
          \le (K+o(1))T_R+O(R^{-e}).                         \tag{C}
$$

For uniformly computable selections the partial sums
through $N<R$ are rational and computable. Let
$A=\sum_{N\ge2} A_N$. This total and $1-\rho$ are left
computably enumerable. To compare their errors, subtract
$1/\lfloor\log_2 R\rfloor$ for $R\ge2$ from both the
partial sum and $Q_R$. The two increasing approximations
still tend to their limits. Their positive errors have
bounded ratio in both directions, by (C) since
$R^{-e}=o(1/\lfloor\log_2 R\rfloor)$. For a rational
version of the second approximation use lower estimates
within $R^{-2}$ and take running maxima after subtraction.
This increases its error by at most $R^{-2}$.

Given a rational upper bound on either limit within
$2^{-b-k}$, wait for its adjusted approximation to be
within $2^{1-b-k}$ of that bound. Then the other adjusted
approximation at this index has error at most $2^{-b}$
for a sufficiently large fixed integer $k$. This proves
the constant precision overhead. It is an existence
statement for $k$. No numerical rate for the relative
error in (B) is assumed. This concerns approximating
reals to a given error, with no request for a choice of
binary expansion at a dyadic boundary.

Entry into $\mathcal F$ is computably enumerable, by
iterating until a cycle in that family appears. Now
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] implies that the total $A$ to $b+O(1)$ bits
decides entry for every start through $2^b$. Conversely
an entry decider computes the density, hence the total.
For a series of computable nonnegative rational terms
a computable total is equivalent to a computable tail
bound tending to zero. One implication uses finite sums.
For the other, compare finite sums with upper estimates
of the total until the gap is small enough.

Taking all cycles recovers more than the total clearing
density. Group the terms of $Q_R$ by the actual cycle
drawn in $G_R$ and put zero on all other cycles. Every
entry of this finite vector is a lower bound for the
corresponding basin density, since the bit gives a
certificate. Its total error in $\ell^1$ equals $T_R$.
Using the adjusted comparison with a larger fixed $k$
to leave room for approximating the finite vector shows
that $A^{\rm all}$ to $b+O(1)$ bits recovers the entire
vector of cycle densities with total absolute error at
most $2^{-b}$. For the nontrivial cycles alone one can
instead use the total of the nonnegative differences
$A_N^{\rm all}-A_N^1$ to recover their combined density.
These statements do not identify a sum of changes with
the density itself.

## Rates outside a set of exceptional scales

The comparisons also give a test for polynomial peaks using
only a subset of the windows. Fix $f_N=W_N$ or $U_N$. A
power bound on $f_N$ outside a set of upper natural density
strictly less than $1/2$ implies polynomial peaks on all
clearing starts.

To see this, let $\alpha<1/2$ strictly exceed that upper
density and choose $0<\epsilon<1/2$ with
$(1-2\epsilon)/(2-\epsilon)>\alpha$. For a clearing unit
$z$ of large peak $H$ take the first $B$ with $p_B(z)$
below $\epsilon$ and the last earlier $A$ with $p_A(z)$
above $1-\epsilon$. Both $A,B$ are comparable to $H$.
The intersection of their windows has length
$\max(0,2A-B)$, at most $\epsilon(A+B)$ since each common
index contributes either a zero to the first window or
a one to the second. Thus
$$
           \frac{B-A-1}{B}\ge
            \frac{1-2\epsilon}{2-\epsilon}-\frac1B .
$$
For large $H$ at least one $A<N<B$ lies outside the
exceptional set. There $p_N(z)$ lies between $\epsilon$
and $1-\epsilon$. If $z\le N^\delta$, (5) of the
[proof](_proof.md) gives $U_N\ge W_N\gg\epsilon/z$ by
using that one unit, whether or not it is a head. The
power bound makes $H$ at most polynomial in $z$. If
$z>N^\delta$ this already follows from $H\ll N$.
The reduction to units completes the proof.

This argument concerns windows. For adjacent changes alone,
ordinary summability already bounds the number of large
terms and cannot give the same inference from rarity.
