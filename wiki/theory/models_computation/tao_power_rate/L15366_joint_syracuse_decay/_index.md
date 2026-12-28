---
name: theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay
desc: |
  The last ternary digit of a geometric Syracuse offset mixes
  jointly with the gap total at rate exp(-c (ln n)^(9/4) /
  (ln ln n)^(1/4)). The Fourier estimate even allows weights
  on disjoint pair totals. This gives no exponential
  rate in n or conclusion about an individual integer orbit.
tags: []
sources: []
id: L15366
statement: |
  Let g_i be independent with Pr(g_i=g)=2^(-g) for integers g>=1,
  L_i=sum_(j=1)^i g_j, Y_n=sum_(i=1)^n 3^(i-1) 2^(-L_i),
  e_n(x)=exp(2 pi i [x]_(3^n)/3^n) using modular inverses.
  Use uniform probability norms on Z/3^n and lift by reduction.
  Set rho_(n,l)(x)=3^n Pr(L_n=l,Y_n=x mod 3^n), rho_n=sum_l rho_(n,l),
  rho_0=1, h_(n,l)=rho_(n,l) minus its average on the three
  lifts of each parent mod 3^(n-1). For every integer n>=1,
  M_n=max_(3 does not divide a) abs E e_n(aY_n) <=
  D_n=||rho_n-rho_(n-1)||_1 <= J_n=sum_l ||h_(n,l)||_1.
  For each fixed 1<=p<2, for all large n,
  sum_l ||h_(n,l)||_p + ||rho_n-rho||_p <= exp(-c_p Phi(n)),
  where Phi(n)=(ln n)^(9/4)/(ln ln n)^(1/4), c_p>0, and rho
  is the density of the infinite sum for Haar probability on Z_3.
  For fixed 0<delta<1 and integers 1<=q<=n, 0<=u<=n^(1-delta),
  replacing digits q+1 through n+u of Y_n mod 3^(n+u) by
  independent uniform trits, retaining L_n and Y_n mod 3^q,
  costs at most exp(-c_delta Phi(q)) in summed absolute mass
  for all large q, c_delta>0.
  For integers 0<=t<n, r=n-t let F_r specify the totals of
  consecutive disjoint pairs among the first r gaps and any
  remaining singleton. Count H integers j>=0 with
  n 20^(-j)>=max(sqrt n,400(t+1)). There are absolute c,C>0
  and K_0>=2 such that for integers K>=K_0 with
  ln n>=C K^4 ln K and H>=C K^3 ln K, for every a prime to 3,
  E abs E(e_n(aY_r) given F_r) <= exp(-c K H ln n).
  At n=16 only +/-2^20 mod 3^16 attain the primitive maximum,
  floor(10^10 M_16)=144094931 and floor(10^10 D_16)=1117486636.
  [map: geometric Syracuse offset]
status: proved
tier: 0
depends_on: [L15365]
created: 2026-12-26T09:46:27Z
updated: 2026-12-26T10:36:39Z
---

# theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_proof|_proof]]: A binary crossing tests powers of nine. Sparse windows of
crossings give the weighted forms in L15365. Integer spacing
then transfers the Fourier bound to ternary digits while
retaining two gap totals.

[[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence/_index|evidence/]]: Enclose every primitive peak and every first norm through level 16.
Check the first five levels again by folding geometric probabilities.

***

**The last ternary digit approaches uniformity even when we
keep the exact number of halvings and all the lower digits.**

## Statement

Let $g_i$ be independent with $\Pr(g_i=g)=2^{-g}$ for integers
$g\ge1$. Put
$$
 L_i=\sum_{j=1}^i g_j,\qquad
 Y_n=\sum_{i=1}^n3^{i-1}2^{-L_i}.
$$
For a dyadic rational $x$ use powers of two inverted modulo
$3^n$ and write $e_n(x)=\exp(2\pi i[x]_{3^n}/3^n)$. Put
$\phi_n(a)=\mathbb E e_n(aY_n)$. Call $a$ primitive if $3\nmid a$.

**A. Joint digit estimate.** Use uniform probability norms
on residues modulo $3^n$, lifting functions by reduction.
Write
$$
 \rho_{n,l}(x)=3^n\Pr(L_n=l,\ Y_n\equiv x\bmod 3^n),\qquad
 \rho_n=\sum_l\rho_{n,l},\quad\rho_0=1.
