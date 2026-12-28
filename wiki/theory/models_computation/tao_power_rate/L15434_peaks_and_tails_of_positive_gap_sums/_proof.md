---
name: theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_proof
desc: |
  The loss at one odd departure supplies a summable majorant.
  It gives the two limits, follows a shift on an escaping ray,
  and bounds the variation by the square of a visitor density.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_index|L15434]]. We treat the unscaled
limits and the persistent terms here. The
[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/haar_tail|real first moment on the ternary integers]]
and its [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/integer_comparison|comparison with whole rows]]
give the tail and the clipped mean.

## 1. Putting the odd source back

Use the notation of the statement. A unit means prime to
three. Site sums are on positive odds unless specified.
Put
$$
 b(u)=\frac{3u}{3u+1},\qquad
 q_n(x)=\prod_{j=0}^{n-1}b(S^jx),\qquad
 D_n(y)=\sum_{S^nx=y}\frac{1-q_n(x)}x .
$$
Use $q_0=1$ and $D_0=0$. For a gap word and any odd
$y=r+2a3^n$, $a\ge0$, invert its steps in the listed order,
replacing the current value $v$ by $(2^{g_i}v-1)/3$.
The congruence with $Y_n$ gives an integer at the first
step and the congruence with the remaining word. Each
integer so obtained is positive and odd, and its next
return has exactly that gap. Conversely an odd source
determines its gap list in reverse order and its lift. Thus
$$
 x=2^{H_n}(y-Y_n)/3^n,\qquad S^nx=y,\qquad
 q_n(x)=(y-Y_n)/y,\qquad
 \frac{R_j(v)}{v}=\sum_{S^jx=v}\frac{q_j(x)}x .
 \tag{1}
$$
In particular $Y_n<r$. The contribution $(1-q_n(x))/x$
at $a=0$ is the summand of $k_n(r)$ before the cutoff if
$r>1$. For $n\ge1$ we have
$$
 0\le k_n(y)\le D_n(y)\quad(y>1),\qquad
 \sum_{y>1}(D_n(y)-k_n(y))\le
 [8(3/4)^8]^n+\frac{\pi^2 n}{72\cdot3^n}.
 \tag{2}
$$
Indeed $q_n\ge(3/4)^n$ bounds the cost of long words
at the first representative by $4^n\Pr(H_n>8n)$, and
$\mathbb E(4/3)^{g_1}=2$. At the higher lifts including
those above $r=1$, both $y$ and $y-Y_n$ exceed $2a3^n$.
Sum $3^n\mathbb E Y_n/(2a3^n)^2$ over $a\ge1$, using
$\mathbb E Y_n=n/3$ since $\mathbb E2^{-g_1}=1/3$.

Set $d_j(u)=R_j(u)/(u(3u+1))$, zero for $j<0$, and
$d(u)=\lim_j d_j(u)$. With $e_j=d_j-d_{j-1}$ write
$$
 L(u)=\sup_j d_j(u),\qquad
 \sum_u L(u)\le\sum_{u,j}|e_j(u)|<\infty.
 \tag{3}
