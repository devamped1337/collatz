---
name: theory/models_computation/L15422_moving_subspace_scales
desc: |
  A conditional count of scales for gaps of successive minima
  when dimension, weights, and forms vary. It applies to one
  or two leading congruences, fixed-base sums, and rational
  changes at two primes. It does not locate the last scale.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), Proposition 12.1.
id: L15422
statement: |
  Assume hyperplane nonvanishing (H) from Evertse and Ferretti
  (2013), Proposition 12.1. Count dyadic scales [2^a,2^(a+1))
  of N, a>=0 integral. Use binary lg, 2<=d<=R, R>=16.
  (a) For integer N let M_i=2^t_i 3^e_i, 0<=t_i<=N,
  0<=e_i<=2N+R integral, A_i=M_i 2^H_i, H_i>=0 of sum <=2N.
  For s=1 or 2 let t_i=0 on the first s coordinates. On
  M_i|x_i impose the s congruences [I C]x=0 mod 2^N with
  |C_ij|<=2^(10R) integral. Use sup norm after dividing by A_i.
  At a strict gap k let S be the span through minimum k.
  Uniformly for 0<tau<=1, lengths admitting lg H_2(S)>=N/16
  and min(1,lg(lambda_(k+1)/lambda_k)/N)>=tau min(k,d-k)^(3/2)
  occupy O(tau^-2 ln(2R/tau)) scales.
  (b) For fixed integer B>=2 let N=h lg B, h>=1 integral,
  0=j_1<=...<=j_d<=j_(d+1)=h integral, M_i=B^j_i m_i,
  m_i positive integers <=2^(CN) on a fixed finite set of
  primes prime to B, C>=1 fixed. Take nonzero integral x with
  M_i|x_i, |x_i|<=M_i 2^H_i, H_i>=0, B^h|sum x_i.
  Charge (j_(i+1)-j_i)lg B at every zero prefix sum.
  If charges plus sum H_i <=(1-eta)N for fixed 0<eta<=1/2,
  the lengths occupy effectively O(R^7 ln(2R)) scales.
  (c) For sufficiently large integer R and 0<kappa<=R^-20,
  outside O(R^14 ln(2R)+lg(1/kappa)) scales of integer N,
  take v=infinity,2,3, U_inf=I, U_p in SL_d(Q) with
  lg H(1,U_p,U_p^-1)<=kappa N exp(-R^15). If |b_vi|<=R
  and sum b_vi<=-1/R, solutions z in Z[1/6]^d to
  |(U_v z)_i|_v<=2^(N b_vi), if any nonzero, all lie in a
  proper rational E with lg H(E)<=kappa N. Any selection of
  rows restricting to a basis on E at each v has total score
  >=-1/R^2. Counts are simultaneous over the permitted data.
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15422_moving_subspace_scales

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15422_moving_subspace_scales/_proof|_proof]]: Gap selection and integer column operations give a special
minor saving. For shears, combining scores before taking
moments controls the rank across all weight classes.

[[theory/models_computation/L15422_moving_subspace_scales/evidence/_index|evidence/]]: Expand products of minors as ordinary polynomials and check
the designated multiplicity tails and the full covariance
matrix of the row degrees over the rationals.

[[theory/models_computation/L15422_moving_subspace_scales/minors|minors]]: Product bases of maximal minors give a row variance identity.
Hyperplane nonvanishing forces high rank for coefficient
conditions on sufficiently separated blocks.

***

**A large gap can isolate a space of high arithmetic height
at only polynomially many scales in these changing systems.**

## Statement

A scale is $[2^a,2^{a+1})$ with integer $a\ge0$. Write
$\lg=\log_2$. For a rational space $E$, let $h(E)$ be the
binary logarithm of the largest absolute coordinate of its
primitive integral exterior vector.

### Heights and the hypothesis (H)

Use the product formula on a number field $K$ of degree $f$.
At a finite place use $|x|_v=(Nv)^{-\operatorname{ord}_v(x)/f}$
with residue field size $Nv$. Put $s(v)=0$ there. At infinity
put $s(v)=[K_v:\mathbb R]/f$ and raise the ordinary modulus
to $s(v)$. In a finite extension $E/K$ the absolute value at
$w\mid v$ restricts to the power $\rho(w/v)=[E_w:K_v]/[E:K]$
of the one at $v$. These powers sum to one as $w$ runs over the places above $v$.

