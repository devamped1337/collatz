---
name: theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits
desc: |
  Five leading bits at one late lift give a signed upper
  test for visiting one. Growing precision loses nothing
  at the limiting scale. On every translated dyadic
  progression the scaled product oscillates exactly when
  escape occurs. The limits assume the Subspace Theorem.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16125
statement: |
  Take positive integers with T(2u)=u, T(2u+1)=3u+2,
  R(y)=3y+2^v_2(y), L_i=floor(log R^i), b_i=2+L_i-L_(i+1),
  binary logs, theta=log 3, gamma=1-theta/2. Let Delta
  subtract the reading on x+1 from that on x. At n>=3 put
  z=R^n/2^L_n, P_n=(Delta b_(n-3))(Delta b_(n-1)),
  C=[z>3/2], A_l=[1+2^(-l)<=z<9/8]+[z>27/16],
  Q_(n,l)=(Delta A_l)(Delta C) for integers l>=4.
  Then P_n<=Q_(n,l), with Q_(n,4) using only floor(16z)
  on each row. Unless R^n is a power of two it determines
  L_(n-j)=floor(log R^n-j theta) through j=min(n,6).
  Seven bits of history need not be determined.
  For the limits assume the finite-place rational Subspace
  Theorem at infinity, 2 and 3. Take x uniform on integers
  in [X,2X), N=floor(log X/gamma), C0 as in L16025,
  Z(X)=sqrt(N) E P_N/(2 C0). Universal visitation of one
  is equivalent to liminf sqrt(N) E Q_(N,4)<=0. For any
  l=l(X) tending to infinity sqrt(N) E(Q_(N,l)-P_N)
  tends to zero. Fix any real beta, any infinite arithmetic
  progression of integers b tending to infinity, and any
  positive integer v. For X=2^(b+beta), convergence of Z(X)
  and Z(2^v X)-Z(X) tending to zero are each equivalent to
  no escaping starts. Write X_n=2^(2n-floor(gamma n))/3^n
  for n with gamma/3<=frac(gamma n)<=2 gamma/3. For small
  fixed h>0 the limit as n grows of
  2Z(X_n)-(1-h)Z((1-h)X_n)-(1+h)Z((1+h)X_n)
  is zero without escape. For any fixed m distinct escaping
  components it is at least an absolute constant times
  (1-e-M) m h^2 for all sufficiently small h depending on
  them, with e,M the escape mass and the extra cycle mean
  weighted by basin mass as in L16026.
  [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L14316, L15502, L16025, L16026]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/_proof|_proof]]: List the first possible crossings of a tripled binary
threshold. Control the resulting error near powers of two.
Differentiate the octave average and locate the four
disjoint strips where the derivative of the integrand
can be nonzero.

[[theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/evidence/_index|evidence/]]: List all six crossing tests and check the common endpoint
at seven steps. Compare the bits and lost signs, and
integrate a finite model of the local second difference.

***

**Five leading digits of each final lift give an upper test
for universal visitation. The signed product itself detects
escape along every translated dyadic progression.**

## Statement

Use binary logs, $\theta=\log 3$, $c=2-\theta$, and
$\gamma=c/2$. On the positive integers use $T(2u)=u$,
$T(2u+1)=3u+2$, and
$$
 R(y)=3y+2^{v_2(y)},\quad L_i(y)=\lfloor\log R^i(y)\rfloor,\quad
 b_i(y)=2+L_i(y)-L_{i+1}(y),
$$
where $v_2$ denotes the exponent of two. Write
$\Delta f=f(x)-f(x+1)$ and index products by the **final**
date $n\ge3$. For integers $l\ge4$ put
$$
\begin{aligned}
 z(y)&=R^n(y)2^{-L_n(y)},&
 P_n&=(\Delta b_{n-3})(\Delta b_{n-1}),\\
 C(y)&=\mathbf1_{\{z(y)>3/2\}},&
 A_l(y)&=\mathbf1_{\{1+2^{-l}\le z(y)<9/8\}}
             +\mathbf1_{\{z(y)>27/16\}},\\
 Q_{n,l}&=(\Delta A_l)(\Delta C).
\end{aligned}
$$

### Finite comparisons

Always $P_n\le Q_{n,l}$. The two integers $\lfloor16z\rfloor$
suffice to compute $Q_{n,4}$. When $R^n(y)$ is not a power
of two,
$$
 L_{n-j}(y)=\lfloor\log R^n(y)-j\theta\rfloor
 \qquad(1\le j\le\min(n,6)).                                    \tag{1}