$$
Let $h_{n,l}$ be $\rho_{n,l}$ minus its average over the three
lifts of each parent modulo $3^{n-1}$, keeping $l$ fixed. Set
$$
 M_n=\max_{3\nmid a}|\phi_n(a)|,\qquad
 D_n=\|\rho_n-\rho_{n-1}\|_1,\qquad
 J_n=\sum_l\|h_{n,l}\|_1 .
$$
The first norm uses the full absolute difference, without a
factor of $1/2$. For every $n\ge1$ we have $M_n\le D_n\le J_n$.
There is an absolute $c>0$ such that for all sufficiently
large $n$,
$$
 J_n\le\exp(-c\Phi(n)),\qquad
 \Phi(n)=\frac{(\ln n)^{9/4}}{(\ln\ln n)^{1/4}} .
$$
The infinite sum defines a law on the ternary integers with
density $\rho$ for Haar probability. For every fixed $1\le p<2$
there is $c_p>0$ such that for all sufficiently large $n$,
$$
 \sum_l\|h_{n,l}\|_p+\|\rho_n-\rho\|_p\le\exp(-c_p\Phi(n)).
$$

Fix $0<\delta<1$. For integers $1\le q\le n$, $0\le u\le n^{1-\delta}$,
keep $L_n$ and $Y_n\bmod 3^q$, replacing digits $q+1$ through
$n+u$ of $Y_n$ by independent uniform trits independent of
these data. The summed absolute difference of the joint masses
before and after replacement is at most $\exp(-c_\delta\Phi(q))$
for all sufficiently large $q$, with $c_\delta>0$.

**B. Prefix estimate.** For integers $0\le t<n$ put $r=n-t$ and
$$
 \begin{aligned}
 C_{n,r}(a,l)&=\mathbb E[1_{L_r=l}e_n(aY_r)],\\
 B_{n,r}(a)&=\sum_l |C_{n,r}(a,l)|,\\
 H&=\#\{j\ge0:n20^{-j}\ge\max(\sqrt n,400(t+1))\}.
 \end{aligned}
$$
Use integer $j$ in this count. Let $\mathcal F_r$ give the sums
of the successive disjoint pairs $(g_1,g_2),(g_3,g_4),\ldots$
among the first $r$ gaps and the last gap if $r$ is odd.
There are absolute $c,C>0$ and $K_0\ge2$ such that for every
integer $K\ge K_0$ satisfying
$$
 \ln n\ge CK^4\ln K,\qquad H\ge CK^3\ln K,
$$
and every primitive $a$,
$$
 B_{n,r}(a)\le\mathbb E|\mathbb E(e_n(aY_r)\mid\mathcal F_r)|
 \le\exp(-cKH\ln n).
$$

**Finite values.** The primitive maximizers at level 16 are
exactly $\pm2^{20}\bmod 3^{16}$. We have
$$
 \lfloor10^{10}M_{16}\rfloor=144094931,\qquad
 \lfloor10^{10}D_{16}\rfloor=1117486636 .
$$

## What it says

The prefix bound allows any complex weight of modulus at most
one on the whole list of pair totals. At $t=0$ this includes
every twist $\exp(i\tau L_n)$ uniformly in real $\tau$.
The proof first shows that many windows of remaining ternary
precision contain many long crossings of binary valuations.
At each such crossing, a short observation usually finds
many pairs where swapping the gaps can give cancellation.

The digit estimate controls averages over the exact totals.
On conditioning on a particular total of positive probability,
the first norm bound divided by that probability still applies.
The rate therefore survives, with a smaller constant, at any
sequence of totals of probability $\exp(-o(\Phi(n)))$ at
the native precision $n$.

## What it does not give

If $L_n=n$, every gap equals one. The conditional phase then
has modulus one. The prefix estimate also needs enough decrease
in precision. At $n=3r$ a choice of primitive frequency gives
$B_{3r,r}(a)\ge1-C\exp(-cr)$. The proof gives this example and
explains the loss from dropping the prefix phase in a moment bound.

