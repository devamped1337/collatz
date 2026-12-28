---
name: theory/g0_cycles/L16073_closure_of_rational_cycles
desc: |
  Positive rational cycles approximate exactly the real and
  2-adic paths above a floor, with independent 3-adic unit
  and finite-prime data. The closure persists under the
  odd-run valuation bound and prescribed divisibility of the
  least-period determinant.
tags: []
sources: []
id: L16073
statement: |
  Write A_0(t)=t/2, A_1(t)=(3t+1)/2 and T(u)=A_(u mod 2)(u)
  on Z_2. From (r,u) in R x Z_2 iterate (A_(u mod 2)(r),T(u))
  to get (r_i,u_i), starting at i=0. D_X requires r_i>=X for
  every i>=0. E_X also requires r_i+1>=2^v2(u_i+1) throughout,
  with v2(0)=infinity. Take D_X for X>=1 or E_X for X>=3.
  (a) Fix n>=0 and require the floor only through n. In the
  E case require the extra bound for i<n and either n=0 or
  u_(n-1) even. Given epsilon>0, m>=1, a unit v mod 3^m, any
  positive moduli L,J,M with gcd(M,6)=1 and any classes mod
  L,J,M, there are nonintegral positive rational T-cycle
  points x of odd denominator with arbitrarily large least
  periods N, r<x<r+epsilon, x=u mod 2^n, x=v mod 3^m and
  (x,x) in the chosen set. If the N departure bits have K
  ones and compose in time order to t -> 3^K t/2^N+c,
  then 2^N>3^K and N,K,c have the prescribed classes.
  (b) For any finite set F of primes >=5 and positive d
  supported on F, restrict these nonintegral periodic points
  in the chosen set to denominators prime to F and
  d dividing 2^N-3^K. Their diagonal closure in
  R x Z_2 x Z_3 x product_(p in F) Z_p is exactly the
  chosen set times Z_3^* times product_(p in F) Z_p.
  [map: shortcut T on odd-denominator rationals]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16073_closure_of_rational_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16073_closure_of_rational_cycles/_proof|_proof]]: Build the end of the word backwards from the target. Short
pairs adjust the intercept without changing the slope and
a unique longest odd run forces least period.

[[theory/g0_cycles/L16073_closure_of_rational_cycles/evidence/_index|evidence/]]: Construct exact cycles with specified floor, parities, and
residues. Replay the reduced numerator and test least
period, including cancellation at five.

***

**A rational cycle can follow any admissible finite prefix and
meet independent residue targets while respecting the floor
on the entire cycle.**

## Statement

Write $A_0(t)=t/2$, $A_1(t)=(3t+1)/2$, and $T(u)=A_{u\bmod2}(u)$
on $\mathbb Z_2$. This includes rationals of odd denominator.
From $(r,u)\in\mathbb R\times\mathbb Z_2$ iterate
$$
 (r_0,u_0)=(r,u),\qquad
 (r_{i+1},u_{i+1})=(A_{u_i\bmod2}(r_i),T(u_i)).
$$
Let $D_X$ require $r_i\ge X$ for every $i\ge0$. In $E_X$
require also
$$
 r_i+1\ge 2^{v_2(u_i+1)}\qquad(i\ge0),                       \tag{1}
$$
where $v_2(0)=+\infty$. Choose $B=D_X$ with $X\ge1$ or
$B=E_X$ with $X\ge3$.

**(a) Finite prefixes.** Let $n\ge0$ be an integer. Suppose
$r_i\ge X$ for $0\le i\le n$. For $E_X$ suppose also that (1)
holds for $0\le i<n$ and that $n=0$ or $u_{n-1}$ is even.
Fix $\epsilon>0$, an integer $m\ge1$, and a unit $v$ modulo
$3^m$. Choose positive integers $L,J,M$ with $\gcd(M,6)=1$
and arbitrary classes $\nu,\kappa,c_*$ modulo $L,J,M$ respectively.

There are nonintegral positive rationals $x$ of odd denominator
with $(x,x)\in B$, periodic for $T$ with arbitrarily large
least periods $N$, such that
$$
 r<x<r+\epsilon,\qquad x\equiv u\pmod {2^n},\qquad
 x\equiv v\pmod {3^m}.
$$
If the first $N$ departure parities of $x$ contain $K$ ones
and compose in time order to $t\mapsto 3^K t/2^N+c$, then
$$
 2^N>3^K,\qquad N\equiv\nu\pmod L,\qquad
 K\equiv\kappa\pmod J,\qquad c\equiv c_*\pmod M .
$$

**(b) Closure.** Let $F$ be any finite set of primes at least
five and $d\ge1$ any integer supported on $F$. Take all
nonintegral positive periodic rationals $x$ of odd denominator
prime to every $p\in F$, with $(x,x)\in B$ and
$d\mid 2^N-3^K$ for the least period. In
$\mathbb R\times\mathbb Z_2\times\mathbb Z_3\times
\prod_{p\in F}\mathbb Z_p$ the closure of their diagonal images is
$$
 B\times\mathbb Z_3^\times\times\prod_{p\in F}\mathbb Z_p .
$$

## What it says

The [proof](_proof.md) makes a single longest odd run, so
the divisibility in (b) holds before any repetition of the
period. Real and 2-adic targets have to agree on the floor
test and, when imposed, (1). The other coordinates vary
independently. In particular every closed condition in this
product that holds on all the indicated rational points holds
on the entire displayed set.

## What it does not give

The construction allows the reduced denominator to grow.
It gives no ordinary integer cycle, no bound for the period
needed at a specified precision, and no obstruction to using
arithmetic conditions outside the fixed set of places.

## What was on file and what is new

[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753(a4)]]
imposes divisibility with regular depth and bank restrictions.
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]
studies sharpness of an odd-count bound under (1).
[[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/_index|L15449]]
approximates certain odd integer starts from below by points
whose first images are periodic. Here the approximant itself
is periodic and approaches from above. The target includes
independent local coordinates. The regular depth restrictions
of L13753 are absent. These comparisons are internal.

## Standing

Author-recorded at tier 0. A research writer supplied the
finite-prefix construction and closure argument in working
notes. The GPT-6 card author read those arguments, derived
the proof here including the least-period condition, and
wrote the [finite checks](evidence/_index.md). No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof uses no other claim as a
premise. It derives the parity and residue facts it needs.

## How to verify

Check that the choice of the last blocks respects the real
floor in reverse. At the joins inspect all odd runs, then
check which pieces can vary after the slope bound has been
set. In part (b) allow for the full valuation lost when
dividing by $1-3^K/2^N$. Run the [checks](evidence/_index.md).

## Roadmap

The closure calculation is complete. It leaves the cost in
denominator and period of matching increasing precision
undetermined.
