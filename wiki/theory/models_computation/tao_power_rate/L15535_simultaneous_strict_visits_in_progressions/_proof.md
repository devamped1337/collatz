---
name: theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/_proof
desc: |
  Removing a prescribed count changes both the scale and the
  image modulus. Compare strict arrivals with the same count
  across individual binary classes before summing over mergers.
tags: []
sources: []
created: 2026-12-26T11:36:23Z
updated: 2026-12-26T11:36:23Z
---

# theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/_proof

***

For [[theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/_index|L15535]]
use [[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_index|L15534]]
for the binary probabilities and
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
for a lower bound in each complete class. The comparison
of different classes uses the paper's strict arrival estimate
specified in Section 3. Use binary logarithms.

## 1. The prefix and the time window

Take $\delta$ from L15534, reducing it to at most $1/16$.
Recall that $X=Ry$, $L=\log R$, $\ell=\lfloor\epsilon L/32\rfloor$,
$t=j+\ell$, $N=j+2\ell$, and $d=2k-N$. Put
$$
 R'=3^k2^{-N}R,\qquad Q=3^k q,\qquad
 L'=\log R'=L-\gamma N+\theta d/2 .
$$
Here $\theta=\log 3<8/5$ and $\gamma=1-\theta/2>1/5$.
Since $j+u,|d|\le\delta\ell$, we have
$$
 \begin{aligned}
 N&\le\epsilon L/8,\qquad 7L/8\le L'\le L,\\
 L'-\log Q&=L-N-\log q\ge \epsilon L/2,\\
 N+L'/\gamma&=(L+\theta d/2)/\gamma .
 \end{aligned}                                                \tag{1}
$$
In particular the arrival dates $H$ in the window satisfy
$N<H<6L$ for all sufficiently large $R$.

For $\alpha X<x\le X$, every track $z=3^a x+b$ is at least
$\alpha X-2^u>\alpha X/2$. For every $0\le i\le N$,
$$
 T^i z\ge 2^{-N}\alpha X/2>2^{H/16}y .                         \tag{2}
$$
Indeed $L-N\ge7L/8$ while $H/16<3L/8$. So a merger at
$t$ and a strict arrival of the center at $H$ give strict
arrivals of all the tracks. Their adjusted counts still
agree at $H$.

## 2. Lower bound for one complete class

