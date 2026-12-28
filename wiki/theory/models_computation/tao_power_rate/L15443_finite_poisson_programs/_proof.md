---
name: theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_proof
desc: |
  Pass to the exact source on fixed tests, then classify
  the functions on integers. At two adjacent levels pair
  the equation with an iterated constant and compare the
  resulting weights with a summable signed mass.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_proof

***

Use the notation of the [[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_index|statement]].
We apply the classification in
[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_index|L15442]] to identify all infinite
solutions. The [entry bound](entry_bound.md) supplies the
constant in the reverse direction.

## 1. Infinite tables

Consistency by summing over lifts defines a linear
functional $U$ on locally constant tests, of total zero.
The argument for (8) in the proof of L15442 uses only the
entry bound and consistency. It gives
$$
 w(i)=\lim_{r\to\infty}U_r(i),\qquad
 U_r(i)=w(i)+O_C((1+r)/q)\quad(1\le i\le q)
$$
for any solution of (3) at every depth. By (2),
$f(i)=iw(i)\in[0,1]$ and $f(1)=0$.

Fix a locally constant test $\phi$. At all sufficiently
large $r$ its depth is at most $r$. By the definition of $K$,
$$
 \sum_{i=1}^q \phi(i)R_r(i)
   =U(\phi-K\phi)+zH(\phi)-\sum_{i=1}^q\rho(i)U_r(i)\phi(i).     \tag{10}
$$
The left side tends to zero. In the last sum the replacement
of $U_r(i)$ by $w(i)$ costs $O_{C,\phi}((1+r)^2/q)$, since
$\sum_{i\le q}\rho(i)\le(1+\ln q)/3$. The infinite tail of
$\rho w$ costs at most $1/(3q)$ before testing. Thus the
exact equation holds with $h=-z$, $\sigma=\rho w$ and
$\sup_i i^2|\sigma(i)|\le1/3$. The size condition of L15442
holds with exponent one. That claim gives (4), including
$z=\kappa b$, since $g=0$ and the integer recurrence after
multiplication by $x$ is precisely the one in (4).

Conversely, for a function satisfying the first line of (4)
we have
$$
             |f(x)-f(Tx)|\le1/(3x).
$$
In the first mode $f=f\circ T$, and in the second
$f=d(f\circ T)$. L15442 gives the mean, the centered tables,
and the exact equation above. In particular
$0\le z=\kappa b\le\kappa<1$. By the
[explicit estimate](entry_bound.md) the entries have error
at most $C_0(1+r)/q$ from $f(i)/i$ with $C_0=10^6$.
Testing on each class gives
$$
 V_r(i):=R_r(i)+\rho(i)U_r(i)
         =\sum_{\substack{x\ge1\\x\equiv i\bmod q}}
            \rho(x)f(x)/x .                                    \tag{11}
$$
Consequently
$$
 \sum_{i\le q}|R_r(i)|
    \le \frac{C_0(1+r)}q\frac{1+\ln q}{3}+\frac1{3q}
    \le \frac{C_0(1+r)^2}q ,
$$
where $\ln q=r\ln3<2r$ for $r>0$. This proves (3).

## 2. Maxima and anchors

In the first mode the largest possible $f$ is the indicator
of all misses, since an orbit meeting the orbit of one must
itself reach one. In the second mode use the homogeneous
classification in L15442. Every eligible $f$ equals $c_E D$
on each escaping component $E$, and vanishes elsewhere.
Here $0\le c_E\le1$ since $D(T^j x)\to1$ on escape. Hence
the largest $f$ is $D$ itself. Positivity in (5) follows
from positive component densities and the lower bound for
$D$ on escape.

A solution with (7) at every applicable level has $f(i)=0$
for $i<m$ and $f(m)\ge a$. Thus $m$ has the indicated type
and cannot share a component with any smaller start.
Conversely, use only the component of $m$, taking $f$ equal
to its indicator in the first mode, or $D$ times that
indicator in the second. L15442 gives $D(m)>2^{-100}$
on escape. Alternatively every finite prefix of an escape
has distinct odd departures greater than one. By the
[[theory/g0_cycles/L13889_distinct_odd_product/_index|product estimate of L13889]]
each prefix has $D_j(m)>20/29$, so $D(m)\ge20/29$.
These constructions give (7). The same argument without
the zeros below $m$ omits the minimality condition.

Without anchors the zero tables with $z=0$ are feasible.
At each finite depth the entries and $z$ lie in a closed
bounded set, so the maximum is attained. Restriction to
smaller depths preserves every applicable condition of (3)
and (7). Taking a convergent subsequence on successive
finite sets of entries gives, by diagonal extraction, a
solution at all depths with the limiting objective. Conversely
each infinite solution supplies every truncation. This proves
(5) and the assertions on feasibility for (3).

