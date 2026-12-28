---
name: theory/models_computation/L15362_terminal_collisions_for_mahler_words
desc: |
  For strict Mahler words the exact and modular counts of equal
  pair sums have the same exponential rate. Finite graphs bound
  it between 2.57222225720195 and 2.57222225722566. A collision
  formula for random binary series controls the modular count.
tags: []
sources: []
id: L15362
statement: |
  For n>=1 let A_n consist of all binary words w of length n
  with y_i=(w_i+y_(i+1))/(3/2)<1 backwards from y_n=0.
  Write C(w)=sum_(i=0)^(n-1) 3^(n-1-i) 2^i w_i. Let E_n and R_n
  count ordered quadruples from A_n with C_1+C_2=C_3+C_4 over
  the integers and modulo 2^n respectively. Then both nth roots
  converge, with lim R_n^(1/n)=max(lim E_n^(1/n),81/32)
  =lim E_n^(1/n) strictly between 2.57222225720195 and
  2.57222225722566. For the endpoint digits P_i obtained by
  iterating b -> (3/2)b-floor((3/2)b) from 1, the outer language
  forbids factors P_0...P_(j-1)1 whenever P_j=0 and 0<=j<k.
  At every k>=3 put m=max{i<=k : i>=1 and P_(i-1)=1}.
  The inner language forbids the outer factors of length <=m
  and P_0...P_(m-1). For either count the outer value is at most
  (1+2^(-floor(m/3)/2))^(4n) times the inner. Both graph rates
  converge exponentially in k, with the outer exact rate strictly
  larger than the strict tree rate at each finite k.
  For any block length l>=1 and rational unit u at 2, let mu_n be
  the law modulo 2^n of sum_(i>=0) 2^(li) u^i D_i with independent
  symbols of common finite law pi on rationals of odd denominator.
  If some integer H>1 separates all distinct symbol prefixes of
  length n/l by their partial sums modulo 2^(Hn) for every large
  multiple n of l, then -log_2(sum_x mu_n(x)^2)/n tends to
  min(1,-log_2(sum_a pi(a)^2)/l).
  [map: powers of 3/2 and binary residue lifts]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T09:32:49Z
updated: 2026-12-26T19:28:31Z
---

# theory/models_computation/L15362_terminal_collisions_for_mahler_words

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_proof|_proof]]: Separate sums of independent blocks at finer binary precision.
Convolution gives a collision exponent at the original precision.
Two finite graphs count exact equalities, with a bound on the
cost of repairing a word from the outer graph.

[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/_index|evidence/]]: Rebuild the depth-63 Mahler graphs, certify the terminal collision
bounds by integer matrix powers, and compare short exact and modular counts.

***

**Pair sums of strict Mahler words coincide more often modulo
a power of two than over the integers, but the two counts have
the same exponential rate.**

## Statement

**(a) Integer lifts.** For $(p,q,\sigma)=(3,2,-1)$ or $(9,8,1)$
and a binary word $w$ of length $n$, put
$$
 C(w)=\sum_{i=0}^{n-1}p^{n-1-i}q^i w_i.
$$
An integer $M_0$ gives integral iterates
$qM_{i+1}=pM_i-\sigma w_i$ through $n$ exactly when
$$
 M_0\equiv\sigma p^{-n}C(w)\pmod{q^n}.
$$
Distinct words give distinct residues.

For $p=3$, set $\beta=3/2$ and let $\mathcal A_n$ be the strict
words, those with $y_i=(w_i+y_{i+1})/\beta<1$ at every step
backwards from $y_n=0$. The nonnegative lifts of these words
are precisely the floors of positive reals $\xi$ passing
$\{\beta^i\xi\}<1/2$ for $0\le i\le n$. At infinite depth each
floor gives at most one such real and floor zero gives none.

For $p=9$ take the full binary cube. At a positive odd start
$x=2M_0-7$, the lift condition means that the first $n$ triples
of shortcut parities are $101$ for bit zero and $110$ for bit
one, in the prescribed order, with an odd state at date $3n$.
Here the shortcut halves evens and takes odds to $(3x+1)/2$.

