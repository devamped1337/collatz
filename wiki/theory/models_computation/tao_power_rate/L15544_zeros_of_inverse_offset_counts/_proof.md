---
name: theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/_proof
desc: |
  Count lifts with the strict upper endpoint. Bound the
  periodic contribution to the fixed-threshold count by
  removing whole laps. For moving thresholds use one fixed
  orbit or the sum over one cycle at every depth.
tags: []
sources: []
created: 2026-12-26T11:34:16Z
updated: 2026-12-26T11:34:16Z
---

# theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/_proof

***

For [[theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/_index|L15544]]
use the periodicity and growth of the offsets and the
fixed-threshold slope of [[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_index|L15542]].
We first count all targets, including the periodic ones.

## 1. The ceilings

For $t=\ln(u/(u-1))$ the condition $L_n(y)>t$ reads
$y<uM_n(y)$. Since the maxima increase, the new sites
at depth $n+1$ are those with
$$
                       uM_n(y)\le y<uM_{n+1}(y).
$$
Write $y=v+jQ$ with $v\in V_{n+1}$, $j\ge0$, and
$Q=Q_{n+1}$. Both offsets are constant as $j$ varies.
The interval of lift indices is
$$
              \left[\frac{uM_n(v)-v}{Q},
                     \frac{uM_{n+1}(v)-v}{Q}\right).
$$
Its lower endpoint exceeds $-1$, so counting all integers
in it gives exactly the ceiling difference in (1).
Every summand is nonnegative.

For $v=Q-1$, reversing $i$ times with gap one gives
$(2/3)^i Q-1$ for $0\le i\le n+1$. All these sites
are positive and congruent to $-1$ modulo six.
The recursion in [[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof|L15542, proof (4)]]
therefore attains the geometric bound $(3/2)^k-1$ at
$v$ for both $k=n,n+1$. The lift interval has length
$u(3/2)^n/(2Q)=u/(36\cdot2^n)$. It contains at least the
floor of that length in integers, proving (1).

If we remove the ceilings from (1), the resulting sum is
$$
             \frac u2\int_{\mathbb Z_3}(M_{n+1}-M_n)\,dm .
$$
Here $m$ is ternary Haar probability. The odd representatives
through $Q-1$ cover each residue modulo $3^{n+2}$ once, with
zero offset on multiples of three. By
[[theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/_proof|L15543, proof (7)]]
the last display decays exponentially with $n$ for fixed
$u$. This calculation does not control the integer count.

The extra condition $L_n(y)>nt$ reads $y<aM_n(y)$ with
$a$ as in (2). For each $v\in V_n$ we now count lift indices
from zero to, but excluding, $(aM_n(v)-v)/Q_n$. Since this
endpoint is greater than $-1$, the answer is its ceiling.
Every departure costs at most $\ln(4/3)$, attained at one.
Thus $L_n(1)=n\ln(4/3)>nt$ for $u>4$ and we subtract one.
This proves (2).

The unit $7$ maps to $11$. Hence $L_n(11)\ge\ln(22/21)$ for
every $n\ge1$. At a combined zero we must have
$$
              \ln(22/21)\le nt\le n/(u-1).
$$
Since $\ln(1+1/21)>1/22$, this proves (3).

## 2. The count at a fixed threshold

Keep $u>4$ integral and fixed. For the second count of (2),
a nonperiodic target has $L_n(y)$ bounded by an absolute
constant, since every path to it is simple. On any cycle
$C$ we have uniformly over its odd sites and over all cycles
$$
                     L_n(y)=n\lambda_C+O(1).                  \tag{5}
$$
Indeed, in any incoming path remove all complete laps after
its first odd cycle site. The remainder ends at $y$ and
is simple, since it contains fewer than $p_C$ returns after
entry. Even if entry is at an even shortcut
site, a repeated even site would have its next odd site
repeated too, since the terminal site is odd. By the
[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof|uniform bound in L15542, §2]]
its cost is bounded, and the laps cost at most $n\lambda_C$.
For the lower bound, start on the cycle to arrive at $y$
in $n$ returns. This gives at least
$\lfloor n/p_C\rfloor\ell_C\ge n\lambda_C-\ell_C$,
and the $\ell_C$ have finite sum.

Only finitely many cycles have $\lambda_C\ge t/2$, since
each such cycle costs at least $t/2$. There is no tie
$\lambda_C=t$. Multiplying the steps over one lap of total
gap $H$ would give
$$
                      \left(\frac{3u}{u-1}\right)^{p_C}=2^H .
$$
A positive rational whose positive integral power is a
power of two must itself be a power of two with integral
exponent, by prime factorization. The base here is strictly
between three and four. Thus (5) and the uniform bound for
nonperiodic targets give, eventually,
$$
                T_n(u)-K_n(u)=\sum_{C\ne C_1}p_C[\lambda_C>t].
                                                                    \tag{6}
$$

For the other count put $R_n=B_n(t)\setminus A_n(t)$ with
$A_n$ from L15542. The sets $R_n$ increase, since $L_n(y)$
increases and the period test detects all returns within
$n$ steps. We show $|R_n|=o(n)$.

Choose $B$ so large that on any simple path the contribution
above $B$ is less than $t/2$. Components meeting $[1,B]$
supply just finitely many periodic sites in total. For any
other component every site of the simple remainder used
in (5) is above $B$. Thus $y\in R_n$ there implies
$n\lambda_C>t/2$, so
$$
 \frac{|R_n|}{n}
 \le O_B(1/n)+\sum_C\frac{p_C}{n}
                         [p_C<2n\ell_C/t].
$$
Each summand tends to zero and is bounded by $2\ell_C/t$.
Summability proves the estimate.

For all large $n$, the disjoint decomposition
$B_n(t)=A_n(t)\cup R_n$ and L15542 (1) give
$$
                     K_n(u)=e(t)+|R_{n+1}|-|R_n|.
$$
The difference is a nonnegative integer. Through depth $N$
it is positive at most $|R_{N+1}|=o(N)$ times. This proves
(4) and the lower limits by (6). With finitely many cycles
$R_n$ stabilizes, giving eventual equality.

## 3. Unbounded parameters

For each $n\ge1$, $S B_n(t)\subseteq B_{n+1}(t)$ since a
maximizing path can be continued one edge. When $K_n(u)=0$
the two finite sets are equal. If $x\in U$ has $3x+1<u$,
then $d(x)>t$ and $L_n(Sx)\ge d(x)$, placing $Sx$ in this
finite forward closed set. The orbit of $x$ must enter a
cycle there. This proves the obstruction for every escaping
unit and the finite certificate when one is the only cycle.

If there is an extra cycle $C$, take $u$ large enough that
$t<\lambda_C$. At **any** depth $n\ge1$ take the paths
of length $n$ on the cycle ending at each of its odd sites.
Each site occurs as a departure $n$ times in total, so
$$
                     \sum_{y\in P_C}L_n(y)\ge n\ell_C
                                          >p_C nt ,
$$
where $P_C$ denotes those odd sites. At least one site,
necessarily above one, contributes to (2). This rules out
combined zeros at unbounded parameters even if the depth
depends on $u$.

Every positive start reaches a unit by stripping initial
powers of two and taking one odd return. The two zero
conditions therefore each imply full convergence. Conversely,
under full convergence the only cycle is the one through
one, $e(t)=J(t)=0$, and (4) gives both zeros eventually
for every fixed integer $u>4$. The point one is in $B_n(t)$
for these parameters. This proves both equivalences.
