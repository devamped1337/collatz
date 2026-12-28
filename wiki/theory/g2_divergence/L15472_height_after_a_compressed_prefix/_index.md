---
name: theory/g2_divergence/L15472_height_after_a_compressed_prefix
desc: |
  For parity words cut into boundedly many pieces of small total
  distinct length, distinct rational inputs require n − o(n)
  numerator bits even after removing fixed odd primes. The starting
  height is O(n), with o(n) denominator bits outside those primes.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513–590, equation (1.1)"
id: L15472
statement: |
  Assume the finite-place rational Subspace Theorem. Use binary
  logs and T(z)=z/2 on even and (3z+1)/2 on odd rationals of odd
  denominator, with parity that of the numerator. Let w be words
  of n departure bits along any sequence with n tending to infinity.
  Assume (C). For every epsilon>0 each sufficiently late w splits
  into at most K(epsilon) nonempty consecutive pieces whose distinct
  words, counted once each, have total length at most epsilon n.
  Fix a finite set P of odd primes including 3. For integers a!=0
  write a_* for |a| stripped of all factors in P. Put h(x/q)=
  log(|x|+q) on reduced fractions with q>0 odd, c=log(x_*) for
  x!=0 and c=0 at zero. Let x/q vary, realizing w, with h=O(n)
  and log(q_*)=o(n). Put X_t=T^t(x/q).
  (a) For each delta>0, h(X_t)=o(n) uniformly for integer
  c+delta n<=t<=n. If some t in [0,n] has h(X_t)=o(n), then
  v_p(x)=o(n) on the nonzero starts for each fixed odd prime p.
  (b) If c<=bn+o(n) for fixed 0<=b<1 then eventually the orbit
  enters a cycle by c+o(n) with least period o(n). Thus pairwise
  distinct inputs X_0,...,X_(n-1) require c>=n-o(n).
  (c) Condition (C) holds on all length-n prefixes of psi(sigma^infty(a))
  for a morphism sigma on a finite alphabet with sigma(a) beginning
  in a, a morphism psi to binary words, possibly erasing,
  and limsup_j |psi(sigma^j(a))|^(1/j)>1. It holds also for length-n
  blocks starting O(n) letters into such a word.
  [map: shortcut T on signed rationals of odd denominator]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g2_divergence/L15472_height_after_a_compressed_prefix

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15472_height_after_a_compressed_prefix/_proof|_proof]]: Extend a basis of monomial multiples by the repeated block
contributions in order of local size. The change of basis
at two uses the numerator after removing fixed odd primes.
A change at an odd prime works in the other direction.

[[theory/g2_divergence/L15472_height_after_a_compressed_prefix/evidence/_index|evidence/]]: Check the repeated-factor exclusions and the affine identity
on the induced subdivisions of all seven- or ten-bit words,
including signed numerators and changing odd denominators.

[[theory/g2_divergence/L15472_height_after_a_compressed_prefix/partitions|partitions]]: First occurrences test the partition condition by factor counts.
Insertion of equal-length closed walks proves it for coded
morphisms even when accessible letters grow at different rates.

***

**For a sufficiently repetitive word, the starting numerator alone
bounds the time after which the reduced heights are sublinear.**

## Statement

Assume the finite-place rational Subspace Theorem. Use binary logs.
Take the shortcut $T(z)=z/2$ on even and $T(z)=(3z+1)/2$ on
odd rationals of odd denominator, including both signs and zero.
Parity is that of the numerator. Consider a sequence of finite
words $w$ of lengths $n\to\infty$, with no nesting requirement.

**Condition (C).** For every $\varepsilon>0$ each sufficiently
late word is a concatenation of at most $K(\varepsilon)$ nonempty
pieces. Counting each distinct piece word just once, their total
length is at most $\varepsilon n$. The bound $K(\varepsilon)$
is independent of $n$.

Fix a finite set $\mathcal P$ of odd primes containing three.
For nonzero integers $a$ write
$$
     a_* = |a|\prod_{p\in\mathcal P}p^{-v_p(a)} .
$$
For a reduced start $X=x/q$ with $q>0$ odd put
$$
    h(X)=\log(|x|+q),\qquad
    c=\begin{cases}\log(x_*)&x\ne0,\\0&x=0.\end{cases}
$$
Let $X$ vary so that the first $n$ departure parities of
$X_t=T^t(X)$ form $w$. Assume (C), $h(X)=O(n)$, and
$\log(q_*)=o(n)$.

