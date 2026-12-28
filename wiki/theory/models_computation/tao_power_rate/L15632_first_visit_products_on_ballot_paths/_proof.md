---
name: theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/_proof
desc: |
  Keep the first-visit product in the signed
  recursion. An exact relation between the excess
  and the date controls arbitrarily late visits.
tags: []
sources: []
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/_proof

***

For [[theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/_index|L15632]]
use the input trit of L13856, the product law of L13863,
and the killed walk estimates in the proof of L15631.
All logs are binary except $\ln$. Write $V$ for the
basin of one, $\tau$ for the first visit to one, and
$$
  d(y)=-D_{\tau(y)}(y),\quad
  \ell(y)=d(y)+M_{\tau(y)}(y),\quad
  Q(y)=y\,3^{J_{\tau(y)}(y)}2^{-\tau(y)}
$$
for $y\in V$. In particular $d(1)=\ell(1)=0$, $Q(1)=1$.

## 1. The product in the source

At $y\in V$ take the signed measure
$$
   \frac{3[y\equiv2\bmod3,\ y>2]}{y-1/2}
                   \delta_{(1-1/(2y))Q(y)}
                    -\frac1y\delta_{Q(y)} .                   \tag{1}
$$
The product is unchanged at the even predecessor.
The odd predecessor $(2y-1)/3$, when present, multiplies
it by $1-1/(2y)$. The exclusion at $y=2$ removes the
step $1\to2$, which cannot extend a first visit.

Sum (1) over $2^b\le y<2^{b+1}$ in $V$ at each label
$(d(y),\ell(y),\tau(y))=(d,\ell,i)$ to form
$E^{[b]}_{d,\ell,i}$. For every $A>0$,
$$
          \sum_{d,\ell,i}\|E^{[b]}_{d,\ell,i}\|_{\rm BL}
                             \ll_A (1+b)^{-A}.                  \tag{2}
$$
Here the tests on $[0,1]$ have supremum norm and
Lipschitz constant at most one. The half shift and
the change of product argument in (1) together cost
$O(2^{-b})$ over the block. Put $m=\lfloor b/2\rfloor$.
For large $b$ no input in the block reaches one by
$m$ since $T^j y\ge y2^{-j}$. Thus membership in $V$
and the label are determined by $(D_m,M_m,T^m y)$.
Replacing $Q(y)$ by $Q(T^m y)$ costs $O(2^{-b/2})$
in total. Indeed it drops the factors $3u/(3u+1)$ at
odd departures $u$ in the prefix, whose reciprocal
sum is $O(2^m/y)$. The remaining term now tests the
triple against $(3[y\equiv2\bmod3]-1)/y$. The date
in [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
is $m$ for every cutoff in the block. Subtract the
estimate at $2^b$, include that endpoint separately,
and use partial summation. One can choose a separate
test at each label since their combination on the
triple is still bounded by one. This proves (2).
The same bound holds with both denominators in (1)
raised to $s$, uniformly in $1\le s\le3/2$.

## 2. Two exact identities

For $s>1$ put $A_s=\sum_{y\in V}y^{-s}\delta_{Q(y)}$,
$q_s=2^{-s}$, $p_s=(3/2)^s/3$. Splitting by first
departure outside the initial point one gives
$$
       (1-q_s-p_s)A_s=\delta_1+
             p_s\sum_{b,d,\ell,i} E^{[b]}_{d,\ell,i}(s),
$$
where the last measures use the powered denominators.
By [[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863 for the natural product law]],
partial summation gives $(s-1)A_s\to\mu$ weakly as
$s\downarrow1$. Indeed the weight on natural measures
through $u$ is $s(s-1)u^{-s}\,du$ on $[1,\infty)$,
of mass $s$ escaping compact intervals. As
$(1-q_s-p_s)/(s-1)\to g=\ln(4/3)/2$, (2) gives
$$
      \delta_1+\tfrac12\sum_{b,d,\ell,i}E^{[b]}_{d,\ell,i}
                                      =g\mu.                   \tag{3}
$$
The series is understood on each test with uniform
absolute bounds on the paired terms.

Let $V_{h,t}$ denote the row in the statement.
The same split with initial allowance $r\ge0$ and
final allowance $h$ gives half the preceding row
at each of $r+1,r-1$ and the signed correction
$$
   \tfrac12[r\ge1]\sum_{b\ge0}\sum_{\ell\le h} E^{[b]}_{h-r+1,\ell,t-1}.
$$
Here $b$ ranges over all nonnegative integers, only
$\ell$ is bounded by $h$, and a negative allowance
gives zero. The condition on the suffix is exactly
$r-1+d=h$, $\ell\le h$. At date zero the row is
$[r=h]\delta_1$. Starting from $r=0$, iterate as in
[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_proof|L15631, Section 4]]
to get
$$
 V_{h,t}=P_t(h)\delta_1+
     \tfrac12\sum_{b,d,\ell,i:\,\ell\le h}
             E^{[b]}_{d,\ell,i}P_{t-1-i}(h+1-d).              \tag{4}