$$
Even the exact endpoint in this case need not determine
the seven preceding bits $b_{n-7},\ldots,b_{n-1}$ for $n\ge7$.

### Tests at large scales

For the rest assume the finite-place rational Subspace
Theorem at infinity, two, and three. Take $x$ uniformly
among integers in $[X,2X)$, with real $X$ tending to infinity.
Let $J_t$ count odd departures before shortcut date $t$.
For $w$ uniform from one through $2^t$ put
$$
 C_0=\frac2{\sqrt\pi}\lim_t\mathbb E|J_t(w+1)-J_t(w)|,\quad
 N=\lfloor(\log X)/\gamma\rfloor,\quad
 Z(X)=\frac{\sqrt N}{2C_0}\mathbb E P_N.
$$
The constant $C_0$ is finite and positive. Every start
visits one if and only if
$$
 \liminf_{X\to\infty}\sqrt N\,\mathbb E Q_{N,4}\le0.
$$
For any deterministic integers $l=l(X)\to\infty$,
$$
 \sqrt N\,\mathbb E(Q_{N,l}-P_N)\longrightarrow0.                 \tag{2}
$$

Fix $\beta\in\mathbb R$, an infinite arithmetic progression
of integers $b$ tending to infinity, and an integer $v>0$.
Set $X=2^{b+\beta}$. Each of the following is equivalent
to the absence of escaping starts, those without a repeated
shortcut site.

* $Z(X)$ converges along the progression.
* $Z(2^v X)-Z(X)$ tends to zero along the progression.

For integers $n$ with $\gamma/3\le\{\gamma n\}\le2\gamma/3$
put $X_n=2^{2n-\lfloor\gamma n\rfloor}/3^n$. For every
sufficiently small fixed $h>0$ the limit
$$
 D(h)=\lim_n\big(2Z(X_n)-(1-h)Z((1-h)X_n)
                         -(1+h)Z((1+h)X_n)\big)                   \tag{3}
$$
exists and is zero if there is no escape. Let $e$ denote
the natural density of escape. For each extra cycle $C'$
of length $p'$ and odd count $q'$ use its basin density
$d_{C'}$ and put $M=\sum_{C'}d_{C'}(2-p'/q')$, excluding
the cycle of one. Then $1-e-M>0$. For any $m$ distinct
escaping components, defined by meeting at possibly different
dates, $D(h)\gg (1-e-M)m h^2$ with an absolute implied
constant for all sufficiently small $h$ depending on this
finite list.

## What it says

The upper test reads just two mantissas. Its bin table
retains a negative entry. Whether neighboring endpoints
realize that entry is a separate question. Translating the
octaves by any fixed factor still detects escape, even with
the exponents restricted to one residue class. A finite
lower limit of $D(h)/h^2$ at zero forces finitely many
escaping components.

## What it does not give

The upper estimate needed to prove universal visitation
remains open. A fixed five-bit reading can lose negative
products. Absence of oscillation alone leaves extra cycles
possible. The limits in (3) take $n$ first at fixed $h$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]] tests visitation with a late
product. [[theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/_index|L16026]]
detects escape by variation over unrestricted scales.
Here the finite test uses leading bits only at the terminal
date. The variation persists on every indicated progression,
and a local second difference gives a separate quantitative
test.

**The search behind "new".** The comparison covers the
claim ledger and the results on neighboring binary lengths,
terminal mantissas, and late products, including
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487 on phase limits for ordered rows]].
No outside priority is asserted.

## Standing

Author-recorded. Working arguments supplied the terminal
cuts, progression test, and local difference. The card
author (GPT-6) reconstructed the crossing proof, the
loss estimate, and the nonconstancy argument on short
arcs. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]]
gives the late product test and its conditional phase
comparison. [[theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/_index|L16026]]
supplies the unweighted profile in its proof, Section 2.
These use the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
over the rationals at infinity, two, and three, fixed
dimensions at least two, coordinate forms except for one
sum at two, and $\epsilon=1/12$. The library checked the
statement. The published proof was not rederived.
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]] bounds the support of the
escape marks only. Its descent computation was not rerun.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316 (3)]] gives lower mass in
small annuli for each escaping component. The inputs are
taken at the stated steps.

## How to verify

Check the first arrival at a power of two in the
[proof](_proof.md), the order of truncation in (2), and
the endpoints of the sampled arc in Section 3. The
[finite checks](evidence/_index.md) cover the short
crossings and test the local profile by exact integration.

## Roadmap

An upper bound $D(h)=o(h^2)$ along any sequence decreasing
to zero would exclude escape. The stated lower limit
condition on the five-bit test would settle visitation directly.
