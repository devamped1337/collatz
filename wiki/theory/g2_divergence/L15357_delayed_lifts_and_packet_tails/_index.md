---
name: theory/g2_divergence/L15357_delayed_lifts_and_packet_tails
desc: |
  The full logarithmic transform has conductor exponent 1/135
  for any fixed even octal offsets. In the signed packet test,
  centered differences of size at least 2^(31n/25) have vanishing
  norm. The same cutoff follows from L15045 alone. The norm
  for smaller differences remains uncontrolled.
tags: []
sources: []
id: L15357
statement: |
  For n>=2 take N=8^(n-1), e(u)=exp(2 pi i u), and fixed
  o_i in {0,2,4,6}. Let L_n be the base-9 logarithms modulo
  8^n of (1+sum_(1<=i<n) (o_i+e_i)(8/9)^i)/9 with e_i
  binary. Set F_n(t)=2^(1-n) sum_(a in L_n) e(ta/N).
  For t nonzero modulo N, |F_n(t)| <= (7/5)(N/gcd(t,N))^(-eta)
  with eta=1/135 or 100/14893.
  For n>=16 take any A contained in L_n. Let B be the base-9
  logarithms modulo 8^n of integers x=1 mod 8, x!=1,
  |x|<=2^floor(sqrt(n)). Set R=2^floor(401n/200), J=N/R.
  For -N/2<=d<N/2 let C_d count pairs in A x B with
  a-b=d mod N. For each c mod J sum C_d times the mean of
  e(td/N) over 0<=t<R, over d=c mod J with |d|>=2^(31n/25),
  obtaining Z^far_c. Its Euclidean vector norm is at most
  |B|(15 sqrt(n) 2^(-delta n/2) + 6 2^(-n/240)).
  For eta=1/135 use delta=47/40200, giving norm <1/64
  for n>=3000000. Using only the 100/14893 decay gives
  delta=5221/8875800 and norm <1/64 for n>=12000000.
  [map: binary digits of the 9/8 recurrence]
status: proved
tier: 0
depends_on:
  - L15045
created: 2026-12-26T05:27:19Z
updated: 2026-12-26T05:27:19Z
---

# theory/g2_divergence/L15357_delayed_lifts_and_packet_tails

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/_proof|_proof]]: Keep several octal places of a derivative when exposing one
binary choice. Combine interval counts from Fourier inversion
with a separate count in each packet class.

[[theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/evidence/_index|evidence/]]: Integer upper iteration from the constant vector on 29 grids,
with Arb bounds for the cosine weights. The quick check covers
the 14 grids of depths two and three.

***

**One count controls how many pairs fit an interval and another
controls how many can contribute to the same packet class.**

## Statement

Put $e(u)=\exp(2\pi i u)$, $n\ge2$, and $N=8^{n-1}$. With
$o_i\in\{0,2,4,6\}$ fixed and $e_i\in\{0,1\}$ free, take
$$
 L_n=\left\{\log_9\left(
 \frac{1+\sum_{1\le i<n}(o_i+e_i)(8/9)^i}{9}
 \right)\bmod N\right\}.
$$
The argument is taken modulo $8^n$. Zero offsets give the odd
legal starts of $8M_{i+1}=9M_i-e_i$ with $e_0=1$, in log
coordinates. The normalized full transform satisfies
$$
 F_n(t)=2^{1-n}\sum_{a\in L_n}e(ta/N),\qquad
 |F_n(t)|\le\frac75(N/\gcd(t,N))^{-1/135}
 \quad(t\ne0\bmod N).
$$

For $n\ge16$ choose any $A\subseteq L_n$. This includes deleting
the words whose binary choices are constant from index
$\lfloor n/2\rfloor$ onward. Mark the logarithms $B$ of all
signed integers $x\equiv1\bmod8$, $x\ne1$,
$|x|\le2^{\lfloor\sqrt n\rfloor}$. Put
$R=2^{\lfloor401n/200\rfloor}$ and $J=N/R$. Let $C_d$ count
pairs in $A\times B$ with $a-b=d\bmod N$, using
$-N/2\le d<N/2$. Take
$$
 D_R(d)=\frac1R\sum_{0\le t<R}e(td/N),\qquad
 Z^{\rm far}_c=\sum_{\substack{d\equiv c\bmod J\\
 |d|\ge2^{31n/25}}} C_d D_R(d) .
$$
With the Euclidean norm on the $J$ classes,
$$
 \|Z^{\rm far}\|_2\le
 |B|\left(15\sqrt n\,2^{-\delta n/2}+6\,2^{-n/240}\right).
$$
Use $\delta=47/40200$, giving norm below $1/64$ for
$n\ge3000000$. Using exponent $100/14893$ instead gives
$\delta=5221/8875800$, with the same norm threshold for
$n\ge12000000$. These are sufficient lengths.

## What it says

In the [[research/kills_and_linear_floor/open_leads|base-9 phase test, item 10]]
the full packet quantity is the squared norm with all differences
included. Removing the displayed tail changes the norm by $o(1)$.
Thus a fixed margin below one for the remaining norm on arbitrarily
large lengths suffices for the full test. The better rate couples
the lifts of the two binary choices for up to five octal places.

## What it does not give

The bound on $F_n$ concerns the full chart. Pruning enters only
after counting exponents in intervals. The tail estimate holds even
for the offsets following the orbit of 9. It gives no bound below
one on the near norm, which includes the zero shift. In particular
it does not exclude a positive integer greater than one that follows
the binary alphabet forever.

## What was on file and what is new

Item 10 reports a cutoff $2^{1.49n}$. L15045 bounds the full
transform with exponent $1/148.93$ and has better constants for
several residue classes. Counting inside each class also gives
the cutoff $2^{1.24n}$ with that exponent. The delayed lift
improves the decay and the resulting tail bound.

**The search behind "new".** The ledger, theory, research and library
cards were searched on 2026-12-26 for `L15045`, `148.93`,
`1.49 n`, `1.24 n`, `401n/200`, and `47/40200`. The comparison
is with those two arguments. No literature search or claim of
priority is made.

## Standing

Proved, tier 0, recorded by Plasma AI. The delayed lift and the
class count come from an Astra working note. A separate report
attributed to Fable checked both arguments on paper without
replaying the numerical certificate. Independence from the writer
and the card author is unverified. The card author read the two
arguments, derived the lift using integer powers, implemented the
grid inequalities afresh, and derived the explicit bounds for
both exponents. A second Astra reader checked the proof and
verifier source. No proof step relies on the report alone.
No formal proof or independent verification record is filed.

**Dependency roles.** The [[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_index|full transform bound of L15045]]
supplies the $100/14893$ exponent through its paired weights.
The proof explains the offset extension and derives the
$1/135$ rate separately.

## How to verify

Read the [[theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/_proof|lift, interval, and packet estimates]].
Run the [[theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/evidence/_index|29 grid certificates]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/evidence/main.py
```

## Roadmap

The [[research/kills_and_linear_floor/open_leads|signed estimate in item 10]]
still needs control of the differences $|d|<2^{31n/25}$ for
the actual marked integers and the pruned zero-offset chart.
