---
name: theory/g0_cycles/L14603_unconditional_profile_exclusions/_proof
desc: |
  An ordinary source of either kind is a positive integer 3x+1 cycle
  with A<2K, hence nontrivial, so L2921 bounds its minimum by
  (2^18433/3)K^(17/3). The gap-free hypothesis puts that minimum at
  the root. That is the height premise of L2979 and L2972, which then
  exclude it.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:07:46Z
---

# theory/g0_cycles/L14603_unconditional_profile_exclusions/_proof

***

This is the proof of
[[theory/g0_cycles/L14603_unconditional_profile_exclusions/_index|L14603]].
It uses the statements of
[[theory/g0_cycles/L2979_three_component_profile_exclusion/_index|L2979]],
[[theory/g0_cycles/L2972_single_interval_profile_exclusion/_index|L2972]]
and the second assertion of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]].
Put $H(K)=(2^{18433}/3)K^{17/3}$, which increases with $K$.

## An ordinary source is a nontrivial cycle

Let $(K,A)$ and a profile $B$ be as in either clause, with exponents
$e_t=B_{t+1}-B_t\ge1$ summing to $A$. The closed unit source has root
label $x_0=C/D$, and the label after $t$ steps is the root label of
the $t$-th rotation of the exponent word. Suppose the source is
ordinary, so that every label is a positive integer. Each label is
odd, since its carry is odd and $D$ is odd. So the labels form a
positive integer cycle of the accelerated odd map
$x\mapsto(3x+1)/2^{v_2(3x+1)}$, with $K$ odd steps and exponent word
$e$.

The trivial cycle $\{1\}$ of that map has the single exponent $2$, so
any presentation of it with $K$ steps has $A=2K$. Here $A<2K$: in
clause (a) by hypothesis, and in clause (b) because $K=2$ is excluded
and $A=\lceil K\log_23\rceil\le2K-1$ for $K\ge3$, since
$3^K<2^{2K-1}$ there. For $K=2$, $A=4$, and the pair $(l,b)=(1,2)$
gives $0<2\ln2-\ln3<4\ln2-2\ln3$, against the hypothesis of clause
(b). So the cycle is nontrivial.

Let $K_0\le K$ be its primitive period. L2921 gives its minimum $m$,
which is the minimum label of the source, as
$m<H(K_0)\le H(K)$.

## The root is the minimum

L2979 and L2972 take the source rooted at its minimum. The gap-free
hypothesis puts the minimum at the root. In both clauses $B_0=0$,
since $0\notin I$, and $\Lambda>0$. For $1\le t<K$ put
$b_t=\lfloor At/K\rfloor$, so $B_t\le b_t$. If
$b_t\ln2-t\ln3\ge0$, then it is positive, since no positive power of
$2$ equals a positive power of $3$, and
$$
 b_t\ln2-t\ln3\le\tfrac{At}K\ln2-t\ln3=\tfrac tK\Lambda<\Lambda,
$$
so the pair $(j,b)=(t,b_t)$, or $(l,b)=(t,b_t)$ in clause (b),
breaks the gap-free hypothesis. Hence $2^{B_t}\le2^{b_t}<3^t$. The
label after $t$ steps is
$x_t=(3^tx_0+c_t)/2^{B_t}$ with $c_t>0$, which follows from
$2^{e_i}x_{i+1}=3x_i+1$ by induction, so
$x_t>3^tx_0/2^{B_t}>x_0$. This holds for the rational labels of
every source of the clauses, ordinary or not: the root label $x_0$
is the strict minimum $m$.

## The exclusion

In clause (a) the source satisfies every hypothesis of L2979, the
root at the minimum $m$ included by the previous section, and
$m<H(K)$; so L2979 says that it
is not ordinary. In clause (b) the same holds with L2972. Either way
the supposition fails, so the source is not ordinary, that is,
$D\nmid C$.

## Remarks

Below $K=262144$ for clause (a) and $K=65536$ for clause (b), the
cited claims need no height premise and L2921 is not used.

The gap-free hypothesis forces $A=\lceil K\log_23\rceil$ whenever
$K\ge2$: if $A$ were larger, then $\Lambda>\ln2>2\ln2-\ln3>0$, and
$(j,b)=(1,2)$ would break it. So clause (b) is the single-interval
case of clause (a) at $K\ge3$, once its counts are seen to be
coprime: a common factor $g>1$ of $K$ and $A$ would give $j=K/g<K$
and $b=A/g$ with $0<b\ln2-j\ln3=\Lambda/g<\Lambda$. It is kept as a
clause because it is the statement of L2972.

The evidence program finds the gap-free coprime pairs with $K\le29$,
namely $(A,K)=(5,3),(8,5),(27,17),(46,29)$, and at each checks
directly that no positive profile of at most three intervals has
$D\mid C$. Positive cycles of $3x-1$ have $D<0$ and are outside the
claim.
