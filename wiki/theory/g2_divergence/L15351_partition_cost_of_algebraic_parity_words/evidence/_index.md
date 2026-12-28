---
name: theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/evidence
desc: |
  Check inverse words, stripped numerators, and compositions
  for three maps, lift a quadratic irrational, and rebuild
  repeated words by first occurrences. All checks are finite.
tags: []
sources: []
created: 2026-12-26T04:46:59Z
updated: 2026-12-26T04:46:59Z
---

# theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/evidence

[[theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/_index|..]]

[[theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/evidence/main.py
~~~

Allow about fifteen seconds. The program uses Python integers and
exact fractions, the standard library, and the shared tools.
The full run tests every nonempty binary word through length
nine. Add `--quick` for length six.

For $(q,c)=(3,1),(5,-1),(15,-3)$ the program compares backward
composition with the sum over positions of ones and tests
the numerator bound before and after removing primes of $2q$.
For each map it tests all 9,216 splits of the 1,022 words
and follows two lifts per word at denominator seven. The
second lift subtracts $2^N$ from the numerator, allowing
negative inputs. This checks the finite inverse identity used
in (a), (b), and (d).

The program also lifts the square root of 17 congruent to one
modulo four. At step $i\ge2$, adding $2^i$ to an odd candidate
changes its square by $2^{i+1}$ modulo $2^{i+2}$. This gives
an irrational source in $\mathbb Z_2$ since 17 is not a square
in $\mathbb Q$. The check compares its forward parities with
all inverse prefix congruences through length 128, or 32 in
quick mode.

For (c), every length with a repeated factor and every allowed
tile width gives a first-occurrence partition. The program
reassembles the word and tests the bound on the total length
of distinct pieces. Of 2,950 full cases, 204 attain equality.

These tests cover finite steps of the [proof](../_proof.md).
They do not test the Subspace Theorem, persistence of relations
on subsequences, the estimates with sublinear errors, or any
infinite word conclusion.
