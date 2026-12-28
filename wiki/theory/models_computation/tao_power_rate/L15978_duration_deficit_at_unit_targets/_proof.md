---
name: theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/_proof
desc: |
  Tight pairs cancel after an affine change of variable.
  A small loss on a long interval gives few remaining terms.
  Grouping nearby terms separates the valuations at two
  while keeping a large gain at three.
tags: []
sources: []
created: 2026-12-27T07:37:41Z
updated: 2026-12-27T07:37:41Z
---

# theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/_proof

***

For [[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/_index|L15978]]
we first use the duration potential. The same construction on
an interval will then give a fixed-dimensional argument by
the Subspace Theorem and a growing-dimensional one by L15388(A).

## 1. Changes of winner

Keep the notation of the statement. At each depth minimize
$x2^{-H_i(x)}$ afresh. By (1), (4), and (6) of the
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|proof of L14166]]
the unique winners satisfy
$$
 \Delta_i=h_{i+1}-h_i\le4,\qquad
 0<\beta_i=2^{\Delta_i}z_i-3z_{i+1}\le1,\qquad
 z_i\le 2^{h_i}y/3^i\le 2^{6+bi}y.                     \tag{1}
$$
In particular a change can have $\Delta_i<0$. For $i\ge1$
take the integer potential $\Phi_i$ of that proof in $[0,10]$.
Put $\Phi_0=12$. The initial bound $2h_1-5+\Phi_1\le12$
and the potential inequality give
$$
 \delta_i=5-2\Delta_i+\Phi_i-\Phi_{i+1}\ge0,\qquad
 s_n=\Phi_n+\sum_{i=0}^{n-1}\delta_i.                   \tag{2}
$$

On any nonempty interval of changes with loss
$E=\sum\delta_i$, start a group at the left end and before
each positive loss inside. There are at most $1+E$ groups.
Apart from its first step each group follows tight edges
of the state table. We recall why each group has at most
twelve steps outside a single block of direct pairs $(2,3)$,
which may be empty.

The tight edges in the section on forced gaps of L14166 are
$$
 XC,\ YX,\ BC,\ CB,\ CD,\ DE,\ EG,\ FB,\ FD,\ GJ,\ HC,\ JL,\ LF,\ LM.
$$
For $YX$ only the change $\Delta_i=3$ is tight.
The competitor retained on $LF$ blocks $FD,DE$ and both
tight exits after $FB,BC$, so a tight tail starting with
$LF$ has at most three edges. Remove it if present.
The remaining run has at most two edges before its first
$C$ and at most six after its last $C$, or at most six
in total if it avoids $C$. Between those visits the only
circuit repeats $CB,BC$. Counting the first step gives
$1+2+6+3=12$. On the circuit $\beta_i=1$ for both steps,
with changes two and three respectively.

## 2. The elementary bound

Put $w_i=23z_i-11>0$. Each direct pair has
$9z_{i+2}=32z_i-11$, so $k$ pairs starting at $i$ give
$$
 9^k w_{i+2k}=32^k w_i,\qquad 9^k\mid w_i.              \tag{3}
$$
For a group starting at $j$, the block starts by $j+12$.
By (1) and (3),
$$
 2k\theta\le\log_2 w_i<11+b(j+12)+Y .
$$
For an empty block the strict upper bound on $2k\theta$
holds as well. The next boundary $j'$ therefore satisfies
$$
 j'\le j+12+2k\le rj+(41+Y)/\theta,\qquad j'+B\le r(j+B)
$$
since $11+12(b+\theta)=41$. Starting at zero and using (2)
gives $n+B\le B r^{1+s_n}$, proving (a), also at $n=0$.

## 3. Small loss on one interval

Fix integers $K\ge100$, $j\ge K^3$ with $Y\le j/10$.
Suppose the loss $E$ on $[j,2j)$ is less than $K/24$.
We construct a vector admissible at scale $j$ for
[[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_index|L15388(A)]]
with $\eta=1/100$. The construction itself uses no scale count.

Write $D_t=h_{j+t}-h_j$ for $0\le t\le j$. By (2),
$$
 -5-E/2\le D_t-5t/2\le5 .
$$
For $0\le t<j$ put
$$
 B_t=3^t2^{-D_{t+1}}
       (11\cdot2^{\Delta_{j+t}}-23\beta_{j+t}-33).
$$
Substituting (1) gives
$$
 B_t=3^t(3w_{j+t+1}2^{-D_{t+1}}-w_{j+t}2^{-D_t}),
 \qquad
 w_j+\sum_{t<m}B_t=3^m2^{-D_m}w_{j+m}
 \quad(0\le m\le j).                                    \tag{4}
$$
Here the sum starts at zero. On a direct pair the two brackets
in the definition of $B_t$ are $-12$ and $32$. Their weighted
sum vanishes since $-12+3\cdot32/8=0$. Delete all complete
pairs in the blocks from Section 1. At most $12(E+1)$ terms
remain. Each satisfies
$$
 \nu_3 B_t\ge t,\qquad \nu_2 B_t\ge-5t/2-8,\qquad
 |B_t|\le 2^{11-bt+E/2}.                                 \tag{5}
