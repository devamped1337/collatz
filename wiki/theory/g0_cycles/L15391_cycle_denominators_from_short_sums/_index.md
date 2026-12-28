---
name: theory/g0_cycles/L15391_cycle_denominators_from_short_sums
desc: |
  With coprime totals the logarithm cancelled from the cycle
  denominator is at most 64 p^(1-1/m) for m constant pieces
  in residue order. With the cut and period bounds below,
  a rational matrix rank determines the leading fraction
  retained even when the totals have a common factor.
tags: []
sources: []
id: L15391
statement: |
  Binary log. For a period p>1 of positive integer gaps g_i,
  take A_i=sum_(j<i) g_j from j=0, p<S=A_p<2p. Let Q be the
  reduced denominator of the p-periodic rational solution of
  2^g_i x_(i+1)=3x_i+1. Put U=max(2^S,3^p), Delta=|2^S-3^p|,
  g=gcd(S,p), p'=p/g, S'=S/g. Rotate to a minimum of A_i-iS/p
  and restart A_0=0. Put c(-ia mod p)=floor(A_i-iS/p), for
  any a=S' mod p' coprime to p, in linear order 0 to p-1.
  (a) If g=1 and c has m maximal constant pieces, then
  log(Delta/Q)<=64 p^(1-1/m), using L328 for Q=1, m>1.
  For m=o(log p), log Q/log Delta tends to one without L328.
  (b) Allow g>=1. On m consecutive pieces cut at every multiple
  of p', let c have respective periods q_j as in L15389. Put
  R=sum_j q_j, D={q_j}, w=sum_(q in D) q,
  W=sum_j max(w,q_j max D), b=m-g+1. If mWR=o(p) and
  b=o(log p), then log Q=(1+o(1))(h/g) log U for integers
  1<=h<=g given by the rank in the proof. The absolute error
  is o(p/g) if also b log(2g)=o(log p).
  (c) Instead let R,d and 1+D_0 be at most fixed powers of log p,
  with d a positive integer, every cut at circular distance at
  most D_0 from a multiple of p/d. Then log Q=(h/g) log U
  + O(sqrt(p) (log p)^O(1)), again for 1<=h<=g.
  (d) With bounded R, primitive families attain h/g=3/4 at g=4
  and h/g=1/2 at g=2 on either side of log 3, the latter even
  at |S/p-log 3|=O(p^(-2)). Both signs are allowed throughout.
  [map: odd returns of 3x+1 on rationals of odd denominator]
status: proved
tier: 0
depends_on: [L15389, L328]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15391_cycle_denominators_from_short_sums

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_proof|_proof]]: A product of differences restricts the numerator to positions
near the cuts. A change of basis bounds an integral matrix.
Its nonzero eigenvalues control all surviving factors at once.

[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/evidence/_index|evidence/]]: Compare matrix rank with polynomial division and check the
finite denominator bounds for both shifts on signed laps,
including primitive words of ranks two and three.

[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/examples|examples]]: Primitive gap lists attain rank fractions three quarters and
one half. Both families have bounded piece costs and occur
on both sides of the critical slope.

***

**For coprime totals a sublogarithmic number of constant
pieces suffices to retain asymptotically the entire logarithm
of the denominator before cancellation. For general totals
the retained fraction can be strictly between zero and one,
even on primitive words.**

## Statement

Use binary logarithms. Let $p>1$ be a period of a list of
positive integer gaps $g_i$. Take $A_0=0$, $A_{i+1}=A_i+g_i$,
$S=A_p$ and $p<S<2p$. The odd return equations
$$
             2^{g_i}x_{i+1}=3x_i+1
$$
have a unique $p$-periodic rational solution. Use its common
reduced denominator $Q>0$ and put
$$
 \begin{aligned}
 U&=\max(2^S,3^p),\qquad \Delta=|2^S-3^p|,\\
 g&=\gcd(S,p),\qquad p'=p/g,\qquad S'=S/g .
 \end{aligned}
$$
Both signs of $2^S-3^p$ are allowed. The lap can repeat a
shorter lap. Rotate to any minimum of $A_i-iS/p$ and restart
the cumulative sums there at zero. Choose any integer $a$
coprime to $p$ with $a\equiv S'\bmod p'$. Set
$$
 u_i=(-ia\bmod p),\qquad c(u_i)=\lfloor A_i-iS/p\rfloor.
$$
Use the list $c(0),\ldots,c(p-1)$ in linear order.

**(a) Constant pieces.** If $g=1$ and this list has $m$
maximal constant pieces, then
$$
                \log(\Delta/Q)\le64 p^{1-1/m}.
$$
When $m=1$ we have $Q=\Delta$. When $m=o(\log p)$ we have
$\log Q/\log\Delta\to1$ as $p\to\infty$. The finite bound at
$Q=1$, $m>1$ uses [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]].
The limit and the finite estimate for $Q>1$ do not need it.

**(b) Periodic pieces.** Allow arbitrary $g$ and use
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_index|the partitions of L15389]].
Take $m$ nonempty consecutive pieces with cuts including
every multiple of $p'$. On piece $j$ require that $c$ be the
restriction of a sequence of positive integer period $q_j$.
Set
$$
 \begin{aligned}
 D&=\{q_j:1\le j\le m\},\qquad k=|D|,\qquad H=\max c,\\
 w&=\sum_{q\in D}q,\quad R=\sum_{j=1}^m q_j,\quad
 W=\sum_{j=1}^m\max(w,q_j\max D),\quad b=m-g+1.
 \end{aligned}
