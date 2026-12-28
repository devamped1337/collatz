---
name: theory/g2_divergence/gf/L15478_centered_meromorphic_radii/interpolation
desc: |
  A small finite window gives a recurrence up to an error of
  the same size. Its dominant terms interpolate on progressions.
  A polynomial clears the poles of a larger centered disc.
tags: []
sources: []
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T22:18:25Z
---

# theory/g2_divergence/gf/L15478_centered_meromorphic_radii/interpolation

***

These facts enter the [state series proof](_proof.md) and the
[proof for powers of a fixed base](prefixes.md). Fix a prime $p$ and
use the complete algebraically closed field $\mathbb C_p$, with
$|p|_p=1/p$. Write $S$ for the forward shift on sequences indexed
from zero.

## 1. Clearing a denominator

On a closed disc about zero of radius in the value group, rescale to
radius one. Series converging there have coefficients tending to zero.
Use their supremum norm. This algebra is complete since a uniform
limit of coefficient sequences tending to zero also tends to zero.
Multiplication is submultiplicative in this norm by the strong triangle
inequality.

Divide a nonzero series by the last coefficient of maximal norm.
The result is $D+E$, where $D$ is a monic polynomial of degree $d$
with coefficients of norm at most one and $\|E\|<1$. Polynomial
division by $D$ gives quotient and remainder of norm at most the
dividend norm, by successive subtraction of shifted multiples. Both
operations extend by continuity to the complete algebra since the
polynomials are dense.

Divide $z^d$ by $D$. The quotient is 1. Replacing $D$ by $D+E$
leaves an error $-E$. Divide that error by $D$ and again use the
quotient with $D+E$. Each new error has norm at most $\|E\|$ times
the previous one. Summing gives
$$
 z^d=Q(D+E)+R,\qquad \deg R<d,\qquad \|Q-1\|<1.
$$
The geometric series in $1-Q$ inverts $Q$. Thus the original series
is a monic polynomial times an invertible series. In particular it
has finitely many zeros in this disc.

If a germ $V$ of radius $R_0$ extends as a quotient of power series
to a larger centered disc, restrict the quotient to a closed disc of
intermediate radius in the value group. Such radii exist because
$p^{\mathbb Q}$ is dense in the positive reals. The factorization
of the denominator gives a nonzero polynomial $Q_0$ with $Q_0V$
converging farther than $R_0$. Conversely any such polynomial gives
a quotient extension. For $V=\sum v_n z^n$ and $d=\deg Q_0$,
$$
 [z^{n+d}]Q_0V=(P(S)v)_n,\qquad P(z)=z^d Q_0(1/z).
$$
Consequently a quotient extension gives a nonzero window whose
coefficients have exponential growth rate strictly below $1/R_0$.

## 2. Solving the window equation

Suppose $L=\limsup |v_n|_p^{1/n}$ is positive and finite.
Let $P$ be a nonzero polynomial and $b=P(S)v$. We use either of
two smallness hypotheses.

- If $L=1$, $\limsup |v_n|_p>0$, and $|b_n|_p=o(n^{-A})$ for
  some $A>0$, the error below has norm $o(n^{-A})$.
- If $\limsup |b_n|_p^{1/n}<L$, the error has norm $O(r^n)$ for
  some $0<r<L$.

In either case there are distinct $\lambda_i$ of norm $L$ and
nonzero polynomials $Q_i$ such that
$$
 v_n=\sum_{i=1}^m Q_i(n)\lambda_i^n+e_n,\qquad m\ge1. \tag{1}
$$

First solve $P(S)e=b$ with the stated error bound. Factor $P$ and
divide out the leading scalar. For a single factor $S-\lambda$ in
the first case, use
$$
 e_n=\sum_{0\le j<n}\lambda^{n-1-j}b_j
 \quad (|\lambda|_p<1),\qquad
 e_n=-\sum_{j\ge0}\lambda^{-1-j}b_{n+j}
 \quad (|\lambda|_p\ge1).