Write $H$ for the product of local coordinate maxima and
$H_2$ for the same height with the ordinary Euclidean norm
raised to $s(v)$ at infinity. Use any common field of
definition. Evaluate on coefficients for a polynomial and
on all maximal minors of a basis for a subspace. Take the
height of the zero space to be one.

Assume the following consequence **(H)** of Evertse and
Ferretti's [[../library/evertse_ferretti_2013_quantitative_subspace/proposition_12_1|Proposition 12.1]].
Take $m,n\ge2$ integral, $0<\varepsilon\le1$ the reciprocal
of an integer, and $P\ne0$ over $\overline{\mathbb Q}$,
homogeneous of degree $r_j>0$ in each of $m$ blocks of
$n$ variables. Suppose $r_j/r_{j+1}\ge2m^2/\varepsilon$
for $j<m$. For hyperplanes $T_j$ through zero in
$\overline{\mathbb Q}^n$ suppose
$$
 r_j\ln H_2(T_j)\ge(n-1)(3m^2/\varepsilon)^m
 \left(\sum_i r_i+\ln H_2(P)\right)
 \quad(1\le j\le m).
$$
At some point on $\prod_j T_j$ there is a nonzero normalized
partial derivative of $P$ with block orders $a_j$ satisfying
$\sum_j a_j/r_j\le2m\varepsilon$. Here a normalized derivative
is the coefficient of an increment monomial. Only this
existence conclusion is needed.

### (a) One or two binary congruences

Let $R\ge16$, $0<\tau\le1$. For a positive integer length
$N$ take $2\le d\le R$, $s\in\{1,2\}$, and set
$$
 M_i=2^{t_i}3^{e_i},\qquad A_i=M_i2^{H_i},
$$
where $0\le t_i\le N$, $0\le e_i\le2N+R$ are integers,
$t_i=0$ for $i\le s$, and the $H_i\ge0$ sum to at most $2N$.
Let $F_1,\ldots,F_s$ be the first rows of
$$
 U=\begin{pmatrix}1_s&C\\0&1_{d-s}\end{pmatrix}
$$
with identity diagonal blocks and integer entries of $C$
of magnitude at most $2^{10R}$. Use the lattice
$$
 \{x\in\mathbb Z^d\mid M_i\mid x_i,\quad
                  2^N\mid F_j(x)\ (1\le j\le s)\}
$$
with norm $\max_i|x_i|/A_i$. At a strict gap
$\lambda_k<\lambda_{k+1}$ of the successive minima let
$S_k$ be the rational span of lattice vectors of norm
at most $\lambda_k$. Set
$$
 g_k=\min\{1,N^{-1}\lg(\lambda_{k+1}/\lambda_k)\},\qquad
 u_k=\min(k,d-k).
$$
Lengths admitting **any** such data with
$$
 \lg H_2(S_k)\ge N/16,\qquad g_k\ge\tau u_k^{3/2}
$$
occupy $O(\tau^{-2}\ln(2R/\tau))$ scales. For the same height
test and $g_k\ge1/(64R^2)$ this gives $O(R^7\ln(2R))$,
taking $\tau=1/(64R^{7/2})$.

### (b) A sum in a fixed base

Fix an integer $B\ge2$, a finite set $\mathcal P$ of primes
prime to $B$, $C\ge1$, and $0<\eta\le1/2$. Take $R\ge16$.
For integer $h\ge1$ let $N=h\lg B$. Take $2\le d\le R$ and
integers $0=j_1\le\cdots\le j_d\le j_{d+1}=h$. Put
$$
 t_i=j_i\lg B,\qquad M_i=B^{j_i}m_i,\qquad A_i=M_i2^{H_i}
$$
with $H_i\ge0$ and positive integers $m_i\le2^{CN}$ supported
on $\mathcal P$. Suppose a nonzero $v\in\mathbb Z^d$ satisfies
$$
 M_i\mid v_i,\qquad |v_i|\le A_i,\qquad B^h\mid\sum_i v_i,
 \qquad
 \sum_i H_i+\sum_{\substack{1\le i\le d\\ \sum_{a\le i}v_a=0}}
              (t_{i+1}-t_i)\le(1-\eta)N .
