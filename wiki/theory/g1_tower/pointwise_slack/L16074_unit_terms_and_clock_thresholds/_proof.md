---
name: theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/_proof
desc: |
  Match the lowest remaining ternary digits with one power
  of two. For an ordered path choose the binary clock first,
  then divide out the entire ternary part of the difference.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/_proof

***

We prove [L16074](_index.md) by elementary congruences.
Only the comparisons use the proposed path inequalities,
and then as hypotheses. All logs are binary.

## 1. Powers of two

For $g\ge1$ the powers $2^a$ over any
$W=2\cdot3^{g-1}$ consecutive nonnegative exponents run
through all units modulo $3^g$. Indeed,
$v_3(4^{3^j}-1)=j+1$ by induction from $4-1=3$,
since cubing $1+3^{j+1}u$ with $3\nmid u$ increases
the valuation of the difference from one by exactly one.
Thus four has order $3^{g-1}$ and two has twice this
order since its reduction modulo three has order two.
There are exactly $W$ units.

## 2. An exact number of terms

Choose $g$ as in (a). Set $t=\lceil\log P\rceil$,
$R_0=\lceil\eta P/\theta\rceil$, and reserve two terms
by starting with $S=2^P-1-2^t$. While $b=v_3(S)<R_0$,
choose $1\le a\le W$ with
$$
 2^a\equiv S/3^b\pmod {3^g}
$$
and subtract $2^a3^b$ from $S$. The valuation rises
by at least $g$ at each subtraction. Each term removed
is less than $2^{W+\eta P}\le2^{(1+\eta)P/2}$.
At most $\lceil R_0/g\rceil\le P$ subtractions are needed.
Indeed, up to this many steps the total including the
reserved terms is at most
$$
 1+2P+P\,2^{(1+\eta)P/2}<2^P
$$
for large $P$. Thus the remainder stays positive and
the valuation argument applies at every step.

The final remainder is odd. Write it as $3^R m$ with
$3\nmid m$. Then $R\ge R_0$ and
$m<2^P/3^{R_0}\le2^{(1-\eta)P}$. Including the two reserved
terms gives at most the stated lower endpoint in (a).
Replace a power of two greater than one by two equal halves
repeatedly within the reserved $2^t$. This adds one term
per split and reaches $2^t\ge P$ terms from that summand
alone. Stop at the prescribed count. The reserved one
ensures primitivity. One sign occurs just once, so a
proper nonempty zero subsum or its complement would have
only terms of one sign, which is impossible.

By maximality of $g$, $\theta g=\log P+O_\eta(1)$.
Hence the lower endpoint is $(\eta+o(1))P/\log P$.
At $P=\lfloor cE\log E\rfloor$ this is
$(\eta c+o(1))E<E$ for all large $E$, and $P\ge E$.
Also, a test asserting finiteness up to a count $f(P)$
cannot include that lower endpoint for infinitely many $P$,
since (1) then gives infinitely many distinct relations.

## 3. Ordered paths

Start at $m_r=1$. Given $m_{i+1}$ prime to six, choose
$k\le K_i\le k+W-1$ by Section 1 so that
$2^{K_i}m_{i+1}\equiv1\bmod3^g$. Put
$$
 z=2^{K_i}m_{i+1}-1,\qquad D_i=v_3(z),\qquad m_i=z/3^{D_i}.
$$
Here $z$ is positive and odd, $D_i\ge g$, and $m_i$ is
prime to six. This works for exactly the requested number
of edges, with no restriction on $r$. Composition gives
$$
 2^N=3^{\sum_i D_i}m_0+
 \sum_{i=0}^{r-1}2^{\sum_{j<i} K_j}3^{\sum_{j>i}D_j}.
$$
Both exponent gaps between consecutive terms are positive
in the specified directions. Thus $N-\log m_0>\theta gr$,
and subtracting $\eta N\le\eta r(k+W-1)$ proves (2).
Dividing a putative bound $Ar+B$ by $r$ and letting
$r$ grow gives the slope restriction.

## 4. Thresholds and implications

Write a general edge as $2^{K_i}m_{i+1}=3^{D_i}m_i+C_i$,
with positive integer banks and tolls prime to six and
$C_i^{1000}\le2^{951 K_i}$. For a path of $r$ edges put
$$
 Q=N-\log m_0-\sum_i\log C_i-\tfrac1{100}(N+\log m_r).
$$
L8864 proposes $Q<\log(r+1)+B_0$ for all nonempty paths
with $D_i,K_i\ge h$ and $K_i\ge k_\star$ for some fixed
$h,k_\star\ge2$ and $B_0\ge0$.

On the paths above $Q$ is the left side of (2) for
$\eta=1/100$. At $(g,k)=(5,631),(6,465)$, respectively,
the right side has positive slope by
$$
 3^{500}>2^{792},\qquad 3^{600}>2^{950}.
$$
The first family satisfies all the hypotheses if $h\le5$
and $k_\star\le631$, the second if $h=6$ and
$k_\star\le465$. Linear growth contradicts the proposed
bound for every fixed $B_0$.

Now assume the inequality of L8864 at its specified constants.
For $D_i,K_i\ge\max(h,k_\star,50)$,
$\log(r+1)\le r\le N/50$, giving $Q\le N/50+B_0$ as in
L8843. At common cutoff $\max(h,k_\star)$ we have
$\log(r+1)\le\sum_i(1+\log(K_i+1))$, giving
[[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|L8833]]
even without its restriction on intermediate bank growth.
For $r=0$ both conclusions hold since
$Q=-(101/100)\log m_0\le0$.

Finally assume L8843 at $k_0,B_0$. Its inequality
$Q\le N/50+B_0$ holds in particular for all nonempty paths
at this cutoff with $N\ge\max(1,\log m_0)$. Since
$1/50<49/1000-\theta/100$ by $\theta<2$, this is the required
case of
[[theory/g1_tower/pointwise_slack/L8859_finite_small_source_supplier/_index|L8859]]
with no allowance for the sum of clock logarithms.
