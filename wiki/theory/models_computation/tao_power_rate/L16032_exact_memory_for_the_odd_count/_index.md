---
name: theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count
desc: |
  For the exact odd count, each distinct continuation
  needs its own state. A biased law on the reversed
  departure word gives the first-order space at every
  cut and a larger peak than the approximate count.
tags: []
sources: []
id: L16032
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on nonnegative integers,
  J_t the odd count before date t. Read a padded n-bit
  word r once from the least significant end and output
  J_n(r) correctly on every word. A deterministic reader
  carries only its state and may depend on length and
  position. At every cut 0<=l<=n the least number of
  states is the cardinality of the set of pairs
  (J_l(v), T^l v mod 2^(n-l)) over integers 0<=v<2^l.
  One reader attains all minima simultaneously. In
  binary logs let h be binary entropy, p the solution
  of h(p)=p log 3 in (1/2,1), q=h(p). The log minimum
  is min(q l,n-l)+o(n) uniformly in l as n grows,
  so the minimum peak log size is q n/(1+q)+o(n).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15023]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/_proof|_proof]]: Read off both state coordinates from a continuation
table. Count the states from above by types and from
below by a Bernoulli source read backwards.

[[theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/evidence/_index|evidence/]]: Compare all continuation rows with the proposed states.
Recover the unreduced site from the reversed parity word.

***

**Correctness on every word raises the leading peak space
for the odd count from $a/(1+a)$ to $q/(1+q)$ bits per
input bit, with $q>a=(\log_2 3)/2$.**

## Statement

On nonnegative integers put $T(2x)=x$, $T(2x+1)=3x+2$ and
$$
 J_t(x)=\sum_{i=0}^{t-1}(T^i x\bmod 2).
$$
For each length $n$ a deterministic reader receives the
$n$ bits of $0\le r<2^n$ once, least significant first,
including any leading zeros. Its next state uses only
its old state and the incoming bit. The rules may depend
on length and position. The final state must give $J_n(r)$
for every input.

For every $0\le\ell\le n$ the minimum number of states
after reading $\ell$ bits is
$$
 M_{n,\ell}=
 \#\{(J_\ell(v), T^\ell v\bmod 2^{n-\ell}):
                    0\le v<2^\ell,\ v\in\mathbb Z\}.
$$
One reader realizes these minima at every cut.

Use binary logs and let $h(t)=-t\log t-(1-t)\log(1-t)$
with $0\log 0=0$. Write $\theta=\log 3$. Let $p$ be the
unique solution of $h(p)=\theta p$ in $(1/2,1)$, and
$q=h(p)$. As $n\to\infty$,
$$
 \log M_{n,\ell}=\min(q\ell,n-\ell)+o(n),\qquad
 \max_\ell \log M_{n,\ell}=\frac q{1+q}n+o(n),
$$
with the first error uniform in $\ell$.

## What it says

The state must distinguish prefixes whenever some
common suffix gives different final counts. The rate of
growth is controlled by a bias at which the available
departure words and the range of the reached site have
the same exponential size.

## What it does not give

There is no estimate of the second-order term or of
the size of a circuit implementing a transition.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_index|L16011]]
gives the peak coefficient $a/(1+a)$ for mean squared
error $o(n)$ on uniform words. Its reader can discard
atypical counts. Here even those counts contribute to
the state set. The reversed word calculation uses the
entropy of a ternary record to count the states required
by this stronger output specification.

**The search behind "new".** The comparison covers the
ledger, related theory pages, research, and library
indexes for one-pass readers, odd counts, memory,
streaming, and state entropy. It concerns the local
corpus only.

## Standing

Author-recorded, tier 0. The card author (GPT-6)
derived the suffix criterion and the uniform estimate
from a working argument on exact peak memory. The
entropy theorem below is used at statement level.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
gives the entropy rate of the record of independent
bits with bias $p$. It enters only the lower estimate
of the asymptotic state count.

## How to verify

Check in the [proof](_proof.md) the location of the
unique minimizing suffix and the exponents of two
in the reversed word. The
[[theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/evidence/_index|finite checks]]
compare complete continuation tables with the states
and recover each site from its reversed departures.

## Roadmap

The minima and their first-order growth are determined.
