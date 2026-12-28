---
name: theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/period
desc: |
  Sum reciprocal bounds across all paths with the
  two pair maps. A determinant calculation and the
  order modulo eleven give the period bounds.
tags: []
sources: []
created: 2026-12-26T07:17:36Z
updated: 2026-12-26T08:54:43Z
---

# theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/period

***

Use the two coordinates of the [minimum proof](_proof.md).
The [period check](evidence/util/period.py) uses only integer and
rational arithmetic. All sums count each departure once, regardless
of the number of ways of reaching it.

## Reciprocal sums for all paths together

In each row take the indicated set of $w$ and work with $z=w$
when $c=11$, $z=w/11$ when $c=1$. Let $z_i$ denote the image
after $i$ pair steps from $z=z_0$. Thus $z>W$ at all dates.
Use the constants in the table.

| Set | $c$ | $W$ | $n$ | $\rho$ | $T$ |
|:---|---:|:---|---:|:---|:---|
| $A_0$ | 11 | $2^{275}$ | 87 | $1/4$ | $2^{-253}$ |
| $A_{134}$ | 11 | $2^{345}/48$ | 96 | $2/3$ | $3\cdot2^{-317}$ |
| $A_{134}\cap11\mathbb Z$ | 1 | $2^{345}/48$ | 96 | $2/3$ | $2^{-318}$ |

The sum $J=\sum 1/z$ is finite. For $Y>1$ there are at most $2^l$
starts through $Y$ with $l=\lceil(\log_2Y)/3\rceil$, since each
length-$l$ schedule fixes the start modulo at least $2^{3l}$ by
the affine equation. Sum over dyadic intervals. Each set maps
injectively into itself, so $\sum 1/z_i\le J$ at every fixed date.

Let $J_R$ denote the part on long departures. Put $f=1+2^{-200}$.
In all three rows
$$
 (1+11/(27W))^n<f,\qquad 128/(27f)-8/9>34/9.
$$
The one-step estimate gives
$J\ge (8/9)J+(128/(27f)-8/9)J_R$, whence $J_R\le J/34$.
In the original coordinate the total logarithmic correction is
$$
 \mathcal E=\sum_R\log_2(1+11/(27w))
     =\sum_R\log_2(1+c/(27z))
     \le \frac{cJ_R}{27\ln 2}\le \frac{cJ}{11\cdot57}.
$$
Here $\ln2>69/100$.

For a window of $n$ pairs put $k_i$ equal to the number of long
steps through step $i$ and write
$$
 G_i=3^{2i+k_i}2^{-3i-4k_i},\qquad
 t=\min_{0\le i\le n}G_i,\qquad k=k_n,\qquad h=3n+4k.
$$
Then $z_i/z\le fG_i$ for $i\le n$. In particular $z>L=W/(ft)$.
Also $f(9/8)^n(3/16)^7<\rho$. Subtract a fraction of the future
reciprocal sum to obtain
$$
 (1-\rho)J\le \sum_z\left(\frac1z-\frac{\rho}{z_n}\right)
       \le \sum_{z:\ k<7}\frac{1-(3/16)^{7-k}}{z}.
$$
Indeed $z_n/z<\rho(3/16)^{k-7}$. Only seven values of $k$ remain.

## Many starts with the same window

For one word of width $h$, order its actual starts increasingly.
Among the first $2^j+1$, if present, two have the same next $j$
letters. Their difference is at least $2^{h+3j}$ in absolute
value by the extended affine equation. Thus the reciprocals of
starts numbered $2^j+1$ through $2^{j+1}$ sum to at most
$2^{-h-2j}$. For $A_0$, summing from $j=0$ and adding the first
start gives the bound
$$
                C(k,t)=L^{-1}+\tfrac43\,2^{-h}.
$$

For the other rows also use the past. Compute $C_{44}$ of the
[minimum proof](_proof.md) by 44 unrestricted modular steps from
zero. This gives the same residue set since the input vanishes
modulo $3^{44}$ even after 22 steps, and every suffix extends
as a word. The set has 299426 residues for each translation.
Sort $2^{-h}C_{44}\bmod3^{44}$ and extend the list periodically,
adding $3^{44}$ each time. Let $d_1,d_2$ be the least distances
to the next entry and to the second next entry. The starts have
one residue $u$ modulo $2^h$, so their values $(z-u)/2^h$ form
a subset of a translate of this list. Thus the second start is
at least $L+d_1 2^h$. From the first start, each two successive
ranks add at least $d_2 2^h$ to the lower bound. Grouping ranks
three through $2^{24}$ in pairs costs at most
$2(1+23\ln 2)/(d_2 2^h)<35/(d_2 2^h)$ in reciprocal sum, by the
harmonic series bound. Use the previous tail from $j=24$.
This gives
$$
 C(k,t)=\frac1L+\frac1{L+d_1 2^h}
       +2^{-h}\left(\frac{35}{d_2}+\frac4{3\cdot4^{24}}\right).
