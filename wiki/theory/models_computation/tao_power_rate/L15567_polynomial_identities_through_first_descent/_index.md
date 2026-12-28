---
name: theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent
desc: |
  On translated progressions and through first descent below
  a power threshold, small polynomial relations on one path
  are branch identities outside a small exceptional set. The
  tests include a growing number of dates, signed odd offsets
  and prescribed composite moduli with common factors.
tags: []
sources: []
id: L15567
statement: |
  Let q be odd, Q=abs(q), T_q(y)=(3^e y+e q)/2 with
  e=y mod 2, x_i=T_q^i(x), F_i(Z) the actual prefix branch
  on a formal input. Use binary logs, nu=1-log(3)/2,
  n=log N, fixed 0<kappa<1. Take either (i) x=A+Q j,
  0<=j<N, A any integer, with dates through (1-kappa)n/nu,
  or (ii) positive x<=N, fixed 0<lambda<=kappa,
  Q<=N^(kappa-lambda), with dates through the first
  x_i<N^kappa inclusive. Use integer dates starting at zero.
  Fix an integer D>=1. Let 1<=m<=log(n)/2048 be integral.
  For sufficiently small fixed b>0 put
  l=floor(b n 2^(-512m)), K=binom(m+1+D,D), H=2^(l/(2048K)).
  Outside O(N exp(-c l)) starts for some c>0, entry in (ii)
  occurs by 16n, and for all 1<=s<=m distinct dates i_j in
  range and all integral P of total degree <=D in s+1
  variables with maximum coefficient magnitude <=H,
  P(x_(i_1),...,x_(i_s),q)=0 iff P(F_(i_1),...,F_(i_s),q)
  is identically zero in Q[Z].
  For fixed rho>0, 0<epsilon<1/D and prescribed M>=N^rho,
  the same holds with vanishing modulo M on the left when
  Q<=M^(1/D-epsilon). More generally fix 0<=gamma<a<1/D,
  zeta>0. It suffices that gcd(M,Q)<=M^gamma and for each
  integer 0<=h<=D and each integral polynomial R of degree
  <=D-h and height <=N^zeta with R(q) nonzero one has
  gcd(M,R(q))<M^(1-a h). For a prescribed positive number
  of moduli multiply the exceptional count by that number.
  Constants may depend only on fixed parameters.
  [map: shortcut T with odd offset q]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_proof|_proof]]: Use the parity profile on a progression and the contraction
after a selected date. Bound the number of predictions
from each later site by controlling integer roots in short
intervals and the common factors of coefficients.

[[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/evidence/_index|evidence/]]: Test progressions, short intervals for the roots, nearby
dates and examples at the offset threshold.

***

**Up to descent below a fixed power, polynomial relations
with small coefficients usually come from the actual
Collatz branches, including when several dates are close.**

## Statement

Write $T_q(y)=(3^e y+eq)/2$, $e=y\bmod2$, $x_i=T_q^i x$, $Q=|q|$,
$\nu=1-(\log_2 3)/2$. Use positive integral $N$ and dates starting
at zero.
Every nonzero odd integer $q$ is allowed, of either sign, including
multiples of three. Choose one of the settings below.

* Take $x=A+Q j$, $0\le j<N$ integral, $A$ any integer, $n=\log_2
  N$, and allow dates through $\lfloor (1-\kappa)n/\nu\rfloor$ for
  fixed $0<\kappa<1$. There is no size condition on $A,q$.
* Take all positive starts through $N$, the same $n,\kappa$, a
  fixed $0<\lambda\le\kappa$, and $Q\le N^{\kappa-\lambda}$. Allow
  all dates through and including $\tau=\inf\{i:x_i<N^\kappa\}$.
  Entry occurs by $16n$ off the exceptional set below.

Fix integers $D\ge1$ and $1\le m\le(\log_2 n)/2048$, with $D$ fixed
and $m$ allowed to vary. For sufficiently small fixed $b>0$ put
$$
       L_i=\lfloor b n 2^{-i}\rfloor\quad(0\le i\le512m),\qquad
       \ell=L_{512m},\qquad K=\binom{m+1+D}{D},\qquad
       H=2^{\ell/(2048K)}.