**(b) The strict tree.** Put $b_0=1$,
$P_j=\lfloor\beta b_j\rfloor$, and $b_{j+1}=\beta b_j-P_j$.
The strict words are exactly those avoiding all factors
$P_0\cdots P_{j-1}1$ with $P_j=0$. At state $j$, reading
$P_j$ advances to $j+1$ and reading a smaller bit returns
to zero. Starting at zero, the possible first returns are
$P_0\cdots P_{l-2}0$ of length $l$ with $P_{l-1}=1$.
The part left after all complete returns is a prefix of $P$.
With $r=2/3$ and
$f(z)=\sum_{l\ge1}P_{l-1}z^l$, we have $f(r)=1$ and
$$
 \beta^n\le|\mathcal A_n|\le3\beta^n,\qquad
 \lim_{n\to\infty}\frac{|\mathcal A_n|}{\beta^n}
 =\frac1{(1-r)r f'(r)}.
$$
In the metric $q^{-j}$ at first disagreement $j$, starting at
zero, the infinite symbolic trees of (a) have Hausdorff dimensions
$\log_2\beta$ and $1/3$, respectively.

**(c) Collision probability for binary series.** Let $l\ge1$
be an integer, $u$ a rational with odd numerator and denominator,
and $D_i$ independent with a common finitely supported law $\pi$
on rationals of odd denominator. Take the law $\mu_n$ modulo
$2^n$ of
$$
 \sum_{i\ge0}2^{li}u^iD_i .
$$
Suppose that for some integer $H>1$ and every sufficiently
large multiple $n$ of $l$, distinct lists of the first $n/l$
symbols in the support give distinct **partial sums** modulo
$2^{Hn}$. With norms for counting measure,
$$
 \lim_{n\to\infty}-\frac{\log_2\|\mu_n\|_2^2}{n}
 =\min\left(1,-\frac{\log_2\|\pi\|_2^2}{l}\right).
$$

**(d) Terminal collisions.** Use $(p,q)=(3,2)$. For ordered
quadruples in $\mathcal A_n^4$ write
$\Delta=C(w_1)+C(w_2)-C(w_3)-C(w_4)$. Let $E_n$ count
$\Delta=0$ and $R_n$ count $\Delta\equiv0\bmod 2^n$. Then
$$
 \begin{aligned}
 \lambda&=\lim_{n\to\infty}E_n^{1/n},\\
 \lim_{n\to\infty}R_n^{1/n}&=\max(\lambda,81/32)=\lambda,\\
 2.57222225720195&<\lambda<2.57222225722566 .
 \end{aligned}
$$
In particular $R_n=O(2.57222225722566^n)$. The interval has
width $2371\cdot10^{-14}$.

**(e) Finite graphs.** At depth $k\ge3$ keep only the forbidden
factors of (b) of length at most $k$ for the outer graph $G_k$.
Let $m$ be the last length at most $k$ with $P_{m-1}=1$. The
inner graph uses the forbidden factors through length $m$ and
also forbids $P_0\cdots P_{m-1}$. Its words are strict. For
either $F=E$ or $F=R$, denote the two graph counts at length
$n$ by $F_k^-(n)$ and $F_k^+(n)$ in inner and outer order. Then
$$
 F_k^-(n)\le F_n\le F_k^+(n)
 \le(1+2^{-\lfloor m/3\rfloor/2})^{4n} F_k^-(n).
$$
The graph counts have limiting $n$th roots approaching $\lambda$
exponentially in $k$. Each outer exact rate strictly exceeds
$\lambda$. The outer word rates decrease to $\beta$ and also
strictly exceed their limit.

## What it says

The term $81/32$ is the rate forced simply by distributing
$|\mathcal A_n|^2$ pairs among $2^n$ classes. Exact coincidences
already grow faster. Part (c) shows why additional congruences
cannot raise the rate further. At every length $n\ge1$, take
two copies of $0^{n-1}1$ against two copies of $0^n$. These
strict words give $\Delta=2^n$, so $R_n>E_n$.

## What it does not give

The numerical bound is for strict words. Applying it unchanged
to a finite outer graph would require a separate check.
Symbolic paths need not lift to ordinary positive integers.
The count does not decide
[[problems/diophantine/mahler_three_halves_problem/_index|existence of a positive Mahler number]]
or the
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|exclusion of infinite binary triple paths in L9960]].

## What was on file and what is new

[[theory/models_computation/L14499_coupled_mahler_count/_index|L14499]]
uses the same coding. Its
[[theory/models_computation/L14499_coupled_mahler_count/_proof|estimate (1)]]
bounds the modular count for $G_{11}$ by $O(2.61942026^n)$.
Here the terminal language is the strict tree and the estimate
identifies the limiting rate. For the full cube with $(p,q)=(9,8)$,
[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722(c)]]
has exact equality of the integer and modular pair counts at
each length. There the signed difference digits are distinct
modulo eight. Modulo two that argument fails.

**The search behind "new".** On 2026-12-26 a search of the
ledger, theory, research, and library pages used Mahler,
$Z$-numbers, terminal energy, terminal collisions, collision
dimension, convolution powers, and the prefix 2.572222. This
comparison is limited to the identified results. No separate
literature search or claim of priority is made.

## Standing

Proved at tier 0, recorded by Plasma AI. The coding, collision
argument, graph comparison, and numerical bounds come from a
supplied working text. The writer's model and that of the
anonymous reader are unspecified. The reader's report treats
the conditional block argument, repairs, and numerical certificate.
Its independence is unestablished. One separate Astra reader
reconstructed the coding, convolution argument, and graph
estimates. Another reconstructed the terminal collision argument
and checked both finite matrices. These were separate readings
of the same text, with no claim of independent verification.
The Astra card author derived (a) through (e), including the
passage to modular rates for both finite graphs. The large row
comparisons use the executable evidence. No formal proof or
verification record is filed.

**Dependency roles.** No other claim is required. The statement
and proof define the coding and derive the rates directly.
The links above are comparisons.

## How to verify

Read the [[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_proof|proof]],
especially the order of conditioning in Section 3 and the two
different moduli in Section 4. Reproduce the
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/_index|finite graph checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/main.py
```

## Roadmap

The rate calculation is complete. A bound for a short interval
of starting floors also needs control of the earlier digits
and their phases.
[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/_index|L15574]]
uses (d) at the end of the word and a joint norm on the
earlier blocks to bound the floor count by $O(X^{0.473610})$
in every interval of length $X\ge2$. The terminal count alone gives no reason for
an individual floor to fail the infinite test.
