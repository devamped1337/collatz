---
name: theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/evidence
desc: |
  At a finite repetition count every one of seven completions
  cancels. A second family tests the same identity on mixed pairs
  where some words retain full denominator.
tags: []
sources: []
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/evidence

[[theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/_index|..]]

[[theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less
using exact integer arithmetic.

Use $U=10$, $V=11100$, $u=1$, and $v=19/5$ in the
[[theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/_proof|construction]].
For each word check admissibility at the formal input,
compute the whole carry directly, and compare it with
the exact short integer identity (5). Verify that $e$
is prime to three and has odd part greater than five.
Iterate at the full unreduced denominator to check the
parities, return, and strict minimum test.

In both modes start at $x=7/12$ with the prescribed prefix
$$
              1^{13}U^{18}V^{1248}1^4 .
$$
The free length is seven with one extra one. At $N=6300$,
the total weight is $3780$ and the phase is in the range
for $\varepsilon=x/2$. The seven possible positions in
order give gcds
$$
                   7,\quad1073,\quad31,\quad7,\quad19,\quad11,\quad49.
$$
The respective primes $7,29,31,7,19,11,7$ divide both $e$
and $\Delta$ and are prime to $Q$. The common exponent
$1260$ is divisible by each prime minus one. Five suffixes
give strict minima and three of these lie in $(x/2,x)$.

The second example uses $x=1/2$, prefix $U^{12}V^{86}1^{45}$,
and free length $101$ with $45$ ones. Use $45-j$ ones,
$j$ mixed pairs in all possible orders, and $56-j$ zeros.
All words give strict minima in $(1/4,1/2)$. At $j=6$
there are 29 cancellations among 64 words. The quick run
takes $j=3$ and finds two among eight.

The repetition counts here replace the factorial choice.
The program does not test the infinite path, its address,
or the asymptotic estimates.