**(a)** For every fixed $\delta>0$,
$$
             h(X_t)=o(n)\qquad(c+\delta n\le t\le n)
$$
uniformly in integer $t$, using reduced fractions. Also, if
there are any times $0\le t\le n$ with $h(X_t)=o(n)$ along
the sequence, then for each fixed odd prime $p$,
$v_p(x)=o(n)$ on the nonzero starts.

**(b)** If $c\le bn+o(n)$ for fixed $0\le b<1$, the trajectory
eventually has a cycle with entry by $c+o(n)$ and least period
$o(n)$. Consequently, if $X_0,\ldots,X_{n-1}$ are pairwise
distinct then $c\ge n-o(n)$. The output $X_n$ may repeat.

**(c)** Let $\sigma$ be a word morphism on a finite alphabet,
$\sigma(a)$ beginning with $a$, and $\psi$ a morphism to binary
words, possibly erasing. If
$\limsup_j|\psi(\sigma^j(a))|^{1/j}>1$, condition (C) holds for
all prefixes of $\psi(\sigma^\infty(a))$ and also for blocks of
length $n$ starting at position $O(n)$.

## What it says

The estimate counts no factors of the numerator from
$\mathcal P$. The factor at two is essential. The start $2^n$
gives $n$ distinct inputs with word $0^n$ and $c=n$.
For each tolerance, cutting this run into a sufficiently large
fixed number of almost equal pieces gives (C).
[[theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/_index|L15473 identifies which periodic suffixes]]
permit smaller heights when inputs may repeat.

## What it does not give

A fixed positive escape would have distinct inputs, so it cannot
supply words satisfying (C) even along a subsequence. No implication
here forces such a word on a general orbit. The estimate has no
effective threshold.

Dropping $h(X)=O(n)$ would invalidate (b). Take
$x=3^{2^n}$ and $q=1$. Repeated squaring gives
$x\equiv1\bmod 2^n$, hence $n$ alternating bits starting with
one, since matching residues lose at most one bit per step.
This word has (C) by cutting into nearly equal numbers of copies
of $10$ with a possible last bit. The even dates have states
$1+(3/4)^j(x-1)$ at dates $2j$, strictly decreasing. The odd
dates also give distinct states by injectivity of the odd branch,
and the two lists have opposite parities. Yet $c=0$.

## What was on file and what is new

[[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402]]
relates the number of factors of proportional length to the initial
height for distinct positive integer inputs. Its first-occurrence
argument also gives a way to recognize (C), explained
[here](partitions.md).
[[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_index|L15201]]
treats fixed infinite histories and includes signed rational
itineraries.
[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|L13723]]
treats morphisms in specific gap and three-step languages.
Here the signed starts and denominators vary. The height estimate
uses a fixed set of odd places even when their contribution to
the original numerator or denominator has linear bit length.

**The search behind "new".** The search on 2026-12-26 covered
the ledger, theory, research, and library cards for “distinct pieces”,
“compressed parity”, “subexponential denominator”, “periodic suffix”,
and “periodic continuation”. It found no matching endpoint
estimate in that scope. There was no outside literature search.

## Standing

Proved at tier 0 under the stated hypothesis. An Astra author
provided the working arguments on morphisms and rational height.
A second Astra reader independent of that writer and the card
author examined both arguments in full. The card author read them,
derived the proof here, and applied the odd-prime estimate at
any small endpoint, including the case $p=3$. The same reader
also checked this extension and the factor-count criterion.
No independent verification record is filed.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
is held at claims checked, with the proof unverified. Over
$\mathbb Q$ at infinity, two, and the fixed odd primes, it bounds
the product of rational forms in (a). Part (b) uses (a).
The monomial construction adapts the argument for repeated
summands in
[the separation lemmas](../../../../paper/parts/p07_machinery/separation_lemmas.tex).
The proof includes the needed changes and imports no result from
that file. Part (c) is elementary.

## How to verify

In [the proof](_proof.md), fix the tolerance before the dimension.
Check that the late terms are small at the offending place, while
the saving for early terms is taken at two. Check separately the
change at an odd prime and the reduction of the endpoints.
[The finite checks](evidence/_index.md) exercise these identities.
For (c) check why the inserted walk is recoverable in
[the partition argument](partitions.md).

## Roadmap

The claim is closed under its stated hypothesis. It supplies
no estimate without the partition assumption.