$$
Such lengths occupy $O_{B,\mathcal P,C,\eta}(R^7\ln(2R))$
scales with effective constant. The last cut after $d$
counts whenever the sum vanishes.

### (c) Rational changes at two primes

Let $R$ be a sufficiently large integer and $0<\kappa\le R^{-20}$.
Outside $O(R^{14}\ln(2R)+\lg(1/\kappa))$ scales of positive
integer $N$ the following holds simultaneously for all the data
below. Take $2\le d\le R$, $U_\infty=1_d$, and determinant-one
rational matrices $U_p$ with
$$
 \lg H(1,U_p,U_p^{-1})\le\kappa N\exp(-R^{15})
 \quad (p=2,3),
$$
using all entries together for each $p$. For $v=\infty,2,3$
take real scores $|b_{vi}|\le R$ with total sum at most $-1/R$.
Consider
$$
 z\in\mathbb Z[1/6]^d,\qquad |(U_v z)_i|_v\le2^{N b_{vi}} .
$$
If there is a nonzero solution, all solutions lie in one
proper rational space $E$ with $h(E)\le\kappa N$. For **every**
choice at each place of rows restricting to a basis of $E^*$,
the sum of all selected scores is at least $-1/R^2$.
In particular one may use the smaller allowance
$\kappa N\exp(-R^{100})$ and count $O(R^{120}+\lg(1/\kappa))$.

## What it says

A scale counts once even if it admits many systems. In (a)
one can change the dimension, the gap index, and every
entry in the shear. In (b) the sum can vanish at intermediate
cuts if their lengths are charged. In (c) the space itself
may depend on the data. Small height makes **every** local
basis test available, including the one with the smallest
sum of scores.

## What it does not give

The count does not locate the last exceptional scale. It gives
no universal exceptional space, no bound on the number of
witnesses per length, and no orbit exclusion. The restriction
on zero prefixes matters. Without it, $v=(1,-1)$ with both
$j_i=0$, both $m_i=1$, and both $H_i=0$ works for every $h$.

## What was on file and what is new

[[../library/stephan_2026_exponent_half_complexity/theorem_2_1|Stephan's weight-family theorem]]
keeps the forms and dimension fixed. Its count includes an
exponential dependence on dimension. [[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026]]
counts scales for a specific path alignment with exponential
dependence on the allowed edit cost. Both comparisons concern
the statements. Neither enters the proof. The estimates here
address joint variation, with polynomial counts under the
specified restrictions.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for twisted
heights, Grassmannians, moving scales, hyperplane nonvanishing,
successive minima and infima, and the $R^7\ln(2R)$ count.
This comparison is internal. It makes no priority claim.

## Standing

Tier 0, author-recorded. The statements and arguments come
from working text by an Astra writer. Other Astra readers,
independent of the writer and card author, examined the minor
basis and rank obstruction, the shear and prefix arguments,
and the two-prime estimate. The card author derived the proofs,
including the box estimate and a separate coefficient cost
per block. In (c) the card author chose a larger gap threshold
and used the row variance bound to obtain the powers $14,15$.
A separate Astra reader checked that sharpening. These
readings confer no independent verification tier.

**Dependency roles.** The only outside estimate is (H) from
[[../library/evertse_ferretti_2013_quantitative_subspace/proposition_12_1|Evertse and Ferretti, Proposition 12.1]].
Its statement was checked against the journal. Its proof
was not verified. In all three parts it supplies a derivative
of small order in the last columns of $m$ blocks after
padding each to $n=\lceil R\rceil$. The argument proves the
implication assuming (H).

## How to verify

Start with the [[theory/models_computation/L15422_moving_subspace_scales/minors|basis and rank argument]].
Check the row variance, the treatment of unequal coefficient
heights, and the minor excluded at just one place. In the
[[theory/models_computation/L15422_moving_subspace_scales/_proof|proof for the three systems]]
check that the gap starts beyond all solutions of norm at
most one in (b) and (c). In (a) and (b) sum the ranks of
the vanishing conditions across all classes before selecting
a class. The [[theory/models_computation/L15422_moving_subspace_scales/evidence/_index|finite tests]]
expand products of minors and check their row statistics.

## Roadmap

The three conditional estimates are closed at the stated scope.