$$
Outside $O(N\exp(-c \ell))$ starts for some constant $c>0$,
simultaneously for every list of $s\le m$ distinct dates in
increasing order and every integral $P$ of total degree at most $D$
and coefficient height at most $H$,
$$
 P(x_{i_1},\ldots,x_{i_s},q)=0
 \quad\Longleftrightarrow\quad
 P(F_{i_1},\ldots,F_{i_s},q)=0\text{ in }\mathbb Q[t].
$$
Here $F_i$ is the rational affine map along the actual prefix of
length $i$, applied to a variable input $t$. For fixed $\rho>0$ and
every prescribed integer $M\ge N^\rho$, the left side may instead
be a congruence to zero modulo $M$ if
$$
                         Q\le M^{1/D-\epsilon}                \tag{1}
$$
for some fixed $0<\epsilon<1/D$. There is no coprimality
requirement on $M$ and no upper bound on it. For a prescribed list
of moduli multiply the exceptional count by the list length.
Constants depend on the fixed parameters.

More generally fix $0\le\gamma<a<1/D$ and $\zeta>0$, require
$\gcd(M,Q)\le M^\gamma$, and impose the following test for $0\le
h\le D$. For every integral univariate $R$ of degree at most $D-h$
and height at most $N^\zeta$ with $R(q)\ne0$, require
$$
                     \gcd(M,R(q))<M^{1-a h}.                    \tag{2}
$$
For a modulus prime to $q$ this allows any small fixed power loss
from $M$ at $h\ge1$, while $h=0$ only needs to exclude actual
divisibility. Condition (1) implies (2) by taking
$\gamma=1/D-\epsilon$, $a=1/D-\epsilon/2$ and
$\zeta<D\epsilon\rho/4$. Indeed
$$
       1-a h-(D-h)\gamma\ \ge\ D\epsilon/2,
       \qquad |R(q)|\le (D+1)N^\zeta Q^{D-h}.
$$
## What it says

An exponent above $1/D$ in (1) cannot hold uniformly even for
moduli prime to $q$. Take $M=q^D-1$ with $q\to+\infty$ and
$P(U)=U^D-1$. At the endpoint with common factors use $M=q^D$,
$P(U)=U^D$. Choose parameters permitting those offsets in the
positive-start version. The obstruction requires no choice of
dates.

For fixed $m$ the bound permits a positive power of $N$
for the height and saves a power of $N$ in the number of
exceptions. For $q=1$ there is no modulus restriction except
size. Taking $m\ge2$ and $D\ge1$, the site residues in
the permitted interval are pairwise separated by more
than $H$ in least cyclic distance. A difference bounded
by $H$ would force two different dates to have equal
branch slopes. Their ratio has nonzero valuation at two.

## What it does not give

A modulus is specified before sampling. The result does
not control simultaneous tests for every modulus in an
interval of polynomial length without paying for the list.
The constants allow very small powers. No single fixed
start is guaranteed to avoid the exceptional sets.

## What was on file and what is new

Searching the register for divisibility of polynomial
values, repeats before descent, offset maps and strict
arrivals gives [[theory/models_computation/tao_power_rate/L14549_long_repeats_before_descent/_index|L14549]], [[theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_index|L15315]] and [[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]]. The first
uses pairs of paths for its polynomial test. The second
works on individual paths under size constraints. The
third controls arrival multiplicities. Here the polynomial
can involve many different dates on one path through the
first entry, over an arbitrary prescribed modulus in the
stated range. One can also start anywhere in a translated
progression. The finite word estimate in [[theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_index|L15565]] uses a
different input law and a power of three.

## Standing

Proved at tier 0. No independent verification is filed.

The author and contributing researchers used GPT-6.3 Astra. The
statement and proof arose in their joint work. A separate reader
using the same model examined the profile transfer, root count
and offset restrictions independently of the author and the
writers of that argument. The author derived the proof in full.
No step rests solely on a reading report.

**Dependency roles.** The [proof](_proof.md) supplies the
profile, prediction, root and coefficient estimates directly.
The other cards serve only for comparison.

## How to verify

Review the [proof](_proof.md), especially the dependence on
the later site in the prediction list and the common factors
in (5). From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
