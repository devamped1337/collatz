---
name: theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/_proof
desc: |
  The sign change supplies the pairs. Forward congruences
  space their lower sites. Counting both histories bounds
  the number of residues that can occur.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/_proof

[[theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/_index|..]]

***

Use [[theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/_index|L16226]]. Write $x_i$ for
successive odd sites and $e_i=\nu_2(3x_i+1)$, with indices
modulo $k$. Set $g=\gcd(n,k)$. For $1\le j<g$ put
$$
 h=jk/g,\quad b_i=jn/g-\sum_{l=0}^{h-1}e_{i+l},\qquad
              1+z_i=\frac{x_{i+h}}{2^{b_i}x_i}.
$$
Their product $\prod_i(1+z_i)$ is one since $\sum_i b_i=0$.
None of the $z_i$ vanish by oddness and least period.
The odd step relation gives
$$
             (3x_i+1)z_{i+1}=3x_i z_i+2^{-b_i}-1.
$$
At a change $z_i>0>z_{i+1}$ we have
$0<3(x_{i+h}-2^{b_i}x_i)<2^{b_i}-1$.
First $b_i>0$, then $b_i\ge3$ by integrality. Since
$M<10m$, only $b_i=3$ and $x_{i+h}=8x_i+1$ are possible.
The partner fixes the shift, so the $g-1$ lower sites differ.

## Forward residues

Each odd start below 100000 reaches one in at most 221
shortcut steps by iteration. The cycle containing one
has no pair, so suppose $m\ge100000$. The next odd sites
after $8x+1$ are $6x+1,9x+2$. Thus $x<10m/9$. Both
members of the pair are units modulo three as odd
successors, giving $x\equiv2\bmod3$.

If $x\equiv1\bmod4$, the next site from $9x+2$ is odd
and above $10m$. For $x\equiv3\bmod4$ the following table
uses $T$ on all positive integers. Each entry in the
first four rows is below $m$ using $x<10m/9$, and the
last entry is odd and above $10m$.

| Class of $x$ | Forbidden site |
| --- | --- |
| $3\bmod16$ | $T^4 x=(9x+5)/16$ |
| $11\bmod32$ | $T^5 x=(27x+23)/32$ |
| $23\bmod32$ | $T^5 x=(27x+19)/32$ |
| $27\bmod32$ | $T^5(9x+2)=(27x+7)/32$ |
| $15\bmod16$ | $T^3(9x+2)=(81x+25)/8$ |

The least site of the whole cycle is odd. These exclusions
leave $7\bmod32$, hence $71\bmod96$.

## Backward histories

Let $D=M-9m-2$ and take the least $r\ge0$ with $3^r>D/288$.
The preceding $r$ gaps fix $x\bmod3^r$ by the odd step
equation. Combined with $7\bmod32$ this fixes at most
one $x$ in $[m,m+D/9]$. Thus $J\ge2$ forces $r>0$ and
$3^r\le D/96$.

At depth $i$ back from $x,8x+1$ let the sites be $u_i,v_i$.
Let $a_i,b_i$ be the gap sums, adding three on the second
side. Every gap is at most four by $3M+1<32m$. Both
$2^{a_i}/3^i$ and $2^{b_i}/3^i$ are in $[0.9,10.01]$.
Indeed the first equals
$$
                   \frac{u_i}{x}\prod_{j=1}^i(1+1/(3u_j)),
$$
and the second uses $v_i$ with denominator $x+1/8<10m/9$.
The products are below $1.001$ since $r\le1+\log_3 m\le m/1000$.

At $(a,b)=(a_i,b_i)$ write $A=(a-b)_+$, $B=(b-a)_+$,
and $z=2^A v_i-2^B u_i$. Use $3u_{i+1}=2^eu_i-1$ and
$3v_{i+1}=2^fv_i-1$. The new scaled difference is
$$
         z'=\frac{2^{e+f}z+2^{B+f}-2^{A+e}}{3\cdot2^{\min(A+e,B+f)}}.
$$
From $(0,3,1)$ extend to $(a+e,b+f,z')$ for $1\le e,f\le4$.
Keep integral differences and the two indicated scale
bounds. Sum multiplicities to obtain $F_i$. For example
the four paths at depth six occupy three states. The
integer recurrence gives
$$
  F_i^2\le3^i\quad(0\le i\le590),\qquad F_{591}^2>3^{591}.
$$
For $r\le590$ conclude from $J\le F_r\le3^{r/2}$.

## Continuing just the first history

For $r>590$ choose one of 23 intervals
$[\tau,\tau+0.005]$, $\tau=1+j/200$, $0\le j\le22$,
containing $x/m$. Since $0.995\le\tau m/x\le1$, now
$0.995\le \tau2^{a_i}/3^i\le10.01$.
For each block beginning at $s$ take the unique integer
$d$ putting $\tau2^d/3^s$ in $[1,2)$, and its cell of
width $1/400$ starting at $l/400$. At offset $i$ keep
integer levels $h=a_{s+i}-d$ with
$$
            (l+1)2^h\ge398\cdot3^i,\qquad l2^h\le4004\cdot3^i.
$$
Start at the least allowed level, whose strictly increasing
continuations include those from every higher initial
level. At each new level sum the multiplicities at strictly
lower preceding levels. The maximum total $V_i$ over
$400\le l<800$ satisfies by the finite calculation
$$
   V_{512}^{200}<3^{149\cdot512},\qquad
   (23 F_{590} V_i3^{141})^{200}<3^{149(590+i)}\quad(0\le i<512).
$$
After choosing $\tau$, no new choice of cell is charged
per block. For $r-590=512q+t$, $0\le t<512$,
$$
 J\le23F_{590} V_{512}^q V_t<3^{-141}(3^r)^{149/200}.
$$
Use $3^r\le D/96$ and $49\cdot287<14100$.
