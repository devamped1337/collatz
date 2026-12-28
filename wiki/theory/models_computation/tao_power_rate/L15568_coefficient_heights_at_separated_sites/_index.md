---
name: theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites
desc: |
  For simultaneous value and Hasse derivative congruences
  with nested moduli, the least polynomial height matches
  the counting scale up to small powers on most paths at
  separated dates. Larger boxes give uniform counts for
  each output and tests on whole residue neighborhoods.
tags: []
sources: []
id: L15568
statement: |
  Fix integers s,D>=1, B=binom(s+D,D) and positive integers
  m_D=1 | m_(D-1) | ... | m_0. Put P=lcm_(0<=j<D)(m_j/m_(j+1))
  and R^B=product_alpha m_(|alpha|) over monomials of degree
  at most D in s variables. For integral z let Phi_z take an
  integral polynomial of total degree <=D to the coefficients
  of U^alpha in F(z+U) reduced modulo m_(|alpha|). Use maximum
  absolute coefficient height. For uniform z mod P the probability
  the kernel contains a nonzero F of height <delta R is
  O_(s,D)(delta^(1/(D(B-1)))) for every delta>0.
  Let x_i=T_q^i x, T_q(y)=(3^e y+e q)/2 for e=y mod 2, q
  odd, Q=abs(q). Use binary logs, nu=1-log(3)/2, n=log N,
  fixed 0<kappa<1. Take either x=C+Q j with 0<=j<N, C
  any integer and dates through (1-kappa)n/nu, or positive
  x<=N with Q<=N^(kappa-lambda), fixed 0<lambda<=kappa, and
  dates through first x_i<N^kappa inclusive. In the first
  case set lambda=kappa. Use nonnegative integer dates.
  Fix d,eta>0 and 0<w<min(nu d,lambda). Prescribe N^o(1)
  chains as above with P<=N^w, gcd(P,Q)<=N^o(1) uniformly.
  Outside O(N^(1-sigma)) starts for some sigma>0, for all
  these chains and tuples z=(x_(i_1),...,x_(i_s)) at dates
  in range with successive gaps >=d n, the least height
  of a nonzero kernel polynomial is between R N^(-eta) and
  floor(R), and every such polynomial of height <=R has
  F(z) nonzero. For every output and H>=R N^eta, its number
  of preimages of height <=H is
  (2 floor(H)+1)^B R^(-B) (1+O(N^(-eta/2))).
  For 1<=t<=D and m_j=M^max(t-j,0), M a positive integer,
  the height and nonzero value assertions also apply when
  kernel membership is replaced by M^t dividing F(z+M v)
  for all integral v. The number of attainable functions
  v->F(z+M v) mod M^t is I=product_alpha(m_(|alpha|) /
  gcd(m_(|alpha|),product_i(alpha_i!))). The upper height
  bound becomes floor(I^(1/B)) and the preimage count holds
  for each attainable function with denominator I replacing R^B.
  [map: shortcut T with odd offset q]
status: proved
tier: 0
depends_on: [L15567]
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/_proof|_proof]]: Translate the lattice of polynomial coefficients. Bound
its exterior powers by counting lower sets of monomials.
Transfer the period of the kernel to separated dates and
count lattice points using short independent vectors.

[[theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/evidence/_index|evidence/]]: Test the degree weights, translated kernels, coefficient
outputs and the factorial cost of testing a neighborhood.

***

**On most trajectories the least coefficient height needed
for simultaneous polynomial congruences at separated sites
matches the counting scale up to arbitrarily small powers.
Above this scale every output gets nearly its expected
number of polynomials.**

## Statement

Fix positive integers $s,D$. Use all $B=\binom{s+D}D$
monomials of total degree at most $D$ in $s$ variables.
Choose a chain of positive integers and put
$$
   1=m_D\mid m_{D-1}\mid\cdots\mid m_0,\qquad
   P=\operatorname{lcm}_{0\le j<D}\frac{m_j}{m_{j+1}}.
$$
For $z\in\mathbb Z^s$
consider the map
$$
     \Phi_z(F)=
     \left([U^\alpha]F(z+U)\bmod m_{|\alpha|}\right)_{|\alpha|\le D}
$$
on integral polynomials of total degree at most $D$. The
notation $[U^\alpha]$ extracts a coefficient. These are
the Hasse derivatives at $z$, with the value itself at
$\alpha=0$. The target is the direct product of the
indicated residue groups. Put
$$
      R^B=\prod_{|\alpha|\le D}m_{|\alpha|},\qquad H(F)=\max_\alpha|[Y^\alpha]F(Y)|.
$$

For $z$ uniform modulo $P$ in all $s$ coordinates and
every $\delta>0$,
$$
 \Pr\left(\exists\,0\ne F\in\ker\Phi_z:\ H(F)<\delta R\right)
      \ll_{s,D}\delta^{1/(D(B-1))}.                              \tag{1}
$$
The kernel is independent of the choice of lift of $z$.

