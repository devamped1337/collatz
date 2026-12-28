---
name: theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_proof
desc: |
  Separate the odd predecessor from its average at
  each date. Compare the resulting signed terms
  with the killed walk and keep the variation
  across all minimum sites.
tags: []
sources: []
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_proof

***

For [[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_index|L15631]]
we use the tilted minimum law in L13778 and the input
class estimate in L13856. All logs are binary except $\ln$.
Put $\theta=\log 3$, $\gamma=1-\theta/2$, $g=\gamma\ln 2$.

## 1. Heads and first visits

Let $\tau(x)$ be the first date minimizing $2^{j/128}T^j x$,
$z(x)=T^{\tau(x)}x$, and $\mathcal H=\{z:\tau(z)=0\}$.
Then $\tau(x)\le128\log x$. A head is odd since a
halving decreases the tilted size. The first minimum of
a suffix starting at or before $\tau(x)$ occurs at
the same site and date along the original orbit. Thus
$\tau$ is exactly the first visit to $\mathcal H$.

There is an absolute $\eta>0$ such that
$$
            \#\{z\in\mathcal H:z\le Y\}\ll Y^{1-\eta}.
                                                                    \tag{1}
$$
For $2^b\le y<2^{b+1}$ and $j\le b$,
$$
  y3^{J_j(y)}2^{-j}\le T^j y\le(y+2^j)3^{J_j(y)}2^{-j}.
$$
Indeed after division by the linear multiplier the
additive increments sum to at most $\sum_{i<j}2^i$.
Each parity word of length $b$ occurs once on this
interval. Adding $2^i$ to a start preserves $i$ bits
and changes the site at $i$ by an odd number, giving
the bijection by induction. Except at $O(2^{(1-\eta)b})$
starts for some $\eta>0$, one has
$|J_j-j/2|\le b/80$ simultaneously for $0\le j\le b$
by binomial tails. On these starts the tilted log size
at $b$ minus that at any $j\le b/2$ is at most
$$
        1-(\gamma-1/128)(b-j)+2\theta b/80<0
$$
for all large $b$. Thus even $\tau(y)\le\lfloor b/2\rfloor$
is exceptional. Summing over $b$ gives (1).
In particular the measure $F_*=\sum_{z\in\mathcal H}\delta_z/z$
is finite. The limiting head law $\pi$ of
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
has $\pi(z)\asymp 1/z$ on heads prime to three and is zero
elsewhere. Both measures have tails $O(Y^{-\eta})$.

## 2. A signed measure with summable moments

Write $D_i=2J_i-i$, $M_i=\max_{0\le j\le i}D_j$,
$d(y)=-D_{\tau(y)}(y)$, $\ell(y)=d(y)+M_{\tau(y)}(y)$.
Let $I(y)$ indicate $y\equiv2\bmod3$ with
$(2y-1)/3\notin\mathcal H$. Set
$$
 a(y)=\frac{3I(y)}{y-1/2}-\frac1y,\qquad
 E_{d,\ell,i}=\sum_{y:\,(d(y),\ell(y),\tau(y))=(d,\ell,i)}
                   a(y)\delta_{z(y)} .
$$
For fixed $i$ the sum has finite absolute mass. There
are at most $2^i$ inputs per head $z$ and each is at
least $2^{-i}z$. On the labels, $|d|\le i$ and
$0\le\ell\le i$ by the unit steps. For $J\ge0$ put
$$
          C_z(J)=\sum_{d,\ell,i}(1+i)^J |E_{d,\ell,i}(z)| ,
$$
where a measure evaluated at $z$ denotes its atom.
We claim that for all $A,J\ge0$
$$
   \sum_{z\in\mathcal H}(1+\log z)^A C_z(J)<\infty,\qquad
   \sum_{z\in\mathcal H}z C_z(J)^2<\infty .                    \tag{2}
$$

For the first assertion split into $2^b\le y<2^{b+1}$,
retaining the block index before taking absolute values.
Replacing $a(y)$ there by $(3[y\equiv2\bmod3]-1)/y$
costs exponentially little in $b$ by (1) and the
$O(y^{-2})$ denominator error. The weights cost only
a polynomial since $\tau(y)\le128(b+1)$ and $z(y)\le y$.

