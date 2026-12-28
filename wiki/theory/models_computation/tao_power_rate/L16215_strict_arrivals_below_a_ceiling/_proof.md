---
name: theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/_proof
desc: |
  Use the initial segment in T4 to start a descent. At each
  later block, an upper bound for the number of paths with
  a bad block follows from two interval counts.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/_proof

[[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/_index|..]]

***

For [[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/_index|L16215]]
use T4 in the paper, `eng_first_visit_supply` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
We use its
small-modulus corollary with $\epsilon=1/2$, whose condition
on the odd modulus after removal of $l$ initial bits with
$i$ ones is
$$
           3^i q\le2^{\delta_4 N_L},\qquad
           N_L=N-l+\theta i,
$$
for an absolute $\delta_4>0$. At $t=2$ we have
$T^2 x/x=(3x+1)/(4x)>3/4=2^{-2\gamma}$, proving sharpness.

## The first block

Choose $\eta>0$ so $\mu=1-(1/2+\eta)\theta>\lambda$ and a
large fixed integer $M$ satisfying
$$
 32/M<\gamma-\lambda,\qquad 1/M<\gamma/4,\qquad
                             \theta/M<\delta_4\gamma/4.
$$
Take successive blocks of $l=\lfloor H/M\rfloor$ parity bits
until fewer than $32l$ remain. For large $H$ there are at
most $M$ blocks. Take $K\ge2$ with $\ln3/(K-1)<2\eta$
and $b>0$ with $2\theta b<\mu-\lambda$. Use allowances
$d_j=bK^{j-M}l$ in block $j$ counting from one.
Call a block good if all its prefixes and suffixes of length
$r$ contain at most $(1/2+\eta)r+d_j$ ones. Its bad fraction
among all words of length $l$ is
$$
 \le2\sum_{r\ge1}e^{-2(\eta r+d_j)^2/r}\ll_\eta e^{-4\eta d_j}.
$$
This uses the binomial tail for fair bits, without assuming
any randomness of paths to the target.

In the first block prescribe a one followed by $R-1$ zeros
for large fixed $R$. Require at most $(1/2+\eta)r$ ones in
every prefix of length $r\ge R$. Given the prescription the
fraction failing this is at most $\sum_{r\ge R}e^{-2\eta^2 r}$
by the same binomial tail. Choose $R$ so this is below $1/4$.
Fewer than a further quarter fail $|2i-l|\le C\sqrt H$ on
the whole block for $C$ and then $H$ large. Discard the
bad first blocks as well, of vanishing conditional fraction.
There remain $\gg2^l$ words.

Each selects one class modulo $2^l$, automatically one modulo
four. Impose the desired class modulo $q$. Since $N/H\to\gamma$,
we have $2^l q\le2^{N/2}$, $N_L>\gamma H/2$, and
$\log_2(3^iq)\le\theta l+\rho_0H<\delta_4 N_L$ for $\rho_0$
small and $H$ large. Apply T4 with prefix length $l$ and sum,
increasing its central range constant if needed. This gives
$\gg\zeta2^N/(q\sqrt n)$ starts with the strict lower bound.

## The first failed block

Consider a failure first at block $j\ge2$. Fix the count $i$
on the preceding $t=(j-1)l$ bits. Write $z=T^t x$ and put
$$
 p=t-\theta i,\quad v=N-p,\quad D=\sum_{k<j}d_k<d_j/(K-1).
$$
The strict lower height and the affine formula give
$2^{(H-t)/16}y<z\le2^v y$, so $v>(H-t)/16\ge2l$.
The suffix offset at $z$ is below $\zeta$, since deleting
a prefix removes nonnegative terms from $y-2^{-N}x$.
Thus $z$ is in an interval of length $\zeta2^v$.
Each failed word restricts $z$ to one class modulo $2^l$.
Since $\zeta2^{v-l}\to\infty$ uniformly, there are at most
$O_\eta(\zeta2^v e^{-4\eta d_j})$ possible $z$.

For each such $z$, the prefix offset is $z-2^{-p}x$.
A one at distance $r$ from the end, counting the final
place as one, contributes $3^{i_r-1}2^{-r}$ where $i_r$
counts the ones in that suffix. Good blocks imply
$i_r\le(1/2+\eta)r+D$, even across block boundaries.
Thus the offset is $O(3^D)$ by geometric summation.
Since $p\ge\mu t-\theta D>0$ this gives $O(2^p3^D)$
possible $x$. Multiplying and summing over counts and
block positions bounds all failures by
$$
 \ll H\zeta2^N\sum_{j=2}^M e^{-2\eta d_j}
                  =o(\zeta2^N/(q\sqrt n)).
$$
Indeed $d_2/H$ tends to a positive constant, so we can
decrease $\rho_0$ to absorb the modulus.

## The two height inequalities

The terminal affine formula gives
$T^t x/x\le(4/3)2^{-t+\theta J_t(x)}$. At $t=2$ use the
exact ratio tending to $3/4<2^{-2\lambda}$ as $x\to\infty$.
Through $3\le t\le R$ the count is one. For $R\le t\le l$
it is at most $(1/2+\eta)t$, and from $l$ to the end of the
last tested block at most $(1/2+\eta)t+2bl$. This proves
the upper bound by $\mu-2\theta b>\lambda$, for $R$ and
then $H$ sufficiently large. In the final segment
$T^t x\le2^{H-t}y$ and $N/H\to\gamma>32/M+\lambda$.
The lower bound was retained from T4.

Take the class one modulo three and fix $\lambda=1/16$,
$c'=1$, and $\zeta=1/4$.

For the assertion under a ceiling take all the stated integer
$n$ and put $H=\lfloor u+\theta n\rfloor$. Then $|H-2n|\ll_B
\sqrt n$, $u-1<N\le u$, and $(y-1/4)2^N>3X/8$. The dates
$H$ are distinct and every arrival is a first visit. Summing
over $\asymp\sqrt u$ counts gives the result. The first image
is even, and all subsequent sites are below $x$.
