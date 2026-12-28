---
name: theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words
desc: |
  A positive level of distribution for divisibility at both ends
  of a Collatz segment and in its displacement after cancellation.
  The error is summed in absolute value over the parity profile
  and the exact common divisor, also under a power weight.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients, Acta Arith. 31 (1976), Theorem 4.1, rational case."
id: L15508
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Take T(2v)=v, T(2v+1)=3v+2, theta=log_2 3 and natural logs otherwise.
  Let r tend to infinity, u=m/r in a fixed compact interval in
  (1,theta]. For bits w_j at times 0<=j<m let J_i=sum_(j<i) w_j,
  Omega={J_m=r, theta J_i>=i for 1<=i<=m}. In a predetermined interval
  of length >=rho m use disjoint adjacent pairs, every s consecutive
  places there containing a pair start. The profile Pi gives their
  sums and all unpaired letters. Fix 0<rho<=1, integer s>=3, C1>=0,
  nu>0. Put S(u)=u log u-(u-1)log(u-1), D=3^r-2^m,
  C=sum_(j<m) w_j 2^j 3^(r-J_(j+1)), G=gcd(C,D) on Omega.
  Take uniform i in [0,M) integral, x=x0+2*3^K i, x0 any positive
  odd integer, K integral in [0,C1 r]. Use the departure parities of
  x. E requires Omega, y=T^m x odd and any prescribed ell bits at
  m+1,...,m+ell. For 0<=z<=S(u)/log 3-nu let P be the conditional
  law given E tilted by G^z. In the model P* take a uniform word
  in Omega for Pi, and independent of it independent Haar pairs
  (X_p,C_p) in Z_p^2 at primes p>=5. Set G*=product_(p|D)
  p^min(v_p(C_p),v_p(D)), Y_p=(3^r X_p+C_p)/2^m, and tilt by
  (G*)^z of untilted mean M_z. For squarefree q prime to six let
  A(q) require each p|q to divide xy(y-x)/G, with the corresponding
  local test using X_p,Y_p,G* in P*. There exist eta,c>0 such that
  uniformly for M>=2^(m-eta r), 0<=ell<=eta r and the choices above,
  for every fixed F>0, B>=1, E_i[1_E G^z]=2^(-m-ell)|Omega| M_z
  (1+O_F(m^-F)), and sum_(q<=exp(cm)) B^omega(q) sum_(pi,l|D)
  |P(Pi=pi,G=l,A(q))-P*(Pi=pi,G*=l,A(q))|=O_(F,B)(m^-F).
  Sum only over the indicated q, including 1, and all profiles pi.
  Here omega counts distinct prime factors. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14504]
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_proof|_proof]]: Separate two rational frequencies from one short correction
record. Sum over their reduced denominators before inverting
for the exact gcd. A maximum over the start residue permits
sparse tests depending on the observed profile and carry.

[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/evidence/_index|evidence/]]: Compare the mixed phase under every adjacent exchange with the
full carry. Test the backward correction recurrence and the
dyadic lift of an odd arrival on partial progression blocks.

***

**A joint sieve for both ends of a long segment can retain the
whole cancellation factor and every odd count to within one.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$, $\theta=\log_2 3$, and natural
logarithms unless marked. Fix $\nu>0$, $C_1\ge0$, $0<\rho\le1$,
and an integer $s_0\ge3$. As $r\to\infty$ take a length $m$ with
$u=m/r$ in a fixed compact subinterval of $(1,\theta]$. Put
$$
 S(u)=u\log u-(u-1)\log(u-1),\quad
 \lambda=S(u)/\log 3,\quad 0\le z\le\lambda-\nu .
$$
On binary words $w$ write $J_i=\sum_{j<i}w_j$, with $j$ starting
at zero. Use the row
$$
 \Omega=\Omega_{r,m}=\{J_m=r,\ \theta J_i\ge i\ (1\le i\le m)\},
 \qquad C=\sum_{j<m} w_j2^j3^{r-J_{j+1}},\qquad D=3^r-2^m .
$$
We have $D>0$ by irrationality. Choose in advance an interval
of length $\ge\rho m$ and disjoint adjacent pairs in it, with a
pair start in every $s_0$ consecutive positions there. Record all
pair sums and unpaired bits as $\Pi$. This includes all bits outside
the interval. The spacing bound stays fixed as $r$ grows.

For a positive odd $x_0$ and an integer $0\le K\le C_1r$, sample
$$
 x=x_0+2\cdot 3^K i,\qquad 0\le i<M,\qquad
 M\ge2^{m-\eta r},\quad 0\le\ell\le\eta r
$$
uniformly in the integer index. Use the word $w_j=T^jx\bmod 2$.
Require the event $E$ that $w\in\Omega$, $y=T^m x$ is odd, and
the departure bits at $m+1,\ldots,m+\ell$ take any one prescribed
string of values. These are exactly $r$ odd returns through $y$.
Iteration gives
$$
 2^m y=3^r x+C,\qquad
 G=\gcd(C,D)=\gcd(y-x,D),\qquad L=(y-x)/G>0.