For the trajectory statement write $n=\log_2 N$ with $N$
a positive integer, $\nu=1-(\log_2 3)/2$ and $0<\kappa<1$.
Use $Q=|q|$ for an odd integer $q$ of either sign, and
$$
       T_q(y)=(3^e y+eq)/2,\qquad e=y\bmod2,\qquad x_i=T_q^i x.
$$
Use nonnegative integer dates in either of two settings.

* Take $x=C+Q j$ for $0\le j<N$, with arbitrary integral
  $C$. Allow dates through $(1-\kappa)n/\nu$ and set
  $\lambda=\kappa$.
* Take positive $x\le N$ with $Q\le N^{\kappa-\lambda}$
  for fixed $0<\lambda\le\kappa$. Allow dates through
  the first $x_i<N^\kappa$, including that site.

Fix $d,\eta>0$ and $0<w<\min(\nu d,\lambda)$. Prescribe
$N^{o(1)}$ chains with $P\le N^w$ and
$\gcd(P,Q)\le N^{o(1)}$ uniformly. Outside $O(N^{1-\sigma})$
starts for some $\sigma>0$, the following hold simultaneously
for these chains and all tuples $z=(x_{i_1},\ldots,x_{i_s})$
with successive date gaps at least $dn$ in the allowed
range.

1. The minimum height in $\ker\Phi_z$ excluding the zero
   polynomial is between $R N^{-\eta}$ and $\lfloor R\rfloor$.
   Every nonzero kernel polynomial of height at most
   $R$ has $F(z)\ne0$.
2. For **every** output $v$ and **every** $H\ge R N^\eta$,
   $$
      \#\{F:H(F)\le H,\ \Phi_z(F)=v\}
        =\frac{(2\lfloor H\rfloor+1)^B}{R^B}
                       (1+O(N^{-\eta/2})).                       \tag{2}
   $$
3. For $1\le t\le D$ and $m_j=M^{\max(t-j,0)}$ with
   $M$ a positive integer, replace
   membership in the kernel by the requirement
   $$
                    M^t\mid F(z+M v)\quad(v\in\mathbb Z^s).
   $$
   Both conclusions of part 1 still hold. More precisely
   there are exactly
   $$
       I=\prod_{|\alpha|\le D}
         \frac{m_{|\alpha|}}{\gcd(m_{|\alpha|},\prod_i\alpha_i!)}
   $$
   attainable functions $v\mapsto F(z+M v)\bmod M^t$.
   The upper bound improves to $\lfloor I^{1/B}\rfloor$.
   For each attainable function (2) holds with denominator
   $I$ in place of $R^B$.

## What it says

For the ordinary map take $q=1$. With $s=D=2$ and
$(m_0,m_1,m_2)=(M^2,M,1)$, the value is tested modulo $M^2$ and
both first partial derivatives modulo $M$. There are
$M^4$ possible outputs for six coefficients. The height
scale is $M^{2/3}$ even when the output is chosen after
the orbit. Requiring divisibility by $M^2$ over the
entire residue class of the two sites gives the same
height exponent. The two tests can differ at small
primes. For $s=1,D=t=3,M=2$ there are $32$ functions
and $64$ derivative outputs. At $z=0$ the polynomial
$Y(Y-2)$ vanishes at every even integer modulo eight
but its quadratic coefficient is odd.

For the two-variable quadratic, ordinary testing of the value alone
uses $(m_0,m_1,m_2)=(M,1,1)$ and has scale $M^{1/6}$.

## What it does not give

The estimate (2) varies the polynomial coefficients at
the observed sites. It implies no uniform distribution
of the sites themselves. Adjacent dates may carry small
exact branch relations. The estimate makes no assertion
about a single specified escaping orbit.

## What was on file and what is new

A register search for polynomial tests, coefficient
height, prime divisibility and Hasse derivatives finds
[[theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_index|L14549]] and [[theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_index|L15315]] as related bounds on polynomial
values. [[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_index|L15567]] treats short relations, allowing nearby
dates and larger moduli. Here separated dates allow the
counting exponent, several simultaneous precisions and
relative estimates for single outputs. In particular
$P$ may be an arbitrary composite in the stated range.

The proof of (1) uses the quantitative nondivergence
method of Kleinbock and Margulis,
[Flows on homogeneous spaces and Diophantine approximation
on manifolds](https://arxiv.org/abs/math/9810036).
The argument below proves the required estimate directly,
including the rank inequality for the chosen chain.

## Standing

Proved at tier 0. No independent verification is filed.

The author and contributing researchers used GPT-6.3 Astra. The
statement and proof arose in their joint work. A separate reader
using the same model examined the exterior power bound, period
of the kernel and neighborhood tests independently of the author
and the writers of that argument. The author derived the proof
in full. No step rests solely on a reading report.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_index|L15567]] supplies the estimate for
the parity counts and affine errors on progressions.
The [proof](_proof.md) derives the lattice, residue
and coefficient counts. The external reference credits
the method and contributes no assumed bound.

## How to verify

Read the [proof](_proof.md), including the order of the
derivative rows, the subspace argument and the transfer
of the residue estimate. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/evidence/main.py
```

The [evidence page](evidence/_index.md) lists the finite tests.

## Roadmap

No mathematical obligation remains for this statement.
