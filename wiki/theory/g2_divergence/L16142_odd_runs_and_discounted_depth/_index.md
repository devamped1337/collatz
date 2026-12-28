---
name: theory/g2_divergence/L16142_odd_runs_and_discounted_depth
desc: |
  A bounded-below potential dropping by a fixed amount on
  large odd steps must detect each binary digit. Its ratio
  to log size has a forced gap near minus one. No linear
  combination of log size and a discounted maximum of future
  run lengths works even with a sublogarithmic error.
tags: []
sources: []
id: L16142
statement: |
  On positive integers let T halve even x and send odd x to
  (3x+1)/2. Put alpha=log2(3). Let u be real, bounded below
  and satisfy u(x)-u(Tx)>=c for all sufficiently large odd x,
  where c>0. No condition on even steps is imposed.
  (a) Put V(x)=u(x)/log2(x) for x>=2. For k>=2 let j=floor(k/2),
  x_k=2^k-1 and y_k=3^j 2^(k-j)-1. As k tends to infinity
  liminf V(x_k)>=c and liminf (V(x_k)-V(y_k))>=alpha c/(1+alpha).
  Hence u cannot be A(x)log2(x)+o(log x) with A having a finite
  limit at -1 in the 2-adic topology along the positive integers.
  (b) For every integer k>=0, each sign separately, and every
  real c'<c there are arbitrarily large positive integers z
  congruent to 2^k-1 mod 2^(k+1) with u(z +/- 2^k)-u(z)>c'.
  No such u can omit a fixed bit while using all other bits, or
  be Phi(log2 x) for uniformly continuous Phi on [0,infinity).
  (c) For real r>alpha-1 put
  D_r(x)=max_(i>=0) (v_2(T^i(x)+1)-ri). The maximum exists.
  There are no real lambda, mu with
  u(x)=lambda D_r(x)+mu log2(x)+o(log x).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16142_odd_runs_and_discounted_depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16142_odd_runs_and_discounted_depth/_proof|_proof]]: Follow a long odd run and then a path returned to a
residue class by changing each image by at most 2^k.
Two finite parity words force incompatible changes in
the discounted maximum during the first run.

[[theory/g2_divergence/L16142_odd_runs_and_discounted_depth/evidence/_index|evidence/]]: Check the odd runs, both choices of correction at every
tested bit, the two parity words and the resulting exact
discounted maxima. Use integer powers to bound the tail.

***

**A potential that is bounded below and drops uniformly on
large odd steps must see every bit of the start. Even the
maximum over all discounted future odd runs fails in any
linear combination with log size and a sublogarithmic error.**

## Statement

On the positive integers let $T$ halve even $x$ and send
odd $x$ to $(3x+1)/2$. Write $\alpha=\log_2 3$. Suppose
$u$ is real valued, bounded below, and for some $c>0$
$$
 u(x)-u(Tx)\ge c\qquad\text{for every sufficiently large odd }x.
 \tag{1}
$$
There is no constraint on even steps.

**(a) Separation near $-1$.** For $x\ge2$ put
$V(x)=u(x)/\log_2 x$. Take $k\ge2$ and let
$$
 j=\lfloor k/2\rfloor,\qquad x_k=2^k-1,\qquad
 y_k=3^j2^{k-j}-1.
$$
Then
$$
 \liminf_{k\to\infty}V(x_k)\ge c,\qquad
 \liminf_{k\to\infty}\big(V(x_k)-V(y_k)\big)
 \ge\frac{\alpha c}{1+\alpha}.
$$
In particular $u$ cannot equal $A(x)\log_2 x+o(\log x)$
if $A$ has a finite limit at $-1$ in the two-adic topology
along the positive integers. This includes every coefficient
depending on only finitely many low bits.

**(b) Jumps at each binary scale.** For every integer $k\ge0$,
each $\sigma\in\{-1,1\}$ and every real $c'<c$, there are
arbitrarily large positive integers $z$ with
$$
 z\equiv 2^k-1\pmod{2^{k+1}},\qquad
 u(z+\sigma 2^k)-u(z)>c'.
$$
The two signs may use different $z$. Thus $u$ cannot depend
only on $(x\bmod 2^k,\lfloor x/2^{k+1}\rfloor)$ for any
fixed $k$. Nor can $u(x)=\Phi(\log_2 x)$ for $\Phi$ uniformly
continuous on the nonnegative reals.

**(c) Discounted depth.** Let $v_2(m)$ be the exponent of two
in the positive integer $m$. For any real $r>\alpha-1$ the
maximum
$$
 D_r(x)=\max_{i\ge0}\big(v_2(T^i x+1)-ri\big)
$$
exists. For this $r$ there are no real $\lambda,\mu$ such that
$$
 u(x)=\lambda D_r(x)+\mu\log_2 x+o(\log x).
$$

## What it says

Let $E_t(x)$ count the even sites among the first $t$
departures. A uniform lower bound
$E_t(x)\ge ct-B(1+\log_2 x)$ for every $t\ge0$, $x\ge1$
would give a nonnegative potential of at most logarithmic
growth satisfying
$$
 u(x)-u(Tx)\ge c-\mathbf 1_{\{x\text{ even}\}}.
$$
Indeed take the supremum of $ct-E_t(x)$ over integers $t\ge0$.
The term at zero is zero and the supremum over $t\ge1$ gives
the inequality by splitting off the first step. Conversely,
summing this inequality with those growth bounds gives the
lower bound on $E_t$. The three restrictions apply already
to the odd part of this requirement.

## What it does not give

Condition (1) alone holds for $u(x)=c\,v_2(x+1)$, since
$Tx+1=3(x+1)/2$ for odd $x$. Its increases on even steps are
unbounded. The theorem leaves the uniform lower bound on
$E_t$ open and does not exclude descent measured only across
longer windows.

## What was on file and what is new

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535]]
records the linear lower bound on even counts among its open
equivalent statements.
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]]
uses the same runs of trailing ones against finite residue
tables for powers of size at odd returns. Here (a) gives a
gap for the normalized potential, and (b) allows the use of
every digit except one.

For $r=2/3$ the depth called $D3$ in
[[theory/wall/wallb/d1/L194_ra1_admission_bar/_index|L194]]
equals $3D_{2/3}$. That card studies changes across windows
for a particular potential. L7759 treats time-dependent finite
weighted sums of valuations in a different step inequality.
Part (c) uses the maximum over the entire future and all
$r>\alpha-1$, with either sign of the coefficients and any
sublogarithmic error.

## Standing

Proved at tier 0. A working argument and a separate reader's
report concerned the three obstructions for potentials with
conditions at both parities. The GPT-6 card author read both
texts and derived the claims using only (1) and a lower bound.
The source reader's model and independence from the source
author are unspecified. The source reading does not verify
this card.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** None. The [proof](_proof.md) includes
the finite parity construction. Other claims give context.

## How to verify

Check the two log denominators in Section 1, both corrections
in Section 2, and the opposite differences of $D_r$ over two
odd runs in Section 3. The [[theory/g2_divergence/L16142_odd_runs_and_discounted_depth/evidence/_index|integer checks]]
test the runs and compute the maxima with a bound on the
remaining tail.

## Roadmap

The linear lower bound on even counts would require a
potential outside the classes excluded here.
