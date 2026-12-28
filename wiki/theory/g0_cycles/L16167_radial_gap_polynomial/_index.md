---
name: theory/g0_cycles/L16167_radial_gap_polynomial
desc: |
  A radial integral bounds cyclotomic cancellation at the
  reduced period. Small residual degree forces large logarithmic
  odd range on long integer cycles. The alternatives do not
  exclude a second cycle.
tags: []
sources: []
id: L16167
statement: |
  Use lg=log_2, theta=lg 3 and T(x)=x/2 for even x, (3x+1)/2 for
  odd x. For any integer polynomial B with nonnegative coefficients
  and B(0)>0 put W=deg B and remove all cyclotomic factors to write
  B=C R, C=product_(k>=2) Phi_k^a_k, r=deg R, retaining content in R.
  (a) For J(k)=sqrt(k) product_(primes l dividing k)(1-1/sqrt(l)),
  sum a_k J(k)<=sqrt(W (ln B(1)+ln max_(abs z=1) abs R(z))/2).
  (b) Take integer odd departure dates 0=A_0<...<A_p=S, p>=2,
  S<=2p, d=gcd(p,S), P=p/d, U=S/d, E_j=P A_j-Uj, and now
  B=sum_(0<=j<p) Z^(E_j-min E). Put D=2^S-3^p,
  N=sum_(0<=j<p) 2^A_j 3^(p-1-j), Q=abs(D)/gcd(D,N),
  M=abs(2^U-3^P), g(F)=gcd(M,F(2^u 3^v)) with uP+vU=1,
  taking inverses modulo M. Then M/g(B) divides Q. Put
  L=max(32,ceil(lg(2p^2+1))), A=2 ln p+6 L^4 sqrt(r),
  beta=max_(2<=k<=2W^2) sqrt(k)/J(k), or 1 for W=0.
  W'=W-r-P+1>=0 and lg g(C)<=lg(6) beta sqrt(W' A/2).
  For coprime positive a,h and k=abs(aP-hU)>0 put X=2^a,Y=3^h,
  swapping X,Y if aP<hU. Then g(R) divides the nonzero absolute
  resultant of R and Y Z^k-X, at most (X+Y)^r p^k. Along words
  with S=ceil(p theta), r=o(P/lg p), beta^2 W A=o(P^2) as p grows,
  lg(M/g(B))=lg M-o(P).
  (c) For a positive integer cycle other than 1,2 in its least
  period cut at an odd site, let m_0,m_1 be the odd extrema and
  H=lg(m_1/m_0). Then S=ceil(p theta), P>(2^(-800)p)^(4/49),
  lg m_0<800+(49/4)lg P and abs(H-W/P)<=S-p theta.
  For any B_R>=lg g(R),
  H+1>W/P>=W'/P>=2 max(0,lg M-B_R)^2/(P lg(6)^2 beta^2 A).
  If P>=2048 and B_R<=P/2 the last lower bound is at least
  P/(2 lg(6)^2 beta^2 A), giving H>=P^(1/3-o(1)) as p grows,
  or H>=P^(1-sigma/2-o(1)) if r<=P^(sigma+o(1)), 0<=sigma<2.
  For J_0=ceil(16 lg p)<P and r<P/(4(1+2J_0)) one may take
  B_R=P/2, giving H>=P^(1/2-o(1)) along this branch. If all
  irreducible factor degrees of R are at most p^o(1), including
  constant R, then H>=P^(1-o(1)). [map: shortcut T]
status: proved
tier: 0
depends_on: [L16161]
created: 2026-12-27T10:46:22Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16167_radial_gap_polynomial

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16167_radial_gap_polynomial/_proof|_proof]]: Integrate the cyclotomic factors together on a radius. Use
a confluent determinant, the discriminant and resultants to
control the residual, then estimate the odd-site range.

[[theory/g0_cycles/L16167_radial_gap_polynomial/evidence/_index|evidence/]]: Check marked words, rotated labels on several grids, and
two rules with edits. Verify the arithmetic for the power
difference bound and test the radial bound with the sum
of absolute coefficients.

***

**Below the stated degree threshold, the logarithm of the odd
range grows at least as the reduced odd period to the power
$1/2-o(1)$.**

## Statement

Use $\theta=\log_2 3$ and natural logarithm $\ln$.
The shortcut $T$ halves even integers and sends odd $x$ to
$(3x+1)/2$.

**(a) Radial estimate.** For an integer polynomial $B$ with
nonnegative coefficients and $B(0)>0$, put $W=\deg B$. Remove
every cyclotomic factor with multiplicity, leaving content in $R$.
Write
$$
 B=CR,\quad C=\prod_{k\ge2}\Phi_k^{a_k},\quad r=\deg R,\quad
 J(k)=\sqrt k\prod_{\ell\mid k,\ \ell\ {\rm prime}}(1-\ell^{-1/2}).
$$
Here $\Phi_k$ is monic with the primitive $k$-th roots as simple
zeros. Then
$$
 \sum_{k\ge2}a_k J(k)
 \le\sqrt{\frac W2\left(\ln B(1)+\ln\max_{|z|=1}|R(z)|\right)}.
$$