For $m=\lfloor b/2\rfloor$ the full label
$(d,\ell,i,z)$ is a function of $(D_m,M_m,T^m y)$
except at the early arrivals in Section 1. Compute
the label by continuing from the retained site,
combining the two excesses and maxima. Use this function
also on the exceptional set at exponentially small cost.
The computed indices there are still $O(1+b)$ in date
and log size since $T^m y\le2^m y$.
For each real $2^b\le U<2^{b+1}$ the date in
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
at cutoff $U$ is exactly $m$. Subtract the estimate at
$2^b$ and include the one omitted endpoint separately.
Partial summation on the block gives
$$
 \left\|\sum_{2^b\le y<2^{b+1}}
     \frac{3[y\equiv2\bmod3]-1}{y}\,
                    \delta_{(d(y),\ell(y),\tau(y),z(y))}\right\|_1
                   \ll_H (1+b)^{-H}                           \tag{3}
$$
for every $H$. The same proof works with $y^{-s}$ for
$1\le s\le3/2$, uniformly, including the replacement of
$(y-1/2)^{-s}$ by $y^{-s}$. The first assertion follows.

For the second assertion fix $i,z$ and odd count $j$ on
the way to $z$. At distance $v=1,\ldots,i$ from the end
the site exceeds $2^{v/128}z$. The linear multiplier
of this suffix is therefore below $2^{-v/128}$ since
its additive part is nonnegative. Each odd step at
that distance contributes one third of this multiplier
to the final additive part $Y$. Thus $Y=O(1)$ in
$$
         y=2^i3^{-j}(z-Y).
$$
Moreover $z/(z-Y)$ is the product of $1+1/(3u)$ over
odd departures $u$, bounded absolutely by the convergent
sum of the reciprocal size bounds in its logarithm.
It follows that $z-Y\gg z$. Since $2^i3^{-j}\ge1$,
the interval for $y$ has $O(2^i3^{-j})$ integers with
total reciprocal mass $O(1/z)$. This also holds for
$i=0$. Hence $A_i(z)=\sum_{d,\ell}|E_{d,\ell,i}(z)|
\ll(1+i)/z$. By Cauchy–Schwarz and the first assertion,
$$
 \sum_z z C_z(J)^2
   \ll\sum_{i,z}(1+i)^{2J+2}z A_i(z)^2
   \ll\sum_{i,z}(1+i)^{2J+3}A_i(z)<\infty .
$$

## 3. Normalization

For $s>1$ take $q_s=2^{-s}$, $p_s=(3/2)^s/3$, and
$A_s=\sum_{x\ge1}x^{-s}\delta_{z(x)}$. A start outside
$\mathcal H$ has the same head as its successor.
Split off the heads and separate even and odd predecessors
of $y$ to get
$$
 (1-q_s-p_s)A_s=\sum_{z\in\mathcal H}z^{-s}\delta_z
   +p_s\sum_y\left(\frac{3I(y)}{(y-1/2)^s}-y^{-s}\right)
                          \delta_{z(y)} .
$$
As $s\downarrow1$, $(1-q_s-p_s)/(s-1)\to g$ by
differentiation. By L13778 (a) and partial summation,
$(s-1)A_s\to\pi$ in first norm. Indeed the averaging
integral of the natural measures uses density
$s(s-1)u^{-s}$ on $u\ge1$, of total mass $s$ and
vanishing mass on compact sets. The uniform block
estimate in Section 2 allows passage to the limit
on the right, giving
$$
              F_*+\tfrac12\sum_{d,\ell,i}E_{d,\ell,i}=g\pi .
                                                                    \tag{4}
$$

## 4. Convolution with the killed walk

Let $F_{h,t}^{(r)}$ be the measure of the statement
with initial allowance $r\ge0$, meaning $M_t\le r$
and $r-D_t=h$. Put $F^{(-1)}=0$. At $t=0$ the measure
is $[h=r]F_*$. At $t\ge1$ it equals
$$
 \tfrac12\big(F_{h,t-1}^{(r+1)}+F_{h,t-1}^{(r-1)}\big)
      +\tfrac12[r\ge1]\sum_{\ell\le h}E_{h-r+1,\ell,t-1}.
