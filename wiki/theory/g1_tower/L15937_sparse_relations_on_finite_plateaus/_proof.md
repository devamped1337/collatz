---
name: theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/_proof
desc: |
  At each modulus the earliest endpoint leaves one free
  letter. Sum the resulting bounds over windows and supports
  before completing the whole parity word to a power of two.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/_proof

***

Use the notation of
[[theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/_index|L15937]].
We choose the letters of each plateau before specifying
the initial integer.

## 1. Successive powers of the modulus

Put $D=3^d$, $A=2^{d+g}$ and $C=D-2^d$. An odd step
multiplies the site plus one by $3/2$. Following the
$d$ odd steps by $g+b_i$ halvings gives
$$
                 A2^{b_i}y_{i+1}=Dy_i+C.
$$
For $i\ge K$ let $L_i(t)=\sum_{\ell=1}^t b_{i-\ell}$.
Iterating $K$ times gives
$$
 \begin{aligned}
 A^K y_i&=D^K2^{-L_i(K)}y_{i-K}+G_i,\\
 G_i&=C\sum_{r=0}^{K-1}D^r A^{K-1-r}2^{-L_i(r+1)}.
 \end{aligned}                                                 \tag{3}
$$
All denominators are units at three. Hence testing
(2) is equivalent to testing the $G_i$ in place of
the sites, independently of the incoming values.

Fix the indices and weights. Draw all letters $b_i$
independently with both values equally likely. Let
$E_r$ mean that $\sum_j w_j G_{i_j}$ vanishes modulo
$D^r$, so $E_0$ is certain. At $0\le r<K$ condition on
all bits strictly to the right of $t=i_1-1-r\ge0$.
The event $E_r$ is determined since terms at lower
indices than $r$ in (3) use only those bits. At index
$r$ the endpoints after the first use positions at
least $i_2-1-r>t$ if any such endpoints exist. Higher
terms vanish modulo $D^{r+1}$.

Thus changing $b_t$ from zero to one changes the sum
modulo $D^{r+1}$ by
$$
          -D^r w_1 C A^{K-1-r}2^{-L_{i_1}(r)-1}.
$$
This is nonzero, even when $3\mid w_1$, since
$0<|w_1|<D$ and $C,A$ are units at three. On $E_r$
at most one value of the fresh bit permits $E_{r+1}$.
Hence $\Pr(E_{r+1})\le\Pr(E_r)/2$ and
$\Pr(E_K)\le2^{-K}$.

The factor $2^{-K}$ is attained by weights $w,-w$
on any two distinct endpoints, $0<|w|<D$. Equal
windows suffice by (3). For endpoints $i<j$, equality
of their windows has probability $2^{-K}$ even with
overlap. Read from right to left and require each bit
from $i-1$ down to $i-K$ to equal the already known
bit $j-i$ places later. The upper bound just proved
then gives equality.

## 2. Simultaneous tests

For each $K,p$ take only the largest $H< D$ allowed by
(1), omitting the pair if none exists. Every smaller
test at this pair is included. There are at most
$\binom{M-K+1}{p}(2H)^p$ choices of indices and weights.
By (1) the probability of a failure at the pair is
at most $(K+1)^{-3}$. Since $2^p\le2^K$, the chance of
any failure on the plateau is at most
$$
          \sum_{K=1}^M\frac K{(K+1)^3}
          <\sum_{K=1}^M\frac1{K(K+1)}<1 .
$$
Choose a successful word at each depth through $v$.
Concatenate their departure bits and append $1^{v+1}0$
to prescribe the final exit. The finite word has a one.
By [[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582(iii)]]
arbitrarily large positive starts realize this word
and land at a power of two at its end. Each reaches
one by halving. Equation (3) preserves every selected
test on every such realization.

## 3. Support size

Write $\log$ for $\log_2$. For fixed $H$ take $\beta=0$.
In the growing case take $H=\lfloor d^\beta\rfloor$.
In both cases $H<D$ eventually and
$\log(2H)=\beta\log d+O(1)$. Put $K=\lceil4M/d\rceil$
and $s=\lfloor cK/((1+\beta)\log d)\rfloor$.
Eventually $1\le s\le M/2$ and $s\le M-K+1$. For
$p\le s$ bound the binomial coefficient by
$\binom M s\le(eM/s)^s$, the latter by taking the
term of order $s$ in $(1+s/M)^M\le e^s$. Since
$M/s\sim(1+\beta)d\log d/(4c)$, the binary log of
the left side of (1) is at most
$$
 3\log(K+1)+s\big((1+\beta)\log d+\log\log d+O(1)\big)
                    =(c+o(1))K.
$$
This proves (1) in the asserted ranges.