**(b) Word bounds.** Take integers $0=A_0<\cdots<A_p=S$ with
$p\ge2$ and $S\le2p$. The first $p$ dates mark odd departures.
Set $d=\gcd(p,S)$, $P=p/d$, $U=S/d$, and, using $0\le j<p$, set
$$
 E_j=P A_j-Uj,\quad B(Z)=\sum_j Z^{E_j-\min_i E_i},\quad
 N=\sum_j 2^{A_j}3^{p-1-j}.
$$
Write $D=2^S-3^p$, $Q=|D|/\gcd(D,N)$, and $M=|2^U-3^P|$.
For integers $uP+vU=1$, let $g(F)=\gcd(M,F(2^u3^v))$ using
modular inverses, with value one for $M=1$. Then $M/g(B)$
divides $Q$. With the factorization in (a), put
$$
 L=\max(32,\lceil\log_2(2p^2+1)\rceil),\quad
 A=2\ln p+6L^4\sqrt r,\quad
 \beta=\max_{2\le k\le2W^2}\frac{\sqrt k}{J(k)}
$$
and use $\beta=1$ if $W=0$. Then
$$
 W'=W-r-P+1\ge0,\qquad
 \log_2 g(C)\le(\log_2 6)\beta\sqrt{W'A/2}.
$$
For positive coprime $a,h$ with $k=|aP-hU|>0$, set
$X=2^a$, $Y=3^h$, interchanging them if $aP<hU$. Then
$$
 g(R)\mid |\operatorname{Res}(R,YZ^k-X)|,\qquad
 1\le|\operatorname{Res}(R,YZ^k-X)|\le(X+Y)^r p^k.
$$
Along words with $S=\lceil p\theta\rceil$, $r=o(P/\log_2 p)$,
and $\beta^2 W A=o(P^2)$ as $p\to\infty$,
$\log_2(M/g(B))=\log_2 M-o(P)$.

**(c) Integer cycles.** Take a positive integer cycle other
than $1,2$ in its least period, starting at an odd site. Use
its actual dates in (b). For minimum and maximum odd sites
$m_0,m_1$, set $H=\log_2(m_1/m_0)$. Then
$$
 S=\lceil p\theta\rceil,\quad P>(2^{-800}p)^{4/49},\quad
 \log_2 m_0<800+\frac{49}{4}\log_2 P,\quad
 |H-W/P|\le S-p\theta.
$$
For every $B_R\ge\log_2 g(R)$,
$$
 H+1>\frac WP\ge\frac{W'}P\ge
 \frac{2\max(0,\log_2 M-B_R)^2}{P(\log_2 6)^2\beta^2 A}.
$$
If $P\ge2048$ and $B_R\le P/2$, the last fraction is at
least $P/(2(\log_2 6)^2\beta^2 A)$ at every degree. Thus as
$p\to\infty$ under this bound, $H\ge P^{1/3-o(1)}$.
If also $r\le P^{\sigma+o(1)}$ for fixed $0\le\sigma<2$,
then $H\ge P^{1-\sigma/2-o(1)}$.

If $J_0=\lceil16\log_2 p\rceil<P$ and $r<P/(4(1+2J_0))$,
one can take $B_R=P/2$, giving $H\ge P^{1/2-o(1)}$
along this branch. If the maximum degree of a nonconstant
irreducible factor of $R$ over the rationals is at most
$p^{o(1)}$, taking the empty maximum as zero, then
$H\ge P^{1-o(1)}$.

## What it says

The geometric sum of length $P$ divides $C$ but contributes
nothing to $g(C)$. The estimate uses only the remaining
cyclotomic degree $W'$. One can test $R$ with several
resultants by taking their greatest common divisor with $M$.
The one-third exponent uses $W\ge r$ for $r\ge P^{4/3}$
and the radial bound below that threshold.

## What it does not give

The divisor in (b) concerns $M$, which may be much smaller
than $|D|$. Part (c) gives no upper bound on the range or
on the residual degree for all cycles. A small residual degree
alone places no restriction here on nonperiodic trajectories.

## What was on file and what is new

The cycle register includes
[[theory/g0_cycles/literal_compensation/L10607_full_d_twisted_carry/_index|L10607 on the twisted numerator]]
and
[[theory/g0_cycles/L12275_free_closing_representatives/_index|L12275 on component divisibility]].
The bounds here integrate all the cyclotomic factors along
one radius. A determinant estimate for the remaining factors
controls the loss from multiplicities.

## Standing

Proved, tier 0. The statement and argument come from working
notes on radial integrals for cycle polynomials. A separate
GPT-6.3 Astra reader examined the source independently of its
writer and the card author. The card author derived the radial
inequality, the determinant and resultant bounds, the power
estimate, and the cycle consequences. The finite inequalities
for the power estimate use the accompanying computation. The
control examples were read as checks, not used as premises.
No independent verification record or formal proof is filed.

**Dependency roles.**
[[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161 supplies the positive excess below one]]
for a nontrivial integer cycle in (c). The word estimates in
(b) use no assertion that the word occurs on such a cycle.

## How to verify

Check the signed logarithm integral in the [proof](_proof.md)
before bounding individual orders. Track the forced geometric
factor separately and take the positive part before squaring
the denominator estimate. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16167_radial_gap_polynomial/evidence/main.py
~~~

The [evidence](evidence/_index.md) includes the finite
inequalities in the power estimate. Finite word checks cannot
prove a uniform bound on the degrees.

## Roadmap

To reach
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of further cycles]],
one would still have to rule out both large residual degree
and sufficiently large odd range, or find a different obstruction.
