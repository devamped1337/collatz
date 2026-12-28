---
name: research/models_computation/tao_power_rate/adjacent_intervals
title: Odd counts on adjacent intervals of length a power of three
desc: |
  The signed change in an odd count test across adjacent intervals
  detects the density of orbits missing one. Replacing a common
  prefix leaves uniform interval averages and an explicit weight
  on the times of odd departures.
tags: []
sources: []
created: 2026-12-24T09:23:45Z
updated: 2026-12-24T09:23:45Z
---

# Odd counts on adjacent intervals of length a power of three

***

Use $T(2u)=u$, $T(2u+1)=3u+2$. Let $J_t(x)$ count odd departures
in the first $t$ steps. For integer $b$ tending to infinity put
$$
 \theta=\log_2 3,\quad\gamma=1-\theta/2,\quad
 N=\lfloor b/\gamma\rfloor,\quad K=\lfloor(N-\sqrt N)/2\rfloor,
 \quad l=\lceil\theta\sqrt N\rceil .
$$
We compare the same test $J_N\le K$ on positive inputs through
$2^b$ and through $2^{b+l}$. Up to $o(1)$ the difference is a sum of
comparisons on adjacent intervals of length $3^j$. Only a band of $l$ input
digits needs to be treated. The averages within both intervals
are uniform, even though the intermediate Collatz sites need
not be uniform.

For $b\le r<b+l$ and $0\le j\le r$ define
$$
 \begin{aligned}
 q_{r,j}(y)&=[J_{N-r}(y)\le K-j],\\
 W_{r,j}&=3^{-j}\sum_{1\le y\le3^j}
                         (q_{r,j}(y+3^j)-q_{r,j}(y)),\\
 D_b&=\frac12\sum_{r=b}^{b+l-1}
       \sum_{|2j-r|\le4\sqrt{b\ln b}}2^{-r}\binom rj W_{r,j}.
 \end{aligned}                                                  \tag{1}
$$
Brackets are indicators and the inner sum is over $0\le j\le r$.
Let $\rho$ be the density of starts visiting one. There are
explicit absolute constants $d_0,p>0$ such that
$$
 d_0(1-\rho)\le\liminf_b D_b\le\limsup_b D_b\le p(1-\rho).       \tag{2}
$$
Thus $\liminf_b D_b\le0$ suffices for convergence of every
positive orbit by the
[[research/models_computation/tao_power_rate/collatz_proof|positive mass of a permanent minimum (3)]].
This last sign estimate is open.

## Replacing the common prefix

Write $P_r$ for the probability of $J_N(x)\le K$ on the
integers through $2^r$, always with $N,K$ fixed from $b$.
For any fixed $A>0$, uniformly on the range of $r$ in (1),
$$
 P_{r+i}=\sum_{j=0}^r2^{-r}\binom rj
       \frac1{2^i3^j}\sum_{y=1}^{2^i3^j}q_{r,j}(y)
                  +O_A(b^{-A})\qquad(i=0,1).                   \tag{3}
$$
Indeed apply the
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|local change in Section 1 of L13790]]
successively for just $r$ stages starting at binary height $r+i$.
At each stage replace one departure by a fair bit and restart
uniformly at the new height. After $s$ fair bits with $j_s$
ones, the height is $v_s=r+i-s+\theta j_s$.

For $0\le s\le r$ the mean height is at least $\theta r/2$.
The probability that any height falls below $b/2$ is exponentially
small in $b$ by the binomial tail bound and a union over $s$.
Stop replacements on such prefixes. At all other stages the
height lies between $b/2$ and $O(b)$, and the time left to $N$
is at least $N-r\gg b$. Thus there is time to recover exact
agreement of both site and count after each change, which needs
only $1+\lfloor v_s^{1/8}\rfloor$ steps. By the local estimate
the cost per replacement in the probability of the test at $N$
is $O_A(b^{-A-2})$. Summing the errors and restoring the discarded
prefixes gives (3), since $2^{v_r}=2^i3^{j_r}$.
This argument replaces one stage at a time in the joint
experiment. It makes no assertion about conditioning the original
start on its first $r$ actual parities.

Subtract (3) at $i=0$ from (3) at $i=1$. The inner difference
is exactly $W_{r,j}/2$. For a fair count $j$ in $r\le2b$ steps
the omitted tail in (1) has mass at most $2b^{-4}$ by the
exponential bound for a sum of independent signs. Summing over
$r$ therefore gives
$$
                         D_b=P_{b+l}-P_b+o(1).                  \tag{4}
$$

## Size of the difference

Let $\delta_c$ be the total density of extra cycle basins and
$\delta_e$ the density of escaping starts. These sum to $1-\rho$.
With $\Phi$ the standard normal distribution function put
$$
 p=\Phi(-1),\quad a_*=(1-\theta/\log_2(10/3))/\gamma,\quad
 d_0=\min(p-\Phi(-1/a_*),p-\Phi(-2))>0.
