---
name: theory/g2_divergence/gf/L15478_centered_meromorphic_radii/prefixes
desc: |
  Powers with increasing exponents of bounded average increment
  have exact centered meromorphic radii when the increments
  fail to be eventually periodic. Zero increments are allowed.
tags: []
sources: []
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/gf/L15478_centered_meromorphic_radii/prefixes

***

This proves the general prefix assertion of [L15478](_index.md).
The finite-prime argument uses [interpolation](interpolation.md).
The complex argument uses the transfer lemma in the paper.

## 1. The radii

Let $q\ge2$ be an integer and let $H_n$ be nondecreasing nonnegative
integers with $H_n=O(n)$. Suppose $g_n=H_{n+1}-H_n$ is not eventually
periodic. Put
$$
 l=\liminf H_n/n,\qquad u=\limsup H_n/n,\qquad
 A_q(z)=\sum_{n\ge0}q^{H_n}z^n.
$$
Taking $n$th roots gives radii $q^{-u}$ over $\mathbb C$ and
$|q|_p^{-l}$ over $\mathbb C_p$.

Over $\mathbb C$, replace $z$ by $q^{-u}z$ to obtain radius one.
The successive coefficient ratios are $q^{g_n}/q^u$. Apply the
transfer lemma, `lem_boundary_transfer` in
`paper/parts/p05_non_reaching_orbits/natural_boundaries.tex`,
with $k_0=q$, $\alpha=q^u$, $\tau=1$, and $m_n=g_n$. The coefficients
are positive. The ratios are exact and every block with product one
has equal endpoint coefficients. Continuation through any arc would
force the increments eventually periodic. Thus the convergence circle
is a natural boundary. A larger centered meromorphic disc would allow
continuation through an arc avoiding poles.

## 2. What a larger finite-prime disc would imply

Fix $p$ and put $d_n=q^{H_n}$ and $L=|q|_p^l$. If $A_q$ extends
meromorphically to a larger centered disc, §§1–2 of
[the window argument](interpolation.md) give
$$
 d_n=\sum_i Q_i(n)\lambda_i^n+O_p(r^n),\qquad
 |\lambda_i|_p=L,\qquad 0<r<L,
$$
where $O_p$ bounds the $p$-adic norm. In particular a dominant root
exists even when it was not known in advance whether $L$ belongs to
the value group. Use the progressions of §3 there.

## 3. Primes dividing the base

Let $p\mid q$. Divide by $\lambda_1^n$ and denote the resulting
coefficients by $w_n$. They differ by $O_p((r/L)^n)$ from a sum
$U(n)$ interpolating on classes modulo $h$. Some $U(n)$ is nonzero,
or the coefficient growth rate would be less than $L$. By continuity
on that class, its norm is a fixed positive number on a progression
of step $s=hp^j$. The same is true for $|w_n|_p$ on its tail.

For every large $n$, take the next index $n+i$ of this progression,
with $0\le i<s$. Since $H_n\le H_{n+i}$,
$$
 |w_n|_p\ge L^i |w_{n+i}|_p .
$$
Hence $|w_n|_p$ has a uniform positive lower bound on the entire tail.
By uniform continuity of the finitely many interpolants on $\mathbb Z_p$,
take $t=hp^k$ with $k$ large enough that $|U(n+t)-U(n)|_p$ is always
below that bound. Then $|w_{n+t}|_p=|w_n|_p$ for all large $n$.
It follows that
$$
 |q|_p^{H_{n+t}-H_n}=L^t.
$$
Since $|q|_p<1$, the exponent is constant. Thus $g_{n+t}=g_n$
eventually, a contradiction.

## 4. The remaining primes

Here $L=1$. Interpolate the unnormalized sum at $n$ and $n+1$ by
$U(t)$ and $V(t)$ on each class $n=ht+j$. At $j=h-1$ use the
interpolant for class zero evaluated at $t+1$ for $V$. On the given
class some fixed value $b$ of $g_n$ occurs for a set of parameters
$t$ of positive upper density. Indeed, the mean of the nonnegative
$g_{ht+j}$ is bounded since $H_n=O(n)$ and $h$ is fixed. At least
half the indices have increment below a fixed bound in each sufficiently
long initial interval.

Then $V- q^b U$ tends to zero on this set. By §3 of
[the interpolation argument](interpolation.md) it vanishes identically.
Since $|d_n|_p=1$, on the whole class
$$
 |q^{g_n}-q^b|_p=|d_{n+1}-q^b d_n|_p\ll r^n.
$$
For $g_n\ne b$ the left side is at least a positive constant times
$1/|g_n-b|$ by (2) there. Now $g_n=O(n)$, which excludes all late
exceptions. On each of the finitely many classes the gap is eventually
constant. This is again a contradiction.
