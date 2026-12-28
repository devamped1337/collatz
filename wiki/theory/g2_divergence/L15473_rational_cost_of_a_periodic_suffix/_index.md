---
name: theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix
desc: |
  A rational realization below one bit per step exists for a
  compressed parity word exactly when a short-period suffix has
  small prefix cost. The true entry determines both the start
  height and the exponent of three in its reduced denominator.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513–590, equation (1.1)"
id: L15473
statement: |
  Assume the finite-place rational Subspace Theorem. Let w be
  binary words of lengths n tending to infinity satisfying (C)
  of L15472. Let J_i count ones before i and put theta=log 3,
  B(l)=max_(0<=i<=l)(i+theta(J_l-J_i)), with binary logs.
  Fix 0<=b<1 and a finite set P of odd primes including 3.
  On rationals of odd denominator take T(z)=z/2 at even numerator
  and (3z+1)/2 at odd numerator. A reduced start x/q, q>0 odd,
  realizes w if its first n departure parities are w. Set
  h=log(|x|+q), c=log(x_*) for x!=0 and c=0 otherwise, with
  a_* the absolute part of a away from P. The following three
  conditions on sequences of realizations and cuts are equivalent.
  (i) Realizations exist with log(q_*)=o(n), h<=bn+o(n).
  (ii) Realizations exist with log(q_*)=o(n), h=O(n), c<=bn+o(n).
  (iii) Cuts 0<=l<n exist with B(l)<=bn+o(n) and suffix w[l,n)
  of some period p=o(n), requiring equality on the overlap.
  Any two sequences as in (ii) eventually agree. Each eventually
  enters a cycle with actual preperiod l and least period p giving
  p=o(n), h=B(l)+o(n)=c+o(n), v_3(q)=J_l+o(n),
  log(q/3^v_3(q))=o(n). Each fixed odd prime s has v_s(x)=o(n)
  along the nonzero starts. If log q=o(n) is required instead,
  the cut test becomes l<=bn+o(n), J_l=o(n) with the same period
  requirement and the true preperiod satisfies l=h+o(n).
  [map: shortcut T on signed rationals of odd denominator]
status: proved
tier: 0
depends_on: [L15472]
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/_proof|_proof]]: At the date when the denominator loses its last three, apply
the distinct-input estimate to the remaining preperiod. The
inverse recurrence then recovers the original height.

[[theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/evidence/_index|evidence/]]: Check all compatible cuts and periods at seven or ten bits.
A second test distinguishes the height of the two-copy
rational from the cost when only short periods are allowed.

[[theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/rates|rates]]: The least lower height ratio is a limit of finite suffix tests.
Complements of sparse indicators distinguish two denominator
restrictions. Unrestricted rational denominators defeat the test.

***

**The true cycle entry of a short rational realization determines
its height to sublinear error.**

## Statement

Assume the finite-place rational Subspace Theorem. Use binary
logarithms and $\theta=\log 3$. Let $w$ range over a sequence
of binary words of lengths $n\to\infty$ satisfying
[[theory/g2_divergence/L15472_height_after_a_compressed_prefix/_index|condition (C) of L15472]].
For every fixed $\varepsilon>0$ the words eventually split into
boundedly many pieces whose distinct words have total length at
most $\varepsilon n$. The bound on the number of pieces may depend
on $\varepsilon$. Count positions from zero. Let $J_i$ count
ones before $i$, and set
$$
               B(l)=\max_{0\le i\le l}
                      \{i+\theta(J_l-J_i)\}.                  \tag{1}
$$

On rationals with odd denominator, use $T(z)=z/2$ at even
numerators and $T(z)=(3z+1)/2$ at odd numerators. Take either
sign or zero. A reduced $X=x/q$, $q>0$ odd, realizes $w$ when
the first $n$ departure parities give $w$.

Fix $0\le b<1$ and a finite set $\mathcal P$ of odd primes
including three. For $a\ne0$, let $a_*$ be $|a|$ with the prime
powers in $\mathcal P$ removed. Write
$h(X)=\log(|x|+q)$ and $c=\log(x_*)$, with $c=0$ at zero.

The following are equivalent, with a choice for each word.