$$
This is [[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]],
including the summable initial term. Expand $1-q_n$ as the
sum of $q_j(x)(1-b(S^jx))$ over $0\le j<n$. By (1),
$$
 D_n(y)=\sum_{u,\ r'\ge1:\ S^{r'}u=y}d_{n-r'}(u),
 \qquad A_n:=\sum_{y>1}D_n(y)
   =\sum_{r'=1}^n\sum_{\tau(u)>r'}d_{n-r'}(u).
 \tag{4}
$$
Here and below $r'$ is a number of odd returns. The last
identity uses $S1=1$, with $\tau(u)$ the time to one.

## 2. Two limits at all depths

We need a bound uniform in the site. Write $R_+(u)=\lim_j R_j(u)$.
For every odd unit $u$,
$$
 R_+(u)/u\ge c D_* \lambda_u\gg 1/u,\qquad
 R_+(u)/u\le c\lambda_u\quad\text{if }u\text{ is nonperiodic},
 \qquad c=\tfrac12\ln(4/3).
 \tag{5}
$$
Indeed in (1) restrict to first visits. Their unweighted
reciprocal sum at depth $j$ tends to $c\lambda_u$ by
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
on the full line. Here $\lambda_u$ is the natural density
of all positive shortcut starts visiting $u$, including
visits at date zero. On these paths $D_*\le q_j\le1$ by
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof|L15433 (2)]]. Off cycles they are all visits.
Use [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
for $\lambda_u\gg1/u$. In particular $R_+\ge\kappa$ on
units for an absolute $\kappa>0$. On nonunits $R_j=0$
at every positive depth and $\lambda_u=0$.

Define $Uf(v)=\sum_{Sx=v}3\cdot 2^{-g(x)} f(x)$ where
$g(x)=v_2(3x+1)$. By (1) we have $U^j1=R_j$. Fatou gives
$UR_+\le R_+$. At a unit the allowed gaps have one parity,
so $U1\le 2[3\nmid v]\le(2/\kappa)R_+$. Positivity gives
$$
               d_j(u)\le(2/\kappa)d(u)\quad(j\ge1).
 \tag{6}
$$

Apply Fatou to (4) over pairs $(u,r')$, extending the sum by
zero at larger $r'$. This gives
$$
 \liminf A_n\ge
        \sum_{u>1,\ 3\nmid u}(\tau(u)-1)d(u).
$$
If the right side is infinite this suffices. Otherwise every
site reaches one since a miss has a unit miss as its next odd
site and (5) holds. The $j=0$ portion of (4) then tends to zero
by summability of $d_0$. Equation (6) gives domination over
the remaining pairs. This proves the limit for $A_n$ and
hence for $K_n$ by (2).

For the slope subtract (4) at consecutive indices to obtain
$$
 A_{n+1}-A_n=\sum_{j=0}^n\sum_{\tau(u)>n+1-j}e_j(u).
$$
For each pair the indicator including $n\ge j$ has variation
at most two in $n$. Use (3) to sum the variations and pass
to the limit. The surviving sum is
$\sum_{\tau(u)=\infty}d(u)$. Equation (2) has a summable
error, so the increment of $K_n$ has this same limit and
finite variation. Cesàro averaging gives the slope of $K_n$.

A least positive miss $m$ must be odd and $3\bmod4$.
Otherwise one halving or two shortcuts would give a smaller
miss. Thus $(3m+1)/2$ is an odd unit miss at most $2m$.
By (5) its term gives a lower bound $\gg m^{-2}$ on the
slope. Finally boundedness on a cofinal subsequence requires
universal convergence, and then (5) identifies finiteness of
the first limit with
$\sum_{u>1,\ 3\nmid u}(\tau(u)-1)\lambda_u/u<\infty$.
It implies $\sum_x\tau(x)/x^2<\infty$ on the odds. Use (5)
for units, then $\tau(x)=1+\tau(Sx)$ at nonunits and
$$
            \sum_{Sx=v} x^{-2}\ll v^{-2}
 \tag{7}
$$
by summing over the gaps $x=(2^g v-1)/3$.

## 3. A fixed threshold

A component consists of sites whose forward orbits meet.
An escaping component $E$ has distinct sites along any
one forward orbit, and the sites tend to infinity. Write
$v_i=S^i v$ from a fixed odd $v\in E$. For $u\in E$ let
$a(u)$ be the unique integer with $S^{i+a(u)}u=v_i$
eventually. Put
$$
 P_E(j)=\sum_{u\in E}d_{j-a(u)}(u),\qquad
 h_E=\sum_{u\in E}d(u),\qquad
 \Lambda_E=\sup_{j\in\mathbb Z}P_E(j).
$$
Changing $v$ only translates the profile. By (3) and (5)
the two limits at negative and positive infinity are $0$
and $h_E>0$, and the sum of the variations over all these
components is finite.

At $y=v_i$ every contributing $u$ in (4) reaches $v_i$ at
precisely $r'=i+a(u)>0$. The sets of such sites increase to
$E$. Thus $D_{i+j}(v_i)$ for $i+j\ge1$ is a subsum of
$P_E(j)$ with error bounded by the sum of $L(u)$ over the
missing sites, independently of $j$. By (2),
$$
 \begin{aligned}
 k_{i+j}(v_i)&=P_E(j)+o(1)\qquad(i,i+j\to\infty),\\
 \Gamma(v_i)&\le\Lambda_E,\qquad
              \Gamma(v_i)\longrightarrow\Lambda_E .
 \end{aligned}
 \tag{8}
$$
Here $\Gamma(y)=\sup_n k_n(y)$. For the lower bound fix a
near-maximizing $j$. Another expression, by increasing the
sets of sources in (1) with $i$ at fixed $j$, is
$$
   P_E(j)=\sum_{x\in E:\ a(x)=j}\frac{1-q_\infty(x)}x,
   \qquad q_\infty(x)=\lim_n q_n(x).
$$
Indeed on each such source $1-q_n$ increases. In particular
$P_E(0)\ge1/(v(3v+1))$, even at a nonunit $v$.

For any odd nonperiodic $y>1$, (4) uses at most one $r'$
per site, hence $\Gamma(y)\le\sum_{u:\ \exists r'\ge1,\
S^{r'}u=y}L(u)$. On a cycle $y>1$, repeated returns of
$u=y$ make $D_n(y)$ tend to infinity by (5), so $\Gamma(y)$
is infinite by (2). For a fixed threshold $t>0$, keep only
enough sites $u$ in (3) for the omitted $L$ mass to be below
$t$. Outside their finitely many forward paths no nonperiodic
site can have $\Gamma>t$. Each path either enters a cycle or
eventually coincides with the ray of its component. Equation
(8) now selects exactly those rays with $\Lambda_E>t$, up to
finitely many sites. Equality cannot select further sites on
that ray. Every such ray crosses each sufficiently large
$(X,2X]$ because $Sx\le2x$. This proves the asserted limit
of the maxima, using summability of the $\Lambda_E$ to attain
any positive maximum. The set of nonperiodic odds in these
intervals is nonempty for large $X$ since it includes the
multiples of three.

## 4. Two separated depths

Take $N=\lceil X\rceil$ or $N=\lceil X^{1-\epsilon}\rceil$
for sufficiently small fixed $\epsilon>0$, and $H\to\infty$.
For the lower bound on the maximum over the sets $I$ of
the statement, select the first $v_i$ above $X$ on one ray
from each of finitely many different escaping components.
The preceding odd sites are distinct and at most $X$, so
$i\le X/2+1$. In fact $i\ll X^{1-\eta}$ for some $\eta>0$
by (2) of L15433 applied to the simple shortcut path through
that crossing. Thus $N-i\to\infty$ for either choice of $N$.
By (8), $k_N(v_i)$ and $k_{N+H}(v_i)$ both tend to $h_E$.
These sites form an admissible set.

For the upper bound use $k_N\le D_N$. A given $u$ in (4)
can charge at most one selected site at one date, since $I$
allows no return within $N+H$ steps. The cost of removing
all $u>U$ is at most $\sum_{u>U}L(u)$ uniformly in the set.
Among the finitely many remaining sources the bounded paths
contribute zero when $X$ is large. In each escaping
component the remaining paths have merged before reaching
the interval, since their initial paths to a common site
are fixed. Thus at most one site in $I$ in this component
receives retained mass. All candidates are within $N$
steps of the common site.

For such a candidate $v_i$ we have $i\to\infty$ and (8)
applies uniformly to both depths. For any $\delta>0$ only
finitely many integers have $P_E(j)>h_E+\delta$, so
$$
  \sup_j\min(P_E(j),P_E(j+H))\le h_E+o(1).
$$
Summing the bounds over the retained components and sending
$U\to\infty$ proves the limit. With $|I|\le l$ use only the
$l$ largest coefficients, padding by zeros.

For the second statistic in the statement, replace $k_N$
by $D_N$ using (2). A fixed $u$ contributes at most $L(u)$
after division by $N$. If it enters an extra cycle then,
eventually, all cycle sites are at most $X$ and their period
is at most $N+H$. All but a bounded number of the first $N$
endpoints then qualify, giving limit $d(u)$ by Cesàro averaging.
Other paths contribute zero. Sum by (3) and use L13797 on the
invariant union of extra cyclic basins, which contains no
escaping site. This proves the claimed second limit.

## 5. Total variation at an individual site

Let $V(y)$ consist of the odd sites visiting a nonperiodic
odd unit $y$, including $y$. On any first-visit path with
odd sites $v_0,\ldots,v_l=y$,
$$
             \sum_{i=0}^l\frac1{v_i}\ll\lambda_y .
 \tag{9}
$$
At each unit site $v_i$ choose an odd unit parent outside
this path of size at most $2^6v_i$. There are two choices
before excluding the preceding site, using the gaps
$1\le g\le6$ with $2^g v_i\equiv4,7\bmod9$ since two
generates the units modulo nine. No other path site can
be such a parent since $y$ is nonperiodic. These parents
are distinct and have disjoint visitor sets. Indeed after
a visit the path follows the listed sites to $y$, and a
later visit to any chosen parent would repeat $y$.
Use L14132 on those sets, all contained in the visitors to
$y$. Only $v_0$ could be a nonunit and then $1/v_0\le2/v_1$.
This proves (9). On any finite subset of $V(y)$ average the
sum of reciprocal sites encountered by positive shortcut
starts through a growing cutoff. Only visitors to $y$ can
contribute and all their selected sites occur by that visit.
Taking first the density limit then the supremum over finite
subsets gives
$$
             \sum_{u\in V(y)}\frac{\lambda_u}{u}\ll\lambda_y^2 .
 \tag{10}
$$

Use $\operatorname{Var}$ for the sum of absolute consecutive
differences over the integers, including the jump from zero
at negative depth. For an odd nonperiodic unit $u$,
$$
          \operatorname{Var} R_j(u)\ll R_+(u)\ll u\lambda_u .
 \tag{11}
$$
To check the first inequality apply the cut formula
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof|L15433 (14)]] at $p=1/2$.
There $W_j(1/2,u)=R_j(u)$ by (1). Each cut $z$ contributes
$uD_z C_{j-k_z}(1/2,z)/z$. Its variation is $O(u/z)$ by
(10) there, and its limit at a unit cut is $\gg u/z$ by
(2) and (9) there. For the nonunit cuts the argument of
L15433 Section 5 bounds their sum of $1/z$ by a constant
times that of the unit cuts. Indeed the terminal cut $u$
is a unit and the re-cut at a unit after one departure
costs $O(e^{-cl})$ at each intervening length $l$ relative
to that unit. Sum over $l$ and then use Fatou on the unit
cuts. This proves (11) with (5).

