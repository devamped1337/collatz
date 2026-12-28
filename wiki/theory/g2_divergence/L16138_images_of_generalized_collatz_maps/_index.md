---
name: theory/g2_divergence/L16138_images_of_generalized_collatz_maps
desc: |
  A finite-time bound for images of an initial interval
  applies at every modulus with invertible digit multipliers.
  The same moment estimate counts distinct orbit visits.
  Its one-window exceptional set has the predicted exponent.
tags: []
sources: []
id: L16138
statement: |
  For an integer m>=2 let f(n)=(a_i n+b_i)/m on n=i mod m
  send positive integers to positive integers. Take integral
  a_i>=1 coprime to m and integral b_i of either sign.
  Put kappa=m+max_i |b_i|, L(t)=log_m(sum_i a_i^t)-t for t>=0
  and s=inf L(t). Let I_k(X) count distinct images at time k
  of the positive integers at most X. If X>=m, 0<d<1,
  L(t)+dt>=0 and integer k>=log_m(X)/d, then
  I_k(X)<=(1+ln(log_m X)/d)m kappa^t X^(L(t)+dt)+m.
  For C>0 the limsup of log_2(I_floor(Cj)(2^j))/j is at most
  max(0,inf_(t>=0)(L(t)+t/(C log_2 m))).
  For L(t)>0 and X>=1 any finite segment of distinct orbit
  values has at most m(2 kappa)^t X^L(t)/(1-2^(-L(t)))
  +(log_m X)(log_2 X+1)+m terms at most X. The middle term
  drops for an invariant injective set or a nonrepeating
  infinite orbit. Thus the occupation exponents and the
  infimum of the image limsups over C are at most max(0,s).
  We have s<1 iff product_i a_i<m^m. If max_i a_i<m then
  s=-infinity. If product_i a_i<m^m and max_i a_i>m, then
  for any fixed lambda>1 and X=m^(k+1)-1, the number of
  n<=X with f^k(n)>=X/lambda is X^(s+o(1)).
  [map: generalized Collatz on positive integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16138_images_of_generalized_collatz_maps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16138_images_of_generalized_collatz_maps/_proof|_proof]]: Count words by their product of multipliers. Restart on
a smaller interval after each window. For a matching
exceptional set choose types with growth just above one
and bound both ends of the affine correction separately.

[[theory/g2_divergence/L16138_images_of_generalized_collatz_maps/evidence/_index|evidence/]]: Compare forward images with the digit and recurrence
bounds on six tables, including signed corrections,
a contracting table and composite moduli.

***

**A moment of the branch multipliers controls the number
of distinct images at any prescribed multiple of the
input length.**

## Statement

Let $m\ge2$ be an integer. For $i=0,\ldots,m-1$ let
$a_i\ge1$ be an integer coprime to $m$ and $b_i$ an integer
with $m\mid a_i i+b_i$. Assume
$$
                 f(n)=\frac{a_i n+b_i}{m}\quad(n\equiv i\bmod m)
$$
maps the positive integers into themselves. The offsets may
have either sign. Put
$$
 \kappa=m+\max_i|b_i|,\qquad
 \Lambda(t)=\log_m\Big(\sum_i a_i^t\Big)-t\quad(t\ge0),\qquad
 s_*=\inf_{t\ge0}\Lambda(t).
$$

### Images

Let $I_k(X)=\#\{f^k(n):1\le n\le X,\ n\in\mathbb Z\}$.
For $X\ge m$, $0<\delta<1$, $t\ge0$ with
$\Lambda(t)+\delta t\ge0$ and integer $k\ge(\log_m X)/\delta$,
$$
 I_k(X)\le
 \left(1+\frac{\ln(\log_m X)}{\delta}\right)
       m\kappa^t X^{\Lambda(t)+\delta t}+m.                     \tag{1}