$$
Suppose $p\to\infty$, $mWR=o(p)$ and $b=o(\log p)$.
There are integers $1\le h\le g$ such that
$$
                \log Q=(1+o(1))\,\frac hg\log U .
$$
The integer may vary along the sequence. The error is relative,
and is also $o(p/g)$ in absolute value if
$b\log(2g)=o(\log p)$.

**(c) Cuts near a grid.** Replace the two asymptotic hypotheses
on $mWR$ and $b$ by the following. For an integer $d\ge1$
and a real $D_0\ge0$, every cut is at circular distance at
most $D_0$ from a multiple of $p/d$ modulo $p$. The quantities
$R,d,1+D_0$ are bounded by a fixed power of $\log p$. Then
$$
      \log Q=\frac hg\log U+O\big(\sqrt p\,(\log p)^{O(1)}\big),
      \qquad 1\le h\le g .
$$
The constants here can depend on that fixed power. This
includes the prime examples of L15389(c) with many
disagreements at every nonzero lag.

In (b) and (c) the fraction $h/g$ is the rational rank
divided by the dimension of the multiplication matrix in
[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_proof|the proof, (4) and (5)]],
with the choices in Sections 4 and 6 respectively. Equation
(7) there is a finite two-sided estimate for any admissible
approximation.

**(d) Primitive examples.** With $R$ bounded, there are gap
lists of least period $p\to\infty$ attaining $h/g=3/4$ at
$g=4$ and $h/g=1/2$ at $g=2$. Each family approaches $\log3$
from either chosen side. The second permits
$|S/p-\log3|=O(p^{-2})$. In the respective constructions
the exact denominators are
$$
 \frac{\Delta}{2^{S'}+3^{p'}}\qquad\text{and}\qquad
 11|2^{S'}-3^{p'}|.
$$

## What it says

Taking one difference for each distinct period leaves a
sum supported near the cuts. Simultaneous approximation
places the corresponding time indices near multiples of
$p/N$. This lets us express the sum in a rational algebra
of dimension $N$ using a basis in which multiplication has
small entries. The nonzero eigenvalues bound how much can
cancel on the factors where the sum survives. The rank
determines the total degree of these factors. The examples
show why one cannot simply use the full determinant in
this step.

## What it does not give

The bounds leave open general words with many cuts and
integer laps that meet the lower bounds of L15389. The
primitive examples are rational laps. They do not exhibit
a new integer cycle.

## What was on file and what is new

For coprime totals $m$ in (a) is the number of nonzero
coefficients of $(z-1)F$ modulo $z^p-2$ in
[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_index|L15356]].
That result gives $\log Q\sim\log\Delta$ at bounded support
and positive sign using Levin's theorem. Here we get a
finite loss bound and allow growing support and either sign.
For integer laps alone,
[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013(ii)]]
already gives a stronger lower bound on the number of cuts
by using the lag inverse to $S$ modulo $p$. The point of (a)
is the size of the factor lost on rational laps.

The scaled cyclic algebra appears in
[[theory/g0_cycles/L8668_full_cyclic_shared_algebra/_index|L8668]]
and [[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968]].
L2968 already has primitive examples of rank fraction $3/4$
in the full algebra. Here the algebra is built after
approximation, in a dimension chosen from the cut positions.
Part (d) gives exact denominators near the critical slope.

[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|L14023]]
uses degrees of surviving factors to bound denominators
at fixed circuit count in time order. The
[[research/g0_cycles/critical_product_spectrum|critical product calculation]]
relates the logarithm of the denominator to a Fourier support
fraction for products of two blocks. Part (b) gives a two-sided
estimate using periods in residue order without prescribing
the blocks, circuit count or proximity to $\log3$.

**The search behind "new".** The repository search on 2026-12-26
covered the ledger, theory, research, library and paper for
folded coefficients, cyclic algebras, rank loss, small
denominators, boundary profiles and lag sums. No claim of
priority outside this comparison is made.

## Standing

Proved at tier 0, recorded by Plasma AI. Astra authors developed
the approximation and rank arguments and the two constructions.
The coordinating author combined the estimates, counted the
free cuts and derived the numerical bound. Separate Astra
readers checked the norm calculation, the limits, the constant
and the primitive examples. A further reader prepared the
finite evidence. No independent verification record or
formal proof is filed.

**Dependency roles.** L15389 supplies the closing formula,
the exclusion of small denominators and the elementary estimate
of $\log(U/\Delta)$ used in the limits. L328 is used only for
the explicit finite extension to $Q=1$, $m>1$ in (a).
The other links are comparisons.

## How to verify

Read the [[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_proof|proof]],
in particular the evaluation at one in Sections 2 and 3.
The two factors need not have coprime values there.
The [[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/examples|examples]]
give (d). The
[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/evidence/_index|finite checks]]
compare the matrix rank with rational polynomial division
and check the divisibilities and worked examples. They do
not prove the limits. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15391_cycle_denominators_from_short_sums/evidence/main.py
~~~

## Roadmap

For coprime totals, does $\log Q\sim\log\Delta$ still hold
when the number of maximal constant pieces is $O(\log p)$
with arbitrary cut positions? For general totals, which
fractions can occur for primitive lists at a prescribed $g$?