- **(i)** There are realizations with $\log(q_*)=o(n)$ and
  $h(X)\le bn+o(n)$.
- **(ii)** There are realizations with $\log(q_*)=o(n)$,
  $h(X)=O(n)$, and $c\le bn+o(n)$.
- **(iii)** There are cuts $0\le l<n$ with $B(l)\le bn+o(n)$
  and a suffix $w[l,n)$ of period $1\le p\le n-l$, $p=o(n)$.
  A period means equality with its shift throughout the overlap.
  It need not divide the length.

Any two sequences as in (ii) agree for all sufficiently large
$n$. For each such sequence the orbits eventually have cycles.
For the **true** first entry $l$ and least period $p$,
$$
 \begin{aligned}
      p&=o(n),& h(X)&=B(l)+o(n)=c+o(n),\\
      v_3(q)&=J_l+o(n),& \log(q/3^{v_3(q)})&=o(n).
 \end{aligned}                                                \tag{2}
$$
For each fixed odd prime $s$, $v_s(x)=o(n)$ along the nonzero
starts.

With the requirement $\log q=o(n)$ in (i) and (ii), replace
$B(l)\le bn+o(n)$ in (iii) by
$l\le bn+o(n)$ and $J_l=o(n)$. The true entry then satisfies
$l=h(X)+o(n)$.

## What it says

Power-of-three denominators can pay for linearly many odd steps.
Even with those denominators, (1) charges for the position of each
cut within the prefix and for all odd departures still to come
before entry. For example the complement of the powers-of-two
indicator has optimal lower height ratio $\theta/2$ under
$\log(q_*)=o(n)$ and ratio one under $\log q=o(n)$.
[The rate argument](rates.md) gives the two formulas and
an application to morphisms with positive lower density of ones.
It also shows how to recover the true entry, least period, and
rational start exactly from the finite word for all sufficiently
late witnesses.

## What it does not give

The realizing fraction may be negative or nonintegral. The
argument excludes no other positive cycle. It supplies no cut
for words without (C). Allowing linearly many denominator bits
outside every fixed set of primes can defeat the necessity
of (iii), as [the two-copy example](rates.md) shows.

## What was on file and what is new

[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034]]
studies minimal rational heights near most centers on a fixed
positive escape under a growth condition. Its denominator varies
without this support restriction.
[[theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_index|L15202]]
bounds the length of a match before exact periodicity for a
given rational start. Here the denominator can change with each
word. The locations of odd steps before a short-period suffix
determine when the sequence admits realizations below a given
linear height.

**The search behind "new".** The search on 2026-12-26 covered
the ledger, theory, research, and library cards for “periodic
suffix”, “suffix of period”, “periodic continuation”,
“subexponential denominator”, “distinct pieces”, and “compressed
parity”. It found no matching cost characterization in that scope.
There was no outside literature search.

## Standing

Proved at tier 0 under the stated hypothesis. An Astra author
supplied working arguments for the two denominator conditions.
A second Astra reader independent of that writer and the card
author read the arguments in full. The card author read them
and derived the proof here, including the formulation with (ii)
and the two-copy example. The same reader checked both additions
separately. The card author also derived the finite recovery
rule. No independent verification record is filed.

**Dependency roles.** [[theory/g2_divergence/L15472_height_after_a_compressed_prefix/_index|L15472]]
at tier 0 gives the cycle entry bound, the estimate at fixed odd
primes, and the lower bound on the remaining preperiod in the
necessity argument. Its partition criterion applies to the
morphic examples. The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem (1.1)]]
enters only through L15472 over the rationals at infinity, two,
and finitely many odd primes. The library holds it at claims
checked, with the proof unverified. The converse construction
is elementary.

## How to verify

In [the proof](_proof.md) examine the first date when the reduced
denominator loses its last three. Check the maximum in the
inverse formula there, then at entry. Compare two realizations
at the later entry. [The finite checks](evidence/_index.md)
exercise periodic extension, reduction, and the two bounds on
the affine numerator.

## Roadmap

The claim is closed under its stated hypotheses. The example
with unrestricted denominators prevents dropping the support
condition from the same cut test.