## 3. Stronger finite tests

In the first mode the exact source (11) satisfies
$$
 0\le V_r(i)-\rho(i)f(i)/i\le
     \begin{cases}
       1/(6q^2)& i\text{ odd},\\
       1/(2q^2)& i\text{ even}.
     \end{cases}                                               \tag{12}
$$
Indeed on writing $x=i+jq$ with $j\ge1$ the summand is at
most $1/(3j^2 q^2)$. Sum over even $j$ when $i$ is odd and
over odd $j$ otherwise. The two sums of $j^{-2}$ are one
quarter and three quarters of the full sum, which is below
two by integration. At odd $i$, $i(3i+1)V_r(i)$ overestimates
$f(i)$ by at most $i(3i+1)/(6q^2)$. On evens use the odd part
by invariance.

One may therefore include $V_r(i)\ge0$ in (3) and impose
(12) with $f(i)/i$ replaced by $U_r(i)$, allowing
$\rho(i)C(1+r)/q$ on either side. In escape mode impose
$V_r(i)=0$. A further strengthening uses variables
$0\le f_x\le1$ through $N=3^n$, $f_1=0$, and the first line
of (4) on edges with both sites in the box. Require
$|U_r(i)-f_i/i|\le C(1+r)/q$ and, in the first mode, (12)
with $f_i$ and
$$
 0\le V_r(i)-\sum_{\substack{x\le N\\x\equiv i\bmod q}}
       \rho(x)f_x/x
    \le \frac1{3s^2}+\frac1{6qs},
$$
where $s$ is the first odd integer above $N$ in the class.
After its first term the step-$2q$ tail is bounded by the
integral of $1/(3x^2)$ from $s$ divided by $2q$.
Retain the inequalities from smaller boxes. All these extra
conditions are rational linear inequalities obeyed by every
true solution. Thus the same limits and anchor tests hold.

For the following refinement assume the finite-place rational
Subspace Theorem as in L15442 (7). Every solution of (4) has
$$
       U_r(i)+b\ln q/q=f(i)/i+o(r/q)
$$
uniformly. By (11) and the tail bound after $q$, in the
first mode this gives
$$
 \sum_i |R_r(i)-\rho(i)b\ln q/q|=o((\ln q)^2/q),\qquad
 \sum_i |R_r(i)|=\frac{b(\ln q)^2}{6q}
                          +o((\ln q)^2/q).                     \tag{13}
$$
Indeed $\sum_{i\le q,\ i\ {\rm odd}}(3i+1)^{-1}
=(\ln q)/6+O(1)$ by comparison with $1/(3i)$.
The additive estimate includes $b=0$.

## 4. A summable mass

For $k_j=K^j1$ we have period $3^j$, mean one, and
$0\le k_j\le2^j$ by induction and Haar adjunction.
Apply (13) of the
[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_proof|proof of L15442]]
to $K1-1$. Thus $\delta_j\ll_B j^{-B}$ for every $B>0$.
On ordinary positive integers the two possible predecessors
give
$$
               V(k_j/x)(y)=k_{j+1}(y)/y .                      \tag{14}
$$
Indeed $d(x)/x$ is $1/(2y)$ at $x=2y$ and $3/(2y)$ at
$x=(2y-1)/3$ when integral.

To prove $G=(V-I+\rho)L$ summable, first freeze the index
at $j$ on $3^{j-1}<y\le3^j$, $j\ge1$, including at the
incoming sites. By (14) the difference term then costs at
most $9\delta_{j+1}$ in absolute sum on this interval by
bounding $1/y$ and taking one whole period. Every predecessor
$x$ satisfies $y/2\le x\le2y$, so its actual index is within
one of $j$. Restoring the lower index costs at most
$6\delta_j$, using $x>3^{j-1}/2$ and $x\le3^{j-1}$. Restoring
the upper index costs at most $3\delta_{j+1}$, using
$3^j<x\le2\cdot3^j$. Each input has only one image.
Finally $\rho(y)L(y)\le k_j(y)/(3y^2)$ costs $O(3^{-j})$
by the period mean. The remaining site $y=1$ is finite.

For comparison, if $A$ pushes masses along $T$ without
weights, in the first mode $G=(A-I)(dL)$. The difference
from $(A-I)L$ is $(I-A)((1-d)L)$, the difference of a
summable mass and its pushforward. It sums to zero on every
component. In
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_proof|L13901, proof Sections 2 and 3]]
the terms $B_i$ sum to $L$ at each site. Its signed sources
sum to $(A-I)L$, so their component totals agree here.
We derive (8) below for both modes from (9).