$$
Here $\lambda^0=1$ also for the zero root. The first sum has the
required bound by splitting at $n/2$. In the second, the terms tend
to zero, and the bound follows by taking the supremum over the tail.
For the exponential hypothesis choose $r$ strictly between the two
growth rates, avoiding all root norms. The same formulas with the
split at $r$ preserve $O(r^n)$ by geometric comparison. Applying
these inverses in succession solves the original equation.

Now $v-e$ satisfies a homogeneous recurrence. A zero root of
multiplicity $j$ affects only the first $j$ terms. Each nonzero
root $\lambda$ contributes $\lambda^n$ times a polynomial in $n$
of degree below its multiplicity, by taking powers of the companion
matrix in Jordan form. For a constant $P$ the homogeneous solution
is zero. No root of norm above $L$ contributes. Indeed, applying
the other root factors with their multiplicities to the tail
preserves its growth bound and isolates that root with a nonzero
polynomial factor. Further copies of $S-\lambda$ lower the degree
to zero, giving growth $|\lambda|_p>L$. A fixed polynomial in $n$
is bounded on the nonnegative integers in the $p$-adic norm.
Thus all roots of norm below $L$ can be absorbed into the error,
increasing $r$ a little if needed. If no root of norm $L$
contributed, in the first case $|v_n|_p$ would tend to zero,
and in the second its exponential growth rate would be less
than $L$. Both contradict the respective hypotheses. This proves (1).

## 3. Interpolation and small values

Divide the sum in (1) by $\lambda_1^n$ so that the new bases are
units. When $L=1$ we may work with the original sum instead. For
any of these finite sets of unit bases $u_i$, take a common $h$
such that
$$
 |u_i^h-1|_p<p^{-1/(p-1)}.
$$
Indeed, nonzero residues belong to finite fields. First kill their
orders. Then repeated $p$th powers approach one, since on writing
$1+w$ with $|w|_p<1$ the next error has norm at most
$\max(p^{-1},|w|_p^{p-1})|w|_p$.

On each class $n=ht+r$, $0\le r<h$, replace $u_i^n$ by
$$
 u_i^r\sum_{j\ge0}\binom{t}{j}(u_i^h-1)^j .
$$
This series in $t$ converges in the coefficient norm of §1 since
$v_p(j!)=\sum_{i\ge1}\lfloor j/p^i\rfloor\le j/(p-1)$.
It agrees at all nonnegative integers $t$ by the binomial theorem.
So the sum interpolates on each class to a power series on the closed
unit disc.

If such a series tends to zero on a set of nonnegative integer
arguments of positive upper density, it is identically zero. Otherwise
it has finitely many zeros in $\mathbb Z_p$ by §1. Outside fixed
neighborhoods of these zeros its norm is bounded below by compactness.
Balls of radius $p^{-j}$ in $\mathbb Z_p$ occupy single classes
modulo $p^j$. All sufficiently late arguments of the set would lie
in finitely many such classes, one per zero, for arbitrarily large
$j$, contradicting positive upper density.

## 4. Separation of powers

For fixed rational $s>0$, $s\ne1$, and integers $d\ge1$,
$$
 \frac{|s^d-1|_p}{\max(1,|s|_p^d)}\gg_{s,p}\frac1d. \tag{2}
$$
For a nonunit the fraction is one. For a unit take $f$ the order
of $s$ modulo $p$, using modulo 4 when $p=2$. If $f\nmid d$, the
numerator is at least $1/2$. Otherwise
$$
 v_p(s^d-1)=v_p(s^f-1)+v_p(d/f).
$$
Indeed, for $w=s^f-1$ of valuation at least one, at least two at
$p=2$, the first nonconstant term of $(1+w)^p$ strictly dominates
the higher terms and adds one to the valuation. A power prime to
$p$ preserves the valuation by the same expansion. This proves (2).
