---
name: theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray
desc: |
  For any odd multiplier the fraction of offsets meeting a
  common power of three has a joint law over exponent windows.
  It gives long runs of discrepancies if any start misses one.
  The center can vary from run to run.
tags: []
sources: []
id: L15662
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers, f the
  indicator of ever visiting 1, d its natural mean,
  gamma=1-(log_2 3)/2. Let H tend to infinity, B=floor(log_2 H)
  and j be uniform in any interval I of H consecutive positive
  integers. Fix a positive odd n in the sample. For fixed
  alpha>0 put S=floor(H^alpha). Let nonnegative integers p,q,r
  satisfy p/sqrt B -> a and (q+r)/sqrt B -> b finite. Let Z
  be the fraction of 1<=s<=S for which all endpoints
  T^B(3^(j+t+c)n), T^(2(j+t)+B)(4^(j+t)3^c n+s)
  agree over integers -p<=t<=q, 0<=c<=r. Set Z=0 at j<=p.
  Uniformly in I,n and jointly for any fixed finite list of
  such choices, Z converges in law to
  d 1_{U>=a,V>=b} (Phi((U-a)/sigma)+Phi((V-b)/sigma)-1),
  sigma=sqrt(alpha/(4 gamma)), Phi standard normal cdf, with
  one common pair U,V>=0 of tail erfc(x+y) at x,y>=0.
  Each marginal has support [0,d]. At a=b=0 the limiting mean
  is d(1-(2/pi)arctan sqrt(alpha/(2 gamma))). On j>=B^2
  the minimum and maximum tend to 0 and d. A positive fraction
  of I lies in any fixed neighborhood of either extreme
  simultaneously across the list.
  If f(n)!=f(3n), for any fixed A,epsilon>0 and finite nonempty
  list of positive alpha, a fraction bounded below of I has a
  center m in {n,3n} such that for each alpha at least
  (d-epsilon)S integers 1<=s<=S have f(s)=1 and
  f(4^(j+t)m+s)!=f(m) for all integers |t|<=floor(A sqrt B).
  The lower bound is uniform in I,n. A least miss l permits
  such n with l/3<=n<=2l+1, f(n)=1 and f(3n)=0. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14131, L14132, L15660, L15661]
created: 2026-12-26T23:11:48Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/_proof|_proof]]: Exclude misses by comparing the leading powers exactly.
Convert first visits into count shifts and compare the lifted
fraction with the available room in the run of the center.

[[theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/evidence/_index|evidence/]]: Check exact first-hit shifts, literal endpoint equality and
the range of the union with the extended power window.

***

**The fraction of offsets meeting one common endpoint has
a limiting distribution determined by two distances along
the sequence of powers of three.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on the positive integers.
Let $f(x)$ indicate ever visiting one, including date zero,
and $d$ be its natural mean. Put
$\theta=\log_2 3$, $\gamma=1-\theta/2$.
For integers $H\to\infty$ let $B=\lfloor\log_2 H\rfloor$.
Sample $j$ uniformly in any interval $I$ of $H$ consecutive
positive integers with a positive odd multiplier $n$ fixed
throughout the sample. All limits are uniform in $I,n$.

For fixed $\alpha>0$ put $S=\lfloor H^\alpha\rfloor$.
Take nonnegative integers $p,q,r$ with
$$
 \frac p{\sqrt B}\to a,\qquad \frac{q+r}{\sqrt B}\to b
$$
for finite $a,b$. Take $Z=Z_j(\alpha,p,q,r)$ to be the
fraction of **all** integers $1\le s\le S$ such that the
entire list of endpoints
$$
 T^B(3^{j+t+c}n),\qquad T^{2(j+t)+B}(4^{j+t}3^c n+s),
 \qquad -p\le t\le q,\quad 0\le c\le r                       \tag{1}
$$
is constant, using all integer $t,c$. Put $Z=0$ for $j\le p$.

