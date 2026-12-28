---
name: theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits
desc: |
  Expanding and contracting returns with the same residue
  and leading binary digits exist at every large length.
  They rule out strict and amortized descent for scores
  reading exact valuations, residues, and leading digits
  at fixed fractions of the binary logarithm.
tags: []
sources: []
id: L16075
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers, binary logs,
  theta=log 3. A cell fixes x=rho mod N (N>=1, 3 does not
  divide rho if 3 divides N) and a nonempty binary prefix
  with integer value p>=1, starting with 1. Write
  I_A for (p+1/4)2^A<=x<(p+3/4)2^A, integral A>=0.
  (a) For each sufficiently large k there are two residue
  classes mod 2^k N and integer shifts e_+=(theta-1)k+O(1),
  e_-=-k+O(1), with constants depending on the cell.
  For either sign, every member x of that class in I_A
  with A>=k+2 has x and T^k x in the cell, bit length
  changing by e_sign, with both departure parities present.
  (b) Fix 0<c<1 real and put H(x)=T^floor(c log x)(x).
  At every sufficiently large A there are starts in I_A
  returning to the cell in one H step with H(x)/x tending
  to infinity. For each fixed r>=1 there are also starts
  there returning after r H steps with H^r(x)/x tending
  to zero. Both endpoints are in the cell and the least
  site throughout each T segment tends to infinity.
  (c) Label x by its residue mod q>=1, first b>=1 binary
  digits, and all v_l(F(x)) for finitely many primes l
  and nonzero integer polynomials F, where defined. For
  any real alpha and real function G of the label, put
  R(x)=alpha log x+G(label(x)). Neither H nor any fixed
  T^d, d>=1, strictly decreases R on all sufficiently large
  inputs. For H no delta>0 and C>=0 give
  R(H^r(x))-R(x)<=C-r delta for every r>=1 and all chains
  staying above a fixed threshold, endpoints included.
  (d) If a real V on positive integers satisfies V(Tx)<=V(x)
  for all large x and either V(x) tends to infinity or the
  inequality is strict for all large x of one parity, then
  V is neither eventually nondecreasing nor eventually
  nonincreasing on any such cell.
  [map: shortcut T on positive integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/_proof|_proof]]: Reserve short pieces to return modulo a fixed integer.
Choose the number of odd steps to preserve the leading
pattern. On a contracting chain, fix the hop lengths
while the final return piece is still unspecified.

[[theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/evidence/_index|evidence/]]: Exact arithmetic returns to two modulo 3600 at consecutive
lengths and across scheduled chains. Recompute the hop
boundaries on the actual orbit.

***

**An exact return to a residue and a leading binary pattern can
increase or decrease the bit length by an unbounded amount.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers and
binary logarithms. Put $\theta=\log 3$. Fix a positive
modulus $N$, a residue $\rho$ modulo $N$ with $3\nmid\rho$
if $3\mid N$, and a nonempty binary pattern beginning
with one, of integer value $p$. The **cell** consists of
integers congruent to $\rho$ with this leading pattern.
For integers $A\ge0$ write
$$
 I_A=\{x:(p+1/4)2^A\le x<(p+3/4)2^A\}.
$$

**(a) Exact time.** For every sufficiently large integer
$k$ there are two residue classes modulo $2^kN$, one per
sign, and two integer shifts
$$
 e_+=(\theta-1)k+O(1),\qquad e_-=-k+O(1)
$$
with constants depending only on the cell. For either
sign, whenever $A\ge k+2$, every $x$ in the corresponding
class in $I_A$ has $x,T^k x$ in the cell. The bit length
increases by $e_+$ or $e_-$ respectively, and both
departure parities occur. Each interval of length at
least $2^kN$ contains a representative of either class
when taken half-open.

