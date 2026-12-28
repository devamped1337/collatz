---
name: theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/_proof
desc: |
  Start with a long odd run, move to the last minimum
  of the corrected potential on that run, and count the
  loss in multiplicity.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/_proof

[[theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/_index|..]]

***

Use [[theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/_index|L16225]]. Put
$\theta=\log_2 3$, $L=\log_2 X$, and $x_i=T^i x$.
Over positive integers through any fixed power of $X$,
$$
                     V(y)=\ln(y+1)+o(L)
$$
uniformly, by separating a fixed initial interval.

## The elementary obstruction

Take $x=2^k-1$ with $k\to\infty$. Then
$x_i+1=2^{k-i}3^i$ through $i=k$. Let $j$ be the last
minimum of $V(x_i)$ on this prefix. Comparing with $i=0$
gives $j=o(k)$. A strict decrease from $x_j$ lands at
index $t>k$ with $\ln(x_t+1)\le k\ln2+o(k)$.
Indeed $V(x_t)\le V(x)$ and $V(y)\ge(1-\epsilon)\ln(y+1)-O_\epsilon(1)$
for every $\epsilon>0$. But $T(y)+1\ge(y+1)/2$ gives
$x_t+1\ge 3^k2^{k-t}$. Consequently $t-j\ge\theta k-o(k)$,
whereas $\log_2(x_j+1)=k+o(k)$.

## Lower count

Fix $a<a'<A$, take small fixed $\delta>0$, and put
$r=\lfloor\delta L\rfloor$, $m=\lfloor(1-2\delta)L\rfloor$
with $a'm\ge aL$ for large $X$. For $x=2^r v-1$,
$2^m\le v<2^{m+1}$, we have $x_i+1=2^{r-i}3^iv$ for
$0\le i\le r$. All these sites are below $X$, since
$\theta<2$. The sites $x_r$ form a progression of step
$3^r$ and length $2^m$.

By L14501(b) for $a'\le1$ and [[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/_index|L16224]]
otherwise, at least $2^{(1-a'\eta)m-o(m)}$ choices of
$v$ give $J_i(x_r)\ge pi$ throughout $1\le i\le a'm$.
Here $J_i$ counts odd departures. Thus $x_{r+i}\ge x_r$
throughout that range. The logarithm at $x_r$ exceeds
the initial logarithm by $r\ln(3/2)$, and the path stays
within a fixed power of $X$. Hence $V(x_{r+i})>V(x)$
for $0\le i\le a'm$. Take the last minimizing index $j$
on $[0,r]$. From $x_j$ strict survival holds for more
than the required number of steps in the sense that
$V(T^i x_j)>V(x_j)$ at every positive integer $i\le aL$.
At fixed $j$ the image determines $v$, losing a factor
at most $r+1$ in the count. Send $\delta$ to zero and
then $a'$ down to $a$. The individual deadline is shorter.
As $1-a\eta>0$, this also proves the limsup assertion.

## Upper count

For the common deadline $n=\lfloor aL\rfloor$, discard
$x\le X^{1/2}$. On the weak event all sites through $n$
are at least $x2^{-o(L)}$ since $T^ix\le2^ix$.
In the product for $x_n/x$ the factors $1+1/(3x_i)$
at odd departures therefore have product $1+o(1)$.
Thus $\theta J_n(x)\ge n-o(L)$, and the parity word
has weight at least $2^{-nH_2(p)-o(L)}$ under bias $p$.

Take $m=\lceil L\rceil$. At $a\le142/95$ and $n>m$,
(7) of the
[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_proof|proof of L14501]]
bounds the mass of cell zero by $2^{m-n+o(m)}$ with
all positions free and $x_0=1,K=0$. Divide by the
least word weight. At $n\le m$ use total mass at most
one and multiplicity $2^{m-n}$. This gives the upper
exponent, including the discarded starts. For individual
deadlines apply this argument on $[2^l,2^{l+1})$ at
$\lfloor al\rfloor$ and sum the geometric bounds. The
loss of a bounded number of steps makes no difference
to the final count estimate.

Finally let $a=44/25$ and $m=\lfloor L\rfloor$.
At time $\lfloor am\rfloor$ the same argument gives
an odd proportion at least $15773/25000<p$ for large $X$.
Apply Lemma 2 of the
[[theory/g2_divergence/L14648_late_first_descents_on_every_interval/_proof|proof of L14648]]
on two intervals of length $2^m$. Its exponent
$0.92183556099184$ is strictly below the stated one,
absorbing both the factor two and the discarded starts.
