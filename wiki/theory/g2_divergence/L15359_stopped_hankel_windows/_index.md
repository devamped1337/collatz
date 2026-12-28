---
name: theory/g2_divergence/L15359_stopped_hankel_windows
desc: |
  A nonsingular stopped Hankel window bounds the first row of full
  column rank. Its exact probability under uniform continuation is
  (2/b)^(d+1). The native doubling test with five added columns passes through
  n+m=49. The law does not sample the least follower.
tags: []
sources: []
id: L15359
statement: |
  For b in {4,8} put f(x)=x+floor(x/b) on nonnegative integers.
  The digit at t>=0 is f^t(x) mod b. A digit is legal if 0 or 1.
  Put v_x(t)=1 if all earlier digits are legal and the digit at t
  is 1 or b-1, and 0 otherwise. For n>=0, m>=1 let a_m(n) be the
  least s>=0 for which the rows (v_(r+2)(n+i))_(0<=i<m) for
  0<=r<=s have rank m over F_2. For d>=0 put
  H=(v_x(n+i+j))_(0<=i,j<=d). All parameters are integers.
  (a) All orders are finite. For x>=2, det H=1 in F_2 implies
  a_(d+1)(n)<=f^d(x)-2. At b=4, a_1(6)=162 and a_4(6)=267.
  (b) For x uniform modulo b^(n+2d+1), conditional on any fixed
  legal n-digit prefix, Pr(det H=1)=(2/b)^(d+1).
  (c) At b=8, a_(m+5)(n)>=2a_m(n) for every n+m<=49. Over
  n+m<=44 the minimum ratio a_(m+5)(n)/a_m(n) is 7017919/233015,
  attained precisely at n+m=9. At n=48 the least x>=2 legal
  for 48 digits is 50250871038753933578455262657 and a_1(48)
  is 802803144164391302560775355903. Among pairs (n,x) with
  0<=n<=48, the first n digits legal, a_1(n)+2<=x and
  x<=floor((2a_1(n)+1)8^5/9^5), the counts by rank 0 through 6
  of H for d=5 are 11,45,5,1,1,0,0.
  [map: stopped digits at 9/8 and 5/4]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T05:32:42Z
updated: 2026-12-26T05:32:42Z
---

# theory/g2_divergence/L15359_stopped_hankel_windows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15359_stopped_hankel_windows/_proof|_proof]]: Shift a stopped row up to the last required legal date. Invert
a padded triangular matrix to count the full windows. Use terminal
rows to reduce the finite comparisons to short lists of starts.

[[theory/g2_divergence/L15359_stopped_hankel_windows/evidence/_index|evidence/]]: Enumerate the legal starts under each cap, find the terminal
pivots and check the orders and the five-column comparisons.

***

**The first illegal digit can supply the last one of a full minor.**

## Statement

Read a one at digits $1$ and $b-1$ until and including the first
illegal digit. Read zeros thereafter. Start the rows at $x=2$,
with index $x-2$. The orders, the conditional law and the finite
comparisons are as in the statement above. In particular the probability
at $b=8,d=5$ is $1/4096$.

## What it says

At $b=8$ these are the orders of vanishing in
[[research/kills_and_linear_floor/open_leads|the power series test in Lead 2]].
A full window uses only consecutive starts along one orbit. If it
occurs at $d=5$ with $f^5(x)-2<2a_1(n)$, it refutes the proposed
doubling at $m=1$. The upper cutoff in (c) suffices for this strict
cost inequality. The lower cutoff selects a particular search interval.
The full comparison in (c) also tests earlier starts and arbitrary
sets of rows. At $b=4$ doubling with gap three fails.

## What it does not give

The probability in (b) uses every continuation with its residue
multiplicity. Selecting the least integer with a given property
changes that distribution. Even at a fixed $n$, singularity of every
single-orbit window under a cost bound would still leave minors
using unrelated rows. The finite check does not settle amplification
at all orders or exclude a fixed integer following legal digits forever.

## What was on file and what is new

Lead 2 gives the coefficient action, shifted rows for an infinite
follower and 105 doubling comparisons through $n+m=14$. Here the
shift works for a finite stopped window, the rank law counts its
continuations, and the ordered-row test covers 1,225 pairs.
L14056 and L14334 count legal starts in intervals. L14335 concerns
extensions under correlated digit sampling. These results do not
count nonsingular stopped windows.

**The search behind "new".** On 2026-12-26 the ledger, wiki and library
cards were searched for the six-column amplification, the stopped
readout, Hankel nonsingularity and the computed orders. The
comparison is internal. No literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The statements and
arguments come from an Astra working note. A report attributed to
Fable checked the shift assuming the row identification, and
checked the reciprocal series count. Its independence is unverified.
That reading did not check the enumeration. The card author
derived the row identification, shift, count and
sparse rank reduction, checked the supplied rank data and wrote
a separate enumerator using high bits of subset sums. A second
Astra reader checked the proof and the enumeration logic.
No review tier or formal verification is claimed.

**Dependency roles.** No claim or external estimate is assumed.
The power series identification is proved here.

## How to verify

Read the [proof](_proof.md) and run the [finite checks](evidence/_index.md)
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15359_stopped_hankel_windows/evidence/main.py
~~~

## Roadmap

For [[research/kills_and_linear_floor/open_leads|amplification (A)]]
one still needs a rank deficiency on every row prefix below
$2a_m(n)$ for the first $m+5$ columns at $n$, or a single full-rank
counterexample. The two-block exclusion L9960 remains open.
