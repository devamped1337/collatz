---
name: theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes
desc: |
  For independent inputs dispersed at every precision,
  mixed polynomials of bounded degree satisfying both
  coefficient bounds escape small sets exponentially.
  For geometric gaps with p_* < p < 1, subsets of full
  size exponent expand under addition and multiplication.
tags: []
sources: []
id: L15815
statement: |
  Use independent positive gaps of law pi with a finite
  exponential moment and 0<s=H(pi)<log_2 3 in bits.
  Let H_j sum the first j gaps and X=sum_(j>=1)
  3^(j-1) 2^(-H_j) in Z_3. Fix integers a,D>=1 and C,lambda>0.
  At depth n let Z be a vector of a mutually independent
  ternary residues, with the whole vector independent
  of X. For each coordinate at each depth 1<=h<=n
  every atom modulo 3^h has mass
  at most C 2^(-lambda h). There is c>0 uniform in n
  and these laws with the following property for
  all large n. Let F in Z_3[x,z_1,...,z_a] have total
  degree <=D. Some coefficient involving x and some
  coefficient involving at least one z variable have
  valuation <=cn. The same monomial may serve twice.
  The probability F(X,Z) mod 3^n lies in any prescribed
  set of <=2^((s+c)n) classes is <=2^(-cn).
  For geometric gaps of bias p in (p_*,1), let A_n
  be the classes through n gaps with H_n<=floor(n/p).
  Then |A_n|=2^(sn+o(n)). For subsets B_n of A_n of
  that same exponent, taking independent uniform inputs
  in B_n for all variables gives the same small-set
  estimate for some c>0. In particular B_n+B_n and
  B_n B_n have size >2^((s+c)n), and additive and
  multiplicative energies are <=2^(-cn) |B_n|^3.
  Here p_* in (0,1) solves H_2(p_*)=p_* log_2 3 and
  pi(k)=p(1-p)^(k-1).
  [map: inverse gap offsets on ternary residues]
status: proved
tier: 0
depends_on: [L15814]
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T05:42:50Z
---

# theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/_proof|_proof]]: Specialize the auxiliary variables and bound the
concentration of a resulting coefficient. Transfer
the estimate to uniform draws from finite gap classes.

[[theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/evidence/_index|evidence/]]: Test finite gap classes, sums and products, polynomial
specialization and covers of roots.

***

**Under the stated degree and coefficient bounds,
polynomial images of an inverse gap offset and
independent inputs dispersed at every precision
put exponentially little mass on sets near the size
of the offset law.**

## Statement

As in [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]], let $g_i$ be independent positive integer
gaps of common law $\pi$ with a finite exponential moment
and $0<s=H(\pi)<\log_2 3$ in bits. Write
$$
       H_j=\sum_{i\le j}g_i,\qquad
       X=\sum_{j\ge1}3^{j-1}2^{-H_j}\in\mathbb Z_3 .
$$
Fix positive integers $a,D$ and constants $C,\lambda>0$.
At depth $n$ take a vector $Z$ of $a$ mutually independent
residues modulo $3^n$, with the whole vector independent
of $X$. For every coordinate and $1\le h\le n$ require
$$
           \max_z\Pr(Z_i=z\bmod3^h)\le C2^{-\lambda h}.
$$

There is $c>0$ depending only on these fixed data and
$\pi$ such that the following holds for large $n$.
Take a polynomial $F\in\mathbb Z_3[x,z_1,\ldots,z_a]$
of total degree at most $D$. Some coefficient of a
monomial involving $x$ and some coefficient of a
monomial involving a $z_i$ must have valuation at
most $cn$. One monomial can meet both requirements.
For every set $A$ of at most $2^{(s+c)n}$ residues,
$$
            \Pr(F(X,Z)\bmod3^n\in A)\le 2^{-cn}.                 \tag{1}
$$
In particular the output has entropy at least
$(s+c-o(1))n$ bits and its overlap with the original
law at depth $n$ is exponentially small.

For $\pi(k)=p(1-p)^{k-1}$ with $0<p_*<p<1$,
$H_2(p_*)=p_*\log_2 3$, let $A_n$ be all residues of
the offset through $n$ gaps with $H_n\le\lfloor n/p\rfloor$.
Then $s=H_2(p)/p$ and $|A_n|=2^{sn+o(n)}$. For any
sequence $B_n\subset A_n$ of the same size exponent,
(1) holds with some $c>0$ for independent uniform
draws from $B_n$ in **all** variables, for sufficiently
large $n$ along the sequence. In particular, taking
a common smaller $c$ if necessary,
$$
 \min(|B_n+B_n|,|B_n B_n|)>2^{(s+c)n},\qquad
 \max(E_+(B_n),E_\times(B_n))\le2^{-cn}|B_n|^3.                 \tag{2}
$$
The energies count ordered quadruples with equal
pair sums or equal pair products, all modulo $3^n$.

## What it says

One may take the secondary inputs to have unrelated
laws. Independent copies of the primary source qualify,
as do uniform draws on all ternary residues. Even on
restricting the geometric offset classes to a subset
of the same size exponent, a vanishing fraction of
pairs have sum or product back in that set.

## What it does not give

A bound on maximum atom at depth $n$ alone does not
suffice for the polynomial assertion. Take $Z$ uniform
on multiples of $3^{\lceil n/2\rceil}$ modulo $3^n$.
Then $X+Z^2=X$ at the tested precision. Likewise,
taking $Z_1=Z_2$ uniform gives $X+Z_1-Z_2=X$ and
violates mutual independence. The estimate gives
no frequency law for one specified orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]] gives power sums for the offset itself and
[[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]] counts exceptional univariate maps. Here a
polynomial in several inputs chooses such a map.
Concentration of the coefficient vector is controlled
by the hypotheses on the additional inputs.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
specialization bound and transfer to the finite sum and product
estimates independently of the writers and the card author. The
card author checked the derivation and is responsible for the
final text.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/_index|L15814]] supplies the polynomial
count, interpolation estimate, stability of the entropy
under conditioning and atom estimate for a single offset.

## How to verify

Read the [proof](_proof.md) and check the two uses of
interpolation, including the case of one mixed monomial.
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
