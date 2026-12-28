---
name: theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/_proof
desc: |
  Stop a fair walk when the log cutoff drops below
  the remaining allowance plus a constant. Reverse
  from a fixed cell and use reflection to control
  late boundary violations and the signed errors.
tags: []
sources: []
created: 2026-12-27T02:26:09Z
updated: 2026-12-27T02:26:09Z
---

# theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/_index|L15878]].
The only comparison with a random walk needed here
is the one-trit estimate with the maximum retained.

## 1. The signed expansion

On cells with $V\ge0$ put
$$
 e(s,H)=f(s,H)-\tfrac12 f(s-1,H+1)
                -\tfrac12[H\ge1]f(s-1,H-1).
$$
These cells have $W\ge L$ and $\gamma s\ge W-\rho>10$.
For all sufficiently large $s$ depending on $\rho$,
$s-1\ge\lfloor(W+\theta-1)/2\rfloor$ since
$W\le\rho+\gamma s$. There are only finitely many
exceptional interior cells since
$(1+\theta/2)H\le\rho+\gamma s-L$.

For every $B>0$,
$$
                        |e(s,H)|\ll_{B,\rho,L} W^{-B}.          \tag{3}
$$
For large $s$, even inputs give exactly the first half
term. Odd inputs require $H\ge1$ and their images give
the class $2\bmod3$ through $2^{W'}+1/2$, $W'=W+\theta-1$.
Dropping a possible last point costs $O(2^{-W})$.
At $d=\lfloor W'/2\rfloor\le s-1$ the remaining test
depends only on $(D_d,M_d,T^d)$ of the image. The first
two quantities check the initial allowance and update it.
The third determines the subsequent path including the
endpoint. Apply
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
to replace three times the class indicator by one, at
cost $O_B(W^{-B})$. Since $2^{W'-W}=3/2$ this gives
the second half term. Enlarge the constant in (3) on
the finite exceptional set.

Start a fair walk at $(p,0)$ decreasing $s$ by one and
changing $H$ by $+1$ or $-1$, killed at $H=-1$.
Let $G_p(s,H)$ be its probability of reaching $(s,H)$
alive with $V\ge0$ at all previous cells. Only
$s+H\equiv h\bmod2$ occurs. For large $p$ the root
is interior. Iteration gives
$$
 f(p,0)=\sum_{V\ge0}G_p(s,H)e(s,H)
             +\sum_{V<0}G_p(s,H)f(s,H).                       \tag{4}
$$
No interior cell has $s=0$. Increasing $H$ decreases
$V$ by two, while decreasing $H$ increases $V$ by
$\theta$. Thus the stopped cells have $H\ge1$
and $-2\le V<0$.

## 2. Reversal at a fixed cell

On the nonnegative integers take a walk from $H$ with
transition probabilities from $k$ to $k-1,k+1$ given by
$k/(2(k+1)),(k+2)/(2(k+1))$, respectively. Write its law
as $\Pr_H^\uparrow$. Start $Z_0=0$ and add $2$ on a
down step and $-\theta$ on an up step. For fixed $s,H$
of the required parity,
$$
 \lim p^{3/2}G_p(s,H)=2\sqrt{2/\pi}(H+1)
       \Pr_H^\uparrow(V+Z_j\ge0\text{ for all }j\ge1).         \tag{5}
$$

Indeed reflection at $-1$ gives the fair surviving
mass at $k\ge0$ from zero after $n$ steps as
$$
 P_n(k)=2^{-n}\binom n{(n-k)/2}\frac{2(k+1)}{n+k+2},
$$
zero off the allowed range and parity. By Stirling
$P_n(k)\ll(k+1)(1+n)^{-3/2}$ and on its parity
$n^{3/2}P_n(k)\to2\sqrt{2/\pi}(k+1)$ for fixed $k$.
First impose the $V$ test only at the first $d$ cells
before $(s,H)$ in reverse. A nonnegative reversed
prefix of length $d$ ending at $k$ has fair weight
$2^{-d}P_{p-s-d}(k)$ including the earlier survival.
The new walk gives this prefix weight
$2^{-d}(k+1)/(H+1)$ by telescoping. This proves (5)
for the truncated test.

In a fair reversed word the increments of $Z$ have
mean $\gamma>0$. A violation at step $j>d$ has fair
probability $O_{s,H}(e^{-cj})$ by the binomial tail.
For $j\le(p-s)/2$ multiply by the earlier survival
mass at the resulting height, bounded by
$O((H+j+1)p^{-3/2})$ for large $p$. For larger $j$
the exponential bound alone suffices. The scaled
tail therefore vanishes on taking $p$ large and then
$d$ large. This proves (5).

On $-2\le V<0$ the probability in (5) is bounded
below by an absolute positive constant for all large $H$.
Force $r$ down steps with $r$ a large fixed integer and
$H\ge r$. These pass every test, cost probability at least
$4^{-r}$, and leave $V+Z_r\ge2r-2$. The chance of failure
$j$ steps later is bounded by
$$
                    (j+1)\Pr_{\rm fair}(Z_j<2-2r)
$$
by the same telescoping ratio from the new height. The
sum over $j\ge1$ tends to zero with $r$ by the exponential
tail, so can be made less than $1/2$.

## 3. Passing to the sum

For $i=p-s\ge\gamma p/4$, reflection gives
$p^{3/2}G_p(s,H)\ll H+1$. At earlier times along
surviving paths $H\le i$ and $W\ge\gamma p+\rho-i$.
All these cells are interior for large $p$ with
$W\gg p$. By (3) their total scaled discrepancy
tends to zero even on counting $O(p^2)$ cells.

On the interior $H=O_{\rho,L}(s+1)$ and $W\gg s$
for large $s$ since $H\le W-L$. Thus
$\sum_{V\ge0}(H+1)|e(s,H)|<\infty$ by (3). The
scaled first sum in (4) has a finite limit by (5)
and domination. The scaled second sum has a finite
limit by the same argument if (2) converges. Otherwise
only finitely many boundary cells have height below
the threshold of the lower bound in §2. Applying (5)
on arbitrary finite subsets above that threshold
forces the scaled second sum to tend to infinity.
This proves both claims.
