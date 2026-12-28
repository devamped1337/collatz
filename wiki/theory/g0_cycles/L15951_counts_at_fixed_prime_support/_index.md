---
name: theory/g0_cycles/L15951_counts_at_fixed_prime_support
desc: |
  The complete carry count has a least period determined
  by the orders at the primes and their least common
  multiple. A divisor bound tests full coverage even
  when the modulus has repeated prime factors.
tags: []
sources: []
id: L15951
statement: |
  For m>1 coprime to 6, r>=2, let n_d=ord_d(2), n_1=1.
  Count ordered independent x_i mod n_m, 1<=i<r, with
  3^(r-1)+sum_i 3^(r-1-i) 2^x_i = rho mod m by V_rho(r,m).
  Set R=rad(m), w_p=v_p(2^n_p-1), b_p=v_p(n_R),
  D(m)=prod_{p^k || m} p^min(k,w_p+b_p), D=D(m), h=m/D.
  (a) n_D=n_R, n_m=h n_R. V_rho(r,m)=h^(r-2)V_rho(r,D)
  and D is the least positive period in rho of the count.
  (b) G_d=n_d sum_{t|d} mu(d/t)t/n_t is nonnegative,
  positive for d>1 exactly when D(d)=d. For r>=3,
  |m V_rho(r,m)/n_m^(r-1)-1| <=
  sum_{1<d|D} G_d^((r-1)/2)/n_d^(r-2), unchanged if
  summed over 1<d|m. At r=3 the sum is m/n_m-1 and
  equality for some rho holds iff -3 is a power of 2 mod m.
  (c) A sum below one suffices for full coverage. It is
  unnecessary. Full coverage holds for r>=D, hence
  eventually uniformly at fixed prime support. This
  concerns complete counts only.
  [map: exact (3x+1)/2^e steps]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15951_counts_at_fixed_prime_support

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15951_counts_at_fixed_prime_support/_proof|_proof]]: Lift powers above the radical, detect a primitive
frequency by differences in each prime coordinate,
and sum the second moments by reduced denominator.

[[theory/g0_cycles/L15951_counts_at_fixed_prime_support/evidence/_index|evidence/]]: Check induced phases, all counts from two through
five letters, primitive moments and the distinction
between complete counts and positive gaps.

***

**At fixed prime support, raising the prime powers
eventually changes every complete count by the same
factor.** The point where this happens for one prime
depends on the other primes.

## Statement

For an integer $m>1$ coprime to six let $n_d$ be the order
of two modulo $d$ for $1<d\mid m$, with $n_1=1$. Write
$n=n_m$. For $r\ge2$ integral count all ordered tuples
$x_1,\dots,x_{r-1}$ independently modulo $n$ satisfying
$$
 3^{r-1}+\sum_{i=1}^{r-1}3^{r-1-i}2^{x_i}
 \equiv\rho\pmod m
$$
by $V_\rho(r,m)$, as a function of the integer $\rho$.
Set $R=\operatorname{rad}(m)$ and
$$
 w_p=v_p(2^{n_p}-1),\qquad b_p=v_p(n_R),\qquad
 D=D(m)=\prod_{p^k\Vert m}p^{\min(k,w_p+b_p)},\qquad
 h=m/D.
$$

**(a)** We have $n_D=n_R$, $n=h n_R$, and
$$
 V_\rho(r,m)=h^{r-2}V_\rho(r,D).                       \tag{1}
$$
The least positive period in $\rho$ is $D$ for every
$r\ge2$. The indicator of a positive count can have a
smaller period.

**(b)** With $\mu$ the Möbius function, put
$$
 G_d=n_d\sum_{t\mid d}\mu(d/t)t/n_t .
$$
Then $G_d\ge0$. For $d>1$ we have $G_d>0$ exactly when
$D(d)=d$, using the prime support of $d$. For $r\ge3$,
$$
 \left|\frac{mV_\rho(r,m)}{n^{r-1}}-1\right|
 \le \sum_{\substack{d\mid D\\d>1}}
       \frac{G_d^{(r-1)/2}}{n_d^{r-2}} .              \tag{2}
$$
Both sides are unchanged on replacing $m$ by $D$. The
sum can equally run over all $d>1$ dividing $m$. At
$r=3$ it equals $m/n-1$, with equality in (2) for
some $\rho$ exactly when $-3\in\langle2\rangle\bmod m$.

**(c)** If the sum in (2) is less than one then every
residue occurs. This condition is sufficient only.
Every $r\ge D$ gives full coverage, so one threshold
works for all moduli with the same prime support.

## Limits of coverage

At $r=3$ every residue occurs modulo $55$, but $61$
residues are absent modulo $275$, including $3$.
The order at $11$ contributes a factor of five to
$n_{55}$, so $D(275)=275$. Also $25\mid275$ while
$D(25)=5$ and $G_{25}=0$.

Even for $m\mid2^E-3^r$, a word of $r$ positive gaps
of sum $E$ has strictly increasing prefix sums
$1\le x_1<\cdots<x_{r-1}<E$. With $E=8$, $r=4$,
$m=25$, the complete count covers every residue.
The words miss $2,13,17,24$ and their zero counts
at $5$ and $25$ are $11$ and $3$. Neither (1) nor
the coverage conclusion passes to these words.
This gives no existence or exclusion of cycles.

## What was on file and what is new

[[theory/g0_cycles/L349_ccet_order_leverage/_proof|L349, Section 3]]
gives the squarefree bound and examples of equality.
Here divisors distinguish the frequencies at prime
powers, and (1) gives the minimal modulus for the
complete counts. The distinction matters for the
[[theory/g0_cycles/L367_rc0_statement/_proof|L367 (U7) sieve]].

## Standing

Proved at tier 0 by Plasma AI. The working text
*Complete residue counts with repeated prime factors*
supplied the divisor bound and the lifting formula.
Two separate source readers checked both. A further
GPT-6 reader independent of the source writer checked
the frequency and lifting arguments and supplied the
least period proof, the equality criterion and the
coverage threshold. The card author (GPT-6) derived
these arguments throughout. A GPT-6 reader independent
of the source writers and the card author checked
the complete proof, including minimality, and the
frequency repair. No verification record is filed.

**Dependency roles.** The proof is elementary and
self-contained. L349 and L367 are comparisons only.

## How to verify

In the [[theory/g0_cycles/L15951_counts_at_fixed_prime_support/_proof|proof]]
check the lifting multiplicity and the simultaneous
nonvanishing of the primitive factors. The
[[theory/g0_cycles/L15951_counts_at_fixed_prime_support/evidence/_index|finite checks]]
compare all residue counts with their periods and
include a test of the induced character.

## Roadmap

For positive gaps of fixed total, the remaining
problem is to decide which lifts can occur together
in the required order.
