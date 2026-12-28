---
name: theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/occupation
desc: |
  The fair affine walk has bounded expected visits to a
  short initial interval over four times the depth. Pairing
  the bits gives small Fourier coefficients after the first
  few steps, assuming the two-adic logarithm bound.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/occupation

***

This page proves the estimate used in
[the short interval correction](corrections.md).
Let $P$ be the fair affine operator there, $N=n+1$, $Q=3^n$,
and $I=[1,4Q/N]$ in least positive representatives. Assuming
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent Theorem 3]]
in the rational two-adic case,
$$
             \sup_v\sum_{k=0}^{4n}P^k{\bf1}_I(v)\ll1.            \tag{12}
$$
For $k<n^{1/3}$ the wrap count in Section 3 of the correction
proof gives $P^k{\bf1}_I\ll(k+1)(2^{-k}+1/N)$. At each odd
count there are $O(1+2^k/N)$ wraps. This sums to $O(1)$.

## 1. A finite set of frequencies

Assume $n$ large. For $k\ge n^{1/3}$ and integers
$1\le h\le N$ we prove
$$
       \left|\mathbb E_v\exp(2\pi i h X_k/Q)\right|\ll N^{-2},    \tag{13}
$$
with $X_k$ the walk endpoint. This will suffice. Indeed for
$J=\lfloor N/16\rfloor$ use
$$
         F_J(u)=J^{-1}\left|\sum_{j=0}^{J-1}
                                 \exp(2\pi iju)\right|^2 .
$$
At $|u|\le2/N$ the real part of the inner sum is at least
$J/2$. All Fourier coefficients of $F_J$ lie in $[0,1]$
and its constant coefficient is one. Applying (13) to
$F_J(X_k/Q-2/N)$ bounds its expectation by $1+O(J/N^2)$,
so the visit probability is $O(1/N)$. This proves (12).

## 2. Pairs of bits

Group the fair bits into consecutive pairs from the final
date backwards. Number the pairs $i=0,1,\ldots$ in this order.
Let $B_i$ be the number of ones in pair $i$,
$s_i=\sum_{j<i}B_j$, and
$$
         u_i=[h3^{s_i}4^{-i-1}]_{Q,\mathrm{centered}},
         \qquad A_i=u_i/Q.
$$
The brackets give the unique representative in $(-Q/2,Q/2)$.
Condition on the pair counts and any leftover bit. In a mixed
pair the two orders have the same slope and their offsets
differ by $1/4$. The subsequent pairs multiply the difference
by $3^{s_i}/4^i$. Given the counts, the endpoint is an affine
sum of independent order choices. The absolute conditional
Fourier coefficient in (13) therefore equals
$$
                        Z=\prod_{i:B_i=1}|\cos(\pi A_i)|.
$$
This is the pair calculation of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, Section 1]]
applied here in the finite residue group.

Call $i$ separated when $|A_i|>\eta=1/100$. This is known
before revealing $B_i$. If $W$ counts separated positions
then for $a=(1+\cos(\pi\eta))/2<1$,
$$
                          \mathbb E(Z a^{-W})\le1
$$
by successive conditioning, since the chance of a mixed pair
is $1/2$. We show that $W\gg\ln^2 n/\ln\ln n$ outside
probability $O(\exp(-c\ln^2 n/\ln\ln n))$. Splitting according
to that event gives (13).

## 3. Controlling a long run of small phases

Use only indices $n^{1/9}\le i\le n^{2/9}$. They are available
for every $k$ under consideration. Write $q'=3^{n-s_i}$ and
$w_i=u_i/3^{s_i}$. This is a nonzero integer because
$1\le h<q'$ for large $n$. For some nonzero integer $c$,
$$
               4^{i+1} w_i=h+cq',\qquad |c|\ll 4^{i+1}.
$$
Here $h<4^{i+1}$ excludes $c=0$. We have uniformly
$$
                     R_i=v_2(w_i)\ll i(\ln n)^2 .                \tag{14}