$$
Indeed (4) bounds the binary denominator exponent by
$\max(0,D_t,D_{t+1})$, even at a decrease. The bracket has
absolute value at most $176$ by (1), giving the real bound.

Include $w_j$ at position zero, before any retained $B_0$.
There are at most $1+12(E+1)\le K$ entries. Join consecutive
positions when their distance is at most $j/(100K)$. The
resulting intervals $[l,r']$ have total width at most $j/100$.
For each take the sum $X$ of its entries, discarding zero sums.
The first sum is positive. It is either $w_j$ alone or the
prefix in (4) through its last retained term, since no deleted
pair can straddle that term. The total sum is positive by (4)
with $m=j$.

For each surviving sum, (1) and (5) give
$$
 \begin{aligned}
 \nu_3 X&\ge l,\qquad \nu_2 X\ge-5r'/2-8,\\
 \log_2|X|&\le -bl+E/2+16+\mathbf1_{l=0}(bj+Y).
 \end{aligned}                                           \tag{6}
$$
For the real bound sum the geometric series with ratio
$2^{-b}<3/4$ and use $w_j<2^{11+bj+Y}$ in the first interval.
As $X$ is dyadic, $|X|\ge2^{\nu_2 X}3^l$. Thus if $X'$ is
the next surviving sum and starts at $l'>r'$, then
$$
 \nu_2 X-\nu_2 X'\ge(5/2)(l'-r')-24-E/2>j/(100K).
$$
Indeed $l'-r'>j/(100K)$ and $j\ge K^3$.

## 4. The three places

Take $x$ to have coordinates $2^{3j}X$ in order. By (6)
these are integers. Every nonzero integer relation $u\cdot x=0$
requires $\|u\|_\infty\ge 2^{j/(100K)}$. Otherwise its last
nonzero summand has uniquely least valuation at two.

Use coordinate forms at infinity and two. At three replace
the first coordinate form by the sum, retaining a basis of
determinant one. The sum has valuation at least $j$ by (4).
Use $|p|_p=1/p$ and put $a(v,L)=-\log_2|L(x)|_v/j$ for
each form $L$ at its place $v$. All form values are nonzero
integers of absolute value at most $2^{6j}$ by (6) and the
bound of $K$ on the number of coordinates. Hence the weights
lie in $[-30,30]$.

In the sum of the weights multiplied by $j$, the scaling
$2^{3j}$ cancels between two and infinity. For an interval
other than the first, (6) contributes at least
$$
 \theta l-5r'/2-8+bl-E/2-16
 =-5(r'-l)/2-24-E/2 .
$$
The first interval has $l=0$ and contributes the same lower
bound plus $\theta j-bj-Y$ because of the sum at three.
Therefore
$$
 j\sum_{v,L}a(v,L)\ge
 (\theta-b)j-Y-\frac{5j}{200}-K(24+E/2)>j/8.             \tag{7}
$$
Here $\theta>3/2$ and $K(24+E/2)/j\le24/K^2+1/(48K)$.
This proves admissibility.

## 5. Fixed dimension and the limit

Suppose $R\to\infty$ along a sequence with $s_n\le C\ln R$
for some fixed $C$. Take the integer powers of twenty in
$$
 n/\sqrt R\le j\le n/2.                                 \tag{8}
$$
There are $(\ln R)/(2\ln20)+O(1)$ such powers. Their
intervals $[j,2j)$ are disjoint, so by (2) some interval
has bounded loss. Choose a fixed $K\ge100$ large enough for
$E<K/24$ on each selected interval. Since
$j\ge(1+Y)\sqrt R$, the other size hypotheses of Section 3
hold eventually.

Pass to a subsequence of constant dimension. Dimension one
is impossible since the product of the three absolute values
of a nonzero integer is at least one. In higher dimension
the bases of Section 4 are now fixed and (7) gives
$$
 \prod_{v,L}|L(x)|_v\le2^{-j/8}\le\|x\|_\infty^{-1/48}.
$$
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
puts these vectors in finitely many proper rational subspaces.
One contains infinitely many, giving a fixed nonzero integer
relation along a subsequence. This contradicts the lower
bound on its norm in Section 4 as $j\to\infty$.
This proves (b), since $\log_2 R=\log_2 n-O_y(1)$ at fixed
$y$. This proof supplies no effective threshold.

## 6. Growing dimension and the rate

Take all the powers in (8) and put
$$
 K=\left\lfloor c_0(\ln R/\ln\ln R)^{1/3}\right\rfloor
$$
for a sufficiently small absolute $c_0>0$. Uniformly for
large $R$ we have $K\ge100$, $j\ge K^3$, and $Y\le j/10$.
Start the grid in L15388(A) at the largest power in (8).
Since $K\to\infty$ and $\eta=1/100$ is fixed, at most
$C_2K^3\ln K$ of the selected scales are admissible.
Choose $C_2c_0^3<1/(8\ln20)$. Then fewer than half the
intervals can have loss below $K/24$. Summing the other
losses in (2) gives $s_n\gg K\ln R$, proving (c).
