---
name: theory/g0_cycles/L15376_witt_relation_bound
desc: |
  Under two Witt vector hypotheses, a small three-place product
  forces a bounded integer relation. The logarithm of the required
  scale ratio grows as k^12 log k for at most k coordinates.
  The result is for rational points with denominators supported
  on two and three.
tags: []
sources:
  - "Luke Sernau, abc-lean, https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src, WittVanishing.Atlas.affineAbsLogHeight_lt and LogTangent.exists_aeval_mem_ball_of_eval_ne_zero"
id: L15376
statement: |
  Assume the rational Witt vanishing implication (V) and the
  one-coordinate elimination implication (E) of proof section 1,
  from the specified declarations of abc-lean. Let k,r,L be
  integers with k>=16, 2<=r<=k and L>=1, and let D>=k be real.
  Suppose log_2(L/D)>=2^180 k^12 log_2 k. At v=infinity,2,3 take
  nonsingular r by r integer matrices A_v with A_infinity=I
  and entries of magnitude <=exp(D). Use the real absolute value
  and |v|_v=1/v for v=2,3. Let x in Z[1/6]^r have all (A_v x)_i
  nonzero. Put d_vi=ln |(A_v x)_i|_v. If |d_vi|<=32L for all
  v,i and sum_(v,i) d_vi<=-L/4, some nonzero z in Z^r satisfies
  z dot x=0 and ln max_i |z_i|<=2^(4k) D.
  [map: none, rational linear forms at infinity, two, and three]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15376_witt_relation_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15376_witt_relation_bound/_proof|_proof]]: A gap in the successive minima selects a rational subspace.
Two conditional results on Witt vectors bound its graph.
A small solution with the same exterior zero constraints
then supplies an integer relation.

[[theory/g0_cycles/L15376_witt_relation_bound/evidence/_index|evidence/]]: Certify scalar parameter margins by integer polynomial expansion
and test degree identities for a Witt matrix row at small depths.

***

**Under two hypotheses on Witt vectors, a small product at
three places gives an integer relation whose coefficient bound
is independent of the scale of the point.**

## Statement

Assume (V) and (E) of
[[theory/g0_cycles/L15376_witt_relation_bound/_proof|Section 1 of the proof]].
Take integers $k\ge16$, $2\le r\le k$, $L\ge1$, and a real $D\ge k$ with
$$
 \log_2(L/D)\ge 2^{180}k^{12}\log_2 k .
$$
Use $\mathcal S=\{\infty,2,3\}$, the ordinary absolute value at
infinity, and $|v|_v=1/v$ at the two primes. At each $v$ take
a nonsingular $r$ by $r$ integer matrix $A_v$ of entries of
magnitude at most $e^D$, with $A_\infty=I$.

Let $x\in\mathbb Z[1/6]^r$. Suppose every row value $(A_vx)_i$
is nonzero. Write $d_{vi}=\ln |(A_vx)_i|_v$ and suppose
$$
 |d_{vi}|\le32L,\qquad \sum_{v,i}d_{vi}\le-L/4 .
$$
There is a nonzero $z\in\mathbb Z^r$ such that
$$
 z\cdot x=0,\qquad \ln\max_i|z_i|\le2^{4k}D .
$$

## What it says

One point suffices. The bound on the relation controls
coefficient growth when eliminating a coordinate. For
$D\le2^{16k^2}$ it suffices that
$\log_2 L\ge2^{181}k^{12}\log_2 k$. This follows by subtracting
$\log_2 D\le16k^2$. The
[[theory/g0_cycles/L15377_local_marks_in_cycles/_index|local mark count in L15377]]
uses this range to bound the number of exceptional lag sums
in a cycle window from below.

## What it does not give

The height threshold on $L/D$ is exponential. The hypotheses
include a fixed fraction of $L$ saved in the product. No estimate
for an arbitrarily small relative saving follows with these same
parameters. There is no conclusion for general number fields or
arbitrary sets of primes. The argument does not prove (V) or (E).

## What was on file and what is new

The [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|provisional effective Subspace Theorem of L13653]]
allows general number fields and gives a bound on hyperplane
height. Its threshold has a different dependence on dimension.
[[theory/models_computation/tao_power_rate/L13907_conditional_bounds_for_unequal_times/_index|L13907]]
uses that threshold with changing numbers of coordinates
in [[theory/models_computation/tao_power_rate/L13907_conditional_bounds_for_unequal_times/_proof|Section 3 of its proof]].

The [compound box argument in abc-lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Corollaries/Subspace/HyperplaneOfGap.lean#L226-L270)
estimates a shortest vector after taking an exterior power.
Here the vanishing argument bounds the whole subspace below
a gap in the original dimension. Fixing the order of the
minors lets one impose just a few weighted sums of degrees
on the auxiliary polynomial. Exterior powers enter only in the
final integer linear algebra.

**The search behind "new".** On 2026-12-26 the repository search
covered the ledger, theory, research, and library Markdown for
Witt vanishing, jet elimination, abc-lean, HyperplaneOfGap,
singleBound, effective subspace bounds, hyperplane heights,
and the dimension exponent. The comparison includes the cited
source files. No separate literature survey was made.

## Standing

Proved as a conditional implication at tier 0, recorded by
Plasma AI. A supplied working text gave the argument using a
gap in the original dimension. A separate anonymous report
checked it and gave a stronger product estimate for the lag
application. The models of that writer and reader are unidentified.
Their independence from one another and from the card author
is unestablished.

An Astra reader derived the refinement using prescribed minors,
concentration in selected directions, and two common denominators.
The Astra card author rederived the implication, chose the direct
depth and degree bounds here, and derived the division and lattice
estimates in the proof. Another Astra reader checked the source
specializations and parameter bounds. These readings do not
constitute a filed independent verification. The card author
checked the cited declarations and relevant definitions against
the specified source text. Their underlying proofs were not
rederived and no Lean build or axiom audit is claimed.

**Dependency roles.** The
[pinned source of the two hypotheses](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src)
is used at the level of its statements. Its
[description](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/README.md#L1-L9)
credits the underlying proof to Alpöge and coauthors and
the simplification to Luke Sernau. For one scalar output,
(V) converts the second valuation test into a rational height
bound. With one chosen variable, (E) converts small translated
coefficients into a bound on that variable's first coordinate.
Section 1 states the hypotheses and identifies their source
parameters. No project claim is used as a premise.

## How to verify

Read the
[[theory/g0_cycles/L15376_witt_relation_bound/_proof|proof of the conditional relation bound]].
The [[theory/g0_cycles/L15376_witt_relation_bound/evidence/_index|finite checks]]
cover parameter inequalities and examples of Witt arithmetic.
They cannot certify the two hypotheses. From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15376_witt_relation_bound/evidence/main.py
```

## Roadmap

Using the implication without hypotheses would require a separate
justification of (V) and (E) or a replacement for their roles
in bounding the rational subspace. The numerical estimates here
do not establish that step.