$$
The even predecessor is never a head. The odd one
has weight $3/(2(y-1/2))$ and is usable just when
$I(y)=1$ and $r\ge1$. The suffix condition is
$r-1+d(y)=h$, $\ell(y)\le h$. Subtracting the
half-weighted ordinary suffix gives exactly the signed
term displayed. Iteration from zero with killing at
$-1$ gives, by reflection,
$$
 F_{h,t}=P_t(h)F_*+
     \tfrac12\sum_{d,\ell,i:\,\ell\le h}
                      E_{d,\ell,i}P_{t-1-i}(h+1-d).             \tag{5}
$$
Here $P_m(k)$ is zero at invalid indices. At a source
the earlier path ends at $r=h+1-d\ge1$ since $\ell\ge d$.
The shifts have compatible parity since $d\equiv i\bmod2$.

## 5. Kernel differences and the peak

Let $W_t(h)=(1+t)^{-3/2}(1+h/\sqrt{1+t})^{-A}$.
For $h,t,u\ge0$, $h+r\ge0$, $r\equiv u\bmod2$,
$$
 |P_{t-u}(h+r)-P_t(h)|
          \ll_A(1+u+|r|)^{A+5}W_t(h).                         \tag{6}
$$
Indeed $P_t(h)=2(h+1)b_t(h)/(t+h+2)$ on the parity
lattice with $b_t(h)=2^{-t}\binom t{(t-h)/2}$.
The Gaussian upper bound for $b_t$ and the exact ratio
$b_t(h+2)/b_t(h)=(t-h)/(t+h+2)$ give
$|P_t(h+2)-P_t(h)|\ll_A W_t(h)$, including the endpoint.
A step decreasing time by one and increasing height by
one has the same estimate from
$P_t(h)=(P_{t-1}(h-1)+P_{t-1}(h+1))/2$, using
$P_t(0)\ll(1+t)^{-3/2}$ at the bottom. If
$u+|r|\le\sqrt{1+t}$ and $t$ is large, first make
$u$ such steps and then adjust height in steps of two.
All intermediate weights are comparable to $W_t(h)$.
For larger shifts with $h\le2(u+|r|)$ use the trivial
bound one. Otherwise $h+r>h/2$ and a Gaussian tail
at the shifted index gives the required decay.
This proves (6), also for negative shifted dates.

Apply (6) in (5) with $(u,r)=(1+i,1-d)$ and use (4).
Omitted terms with $\ell>h$ have $i>h$, and
$P_t(h)/(1+h)\ll_A W_t(h)$. Thus the error in the
atom at $z$ is
$$
         |F_{h,t}(z)-gP_t(h)\pi(z)|
                 \ll_A C_z(A+5)W_t(h).                        \tag{7}
$$
Summing in $z$ proves the claimed bound. Summing
$W_t(h)$ in $h$ gives $O((1+t)^{-1})$ for $A>1$.
Summing in $t$ gives $O((1+h)^{-1})$ by splitting
at $t=h^2$ and taking $A>1$.

At $t=n^2$, $h=n$, one gains one more power of $n$.
With $\phi$ the standard normal density, put $f(v)=v\phi(v)$.
Stirling and the rational prefactor give on the parity lattice
$$
 P_m(j)=4m^{-1}f(j/\sqrt m)+4m^{-3/2}f'(j/\sqrt m)+O(m^{-2})
                  \qquad(m\ge1,\ j\ge0).                     \tag{8}
$$
Indeed up to $j/\sqrt m\le\ln m$, the binomial mass is
$2m^{-1/2}\phi(v)(1+O((1+v^4)/m))$ at $v=j/\sqrt m$.
Expanding $2(j+1)/(m+j+2)$ gives the second term
$4m^{-3/2}(1-v^2)\phi(v)$. All remainder polynomials
times the Gaussian are bounded. Beyond this range
the Gaussian bound suffices.

For $i\le n/10$, the two kernels in (6) at this peak,
with $(u,r)=(1+i,1-d)$, differ by
$O(n^{-4}(1+i)^2)$ by (8), since $f'(1)=0$.
For $i>n/10$ the same bound with power four follows
from the trivial bound one and covers all omitted terms
as well. Using (2), (4), and (5) gives first norm error
$O(n^{-4})$. Finally $P_{n^2}(n)\sim4\phi(1)n^{-2}$
by (8). This gives the normalized error. Truncating
to $z\le n^C$ for sufficiently large fixed $C$ preserves
it by the tail in Section 1.