$$
The probability $P$ is the law on $E$ weighted by $G^z$ and
normalized.

For the comparison law take an independent uniform word on
$\Omega$ for the profile. Separately at every prime $p\ge5$
take a pair $X_p,C_p$ of independent Haar integers in $\mathbb Z_p$,
independently over primes. Set
$$
 G_*=\prod_{p\mid D}p^{\min(v_p(C_p),v_p(D))},\qquad
 Y_p=(3^r X_p+C_p)/2^m,\qquad L_p=(Y_p-X_p)/G_* .
$$
Both $C_p/G_*$ and $L_p$ are integral at $p$. Weight the law by
$G_*^z$ and divide by its untilted mean
$$
 M_z=\prod_{p^a\parallel D}
 \left(1+\sum_{j=1}^a(p^{jz}-p^{(j-1)z})p^{-j}\right).
$$
This is $P_*$. Its word supplies no value of the carry $C_p$.

Write $\omega(q)$ for the number of distinct prime divisors.
For squarefree $q$ prime to six, $\mathcal A(q)$ means $q\mid xyL$.
In the model require $p\mid X_pY_pL_p$ for each $p\mid q$.
For some $\eta,c>0$, uniformly in the stated choices, every
fixed $F>0$ and $B\ge1$ give
$$
 \mathbb E_i[{\bf1}_E G^z]
       =2^{-m-\ell}|\Omega|M_z(1+O_F(m^{-F})),                    \tag{1}
$$
$$
 \sum_{q\le e^{cm}}' B^{\omega(q)}
 \sum_{\pi}\sum_{l\mid D}
 \left|P(\Pi=\pi,G=l,\mathcal A(q))-
 P_*(\Pi=\pi,G_*=l,\mathcal A(q))\right|
 \ll_{F,B}m^{-F}.                                                 \tag{2}
$$
The prime on the sum keeps exactly the indicated moduli, including
one. All constants may depend on the fixed row interval and
$\nu,C_1,\rho,s_0$. The two exponents $\eta,c$ do not depend on
$F,B$.

## What it says

The term $q=1$ already compares the exact gcd jointly with the
profile. Every mixed pair changes only its intermediate count
when reversed, so the profile fixes the entire prefix path to
within one count. The other moduli in (2) permit simultaneous
sifting of $x,y$, and $L$. This matters when the interval of starts
is shorter than a full parity period.

## What it does not give

There is no relative estimate at every individual profile or
modulus of exponential size. The exterior bits are observations
whose errors are summed. For instance take $m=3n$, $r=2n$ with
$4\mid n$ and fix the first $2n$ bits to one. Only the word ending
in $n$ zeros remains. It passes the prefix inequalities, and
$5$ divides both $3^{2n}-2^{2n}$ and $3^{2n}-2^{3n}$. This
forces $5\mid G$, while the untilted comparison gives probability
$1/5$. A full period of odd starts realizes this example with
odd arrival.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504]]
compares a dyadic interval of indices and a prescribed continuation
with the profile. Here two rational frequencies also carry the
modulus of a progression and the odd part of the affine sum.
Counting their reduced pairs only once allows a positive level
in (2). The
[[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_index|single-start valuation comparison]]
concerns component labels on progressions. Our tests involve two
sites and the exact gcd on a restricted row.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for paired profiles, joint
source and carry, prime valuations, divisibility of the displacement,
levels of distribution, and sifting. The distinction above is
internal. No outside literature search or priority claim is made.

## Standing

Proved at tier 0 under the stated Subspace Theorem. An Astra
working argument gave the two-frequency estimate, inversion,
and sieve. Other Astra readers separate from the writer and
card author examined the lifts, the progression comparison, the
gcd atoms, and the level sum in parts. The Astra card author read
the whole argument and derived (1) and (2), organizing the
errors by residues of $C/G$ and using suffix deletion for large
divisors. These readings carry no independent verification tier.

**Dependency roles.** Sections 2–5 of
[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504]]
supply the correction encoding and the probability bounds for
its readings. The [[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_proof|proof of those bounds]]
is used at tier 0. The extension to two rational frequencies and
the separation and summation arguments are given here. We assume
the rational case of Schlickewei's Theorem 4.1 in the exact form
in Section 1 of the proof. Its external proof has not been checked
here.

## How to verify

Check the sign and denominators in the
[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_proof|mixed character proof]], the order of
maximization over residue classes, and the multiplicity of a
reduced pair in the sum over $q$. The
[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/evidence/_index|exact tests]]
check the finite algebra on words and progressions.

## Roadmap

[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_index|Sifting the displacement]]
uses (2) with exact gcd atoms. The
[[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_index|valuation law at moving dates]]
uses the residue bound in the proof for prime powers of
subexponential product.