**Joint law.** For any fixed finite list of parameter choices,
jointly,
$$
 Z\Longrightarrow d\,\mathbf1_{\{U\ge a,\ V\ge b\}}
 \left[\Phi\left(\frac{U-a}{\sigma_\alpha}\right)
      +\Phi\left(\frac{V-b}{\sigma_\alpha}\right)-1\right],
 \qquad \sigma_\alpha=\sqrt{\alpha/(4\gamma)}.                \tag{2}
$$
Here $\Phi$ is the standard normal distribution function.
The same pair $U,V$ serves for every choice, with
$\Pr(U\ge x,V\ge y)=\operatorname{erfc}(x+y)$ for $x,y\ge0$.
Each marginal has support $[0,d]$. At $a=b=0$,
$$
 \mathbb E Z\longrightarrow
 d\left(1-\frac2\pi\arctan\sqrt{\frac{\alpha}{2\gamma}}\right). \tag{3}
$$
Restricted to $j\ge B^2$, the minimum and maximum tend to
$0,d$ respectively. For any fixed neighborhood of either
extreme, a fraction bounded below of $I$ has $j\ge B^2$
and all the fractions in the list in that neighborhood.

**Discrepancies.** Suppose $f(n)\ne f(3n)$. Fix $A,\epsilon>0$
and any finite nonempty list of positive powers $\alpha$.
For a fraction bounded below of $j$ in $I$, uniformly in
$I,n$ for all large $H$, there is a single $m\in\{n,3n\}$
such that for each $\alpha$,
$$
 \#\{1\le s\le S:f(s)=1,\ f(4^{j+t}m+s)\ne f(m)
        \text{ for every integer }|t|\le\lfloor A\sqrt B\rfloor\}
 \ \ge (d-\epsilon) S .                                      \tag{4}
$$
If there is a least miss $\ell$ of one, such an odd $n$
exists in $[\ell/3,2\ell+1]$ with $f(n)=1,f(3n)=0$.

## What it says

The endpoint test in (1) requires literal equality. The
start $3^j n$ occurs in every list. Large values in (2)
arise when the run containing that start extends sufficiently
far in both directions. In (4) the same center works for
all shifts and all powers of $H$ at that $j$.

## What it does not give

The center may change with $j$. The sampled offsets occupy
a small part of the integers around $4^j m$ for $j\ge B^2$.
The result neither supplies a miss nor rules one out.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_index|L15490]]
samples the multiplier in a binary lift. L15660 matches
selected offsets at staggered powers. Here the multiplier
is fixed, the centers use the same exponents, and every
offset through $S$ enters the denominator.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, library, paper parts and pending work were
searched for $4^j n+s$, $3^j n$, fixed rays, exponent intervals
and $\operatorname{erfc}(x+y)$. The comparison is limited
to these sources. No outside literature search was made.

## Standing

Proved at tier 0. An Astra writer supplied the endpoint
law, mean and discrepancy argument in a working note.
An Astra reader independent of the writer and the card's
author examined the source and suggested the first-hit
argument. The Astra author of this card read the full
argument and derived the proof, comparing the empirical
fraction directly with the distances to both run ends.
The inputs are used at tier 0 without rederiving their
proofs. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives the first visit time law among visitors to one.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives their density and its positivity.
[[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_index|L15661 (1), (3)]]
gives family agreement and both distances to the ends of a run.
[[theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_index|L15660]]
supplies the ordered pair from a least miss.

## How to verify

In the [proof](_proof.md), check both parities of the first
visit to one and the factor $10/3$ for a miss. Compare the
ranges of the two lists and of their union before averaging
over offsets. The [[theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/evidence/_index|finite checks]]
include literal endpoint tests and shifts of both signs.

## Roadmap

The joint law concerns exponents sampled from an interval.
The argument gives no lower bound for the fraction of
successful offsets separately at every large exponent.