The power $9/4$ is on the logarithm. This estimate does not
supply exponential decay in $n$, a numerical starting threshold,
or a bound for a prescribed integer orbit. Changing the carry
from one to any integer prime to three just multiplies every
offset by a ternary unit, permuting residues and frequencies.
The estimates alone cannot distinguish such carries.

## What was on file and what is new

[[../library/tao_2019_almost_all_orbits/proposition_1_17|Tao's Proposition 1.17 bounds the primitive coefficients by every fixed inverse power]].
Reversing the independent gaps preserves their joint law and
their sum. [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2) keeps the total and allows a square root number of extra digits]]
at every fixed inverse power. The proof of
[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_index|L13732 (a1) gives a stationary lifting error of order at most exp(-b ln² n)]]
for a range of $b>0$. The exponent here has the additional
factor $(\ln n/\ln\ln n)^{1/4}$ over $\ln^2 n$.
[[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_index|L13793 treats a linear excess of digits]]
at a different rate with a finite-place Subspace Theorem input.

At multiplier three and carry one, $B_{n,r}$ here is the row
sum $\gamma_{n,r}$ of
[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|L13759 (a2), which estimates the deficit at fixed block length]].
Its part (a3) treats the iterated kernels. For prefixes that
traverse enough scales, we bound the average modulus from
above with pair totals revealed.
The obstruction at $n=3r$ is a special case of
[[theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_index|L1169's coherent early prefixes]].
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 gives marginal convergence below the second moment and linear second moment growth]].
For $1\le p<2$ we also sum the digit errors over the exact
totals. The restriction $p<2$ matters, as
[[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_index|L15046 gives a positive floor on every collision increment]].

**The search behind "new".** On 2026-12-26 the search covered
the ledger, theory, research, and library Markdown for Syracuse
Fourier and multiplicative estimates, primitive frequencies,
joint digit mixing, sparse crossings, simultaneous sparse scales,
the exponent $9/4$ with iterated logarithms, and the two level-16
floors. It also considered the digit iteration in
`paper/parts/p07_machinery/ternary_digits.tex`. These are
comparisons within that scope. No literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The two estimates,
the crossing argument, and the finite recurrences come from
a supplied working text. An anonymous reader reported checking
the proofs and replaying the finite calculation. That reader's
model and independence from the writer and card author are
unestablished. Two separate Astra readers reconstructed the
walk argument. One gave the shorter transfer retaining both
totals and the interpolation below two. The other checked the
arithmetic application, supplied the successive-difference
basis, and derived the extra-digit range. The card author
rederived the crossing and selection estimates, the use of the
grid with that basis, the transfer and its extensions, the
separate shift comparisons, and the enclosure bounds. A separate
Astra implementation checks the finite table. No inference rests
on the anonymous report alone. No formal proof or independent
verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_index|L15365 (8) bounds the number of sparse windows]]
with $\eta=10^{-5}$ in the prefix proof. Both digit results
use that prefix proof. The spacing argument of L13759 (a1)
is derived here. The comparisons above supply no premises.
The numerical computation is used only for the finite values.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_proof|the proof of both estimates and the finite recurrences]].
The [[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence/_index|integer checks]]
enclose the primitive peaks and first norms through level 16
and test the crossing and digit identities on small words.
They do not test the eventual bounds. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence/main.py
```

## Roadmap

To obtain the power bound in
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150 through its joint Fourier hypothesis]],
one would need uniform exponential decay for the linear twists.
The conditions in B above give $H=O(\ln n)$ and
$K=O((\ln n)^{1/4})$ even at full depth.
[[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_index|L15388 (B,C)]]
gives the same prefix estimate for sufficiently large $K$
with just $H\ge CK^3\ln K$. For fixed $0<\delta<1$ and
$t\le n^{1-\delta}$ this permits $K$ of order
$(\ln n/\ln\ln n)^{1/3}$. In the joint digit estimates
this replaces $\Phi(n)$ by $(\ln n)^{7/3}/(\ln\ln n)^{1/3}$
throughout, with adjusted constants. This still does not
control the linear number of entries in
[[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|L1152's proposed budget]].
[[research/models_computation/tao_power_rate/arithmetic_limits|The arithmetic limits of pairwise depth bounds]]
explain why controlling each crossing separately is insufficient.