$$
By the [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|critical odd count law (1) in L13790]],
$P_b$ tends to $p\rho+\sum_{C\ \mathrm{extra}}\delta_C\Phi(-1/a_C)$.
Here $\delta_C$ is the basin density, $p_C$ the odd fraction of a lap,
and $a_C=(1-\theta p_C)/\gamma$. Multiplying the step ratios around
the lap gives $0<a_C\le a_*$ for extra cycles since each odd site
is at least three.

For $P_{b+l}$ put $N'=\lfloor(b+l)/\gamma\rfloor$ and
$\sigma=\theta/(2\gamma)$. Then
$$
                  (N-N')/(\sigma\sqrt{N'})\to-2 .
$$
On any subsequence take a further subsequence as in the
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|process limit and profile bounds in Sections 3 and 4 of L13790]].
Thus $(2J_N-N)/\sqrt{N'}$ converges in law to
$$
                Z+h_A((-2-Z)_+),
$$
where $Z$ is standard normal and the independent component $A$
has the natural component weights. On a cyclic component
$h_A(u)=(1-a_C)u$ by periodicity, with $a_C=1$ for the cycle
through one. On escape $h_A(u)\ge u$ by the distinct site
correction bound. In particular the limit is always at least $Z$.

The threshold tends to $-1$. For a cyclic component the limit
is strictly below $-1$ exactly when $Z<-1$, up to null sets.
For escape this certainly holds on $-2<Z<-1$. Applying the open
and closed set bounds at the threshold gives
$$
 p(\rho+\delta_c)+(p-\Phi(-2))\delta_e
       \le\liminf_b P_{b+l}\le\limsup_b P_{b+l}\le p.
$$
This allows an atom at the threshold on escape. The bounds
apply to the full sequence since every subsequence admits the
stated refinement. Subtracting the limit for $P_b$ proves (2).

## A separation inside the band

Set
$$
       r_*=\left\lfloor N-\theta K-\log_2(N+1)\right\rfloor-1.
$$
This is $b+(\theta/2)\sqrt N+O(\log N)$ and lies strictly inside
the band for all large $b$. Denote the parts of (1) from $r<r_*$
and $r\ge r_*$ by $D_b^-$ and $D_b^+$, respectively, including
the factor one half.

**Every input counted by either indicator in the first part
already repeats by the test time.** In fact let $t=N-r$,
$y\le2\cdot3^j$ and $J_t(y)\le K-j$. If the $t$ departure sites
were distinct, then
$$
 \begin{aligned}
 T^t y
 &=y\,3^{J_t(y)}2^{-t}
      \prod_{i<t,\ T^iy\ \mathrm{odd}}(1+1/(3T^iy))\\
 &\le 2\cdot3^K2^{r-N}(N+1)<1 .
 \end{aligned}
$$
Here the product is at most $\prod_{i=1}^t(1+1/i)=t+1$.
The same argument at $r_*$ for the original inputs $x\le2^{r_*}$
with $J_N(x)\le K$ uses $3^K2^{r_*-N}(N+1)<1$.
Hence no escaping start can contribute to $P_{r_*}$.

At height $r_*$ the normalized time in the process limit now
tends to $-1$. The convergence there holds jointly with the
component. Indeed the coupling in Section 2 of L13790 matches
the states at all sufficiently late times on its success event,
so the uniform original start and the restarted one are in the
same component. In Section 3 the component of the restarted start
is replaced by an independent draw in total variation. The same
errors therefore allow recording the component throughout.
On any cyclic component the limiting variable is
$Z+(1-a_C)(-1-Z)_+$, strictly below $-1$ exactly for $Z<-1$
and equal to it only for $Z=-1$. Truncating to finitely many
components and then restoring their summable tail gives
$P_{r_*}\to p(\rho+\delta_c)$. The elementary exclusion above
avoids any need for a continuity assumption on escaping profiles
at $-1$.

Apply (4) separately to each part of the sum. We obtain
$$
 \begin{aligned}
 D_b^-&\longrightarrow
          \sum_{C\ \mathrm{extra}}\delta_C(p-\Phi(-1/a_C)),\\
 (p-\Phi(-2))\delta_e
   &\le\liminf_b D_b^+\le\limsup_b D_b^+\le p\delta_e .
 \end{aligned}                                                  \tag{5}
$$
Thus the two signed comparisons can be attacked separately.
For the first one every nonzero difference in the adjacent
intervals comes from a repeat on at least one side. In the
second comparison all cyclic components together have zero
limiting difference between the original starting intervals.

## The left derivative at the split

For $0<e<1$ let $V_b(e)$ be the part of $D_b^-$ with
$r_*- \lfloor e(r_*-b)\rfloor\le r<r_*$. Write $\phi$ for
the standard normal density and $P_C$ for the least shortcut
period. Then
$$
 \lim_{e\downarrow0}\frac1e\lim_b V_b(e)
 =\phi(1)\sum_{C\ \mathrm{extra}}\delta_C(a_C^{-1}-1)
 \gg\sum_{C\ \mathrm{extra}}P_C.                                \tag{6}
$$
Infinite values are allowed. In particular a finite upper bound
on this derivative would give only finitely many extra cycles.

Indeed at the lower end of the range the scaled time tends to
$-1+e$. The same distinct site bound excludes escape there.
In a cyclic component the cutoff on $Z$ becomes
$Z\le-1-e(a_C^{-1}-1)$, a continuity point. Subtract as in (4)
to obtain
$$
 \lim_b V_b(e)=\sum_{C\ \mathrm{extra}}\delta_C
       \big(\Phi(-1)-\Phi(-1-e(a_C^{-1}-1))\big).
$$
After division by $e$ each term increases as $e$ decreases,
since $\phi$ increases to the left of zero as its argument
increases. This proves the equality by monotone convergence.

If $k_C$ counts odd sites, let $\eta_C=P_C\ln2-k_C\ln3$.
The [[research/models_computation/tao_power_rate/minimum_cycle_mass|first visit bound through one lap (1)]]
gives $F_d(z)\gg\eta_C$ at the minimum $z$ of $C$ for every
$d\ge k_C$. The
[[research/models_computation/tao_power_rate/record_flux|entrance identity (2)]]
therefore gives $\kappa\delta_C\ge f(z)\gg\eta_C$, where
$\kappa=\tfrac12\ln(4/3)$. Now
$a_C=\eta_C/(\gamma P_C\ln2)$ and $1-a_C\ge1-a_*>0$,
giving the lower bound in (6). No independent upper bound for
the derivative follows from the boundedness of the probabilities.

## Comparison with translated intervals

This derivative can also be read from the
[[theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_index|translated gap intervals of L13791 (1) and (2)]].
Use that page's $c=\sqrt2\ln2$, $h_C=k_C\ln(4/3)/\eta_C$
and $\lambda=\theta/2$. The identity
$P_C\ln2=k_C\ln3+\eta_C$ gives
$$
                     a_C^{-1}-1=\lambda(h_C-1).
$$
Taking $v=0$ in its positive profile $F_v$ and letting $t$
decrease to zero shows that the left side of (6) equals
$2\lambda\phi(1)(F_0(0+)-1)$, by monotone convergence.
This concerns the limiting profile only.

For $0<e<1$ take instead $t=c\lambda e$ and $v=c-t$.
Then $(-v-h_Ct)/c=-1-e(a_C^{-1}-1)$, so
$$
 \lim_b V_b(e)=p(\rho+\delta_c)-1+\lim_m A_m^-(t).
$$
The count on the right uses the corresponding choice of $v$
for its starting interval. This pointwise identity uses the
negative translation. It makes no pointwise assertion for the
positive translation, where L13791 supplies an integral limit.

## The remaining signed estimate

In (1) a low and high input differ by just $3^j$. There is an
exact description using the times of odd departures. For $k\ge0$
let $t_k(y)$ be the date of the $(k+1)$st odd departure, starting
at date zero. Then $q_{r,j}(y)=[t_{K-j}(y)\ge N-r]$ in the
central band for large $b$. If $y=2^v x$ with $x$ odd, then
$$
                 t_k(y)=v+\sum_{i=0}^{k-1}v_2(3S^ix+1),
$$
where $Sx$ is the odd part of $3x+1$. Thus the same two times
can be used at every retained $r$ for fixed $j,y$.
Writing
$$
 B_j(t)=\sum_{\substack{b\le r<b+l,\ 0\le j\le r\\
                        |2j-r|\le4\sqrt{b\ln b},\ r\ge N-t}}
                     2^{-r}\binom rj ,
$$
one obtains the exact identity
$$
 2D_b=\sum_j3^{-j}\sum_{y=1}^{3^j}
           \big(B_j(t_{K-j}(y+3^j))-B_j(t_{K-j}(y))\big),       \tag{7}
$$
where only $j$ occurring in (1) are included. The weight is
nondecreasing, bounded by two since
$\sum_{r\ge j}2^{-r}\binom rj=2$, and has increments
$O(b^{-1/2})$ by the central binomial bound.

Both signs already occur in each range. For $b=32$ one has
$N=154$, $K=70$, $r_*=34$. At $(r,j)=(32,16)$ the two choices
$y=86007,2107182$ give date pairs $(92,123)$ and $(123,101)$
at cutoff $122$. At $(r,j)=(35,17)$ the choices $y=645055,6321546$
give the same pairs at cutoff $119$. These follow by iterating
the displayed formula for $t_k$ on both inputs. A pointwise
ordering of the two indicators therefore fails.

This supplies a smoothness estimate in the time variable.
A bound obtained by charging the absolute difference of the
two dates at that rate can still lose a constant after summing
over $j$. The needed comparison concerns the **sign** of the
weighted differences, including pairs whose dates lie on
opposite sides of the cutoff. The common prefix calculation
alone supplies no such sign.