In (4) each $u$ occurs at most once. For units its term
has variation $O(\lambda_u/u)$ by (11). At a nonunit only
$d_0(u)$ survives. Charge its $O(1/u^2)$ cost to the unit
$Su\in V(y)$ by (7) and L14132. Thus (10) gives
$\operatorname{Var}D_n(y)\ll\lambda_y^2$. It also follows
from (1), (4), (3), and L14169 that
$$
 D_\infty(y)=\lim_n D_n(y)=\sum_{u\in V(y),\,u\ne y}d(u)
                           =c\lambda_y-R_+(y)/y .
 \tag{12}
$$

Set $n_0(y)=\min\{n\ge1:y<2\cdot3^n\}$. The sequence $k_n(y)$
is zero before $n_0(y)$. At all later depths every congruent
word has first representative $y$. By (1), (9), and the simple
path bound, $1-q_n\ll\lambda_y$ and $1/x\ll 3^n2^{-H_n}/y$.
Therefore
$$
  0\le D_n(y)-k_n(y)\ll \lambda_y^2\,[6(3/4)^8]^n
                           \quad(n\ge n_0(y)),
 \tag{13}
$$
using $1/y\ll\lambda_y$ and the same gap moment as in (2).
Truncating a sequence initially zero by replacing a prefix by
zeros does not increase its variation. The errors in (13)
have summable variation, proving
$\operatorname{Var}k_n(y)\ll\lambda_y^2$. At an odd multiple
of three all the terms vanish, so the conclusion holds there
as well.

On an escaping component the visitor density $\lambda_{v_i}$
is at most its relative density $p_E$ among odds. Indeed for
any odd site, membership of an even start in the visitor set
is equivalent to membership of its half, so its visitor density
among odds equals the full density. Component densities exist
by L13797. Apply Fatou to the translated differences in (8) to
obtain
$$
              h_E\le\Lambda_E\le\operatorname{Var}P_E\ll p_E^2.
$$
Since the component densities sum to at most one this gives
$\sum_E\sqrt{\Lambda_E}<\infty$.
