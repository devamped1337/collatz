---
name: theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/evidence
desc: |
  Polynomial division tests stable ideals and orders at roots
  of orders one and three. Direct digit iteration and a binary
  subset transform check the two ends of the expansion.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/evidence

[[theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/_index|..]]

[[theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/evidence/main.py
~~~

Both modes use exact integers and coefficient masks over
$\mathbb F_2$ and take a few seconds or less. The eleven
alphabets include all eight possible orders at one and
three complete alphabets with different digit differences.

For each alphabet and every nonzero polynomial $P$ of
degree at most ten, compare divisibility of $U_D(t^iP)$
by $P$ for $0\le i<8$ against the classification in the
[proof](../_proof.md). These multiples suffice by (1).
For a complete alphabet write $g$ for the gcd of its
digit differences. The normalized factor $Q$ must divide
$t^g+1$, which is squarefree since $g$ is odd. The other
condition is $Q(t)\mid Q(t^9)$, since $\phi(b)^8=b^9$
and the roots of a binary polynomial are permuted by
Frobenius. The fixed images are checked for $1\le c\le20$.

For each $0\le e\le24$ test (a) on $Q=(t+1)^e$ at one
and at the roots of $t^2+t+1$. All three map to one under
$\phi$. Compute orders by repeated division on the same
eight multiples and compare the minimum with the prediction.

For $0\le n\le4$ use direct iteration for $0\le s<8^n$.
The subset transform on $3n$ bits recovers the binomial
coefficients. Indeed $(1+u)^s$ factors into $1+u^{2^j}$
over the set bits of $s$, and summing twice over subsets
is the identity modulo two. Check the top index for every
alphabet. For the binary test compare all these values
and the first occupied index with shortcut triples and
odd endpoints in the coordinate $x=2(s+2)-7$. This finite
comparison allows the two negative values of $x$ at
$s=0,1$, which both fail the first triple with odd endpoint.

Add `--quick` to reduce the limits on degree, $c$, $e$,
and $n$ to $6,12,8,3$, respectively. These tests do not
establish the general local order or series law and do
not decide infinite survival.
