---
name: theory/models_computation/tao_power_rate/L15781_restricted_parity_windows
desc: |
  At one shortcut date, every long subinterval of a random
  window has the same exponential count profile in every
  small residue class. Both restrictions may be chosen
  after seeing the window. The test interval for the count
  is fixed.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, finite-place rational Subspace Theorem on p. 741"
id: L15781
statement: |
  Assume the rational Subspace Theorem at infinity, two,
  and three. Use T(2u)=u, T(2u+1)=3u+2 on positive integers.
  J_n counts odd departures before date n. Use binary logs.
  Put theta=log 3, f(p)=H_2(p)-theta p for binary entropy
  in bits, p_* the positive zero of f. For 0<=p<=p_* put
  c(p)=(p-1/2)/(1-theta p), psi(c(p))=f(p)/(1-theta p).
  Put K=[-1/2,c(p_*)]. Fix an interval I whose interior
  meets the interior of K. For positive integers h tending
  to infinity put n=ceil(h^(3/2)), Z(x)=(J_n(x)-n/2)/h.
  Let X be a positive random integer whose law modulo 2^(2n)
  differs from uniform by o(1) in total variation. Take any
  deterministic nonnegative r_h,s_h=o(h). Uniformly over
  intervals W of consecutive integers in [X,X+2^h) with
  size >=2^(h-r_h), integers 1<=M<=2^s_h and classes a mod M,
  h^(-1) log #{x in W : x=a mod M, Z(x) in I}
  tends to sup_{c in I intersect K} psi(c) in probability.
  This means convergence of the supremum absolute error to
  zero, using log 0=-infinity.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14505]
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15781_restricted_parity_windows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/_proof|_proof]]: A binary prefix and one odd step give an admissible
class for strict arrivals. Place a common endpoint
inside the scaled interval and test a list determined
before the remaining bits are used.

[[theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/evidence/_index|evidence/]]: Test the residue formula in both directions and compare
the sets placed by strict inverse words with direct counts
in two subintervals. Include moduli sharing factors with six.

***

**The odd count has the same exponential multiplicities
in every sufficiently long subinterval and every sufficiently
small residue class, simultaneously.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Write $J_n(x)$ for the number of odd sites at dates
$0,\ldots,n-1$. Assume the rational Subspace Theorem at
infinity, two, and three. Use binary logarithms and binary
entropy $H_2$ in bits. Set $\theta=\log 3$ and
$f(p)=H_2(p)-\theta p$. Let $p_*$ be its positive zero.
For $0\le p\le p_*$ define
$$
 c(p)=\frac{p-1/2}{1-\theta p},\qquad
 \psi(c(p))=\frac{f(p)}{1-\theta p},\qquad
 K=[-1/2,c(p_*)].
$$
Fix an interval $I$ whose interior meets the interior of $K$.

Let positive integers $h$ tend to infinity and put
$$
 n=\lceil h^{3/2}\rceil,\qquad Z(x)=\frac{J_n(x)-n/2}{h}.
$$
Take a random positive integer $X$ with law modulo $2^{2n}$
at total variation distance $o(1)$ from uniform. Fix any
deterministic nonnegative $r_h,s_h=o(h)$. Let $W$ range over
intervals of consecutive integers in $[X,X+2^h)$ of size at
least $2^{h-r_h}$. Take all integers $1\le M\le 2^{s_h}$ and
all classes $a\bmod M$. Put
$$
 N(W,M,a)=\#\{x\in W:x\equiv a\bmod M,\ Z(x)\in I\}.
$$
With $\log 0=-\infty$,
$$
 \sup_{W,M,a}\left|
     \frac{\log N(W,M,a)}h-\sup_{c\in I\cap K}\psi(c)
 \right|\ \xrightarrow{\Pr}\ 0.                                 \tag{1}
$$

## What it says

The class can be divisible by three, the modulus even, and
both can depend on the observed window. The construction
chooses one intermediate site per subinterval for all
moduli and classes. The proof then tests every possible
continuation needed for these choices on a common event.

## What it does not give

The interval $I$ is fixed. The theorem does not count an
exact prescribed deviation, give relative errors on the
counts, or apply to a specified deterministic base. It gives
no conclusion about eventual entry into a cycle.

## What was on file and what is new

The [[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/windows|window argument of L15498, §§2 and 3]]
uses first contraction and frequencies in the unrestricted
window. Its cost function is $1-\psi$. Here the lower bound
must hold even after imposing both restrictions in (1).
The [[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|strict arrivals of L14505(2)]]
allow control of a residue class at a unit start. We recover
arbitrary starts by a binary prefix and one odd step.

**The search behind the comparison.** The search covered
the main and proposed claim statements on parity counts,
short intervals, and prescribed residues. The probability
of agreement on a whole interval concerns a different event.
No external priority is claimed.

## Standing

Proved at tier 0, recorded by Plasma AI. The working text
*The full range of odd counts in a short interval* supplied
the statement and the two stopping arguments. A separate
source reader checked the affine formula, congruence,
placement, and simultaneous probability estimate under
the cited inputs. The source report is independent of the
source writer according to the supplied account and is
separate from this card's author. The reader's model is
unrecorded in the report. The card author (GPT-6) derived
the restricted formula, including the uniform choice of
the intermediate site, and wrote the finite checks. The
later comparison by powers of three is outside this claim.
No independent verification record is filed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed both stopping arguments, the
lift to a prescribed class and the simultaneous continuation
estimate from the working proofs at the stated inputs.

**Dependency roles.** We use
[[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505(2) at tier 0]]
for its uniform lower bound at fixed positive strictness,
on a compact range of count ratios and with a sufficiently
large fixed gap cap. Through that bound the lower estimate
in (1) uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
for fixed rational forms at infinity, two, and three. The
library checked the statement against the page image. The
proof is assumed and the threshold need not be effective.
The upper estimate is elementary.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/_proof|proof]]
check that the candidates depend only on exposed bits,
even when the final choice of interval does not. Run the
[[theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/evidence/_index|finite checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/evidence/main.py
~~~

## Roadmap

Determine how fast the deviation interval can shrink
while the lower count still has the predicted exponent.
