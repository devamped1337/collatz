---
name: theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut
desc: |
  Under a signed history estimate, nonpositive shifted
  sums force a central block of ternary digits of period
  at most two. The ordinary sum is nonnegative through
  a growing denominator bound. A negative shifted sum
  requires a small dyadic factor in the denominator.
tags: []
sources: []
id: L15853
statement: |
  Use T(2v)=v, T(2v+1)=3v+2. At integer p>=1 put +1
  for odd x, -1 for even x at r=T^p(x)/3^J, 1<=x<=2^p,
  J the odd departure count. S_p(t) sums the net masses
  through t. D_p(t) first moves each positive net mass at
  r right by one reciprocal of its reduced denominator.
  Assume Bobčík's signed history estimate, Lemma 3.1 at
  block size 2^60, as in L15075. There is c>0 such that
  for all sufficiently large p, n=floor(p/4),
  L=floor(c sqrt(p) ln p), B={0,1/8,1/4,3/8,1/2,3/4},
  and all 0<=t<=1, D_p(t)<=0 implies that the fractional
  parts of 2^l 3^k t avoid [1/6,2/9) and [5/6,8/9)
  for integers 0<=l<=12, abs(k-n)<=2L, and that the
  circle distance of 3^(n-L+2)t to B is below 3^(-2L).
  For rational t of reduced denominator at most 3^L one
  has S_p(t)>=0, and D_p(t)>=0 unless the denominator
  is 2^h 3^m with 1<=h<=3, m>=0 and frac(3^m t) in B.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15075, L15076]
created: 2026-12-27T02:22:18Z
updated: 2026-12-27T02:22:18Z
---

# theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/_proof|_proof]]: Express the signed sum by first crossings. Central
crossings at a unit exceed all possible losses. A
finite cover restricts the cut, and a count of short
suffixes treats the remaining rational cases.

[[theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/evidence/_index|evidence/]]: Compute the twelve-step cover with rational endpoints.
Compare inverse crossing and loss formulas with forward
sums at three families of rational cuts.

***

**Under the signed history estimate, a cut whose shifted
sum is nonpositive must have a long central run of ternary
digits of period at most two.**

## Statement

For $T(2v)=v$, $T(2v+1)=3v+2$ and an integer $p\ge1$,
use $1\le x\le2^p$. At $r=T^p(x)/3^{J_p(x)}$, where
$J_p$ counts odd departures, add one for an odd start
and subtract one for an even start. Write $s_p(r)$ for
the resulting mass and $N(r)$ for the reduced denominator.
Set $s_p^\pm(r)=\max(\pm s_p(r),0)$ and
$$
 S_p(t)=\sum_{r\le t}s_p(r),\qquad
 D_p(t)=\sum_{r+1/N(r)\le t}s_p^+(r)-\sum_{r\le t}s_p^-(r).
$$
Assume Bobčík's signed history estimate at block size
$2^{60}$ as in L15075. There is an absolute $c>0$ such
that the following holds for all sufficiently large $p$.
Put
$$
 n=\lfloor p/4\rfloor,\qquad L=\lfloor c\sqrt p\ln p\rfloor,
 \qquad \mathcal B=\{0,1/8,1/4,3/8,1/2,3/4\}.
$$
For $0\le t\le1$, if $D_p(t)\le0$ then
$$
 \begin{aligned}
 \{2^l3^k t\}&\notin[1/6,2/9)\cup[5/6,8/9)
                   &&(0\le l\le12,\ |k-n|\le2L),\\
 \operatorname{dist}_{\mathbb R/\mathbb Z}
             (3^{n-L+2}t,\mathcal B)&<3^{-2L}.
 \end{aligned}
$$
Here $l,k$ are integers. For every rational $t\in[0,1]$
of reduced denominator $Q\le3^L$, we have $S_p(t)\ge0$.
If $D_p(t)<0$ at such a cut, then necessarily
$$
    Q=2^h3^m,\quad 1\le h\le3,\quad m\ge0,\quad
                         \{3^m t\}\in\mathcal B .
$$

## What it says

Taking the next $L$ trits after position $n-L+2$,
nonpositivity allows only initial segments of repetitions
of $0,2,01,02,10,1,20$. This includes either available
expansion at terminating cuts. The same test applies
to a nonpositive ordinary sum since $D_p(t)\le S_p(t)$.

## What it does not give

The exceptional denominator condition is necessary only.
The test gives no general sign at very small positive
cutoffs whose central digits are all zero. No conclusion
about escape follows.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_index|L15077]]
compares short records near the start given a central odd
count. The present test sums signed counts at different
targets. It uses the central signs to restrict a single
real cutoff, even after displacement.

**The search behind "new".** On 2026-12-27 the ledger,
nearby theory, research pages, and library were checked
for signed order, central trits, inverse counts, rational
cutoffs, and signed histories. The comparison includes
the separate arguments on ternary grids and time
frequencies at fixed precision. No outside literature
search was made.

## Standing

Proved, tier 0, conditional on the signed history estimate.
Working arguments on normalized endpoints supplied the
crossing expansion, the simultaneous tests, the circle
cover, and the rational comparison. The GPT-6 card author
derived the expansion and the finite and rational arguments,
using a single short suffix for the shallow count estimate.
The author ran the cover and direct row checks. The
upstream estimates were read at the passages used and
taken as inputs. No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075]]
at precision one bounds the errors in appending a single
step, summed over odd counts.
[[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076]]
at derivative zero supplies the uniform limit of total
mass and its positive lower bound on units. Both tier 0
inputs assume [[../library/bobcik_2026_uniform_exact_depth_limits/histories|Bobčík, Lemma 3.1]],
the last-block estimate with arbitrary signs on histories,
at block size $2^{60}$. Its library status is claims checked.

## How to verify

Check the strict upper edge in (1), the loss after
cancellation in (2), and the uniform binomial ratios in
Section 2 of the [proof](_proof.md). Run the
[[theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/evidence/_index|rational cover and crossing checks]].
In Section 4 check the comparison of simplex volumes
before restricting to a short suffix.

## Roadmap

The shifted sign remains open in the specified classes
with $m\ge2$. The finite test also leaves cuts beyond
the rational range whose digits pass the test.