$$
This is a finite calculation at each date since an
input hitting one by $t$ is at most $2^t$.

## 3. Summing without an arrival-time moment

Put $\theta=\log 3$, $\gamma=1-\theta/2$.
On a nonempty source,
$$
   \gamma i=\log y-\theta d/2-\log Q(y),\qquad
         d_+\ll1+b,\qquad i\ll1+b+(-d)_+.                    \tag{5}
$$
The bounds follow from $Q\le1$ and the positive lower
bound in L13863. For the nonzero shifted kernel put
$m=t-1-i$ and $j=h+1-d$. Then $0\le j\le m$,
$h\le j+O(1+b)$, and $t\le m+O(1+b+j)$.
The reflection formula and Gaussian bound give
$(1+m+j^2)P_m(j)\ll1$ and $\sum_j P_m(j)\ll(1+m)^{-1/2}$.
Consequently
$$
 \begin{aligned}
 (1+t+h^2)P_m(j)&\ll(1+b)^2,\\
 \sqrt{1+t}\sum_{h\ge\ell}P_{t-1-i}(h+1-d)&\ll\sqrt{1+b}.
 \end{aligned}                                                \tag{6}
$$
For the second bound, $t\ll m+1+b$ whenever some
term is nonzero. Also for $h\ge\ell$,
$\sum_{t\ge0}P_{t-1-i}(h+1-d)=2$. In fact $P_m(j)/2$
is the probability of first hitting $j+1$ at date
$m+1$ in the unrestricted fair walk, by reversing the
prefix and appending the last up-step. The walk hits
this level almost surely by reflection. The unshifted
kernel has these bounds as well.

Subtract $gP_t(h)\mu$ using (3) in (4). Each term
now has the difference
$$
       [\ell\le h]P_{t-1-i}(h+1-d)-P_t(h).
$$
For fixed $b,d,\ell,i$ and $\ell\le h$, the absolute
value is bounded for every $A>0$ by a constant depending
on this label and $A$ times
$$
            W_t(h)=(1+t)^{-3/2}(1+h/\sqrt{1+t})^{-A}
$$
by [[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_proof|L15631 (6) on the parity lattice]],
since $d\equiv i\bmod2$. For $h<\ell$ the remaining
unshifted kernel satisfies the same estimate with a
constant depending on $\ell,A$. Taking $A>3$, the product
$(1+t+h^2)W_t(h)$ vanishes as $t+h^2\to\infty$.
The sums in $t$ and $h$ are $O((1+h)^{-1})$ and
$O((1+t)^{-1})$ respectively by splitting at $t=h^2$.
For each of the three limits, (6) and the bound on the
sum over dates give domination by a polynomial in $b$.
Use (2) to pass through the series. This proves the
three assertions.

Finally, for $h/\sqrt t\to v\in(0,\infty)$ with
$t\equiv h\bmod2$ and $t\to\infty$, reflection and
Stirling give $tP_t(h)\to4v\phi(v)$, with $\phi$ the
standard normal density. The exact row therefore has
the stated product limit after scaling. For $t=h^2$,
$h\ge2$, first visit at $t$ is exactly $T^t x=1$ and
$T^{t-2}x\ne1$ since the ordinary cycle has period two.