Fix any class $A'$ modulo $2^N q$ with $J_N(x)=k$. Write
$K(A')$ for the number of centers in this class in the
starting interval with a strict visit in the window. For
$x$ in the class,
$$
 v=T^N x=3^k2^{-N}x+w,\qquad 0\le w<3^k .                     \tag{3}
$$
The parities are fixed. At each odd departure $i<N$ the additive
term contributes at most $2^{i-N}3^k$ to $w$, giving the
bound by summation. Changing $x$ by $2^N q$ changes $v$ by
$Q$. Thus the affine expression on the unrestricted integer
progression runs bijectively through one class modulo $Q$.
We check positivity when pulling back.

Apply L14134 at ratio $R'$, target $y$, lower fraction
$\beta=(1+\alpha)/2$, and time parameters $s_1,s_2$.
Use binary exponent zero, imbalance bound zero, odd modulus
$Q$, and prime set $S\cup\{3\}$. The margin $\epsilon/2$
works by (1). We obtain $\gg R'/Q$ sites $v$ in the image
class in $(\beta R'y,R'y]$ reaching $y$ strictly at a date
$H-N$ in the required window. Each gives a center since
$$
        \alpha X<\beta X-2^N<x=2^N3^{-k}(v-w)\le X .
$$
Here $2^N/X=o(1)$ uniformly. Equation (2) covers the prefix,
so
$$
                       K(A')\gg R/(2^N q).                    \tag{4}
$$
This proves the required lower estimate per class using only
the lower bound on visits.

## 3. Comparison before summing over classes

Fix the total time $H$ and count $n=J_H(x)$ of a strict
arrival of the center. Set
$$
 W=2^H3^{-n},\quad h=H-N,\quad b'=n-k,\quad
 V=h-\theta b'=\log W-N+\theta k.
$$
On such a path,
$$
 1\le\frac{yW}{x}
  =\prod_{\substack{i<H\\T^i x\ {\rm odd}}}
       \left(1+\frac{1}{3T^i x}\right)
  \le C_*=\exp\left(\frac13\sum_{r\ge1}2^{-r/16}\right).
$$
Hence $\alpha R<W\le C_*R$. Only $O(1)$ counts are possible
per date. For **all** pairs in this range and the time window,
$$
 V=L'+O_\alpha(1),\qquad h=L'/\gamma+O(\sqrt L),\qquad
 2b'-h=2(\gamma h-V)/\theta=O(\sqrt h).
$$
In particular $0\le b'\le h$ for large $R$. By (1),
$Q\le2^{(1-\epsilon/3)V}$. The starting interval is exactly
the condition that the offset $y-x/W$ lie in
$$
              I_{H,n}=[y-X/W,y-\alpha X/W).
$$

Use *Strict arrivals in a prescribed class*, range (2),
equation `strict_bands_additive` in
`paper/parts/p04_backward_tree/strict_arrivals.tex`.
Its binary depth is $N$, prefix count $k$, remaining duration
$h$, remaining count $b'$, and image modulus $Q$. The last
displayed bounds verify centrality and the required margin,
with the fixed prime support enlarged by three. The additive
estimate allows arbitrary intervals, including the indicated
endpoint conventions. For this pair it gives the count in
$A'$ as
$$
 \frac{W}{2^N q}
       \left(B_y(I_{H,n})p_h(b')+o(L^{-1/2})\right),           \tag{5}
$$
where $p_h(b')=2^{-h}\binom h{b'}$. Indeed the prefactor in
that estimate is $2^V/Q$. The error is uniform in the target,
class, and interval. Here $B_y(I)$ is the limiting total
weight of strict arrivals at $y$ with offset in $I$ at a
given date tending to infinity, with weight $3^n2^{-H}$ at
date $H$ and count $n$. The proposition *The offset measure*
in `paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
gives $B_y(\mathbb R)\ll1$ uniformly.

Sum over the $O(\sqrt L)$ pairs just specified. The sets are
disjoint because strictness forces the first visit and the
count is then determined. Put
$$
        M=\sum_{H,n}\frac{W}{R}\,B_y(I_{H,n})p_h(b').
$$
Then
$$
              K(A')=\frac{R}{2^N q}\big(M+o(1)\big).           \tag{6}
$$
Neither the summation set nor its summands depend on $A'$
or $q$. The binomial bound $p_h(b')\ll L^{-1/2}$ gives
$M\ll1$. By (4), $M\gg1$. Thus (6) has relative error $o(1)$
even for a single binary continuation.

## 4. The two counts

Write $r=A\bmod 2^j$. Each binary lift of $r$ modulo $2^N$
combines with $A\bmod q$ to make exactly one class $A'$,
since $q$ is odd. Both tests of L15534 require $J_N(x)=k$.
There are $2^{N-j}P$ complete classes passing the merger
test and $2^{N-j}D$ passing just the count test. The first
set contributes exactly the simultaneous visits by (2).
The second requires a strict visit only for the center.
Summing (6) over each set proves the formulas on the card.
In particular no absolute error for the whole set of lifts
has been divided by an exponentially small probability.

## 5. Central windows and consecutive starts

For $|d|\le\sqrt L/16$ the displacement of the center of
the window from $L/\gamma$ is less than $\sqrt L/4$.
Thus the window with $(s_1,s_2)=(-1/2,1/2)$ lies inside
$|H-L/\gamma|<\sqrt L$, which lies inside the window with
$(s_1,s_2)=(-2,2)$ by (1). There are $\asymp\sqrt L$ choices
of $k$ in this range, and $d^2/\ell=O_\epsilon(1)$. Summing
the disjoint counts gives the bounds for the central window.

For the block assertion use $3R/4$ in place of $R$, take
$\alpha=2/3$, $\epsilon=1/2$, $q=1$, $j=0$, and set
$u=\lfloor \lambda\log R\rfloor$. For sufficiently small fixed
$\lambda>0$ the lower bound gives
$\gg R\exp(-C_0\lambda^2\log R)$ centers. Keep the tracks
$a=0$, $0\le b<2^u$. The starts lie in $(Ry/2,Ry]$ for
large $R$. Select the least remaining center and remove the
centers in its block, repeating until none remain. This costs
at most a factor $2^u$. Choose $\lambda$ small enough that
$\lambda+C_0\lambda^2/\ln 2<\eta$. Taking any fixed
$0<\rho<\lambda$ gives the claimed lengths after rounding.
