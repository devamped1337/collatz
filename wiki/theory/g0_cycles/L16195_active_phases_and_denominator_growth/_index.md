---
name: theory/g0_cycles/L16195_active_phases_and_denominator_growth
desc: |
  For a ceiling word of short excess width, the number
  of active roots of unity determines the leading logarithm
  of the reduced return denominator. The lower asymptotic
  for primitive words with growing common divisor is sharp.
  For primitive words with prime-power common divisor a wider
  window suffices for an exponential lower bound in the odd count.
tags: []
sources: []
id: L16195
statement: |
  Write lg=log_2 and theta=lg 3. Take a cyclic word of p>=1
  positive integer gaps g_i, A_j=sum_(0<=i<j) g_i, S=A_p,
  d=gcd(p,S), P=p/d, U=S/d. Require S=ceil(p theta).
  For 0<=j<p put E_j=P A_j-U j, e=min E_j, W=max E_j-e.
  Let R be sum_j Z^(E_j-e) after dividing out all monic
  cyclotomic factors with multiplicity, retaining content.
  Put r=deg R. The periodic rational solution x_j of
  2^g_j x_(j+1)=3x_j+1 has x_0=N/D, D=2^S-3^p,
  N=sum_j 2^A_j 3^(p-1-j), common denominator Q=D/gcd(D,N)
  and odd log range H=lg((max x_j)/(min x_j)).
  Asymptotics are for p tending to infinity, uniform in d.
  Let L=W-P+1. For each value E put
  I_E={floor(j/P) : E_j=E}. Count in Lambda each d-th root
  of unity z for which sum_(h in I_E) z^h is nonzero for
  some E. A primitive word is not a proper repetition.
  (a) For L<=P/(lg p)^(33/8),
  lg Q=theta P Lambda + O(Lambda sqrt(P(1+L) lg p)).
  (b) In (a) for primitive words with d tending to infinity,
  lg Q >= (theta/2-o(1)) P (ln d)^2/ln ln d. The leading
  constant is attained asymptotically on a family with
  d=P^(1-o(1)), r=P^o(1), H<5/2.
  (c) For primitive ceiling words with d>1 a prime power
  and L=o(P/lg p), lg Q >= (theta-o(1)) P phi(d)
  >= (theta/2-o(1)) p, where phi is Euler's totient.
  (d) For any ceiling word put J=ceil(4 lg(3p)). If P>=512
  and 4(1+2J)L<=P then lg Q>P/2. Under the same conditions
  for primitive words with d>1 a prime power,
  lg Q>P/2+P phi(d).
  [map: shortcut T on integers and rationals of odd denominator]
status: proved
tier: 0
depends_on: [L16194]
created: 2026-12-27T11:50:22Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16195_active_phases_and_denominator_growth

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16195_active_phases_and_denominator_growth/_proof|_proof]]: Folding the block indicators isolates the active orders.
Resultants control numerical cancellation even when factors share
primes. A construction using distinct prime block periods attains
the lower asymptotic for primitive words of short excess width.

[[theory/g0_cycles/L16195_active_phases_and_denominator_growth/evidence/_index|evidence/]]: Check active orders, cancellation and reduced denominators on marked words.

***

**For short excess width, each active root contributes the same leading amount to the logarithm of the return denominator.**

## Statement

Put $\lg=\log_2$ and $\theta=\lg 3$. Take a cyclic word of $p\ge1$ positive integer gaps $g_i$. Define

$$
 A_j=\sum_{0\le i<j}g_i,\quad S=A_p,\quad
 d=\gcd(p,S),\quad P=p/d,\quad U=S/d.
$$

Require the ceiling $S=\lceil p\theta\rceil$. For $0\le j<p$ put $E_j=PA_j-Uj$, $e=\min_j E_j$, $W=\max_j E_j-e$. Divide all monic cyclotomic factors out of $B(Z)=\sum_{j<p}Z^{E_j-e}$ with multiplicity, retaining content in the residual polynomial $R$. Let $r=\deg R$.

The periodic solution of $2^{g_j}x_{j+1}=3x_j+1$ has positive rational odd sites with $x_0=N/D$, common reduced denominator $Q$ (written $Q_w$ in the proof) and binary log range $H$, where

