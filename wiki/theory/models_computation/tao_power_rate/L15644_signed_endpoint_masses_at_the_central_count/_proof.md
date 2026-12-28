---
name: theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/_proof
desc: |
  Doubling gives a first difference of binomial masses.
  At moving sites its Gaussian derivative is largest one
  standard deviation from the center. Whole laps give a
  one-sided integral at each extra cycle.
tags: []
sources: []
created: 2026-12-26T23:06:17Z
updated: 2026-12-26T23:06:17Z
---

# theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/_proof

***

For [[theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/_index|L15644]] we use the notation and estimates of
[[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_proof|L15643, proof §§1–4]]. In particular
$\theta=\log_2 3$, $\gamma=1-\theta/2$, and logs are
binary. Write $G_y(h,j)$ for the unsigned reciprocal
sum over all visits at time $h$ and odd count $j$.

## 1. The difference of two rows

The even starts in $G_y(H,k)$ are the doubles of the
starts in $G_y(H-1,k)$ with half their reciprocal weights.
It follows that
$$
             S_H(y)=G_y(H-1,k)-G_y(H,k).                       \tag{4}
$$
For a target set $A$ satisfying the quota in L15643 and
contained in $[1,R]$, the corresponding first-visit identity
holds for all large $H$. Use $F_{A,y}$ in place of $G_y$.
The only possible extra hit upon doubling is at the new
initial date. By (4) of the cited proof every first visitor
at $H-1,k$ is at least a constant times $2^{\gamma H-1}y$,
so its double exceeds $R$.

For all visits take the source $E_y(s,i)$ of L15643 at
the singleton $\{y\}$. At a periodic site $y\ge3$ add
$r\ge0$ whole laps with period $P$, odd count $l$, and
$\delta=2l-P$. At a site with no return within $H$ use
only $r=0$. For the first-visit identity use the source
at the entire set, again with only $r=0$. The kernel
multiplying a source entry after subtraction is
$$
 \begin{aligned}
 n&=H-s-rP,\qquad j=k-i-rl,\qquad w=n-2j=2i-s+r\delta,\\
 K(n,j)&=p_{n-1}(j)-p_n(j)=\frac{w}{n}p_n(j)\qquad(n\ge1).
 \end{aligned}                                                   \tag{5}
$$
At zero laps omit the terms involving $P,l,\delta$.
For $n=0$ the difference is $-[j=0]$ and for $n<0$
it is zero.

## 2. Tail bounds for the signed kernel

For each source entry put $b'=\log y+s-\theta i$.
The contribution from $b'>\epsilon H$ is negligible for
any fixed $\epsilon>0$ even after scaling by $H$ and
allowing $H+1$ laps. Apply the last bound of
[[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_proof|L15643, proof (3)]] with exponent four.
Elsewhere
$$
 2i-s=\frac{2}{\theta}\big(\log y+\gamma s-b'\big)
                  \ge\frac{2\gamma}{\theta}s
                            -\frac{2\epsilon H}{\theta}.
$$
If $0\le n<H/2$, then $s+rP>H/2$. Use
$\delta/P>3/20$ from L15643 for extra cycles. Thus
$w\gg H$ for sufficiently small $\epsilon$, and (5)
is exponentially small, including zero at $n=0$.
For $n\ge H/2$ the binomial upper bound gives
$$
            |K(n,j)|\ll H^{-1}\exp(-c_1w^2/H).                \tag{6}
$$
Without laps this stays bounded after multiplication by
$H$. With laps the sum of the exponentials over $r$ is
$O(1+\sqrt H/\delta)$ by comparison with the Gaussian
integral on a grid of spacing $\delta$. The lap sum of
absolute values stays bounded after multiplication by
$\sqrt H$.

In either case the scaled contribution of $b'>B$ tends
uniformly to zero as $B$ increases after $H\to\infty$,
by (3) in the cited proof. For first visits the assertion
includes summation over all $y\in A$.

## 3. The term with no laps

For fixed $B$ and $b'\le B$, (6) of the cited proof gives
$w=\Delta_y+O_B(1)$ at zero laps. If $|w|=O(\sqrt H)$
then the identity for $2i-s$ gives $s=O_B(\sqrt H)$, with
the bound depending also on the window. Thus $n/H\to1$
and Stirling in (5) yields
$$
         H K(n,j)=2u_y\phi(u_y)+o_B(1),
                   \qquad u_y=\Delta_y/\sqrt H .
$$
When $|w|/\sqrt H\to\infty$ both terms vanish by (6)
and the bounds at $n<H/2$. This gives uniform convergence
on bounded strips. Summing and then increasing $B$ gives
$$
 \begin{aligned}
 H S_H(y)&=2c d_{\{y\},y}u_y\phi(u_y)+o(1),\\
 H S_{H,A}(y)&=2c d_{A,y}u_y\phi(u_y)+o(1).                   \tag{7}
 \end{aligned}
$$
The first line holds uniformly for sites in the stated
range with no return through $H$. The second holds for
first visits with the absolute errors summing to $o(1)$.

Sites of eventually periodic paths have negligible total
in the second line by (5) of the cited proof. Indeed keep
first visitors through a fixed bound and note that their
eventually periodic paths have only finitely many sites,
with bounded $\Delta_y$. Then increase the bound. This
also gives a uniform negligible contribution from such
sites to the first line considered one singleton at a time.
On an escaping component the densities of first labels sum
to at most $d_C$. The bound $|u|\phi(u)\le\phi(1)$ thus
gives the required upper estimates, including all norms in
(3) of the statement.

Use the table of [[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_index|L15643]] with threshold
$e=\lfloor\sqrt H\rfloor$. The argument proving (8) there
only requires $e\to\infty$ and $e\le(2/\theta-1)H$.
Every selected site lies below $R$ for large $H$. In fact
before the first visit to one, each odd departure multiplies
by at most $5/3$, so at the first date $t$ attaining $e$,
if one has not yet been visited,
$$
   \log T^t x\le\log H-t+\tfrac12(t+e)\log(10/3)
        \le\log H+(\log(10/3)-1)e
$$
using $t\ge e$. After a visit to one only one and two
occur. For each fixed escaping component the selected target
from its least member has $u_y=e/\sqrt H\to1$, cannot
return to itself, and has limiting first-label density
$d_C$ both in the table and as a singleton. This proves
the lower estimates by retaining any finite collection of
components. It gives (3) and the second limit of (1) with
the no-return restriction.

## 4. Extra cycles

At each fixed periodic site $y\ge3$ and fixed source
$(s,i)$, for $0\le r\le A\sqrt H$ at fixed $A$ one has
$n/H\to1$ and $w/\sqrt H=\delta r/\sqrt H+o(1)$ uniformly.
Stirling in (5) gives
$$
 \lim_H\sqrt H\sum_{0\le r\le A\sqrt H}K(n,j)
       =\int_0^A 2\delta v\phi(\delta v)\,dv .
$$
By (6) and the estimate for $n<H/2$ the remaining scaled
tail vanishes as $A$ increases. The full integral is
$2\phi(0)/\delta$. The bounds in §2 and the source mass
$c d_C$ at a cycle site give
$$
             \sqrt H\, S_H(y)\longrightarrow
                    2c\phi(0)d_C/\delta .
$$
For periodic sites tending to infinity there are no
bounded source strips eventually, since each bounded
start visits only finitely many periodic sites. Thus
the scaled values tend to zero uniformly there by §2.
Sites without a return give $O(H^{-1})$ by (7).
This proves the first limit in (1), and absence of
extra cycles gives the second by §3. Finally all
nonempty components have positive density by L15643.
This proves (2).
