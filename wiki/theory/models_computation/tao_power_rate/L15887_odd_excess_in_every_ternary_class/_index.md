---
name: theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class
desc: |
  At a quarter of the combined length, odd starts
  outnumber even starts under the height cutoff in
  every prescribed ternary class. The leading term
  needs a signed history estimate. Its coefficient
  is bounded below throughout the octave.
tags: []
sources: []
id: L15887
statement: |
  Use positive T(2v)=v, T(2v+1)=3v+2 and
  U(x)=(3x+2^v_2(x))/2. Assume Bobčík's signed history
  estimate, Lemma 3.1 with block size 2^60, as in L15075.
  Write F_0(t) for the limit of (3/4)^H times the number
  of positive x with T^H x=t. For 1<=rho<2, let C(rho)
  sum (3/4)^r F_0(t)/2 over integers r,d>=1 with
  t=floor(rho 2^r/3^d) odd and rho 2^r/3^d-t<1/3.
  This series converges uniformly and inf C>0.
  There is a constant c>0 such that for nonnegative
  integers b,m,h, n=b+m tending to infinity,
  abs(m-n/4)<=c sqrt(n) ln n, h<=c ln^2 n and any
  a mod 3^h, the sum of (-1)^(x+1) over positive
  x=a mod 3^h with U^m(x)<=rho 2^b equals
  binom(n,m) 3^(-m-h) (C(rho)+o(1)) uniformly in all
  these choices. [map: shortcut T and odd clock U]
status: proved
tier: 0
depends_on: [L15075, L15076]
created: 2026-12-27T03:55:43Z
updated: 2026-12-27T03:55:43Z
---

# theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/_proof|_proof]]: Convolve the inverse counts from a short initial
depth. Estimate even starts by deleting their first
step, then sum at the unique upward crossings of
the height cutoff.

[[theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/evidence/_index|evidence/]]: Compare signed counts from the odd clock and from
inverse paths at height crossings. Use every class
through three trits and include exact boundary ties.

***

**Under the signed history estimate, the same positive
coefficient governs the odd excess in every ternary
class, including classes divisible by three.**

## Statement

On positive integers take $T(2v)=v$, $T(2v+1)=3v+2$ and
$$
               U(x)=\frac{3x+2^{v_2(x)}}2 ,
$$
where $v_2$ is the exponent of two. Assume Bobčík's
signed history estimate with block size $2^{60}$ as in
L15075. Use the full inverse tree in shortcut time,
including earlier visits, and set
$$
 F_0(t)=\lim_{H\to\infty}(3/4)^H\#\{x\ge1:T^H x=t\}.
$$
For $1\le\rho<2$ put $v_{r,d}=\rho 2^r/3^d$ and
$t_{r,d}=\lfloor v_{r,d}\rfloor$. The series
$$
 C(\rho)=\frac12
     \sum_{\substack{r,d\ge1\\ t_{r,d}\ {\rm odd}\\
                         v_{r,d}-t_{r,d}<1/3}}
           (3/4)^r F_0(t_{r,d})                               \tag{1}
$$
over integer pairs converges uniformly and
$\inf_{1\le\rho<2}C(\rho)>0$.

There is an absolute $c>0$ with the following property.
Take nonnegative integers $b,m,h$ with
$$
 n=b+m,\qquad |m-n/4|\le c\sqrt n\ln n,\qquad h\le c\ln^2 n.
$$
Uniformly in these choices, $\rho$, and $a\bmod 3^h$,
as $n\to\infty$,
$$
 \sum_{\substack{x\ge1,\ x\equiv a\bmod3^h\\U^m(x)\le\rho2^b}}
           (-1)^{x+1}
       =\frac{\binom nm}{3^{m+h}}\big(C(\rho)+o(1)\big).       \tag{2}
$$

## What it says

The number of prescribed trits of the start may grow.
At every allowed cutoff, the odd count exceeds the even
count in each class for all sufficiently large $n$.
Taking $h=0$ gives the unrestricted count.

## What it does not give

This does not prove the signed history estimate, or a
sign at all ratios of the odd clock to the length.
The sum in (2) compares parities of starting integers.
It does not impose a primality condition.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_index|L15077]]
estimates the distribution of a short record near the
leaf for a specified tree root.
[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_index|L15505]]
counts continuations with a prescribed binary block.
Here one sums over crossing sites and dates. Formula
(1) keeps the dependence on the real cutoff while (2)
allows a growing ternary restriction on the input.

**Search scope.** The ledger, related claims on inverse
counts and signed thresholds, and the library result on
signed histories were checked for quarter bias, leaf
residues, and odd excess. This is an internal comparison.

## Standing

Proved at tier 0 conditional on the signed history
estimate. Working notes on height cutoffs supplied the
statement, the inverse count argument, and the three
intervals giving a positive lower bound. The card author
(GPT-6) derived the uniform estimates and the crossing
identity and checked the inputs at the statements used.
No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075]]
controls one more inverse step and the final restriction
to a prescribed class.
[[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076]]
at derivative zero gives the uniform mass limit and its
lower bound on units. Both use
[[../library/bobcik_2026_uniform_exact_depth_limits/histories|Bobčík, Lemma 3.1]],
the signed estimate with arbitrary tests of the count
history at block size $2^{60}$. The library records
claims checked. Its proof is taken as an input.

## How to verify

Check the change of residue for even starts, the upper
edge of the crossing interval, and the uniform errors
after summing (4) in the [proof](_proof.md). The
[[theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/evidence/_index|finite checks]]
compare direct counts in every class with the inverse
formula and check the intervals at site one.

## Roadmap

The positive range in (2) is conditional. A proof
without the history assumption would require sufficient
control of leaf residues at central counts.