$$
 D=2^S-3^p,\quad N=\sum_{j<p}2^{A_j}3^{p-1-j},\quad
 Q=D/\gcd(D,N),\quad H=\lg\frac{\max_j x_j}{\min_j x_j}.
$$

All asymptotics are as $p\to\infty$, uniformly in $d$ subject to the stated conditions.

Put $L=W-P+1\ge0$. For each deviation value $E$ let $I_E=\{\lfloor j/P\rfloor:E_j=E\}$. A $d$-th root of unity $\zeta$ is active if $\sum_{h\in I_E}\zeta^h\ne0$ for at least one $E$. Let $\Lambda$ count all active roots, including $1$. A word is primitive if it is not a proper repetition.

**(a)** If $L\le P/(\lg p)^{33/8}$, then

$$
 \lg Q=\theta P\Lambda+
 O\left(\Lambda\sqrt{P(1+L)\lg p}\right).
$$

**(b)** In (a), for primitive words with $d\to\infty$,

$$
 \lg Q\ge(\theta/2-o(1))P\frac{(\ln d)^2}{\ln\ln d}.
$$

Here $\ln$ is natural. A family with $d=P^{1-o(1)}$, $r=P^{o(1)}$ and $H<5/2$ attains the leading constant asymptotically.

**(c)** For primitive ceiling words with $d>1$ a prime power, the wider hypothesis $L=o(P/\lg p)$ suffices for

$$
 \lg Q\ge(\theta-o(1))P\varphi(d)\ge(\theta/2-o(1))p,
$$

where $\varphi$ denotes Euler's totient.

**(d)** For any ceiling word let $J=\lceil4\lg(3p)\rceil$. If $P\ge512$ and $4(1+2J)L\le P$, then $\lg Q>P/2$. Under these same conditions, for primitive words with $d>1$ a prime power, $\lg Q>P/2+P\varphi(d)$.

## What it says

The [proof](_proof.md) groups equal deviations by blocks of $P$ dates. Inactive orders cancel from the numerator jointly. At active orders a resultant bounds how much cancellation can remain. Distinct numerical factors may share primes, so the lower estimate uses a divisibility inequality.

For a primitive word the least common multiple of the active orders is $d$. Charging each exact prime power dividing $d$ to an order containing it gives the lower constant in (b). Shifting dates on separate prime periods realizes that constant with bounded odd range.

## What it does not give

Activity alone does not guarantee nonvanishing of every auxiliary resultant. The proof uses degree, coefficient size or the top prime-power order to justify nonvanishing. The sharp family consists of rational returns. Neither the asymptotic nor the finite exclusion covers every integer cycle candidate.

## What was on file and what is new

[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_index|L15391]] uses a matrix rank under restrictions on pieces and periods in residue order. [[theory/g0_cycles/L15739_denominators_at_small_total_excess/_index|L15739]] studies small total excess for primitive returns. Here the width condition permits arbitrary placements of the varying dates in the blocks, and (a) includes repetitions.

## Standing

Proved, tier 0. The statement and proof adapt internal notes on surviving phases of ceiling words. The card author derived the folding, norm bounds, primitive phase count, sharpness construction and finite exclusion from the integral estimates below. A GPT-6.3 Astra reader independent of the source writer and card author examined the source proof and verifier logic, taking the finite arithmetic certificates as inputs. The reading did not rerun the examples or review this adaptation.

**Dependency roles.** [[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_index|L16194]] supplies separation at short approximating denominators, the size of $P$, the explicit inequality for (d) and the two prime sums in (b).

## How to verify

In (13) cancel the inactive product before estimating the active factors. Check all three nonvanishing tests in (17), including the reduction of an extreme coefficient modulo a prime different from the base prime of $d$. For (18) check the possible common prime factors. Run the [finite checks](evidence/_index.md) from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16195_active_phases_and_denominator_growth/evidence/main.py
~~~

The word sweep through duration twelve, the balanced and overlapping block examples and the finite exclusion example test the identities. They give no cutoff for the asymptotics.

## Roadmap

[[theory/g0_cycles/L16196_roots_and_odd_range/_index|L16196]] uses the identity-order argument on $R$ without the width restriction. For a positive integer cycle $Q=1$, so each applicable strict lower bound for $\lg Q$ excludes that word.