## 5. Pairing the last equation

Write $N=3q$, $u_x=U_{n+1}(x)$, $p_x=xu_x$ and $B=n^2$.
In the two-level problem
$$
 |u_x|\le1/x+B/N,\qquad
 U_n(i)=u_i+O((1+B)/q) \quad(1\le i\le q).
$$
In (1) the unused modular branch at $x\le q$ has representative
$(x+q)/2$ for odd $x$ and $(3x+1+3q)/2$ for even $x$.
Its entry is $O((1+B)/q)$. The other branch reads $Tx$,
using the projected entry at $Tx$ only for even $x$.
Since each residual is bounded by (6),
$$
         |(1-\rho(x))p_x-d(x)p_{Tx}|
              \ll (1+n)^3 x/q\qquad(1\le x\le q).              \tag{15}
$$

Put $l=\lfloor n/2\rfloor$, $M=3^l$ and
$\Delta=k_{l+1}-k_l$. The finite form of (10) holds for
$k_l$ since $l\le n$. Using $H(k_l)=1$, we get exactly
$$
 z=\sum_{x\le N}u_x\Delta(x)
      +\sum_{i\le q}\rho(i)U_n(i)k_l(i)
      +\sum_{i\le q}R_n(i)k_l(i).                              \tag{16}
$$
The last term costs at most $2^l n^3/q$.

Restrict the first sum to $x\le M$. For the omitted part
through $3M$ use $1/x\le1/M$. On each subsequent period of
length $3M$ use $1/x\le1/(3Mj)$ for period index $j\ge1$.
The term $B/N$ in the entry bound applies across all periods.
The total cost is $O((1+n+B)\delta_{l+1})$.
In the second sum substitute $u_i$ and truncate at $M$.
The projection error and the tail together cost
$$
           O\left(2^l\left(\frac{(1+B)(1+\ln q)}q
                                      +\frac1M\right)\right)
$$
by $\rho(i)\le1/(3i)$ and the bound on $u_i$.

The two retained sums equal
$\sum_{y\le M} p_y(V-I+\rho)(k_l/x)(y)$ by (14).
To replace $k_l/x$ by $L$, put $e(x)=k_l(x)/x-L(x)$.
This difference vanishes on $M/3<x\le M$. On $x\le M/3$
we have $Tx\le M$, so its coefficient is exactly
$d(x)p_{Tx}-(1-\rho(x))p_x$. By (15) the cost is
$O((1+n)^3 M/q)$ since
$$
       \sum_{x\le M} x|e(x)|\le M+\sum_{j=0}^l3^j<3M .
$$
Incoming sites $x>M$ with $Tx\le M$ have $x\le2M$ and
$e(x)=-\Delta(x)/x$. Their contribution costs at most
$3(1+BM/N)\delta_{l+1}$, again by one period.
Combining these bounds proves (9).

## 6. Passing to the limit

Take any $f$ in (4). Its rows satisfy the two-level tests
for all sufficiently large $n$, since
$10^6(n+2)\le n^2$ and $10^6(1+n)^2\le n^3$ eventually.
The same holds with (7) for the anchored functions of
Section 2. For fixed $x$ we have $p_x\to f(x)$, and on
$x\le M$ the bound $|p_x|\le1+BM/N$ is uniformly bounded.
Absolute summability in (9) proves (8). Taking the largest
$f$ proves the lower limit for the two-level maxima.

Conversely from feasible rows at unbounded depths extract a
subsequence on which $z$ and all fixed $p_x$ converge.
The limits $f(x)$ of $p_x$ lie in $[0,1]$, vanish at one,
and obey the equation in (4) by (15). Hence they give a
genuine infinite solution with their own natural mean $b$.
The same uniform bound through $M$ gives convergence of the
sum in (9) to the right side of (8). Thus the limiting $z$
must be $\kappa b$. Taking maximizers along the upper limit
proves (5) for this version. Conditions (7) pass to the
limit at the fixed sites, proving both anchor assertions.

Under the additional assumption in Section 3, one may also
use $e=2(n+1)/(3q)$ on the upper level and $2(n+1)^2/q$
for (6). Indeed the entry profile there and (13) give
eventual feasibility of every genuine solution because
$0\le b\le1$, $\ln3<2$, and $(\ln3)^2/6<2$. The converse
uses only the original larger tolerances at large $n$.
