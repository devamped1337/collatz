---
name: theory/g0_cycles/L15414_fractions_at_two_moduli/_proof
desc: |
  Summation over signed numerators produces a divisor sum for
  each Fourier frequency. Parseval in the two residue systems
  gives part (a). Two separate second moments give (b) and (c).
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15414_fractions_at_two_moduli/_proof

***

Use the notation of [[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414]].
The proof of (a) below is elementary. The [determinant
calculation](determinant.md) proves (b) under W, and the
[projective calculation](projective.md) proves (c) under H.

## Summation over the numerator

Let $z$ be the left endpoint. Take a fixed smooth nonnegative
function $W_0$ supported on $[-1,2]$, at least one on $[0,1]$.
Weight each fraction $x$ by $W_0((x-z)/U)$. For $L=PQ$,
write $F$ for the product of the two indicators on residues
modulo $L$. Use normalized finite Fourier coefficients with
negative sign, so by the Chinese remainder theorem
$$
 F(y)=\sum_{h\bmod L}\widehat F(h)e(hy/L),\qquad
 \widehat F(h)=\widehat{1_A}(h\bar Q)
               \widehat{1_B}(h\bar P).
$$
The inverses use moduli $P$ and $Q$ respectively. A trivial
coordinate contributes just its mean. For a real function put
$\widehat W_0(u)=\int W_0(y)e(-uy)\,dy$.

We use the smooth summation formula
$$
 \sum_{m\in\mathbb Z} w(m)e(\alpha m)
        =\sum_{\ell\in\mathbb Z}\widehat w(\ell-\alpha).
$$
Indeed the periodization of $w(y)e(\alpha y)$ has the indicated
coefficients. For smooth compactly supported $w$ they decay faster
than any power by integration by parts, so evaluation at zero
gives the formula. The same argument works in two variables.

For fixed $d$ insert $\sum_{e\mid(n,d)}\mu(e)$ to count reduced
fractions. Write $d=er$ and $n=em$. The fraction $m/r$ has
residue $m\bar r\bmod L$ even when the pair is unreduced. At mode
$h$ summation in $m$ gives
$$
 \sum_{\ell\in\mathbb Z}rU\widehat W_0(bU/L)e(-bz/L),\qquad
 b=r(\ell L-h\bar r).
$$
As $h\bmod L$ and $\ell$ vary, $b$ runs once over all multiples
of $r$. Indeed $b\equiv-h\bmod L$ determines $h$, then $\ell$
is unique. Thus the weighted count is
$$
 U\sum_{b\in\mathbb Z}
 \widehat F(-b)\widehat W_0(bU/L)e(-bz/L)
 \sum_{\substack{D\le d<2D\\(d,6)=1}}
 \sum_{r\mid(d,b)} r\mu(d/r).
$$

## The nonconstant frequencies

The coefficient at $b=0$ uses $\widehat F(0)=Z/L$
and $\sum_{r\mid d}r\mu(d/r)=\varphi(d)$, giving
$O(D^2UZ/L)$. For $b\ne0$ the last two sums together have
absolute value at most
$$
 \sum_{\substack{r\mid b\\r<2D}} r(1+D/r)\ll D\tau(|b|).
$$
We use $\tau(n)\ll_\varepsilon n^\varepsilon$ throughout.
For primes $p$ with $p^\varepsilon\ge2$, $k+1\le p^{k\varepsilon}$
for every $k\ge0$. For each of the remaining finitely many
primes the ratios are bounded, proving the estimate by
multiplication.

By Cauchy–Schwarz on the two Fourier coefficients, periodicity,
and Parseval,
$$
 \sum_{0<|b|\le Y}|\widehat F(-b)|
 \ll \sqrt{\frac ZL(1+Y/P)(1+Y/Q)}.
$$
Indeed one period of squared coefficients of the first factor
sums to $|A|/P$, and the second gives $|B|/Q$. Start with
$Y=\max(1,L/U)$, then sum over dyadic annuli beyond it.
The displayed bound grows at most linearly in the scale factor.
Decay of order greater than $2+\varepsilon$ absorbs this and the
divisor loss. For $U\le L$ use
$$
 \frac{U^2}L(1+Y/P)(1+Y/Q)=(1+U/P)(1+U/Q).
$$
For $U>L$ the left side is at most four times the right.
This proves (a), uniformly in $z$.