$$
For $v_2(h)\ne v_2(c)$ take the lesser valuation. Otherwise
$-h/c$ is a rational two-adic unit of logarithmic height
$O(i)$. When multiplicatively independent of $3$, apply the
cited Theorem 3 to $3,-h/c$ with exponents $n-s_i,1$.
The prime is two, the field and principal-unit parameters
are $D=g=1$, and we may use logarithmic height parameters
$\ln3$ and $\max(\ln2,\ln\max(h,|c|))$. The logarithmic
bracket is $O(\ln n)$. This bounds $v_2(q'+h/c)$ as in (14),
and $v_2(c)=O(i)$. In the dependent case $-h/c=\pm3^b$
for some integer $b=O(i)$ in absolute value, by rational
prime factorization. The exponent $n-s_i-b$ is positive.
For every integer $d\ge1$, $v_2(3^d\pm1)=O(\ln(2d))$
by repeated difference of squares, which suffices here.

Use consecutive complete blocks $[t,t')$ starting at
$t=\lceil n^{1/9}\rceil$, with $t'=\lceil t(\ln n)^4\rceil$
and ending before $n^{2/9}$. There are $\gg\ln n/\ln\ln n$
blocks. In $[t,2t]$ stop at the first $i$ with $R_i\ge\sqrt t$.
If there is no stop, each run of consecutive unseparated
indices there has length at most $1+\sqrt t/2$. In fact
$$
                        4u_{i+1}=3^{B_i}u_i
$$
for consecutive unseparated positions, since the congruence
has difference of absolute value at most $13\eta Q<Q$.
Thus a run loses two in valuation at each step. In this case
there are $\gg\sqrt t$ separated positions.

## 4. Fresh bits after the stop

At a stop condition on just the counts before $i$. Write
$R_i=2l+\delta$, $\delta\in\{0,1\}$, $w=w_i/2^{R_i}$ odd,
and $S=\lfloor(\log_2 n)/3000\rfloor$.
Then $i+l+S<t'$ by (14), and $2^{2S}\le\sqrt l$ for large
$n$. The count $Z_0=s_{i+l}-s_i$ has distribution
$\operatorname{Bin}(2l,1/2)$. Fix independently the next
$S$ pair counts and let $q_s=s_{i+l+s}-s_{i+l}$. For
$3\le s\le S$ and $d=2s-\delta$, modular division gives
$$
 A_{i+l+s}\equiv
     \frac{w3^{Z_0+q_s}}{2^d q'}
     -\frac{w3^{Z_0+q_s}(q')^{-1}}{2^d}\pmod1,
$$
where $(q')^{-1}$ is taken modulo $2^d$. Indeed the integer
numerator after division modulo $q'$ solves
$2^d v\equiv w3^{Z_0+q_s}\pmod{q'}$.
Outside probability $O(e^{-c_1 l})$ we have $Z_0\le11l/10$.
The first fraction is then exponentially small in $l$, since
$|w|\le q'2^{-R_i}$, $q_s\le2S$, and $3^{11}<4^{10}$.

Modulo $2^{2S}$ the law of $Z_0$ is at most an absolute
constant times uniform. Indeed a unimodal law with peak $p$
assigns any class modulo $b$ mass at most $1/b+2p$ by summing
its variation on successive blocks of size $b$. Here the
binomial peak is $O(l^{-1/2})$.

Under a uniform exponent modulo $2^{2S}$, $3^{Z_0}$ is
uniform on its subgroup modulo $2^d$. Its order is
$2^{d-2}$ for $d\ge3$ since $v_2(3^{2^j}-1)=j+2$ for $j\ge1$.
Given its value modulo $2^{d-2}$, there are four equally
likely lifts at each of the tested $d\ge5$. The specified odd
multiplier in the second fraction preserves the four equal
spacings. At most one choice puts the second fraction within
$2\eta$ of an integer. All earlier tests of that fraction
depend only on the lower bits. If $J'$ counts these near
hits, iteration gives $\mathbb E\,2^{J'}\le(5/4)^{S-2}$.
Fewer than $S/4$ separated positions would require at least
$3S/4-2$ near hits, outside the exceptional binomial event.
Restoring the comparison with the binomial law gives
probability $O(e^{-c_2 S})$ for this failure.

Thus conditional on entering any block, except with
probability $O(n^{-c_3})$, it adds at least $c_4\ln n$
separated indices for some absolute $c_3,c_4>0$. The stop
was decided before the fresh bits. Multiplying conditional
bounds for any specified half of the blocks and summing over
such subsets gives the asserted tail for $W$.