$$

Initialize one count at $(k,t)=(0,1)$. At step $i$ extend to
$k'=k,k+1$ below seven and replace $t$ by
$\min(t,3^{2i+k'}2^{-3i-4k'})$. The counts $N(k,t)$ after step $n$
sum at fixed $k$ to $\binom nk$. The [calculation](evidence/util/period.py)
recomputes all fourteen spacing pairs and verifies, row by row,
$$
 \mathcal E\le\frac{c}{11\cdot57(1-\rho)}
     \sum_{k,t}N(k,t)\left(1-(3/16)^{7-k}\right) C(k,t) < T.
$$
For the last strict comparison it rounds each $C(k,t)$ upwards
to a multiple of $2^{-450}$.

## Periods and direction of change

Use $a,b$ for the counts of $R,P$ in a nonempty segment. Put
$$
  r=3a+2b,\quad s=7a+3b,\quad
  E=s-r\theta,\qquad \theta=\log_2 3 .
$$
The logarithm to base two of the ratio of final to initial $w$
equals $-E$ plus the sum of corrections along the segment.
For a cycle counted over its least period the pair departures
are distinct. Hence $0<E<3\cdot2^{-317}$ and the sum of $E$
over all tiled cycles has the same strict upper bound. Each cycle
has a long step, and a four always singles out a pair start, so
the least lap used here is also the least odd period.

If $11\mid w$, the last row gives $E<2^{-318}$. Otherwise
the multipliers of $w$ modulo eleven are $2^3,2^7$ respectively
for $P,R$. Closure implies $10\mid s$ since two has order ten.
Thus $b=a+10d$ with $d$ integral. In these coordinates
$$
                  r=5a+20d,\qquad s=10a+30d.
$$

The following determinant calculation bounds $r$ whenever
$a>0$ and $0<E<T$, independently of any sign restriction on
the second coordinate. For each row take positive integer columns
$U=(p,q)$, $V=(v,u)$ with $pu-qv=1$, $E(U)\ge T$ and $E(V)<0$.
Write the count vector as $iU+jV$ with integers $i,j$.
If $i\le0$, positivity of $a$ forces $j>0$ and gives $E<0$.
If $i>0$ and $j\le0$, then $E\ge T$. Thus $i,j\ge1$ and
$r\ge r(U+V)$.

| Coordinates | $T$ | Check on $r(U+V)$ |
|:---|:---|:---|
| $(a,b)$ | $2^{-253}$ | $>2^{255}$ |
| $(a,b)$ | $3\cdot2^{-317}$ | $=R_1>2^{317}$ |
| $(a,b)$ | $2^{-318}$ | $=R_0>2^{319}$ |
| $(a,d)$ | $3\cdot2^{-317}$ | $>2^{322}$ |

Here $R_0,R_1$ are given on the [claim page](_index.md).
To reproduce the columns use $2\operatorname{atanh}(1/D)$ at
$D=5,7$ for $\ln(3/2),\ln(4/3)$. Sum through power 289 and
bound the positive tail by $2D^{-291}/(1-D^{-2})$. Their sum
encloses $\ln 2$ between $69/100$ and $7/10$. Twice the first
plus the second encloses $\ln 3$. Divide with outward endpoints
for $\theta$. Start the columns at $(1,13),(1,14)$ for the first
three rows and $(1,1),(0,1)$ for the last. Using the midpoint
in place of $\theta$, replace $U$ by $U+V$ if the sum has
$E\ge T$, or $V$ by $U+V$ if the sum has $E<0$. Otherwise stop.
The [check](evidence/util/period.py) tests positivity, determinant,
both inequalities with outward endpoints, positivity of $E(U+V)$
and the displayed comparisons. Only these final tests are needed.

This proves the period bounds. In particular any segment of
$r<R_0$ odd steps in whole pairs has distinct departures.
A repeat would yield a cycle within the segment. For the claimed
shorter ranges on $A_0$ and $A_{134}$ the total correction over
the segment is therefore below the appropriate threshold.
If $E<0$ the pair coordinate increases. If $E>0$ then $a>0$
and the first two determinant rows give $E\ge T$, so it decreases.
The equality $E=0$ is impossible by unique factorization.
