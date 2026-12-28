---
name: theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes
desc: |
  Fix a countable subfield K of Q_3. On one common full set
  for biases at or above the entropy threshold, dependence
  over K forces equal biases. Above the threshold it is
  equivalent to agreement of the decoded tails.
tags: []
sources: []
id: L15816
statement: |
  Use independent positive gaps with probability
  p(1-p)^(k-1) at k. Put H_j=sum_(i<=j) g_i and
  mu_p=law(sum_(j>=1) 3^(j-1) 2^(-H_j)) on Z_3.
  Let D_n(x) be the least H_n giving x mod 3^n, or
  infinity. Let p_* be the unique root in (0,1) of
  H_2(p_*)=p_* log_2 3 for binary entropy.
  For every fixed countable subfield K of Q_3 one Borel
  set S has full mu_p mass for every p in [p_*,1).
  On S the tag p(x)=lim n/D_n(x) lies in this range.
  It equals p almost surely under each mu_p and there
  is one Borel decoder of the inverse bits (ones at H_j)
  correct almost surely for every such p.
  For x,y in S, algebraic dependence over K implies
  p(x)=p(y). A relation y=ax+b with a,b in K and a!=0
  holds for some such coefficients iff the decoded
  bits agree after deleting finite prefixes on both
  sides, possibly of different lengths. In this case a,b
  are rational. When at least one tag exceeds p_*,
  algebraic dependence over K is equivalent to this
  common tail condition.
  For fixed p in (p_*,1) and fixed degree bound D>=2,
  there exists c>0 such that, at precision n sufficiently
  large, every measure on pairs with marginals dominated
  by mu_p and supported on P(x,y)=0 mod 3^n has mass
  <=2^(-cn) for absolutely irreducible integral P of
  degree 2 through D and coefficients of magnitude
  <=2^(cn). At p=p_* there exists b in 3 Z_3 for which
  the overlap M_n modulo 3^n of mu_p and its image under
  x -> x+3x^2+b has liminf -log_2(M_n)/n=0.
  [map: inverse shortcut digits on the 3-adic integers]
status: proved
tier: 0
depends_on: [L15811, L15814, L15023]
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T05:42:50Z
---

# theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/_proof|_proof]]: Read the bias from a minimum duration and remove
exceptional pairs on lines and curves by Borel tests.
Give a quadratic obstruction to a uniform rate at
the threshold.

[[theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/evidence/_index|evidence/]]: Check duration lists, derivative bounds for lifts,
tangent maps and averages of translated overlaps.

[[theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/plane_curves|plane_curves]]: Exclude mass on nonlinear plane curves at strict
bias. Keep the estimate uniform at bounded degree
for small integral coefficients.

***

**Fix a countable coefficient field $K$. One set of
inverse codes then works for every bias from the
entropy threshold up to but excluding one. Points
of different biases on this set are algebraically
independent over $K$. At a common strict bias,
dependence over $K$ is equivalent to a shared tail.**

## Statement

Take independent gaps with $\Pr(g_i=k)=p(1-p)^{k-1}$
for $k\ge1$. Set
$$
 H_j=\sum_{i\le j}g_i,\qquad
 Z=\sum_{j\ge1}3^{j-1}2^{-H_j},\qquad
 \mu_p=\mathcal L(Z)
$$
on $\mathbb Z_3$. The inverse bits have ones at the
positions $H_j$, starting at one. Use the root
$p_*\in(0,1)$ of $H_2(p_*)=p_*\log_2 3$, with binary
entropy in bits. Let $D_n(x)$ be the minimum $H_n$
over words giving $x$ modulo $3^n$, or infinity if
there is no such word.

Fix any countable subfield $K$ of $\mathbb Q_3$.
There exists **one** Borel set $S=S_K$ with
$\mu_p(S)=1$ for every $p_*\le p<1$, with the
following properties.

1. The limit $p(x)=\lim_{n\to\infty} n/D_n(x)$ exists
   in $[p_*,1)$ on $S$. There is one Borel decoder of
   the inverse bits there. For inputs of bias $p$ it
   reads the actual bits and $p(x)=p$, almost surely.
   Every decoded tail remains in $S$ with the same
   parameter.
2. For $x,y\in S$, algebraic dependence over $K$ implies
   $p(x)=p(y)$. If at least one parameter is strictly
   greater than $p_*$, the following are equivalent.
   * Some nonzero polynomial over $K$ vanishes at $(x,y)$.
   * There are $a,b\in K$ with $a\ne0$ and $y=ax+b$.
   * The decoded strings agree after removing two finite
     prefixes, possibly of unequal lengths.
3. The last two conditions are equivalent also when
   both parameters are $p_*$. In every affine relation
   above the coefficients are rational.

For fixed $p>p_*$ in this range and fixed $D\ge2$ there
is $c>0$ such that the following holds for large $n$.
Let $P\in\mathbb Z[X,Y]$ be absolutely irreducible, of
total degree two through $D$, with coefficient magnitudes
at most $2^{cn}$. Every measure on pairs with both
marginals dominated by $\mu_p$, supported on
$$
                         P(x,y)\equiv0\bmod3^n,
$$
has mass at most $2^{-cn}$. For a fixed nonlinear
polynomial irreducible over $\mathbb Q_3$, integral at
three, depending on both variables and having a point
over that field, the same conclusion holds with a
constant depending on the polynomial.

At $p=p_*$ there is a fixed $b\in3\mathbb Z_3$ for
which the overlap $M_n$ of $\mu_p$ with its image
under $x\mapsto x+3x^2+b$, computed modulo $3^n$,
satisfies
$$
                   \liminf_{n\to\infty}
                   -\frac{\log_2 M_n}{n}=0.
$$

## What it says

At strict bias the inverse bits identify the algebraic
dependence class of every point within this set.
The conclusion holds for all pairs on the chosen set,
including pairs drawn dependently. The minimum duration
test works without first supplying the bias.

## What it does not give

The set may depend on $K$. It cannot serve every
countable field at once since any two points themselves
generate a countable field over $\mathbb Q$.
The quadratic example leaves the exact nonlinear
question open when both parameters equal $p_*$. Its
coefficient $b$ need not be rational. The assertion
is pairwise. It gives no guarantee about a specified
integer or about algebraic independence of larger tuples.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]] gives the entropy of the trit record.
[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_index|L15540]] considers affine images at bias $3/4$.
[[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] supplies the exact affine tests for all biases
in the statement. Here the minimum duration distinguishes
biases, the curve estimate excludes nonlinear factors,
and a single Borel construction enforces all tests.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
simultaneous Borel construction, the two derivative cuts, the
height estimate and the critical example independently of the
writers and the card author. The card author checked the
derivation and is responsible for the final text.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] supplies affine singularity,
the word maps and the decoder at a fixed bias. [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]]
supplies the entropy, coefficient and interpolation
bounds. The conditional lower bound at equality follows
by the same argument using [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]].

## How to verify

Read the [proof](_proof.md) and the
[plane curve estimate](plane_curves.md). Check the
derivative valuations, the uniformity in the integer
height and the Borel tests across biases.
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
