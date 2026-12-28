---
name: theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/_proof
desc: |
  Use a gap threshold to predict the integer label of
  a line. Count failing pairs in smaller strips and
  apply a multiplicity bound. Approach the logarithm
  from below to force nonzero residues.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T00:43:37Z
---

# theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/_proof

***

Use the notation of the [statement](_index.md). The
only estimate on the collection needed through (5) is
$$
      \#\{C:|\eta|\ge u\}\ll U u^{-\sigma}
                       \qquad(0<u\le1).                          \tag{7}
$$
This counts cycles with their full multiplicities.

## The input at a given gap

For the rational families use [[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]] with threshold
$u\ln 2$ in natural logs. For the first choice sum
$\varphi(q)\le q$ through $Q$. For the second sum
$70q+400(q/(u\ln 2))^\sigma$ with $\sigma=H_2(1/\theta)$.
Here $Q^{1+\sigma}\le Q^2$, so both terms are covered
by (7) with $U=Q^2$.

For the tiled family, odd returns on each least lap
give a single least odd cycle with the same set of
odd sites. Different cycles have disjoint sites.
The sum of the odd gaps is $A$, and multiplication of
the step ratios gives
$$
             \eta=\sum_{y\ {\rm odd\ in\ the\ lap}}
                             \log_2(1+1/(3y))>0 .
$$
There are $O(Y^\sigma)$ such sites through $Y\ge1$
over the entire family by [[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/_index|L15350]]. Thus at most
$O(u^{-\sigma})$ cycles meet the odd range $y\le1/u$.
The contribution from all larger odd sites to the
displayed sum over all cycles is
$$
           \ll\sum_{j\ge0}(2^j/u)^{\sigma-1}\ll u^{1-\sigma}.
$$
Dividing by $u$ gives (7) also for cycles missing the
initial range.

## The predicted integer

Irrationality of $\theta$ follows from unique
factorization. Among the multiples of $\theta$ from
zero through $\lfloor2H\rfloor$ modulo one, a circular
gap is at most $1/(\lfloor2H\rfloor+1)<1/(2H)$.
Take the positive index difference for $k$ and the
nearest integer to $k\theta$ for $p$, then divide by
their gcd. This proves existence in (1).

Whenever $K\in I$ the integer $kA-pK$ satisfies
$$
      kA-pK-\delta x=k\eta+\delta(K-x),\qquad
             |\delta(K-x)|<1/4 .                                 \tag{8}
$$
If $|\eta|<1/(4k)$ this gives exactly (2). This one
test is independent of $x$. Use (7) to count its
exceptions. For $I=[0,H]$ the right side of (2) is
zero, so the predicted pairs are positive multiples
of $(k,p)$.

There are infinitely many coprime positive $k,p$
with $0<k\theta-p<1/k$. To see this, start at the
bracket $1/1<\theta<2/1$. Replace one endpoint by
the mediant so the two still bracket $\theta$. The
determinant stays one in absolute value. Each side
changes infinitely often, since with one fixed the
other would tend to that rational. Just after the
upper side changes, its denominator exceeds the
lower denominator $k$. The bracket has length less
than $1/k^2$, so the lower endpoint $p/k$ works.
These lower denominators are unbounded. At $H=k/2$
the line in $[0,H]$ contains no pair with $1\le K\le H$,
proving the assertion about the entire count.

## Ordering by multiplicity

For an interval of length $H$ as in (1), count all
integer pairs with $K\in I$, $|\eta|\le u$ that
fail (2). The count is zero unless $ku\ge1/4$.
By (8) there are at most $2ku+3/2\le8ku$ possible
integer values of $kA-pK$ in that case. On any one
line the $K$ coordinates are spaced by at least $k$
by coprimality. Each has at most $1+H/k\le3H/k$
points. Thus the count off the predicted line is at
most $24Hu$ for every $u>0$. Over the list it is at
most $24Lu$, even if the intervals overlap.

The full collection of failing pairs comes from
cycles with $|\eta|\ge1/(4k_*)$. This proves finiteness
and one bound in (3). For the other take
$u=\min(1,j/(48L))$. Fewer than $j$ failing pairs
have $|\eta|<u$. Deleting the $j-1$ largest
multiplicities leaves at most the total left by
deleting those small gaps. Apply (7) to get (3).
If $m>0$ pairs have multiplicity at least $B$,
take $j=\lceil m/2\rceil$. Then
$mB\ll U(1+L/m)^\sigma$. Splitting at $m=L$ gives (4).

On a predicted line the signed gaps lie on a grid
of step $|\delta|$. If there are at least $j\ge2$
occupied points then $j\le1+H/k$ and $u=j|\delta|/8$
is less than one. The number with $|\eta|<u$ is at
most $\lceil j/4\rceil\le j-1$. Apply (7) after the
same deletion to get (5). In $[0,H]$ all points
on the line have $|\eta|\ge|\delta|$, giving the
remaining case.

For the tiled cycles use $\sigma=0.073074$.
At $B=1$ in (4) the exponent is
$\sigma/(1+\sigma)<0.068098$. We have
$|\delta|\gg k^{-w}$ for $w=91/20$ by [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]],
and for $w=4.12$ with the prime estimate in [[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]].
If $m\ge4$ distinct pairs occur on the line, then
$m\le1+H/k$, and (5) at $j=\lceil m/2\rceil$ gives
$$
       m^{1+\sigma}\ll|\delta|^{-\sigma}
                           \ll k^{w\sigma}\ll (H/m)^{w\sigma}.
$$
The exponent $w\sigma/(1+(1+w)\sigma)$ is below
$0.219094$ at $w=4.12$. In $[0,H]$ we may take
$j=1$ for a
total on the line of $O(H^{w\sigma})$, using
$k\le2H$. This also covers the exceptions and
$w\sigma=0.30106488$ for $w=4.12$. For $w=91/20$,
the distinct-pair exponent is below $0.236551$
and $w\sigma=0.3324867$.

## Approaching from below

For a positive integer cycle with $0<\eta<1/(4k)$
and $0<\delta<1/k$, the integer
$$
                  v=kA-pK=k\eta+\delta K
$$
is positive and less than $1/4+K/k$. Hence
$K>3k/4$, $v<4K/(3k)$. For $1\le t\le k/4$,
$$
          0<tv<K/3<A/2,\qquad
          \operatorname{dist}(Ktp,A\mathbb Z)=tv.
$$
Thus $tp$ is nonzero modulo $A$, including when
$K,A$ have a common factor. Apply [[theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/_index|L15823]] with
$a=K$, $R=1$ and $V=tv$. We have $A/V\gg k/t$,
and $A\to\infty$ uniformly. This proves (6).
For $t\le Ck^b$ both scales in its denominator
are $\gg_C k^b$ since $(1-b)/(2w+1)=b$.
This gives the common progression. Use the same two
choices for the logarithm estimate as above.
