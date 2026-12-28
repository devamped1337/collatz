---
name: theory/g2_divergence/L15353_odd_return_score_gap/evidence
desc: |
  Reconstruct the small shifts by forward equations and check
  both families, the transfer equality, and the reversal.
created: 2026-12-26T04:57:33Z
updated: 2026-12-26T04:57:33Z
---

# theory/g2_divergence/L15353_odd_return_score_gap/evidence

[[theory/g2_divergence/L15353_odd_return_score_gap/_index|..]]

[[theory/g2_divergence/L15353_odd_return_score_gap/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15353_odd_return_score_gap/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L15353_odd_return_score_gap/evidence/main.py --quick
```

Both modes run the complete check in a few seconds with integer
arithmetic and the shared tools package. No external data are
needed.

The [[theory/g2_divergence/L15353_odd_return_score_gap/_proof|proof]] builds the
offset table by reversing gaps. The checker instead lists all
positive shifts through six and odd offsets inside (2). From a
candidate $(A,h,e)$, the number $3e-2^h+1$ must equal $2^f e'$
in forward order. Zero allows a meeting exactly when $h$ is
even, with $f=h+A$. A positive value fixes $f$ by its binary
valuation and $e'$ by its odd part. The next shift is $h+A-f$.
Starting with the three zero states and the permitted entries
at shift six, admit candidates whose next states are already
present, respecting the restriction on adjacent twos. This
checks the full closure size and the seven small positive states.

The checker also follows the odd paths and compares squared
scores for $0\le k<64$ in each sharp family. It checks the
equality at 25 and the ten-step reversal at 27307. These examples
do not establish the universal bounds. The proof justifies
the cutoff, the score estimates, and the infinite families.