**(b) Scheduled returns.** Fix a real $0<c<1$ and put
$H(x)=T^{\lfloor c\log x\rfloor}(x)$. For every sufficiently
large $A$ one can choose $x\in I_A$ in the cell with
$H(x)$ in the cell and $H(x)/x\to\infty$ as $A\to\infty$.
For every fixed integer $r\ge1$ one can also choose
$x\in I_A$ in the cell with $H^r(x)$ in the cell and
$H^r(x)/x\to0$. In both constructions the minimum over
the whole intervening $T$ segment, endpoints included,
tends to infinity.

**(c) Scores.** Fix integers $q,b\ge1$, finitely many primes
$\ell$, and finitely many nonzero integer polynomials $F$.
For integers having at least $b$ bits and with every
$F(x)\ne0$, let $L(x)$ consist of $x\bmod q$, the first
$b$ binary digits, and all $v_\ell(F(x))$. Take any real
$\alpha$, any real function $G$ of these labels, and
$$
 R(x)=\alpha\log x+G(L(x)).
$$
Neither $H$ nor any fixed $T^d$, $d\ge1$, strictly decreases
$R$ on all sufficiently large inputs. For $H$ there are
also no $\delta>0$, $C\ge0$, and threshold such that
$$
 R(H^r(x))-R(x)\le C-r\delta
$$
holds for every $r\ge1$ whenever the chain through $H^r(x)$
stays above that threshold and in the domain.

**(d) Weak descent.** Let $V$ on positive integers be
real-valued with $V(Tx)\le V(x)$ for all large $x$.
Suppose either $V(x)\to\infty$ or the inequality is
strict for all large $x$ of one parity. Then $V$ is
neither eventually nondecreasing nor eventually
nonincreasing on any such cell.

## What it says

The orders of growth in (a) come from words with bounded
numbers of zeros or bounded numbers of ones. The [proof](_proof.md)
retains the leading pattern in both cases. For the contracting
chains in (b) it determines the hop boundaries inside one long
even run before choosing the integer start. No sign restriction
on the logarithmic coefficient is needed for (c). A bound
on the one-hop increment divided by $\lfloor c\log x\rfloor$
by a negative constant plus a vanishing error would also imply
eventual strict descent.

## What it does not give

Part (b) fixes $r$ before increasing the size of the inputs.
Only the endpoints must lie in the same cell. The argument
does not treat $c=1$, an input-dependent additive allowance,
or general adaptive schedules.

## What was on file and what is new

[[theory/g0_cycles/L866_finite_coordinate_return_loops/_index|L866]]
constructs expanding arithmetic returns with bounded odd runs.
[[theory/wall/wallb/d2_d3/L14374_delayed_rank_descent/_index|L14374]]
protects all intermediate dates through a longer deadline for
ranks respecting large increases within arithmetic labels. Its
separate signed application uses a specified score. Here the
two directions apply to each prescribed cell at an exact time.
[[theory/wall/wallb/d2_d3/L196_four_family_farkas/_index|L196]]
and
[[theory/wall/wallb/d2_d3/L248_growth_amortization/_index|L248]]
treat particular lists of valuation forms. Part (c) answers
the descent question for
[[research/wall/wallb/d2_d3/four_family_farkas_l196/doors/unrestricted_u_rebasing/_index|arbitrary finite lists]]
by returning to the same label. It does not establish the
proposed choice of four families. These comparisons are internal.

## Standing

Author-recorded at tier 0. A research writer supplied return
words and the score obstruction in working notes. The GPT-6
card author read the arguments, derived the exact-time
version and the scheduled construction below, and wrote
the [checks](evidence/_index.md). No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** No other claim is assumed. The proof
derives its modular and approximation facts directly.

## How to verify

Check the two different powers of two needed at the start
and end of a return. In the scheduled case check the length
of the final even stretch against the last two boundaries.
Run the [finite constructions](evidence/_index.md).

## Roadmap

The stated exact and scheduled returns are proved. At $c=1$
the available interval need not contain a complete residue
system for the required word.