$$
In particular for each fixed $C>0$,
$$
 \alpha_C=\limsup_{j\to\infty}
    \frac{\log_2 I_{\lfloor Cj\rfloor}(2^j)}{j}
 \le\max\left(0,\inf_{t\ge0}
             \left(\Lambda(t)+\frac{t}{C\log_2m}\right)\right),
 \qquad \inf_{C>0}\alpha_C\le\max(0,s_*).                       \tag{2}
$$

### Occupation

For a finite segment $x_0,\ldots,x_L$ of pairwise distinct
positive integers with $x_{i+1}=f(x_i)$ let $N(X)$ count its
terms at most $X$, with no restriction on the intervening terms.
For all $X\ge1$, $t\ge0$ with $\Lambda(t)>0$,
$$
 N(X)\le
 \frac{m(2\kappa)^t}{1-2^{-\Lambda(t)}}X^{\Lambda(t)}
          +(\log_m X)(\log_2 X+1)+m.                            \tag{3}
$$
For any set $S$ with $f(S)\subseteq S$ and $f$ injective on
$S$, the same bound holds for $\#\{n\in S:n\le X\}$ without
the logarithmic term. This includes every nonrepeating
infinite orbit and the union of all periodic points.
All these counts are $O_{f,\epsilon}(X^{\max(0,s_*)+\epsilon})$
for every $\epsilon>0$, uniformly over segments and sets.

### Contraction and sharpness of the exceptional-set count

We have $s_*<1$ exactly when $\prod_i a_i<m^m$. When
$\max_i a_i<m$, we have $s_*=-\infty$. Suppose instead
that $\prod_i a_i<m^m$ and $\max_i a_i>m$. For any fixed
$\lambda>1$, at $X=m^{k+1}-1$ we have
$$
        \#\{1\le n\le X:f^k(n)\ge X/\lambda\}
                         = X^{s_*+o(1)}\qquad(k\to\infty).     \tag{4}
$$
Thus the direct count of all starts that fail to fall by
this factor after $\lfloor\log_m X\rfloor$ steps already
costs this exponent along a subsequence.

## What it says

For $T_d(2u)=u$, $T_d(2u+1)=(3(2u+1)+d)/2$ with odd
$d\ge-1$, put $v=\log_3 2$. Then $s_*=H_2(v)$, binary
entropy in bits. Positive rational starts with a fixed
odd denominator $d$ in the shortcut map follow $T_d$
on numerators when the denominator is kept fixed.
For even halving and odd $(5n+1)/2$ the bound has $s_*=1$.

## What it does not give

Equation (4) counts starts. Distinct images may be much
fewer, and an individual segment need not contain many
of these starts. Neither divergent orbits nor additional
periodic points are asserted to exist for any given map.

## What was on file and what is new

For the ordinary shortcut map
[[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950]]
gives a segment bound above the entropy exponent and
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives constant ten at that exponent.
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]]
uses the finite-place Subspace Theorem for a smaller
exponent at sufficiently long linear times.
[[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_index|L14194]]
controls binary joint multiplicities even on translated
intervals with a common rule for bounded corrections,
at times of order $j\log j$ and later on $2^j$ inputs.
Here (1) gives explicit dependence on the linear time
budget for each modulus and multiplier table, and (4)
identifies the cost of one step of the counting argument.

**The search behind "new".** The ledger and the theory
entries were compared for occupation, image exponents,
generalized Collatz maps, average contraction, digit
multipliers and bounded corrections. This comparison is
local to the corpus. No outside priority claim is made.

## Standing

The working argument supplied the moment and image estimates
and the large-multiplier construction for nonnegative
corrections. GPT-6 as card author reconstructed the bounds
and controlled signed corrections in the lower bound.
No independent verification record is filed here.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof is elementary apart from
standard calculus, convexity and Stirling's formula.
The entries cited for comparison are not premises.

## How to verify

Read the [proof](_proof.md) and run the
[finite comparisons](evidence/_index.md) from the repository root.

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16138_images_of_generalized_collatz_maps/evidence/main.py
```

## Roadmap

A stronger occupation estimate for a particular map can
use constraints on which of the starts in (4) can belong
to the same segment.
