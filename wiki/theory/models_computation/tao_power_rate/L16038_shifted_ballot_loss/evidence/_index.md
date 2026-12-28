---
name: theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/evidence
desc: |
  Enumerate shifted lists and their competitors at bounded
  totals. Test the three-lift reduction and refreshment of
  ternary residues after reading binary digits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/evidence

[[theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/_index|..]]

[[theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/evidence/main.py
```
or add `--quick`. The driver uses integers, rational
arithmetic, and the repository tools. Allow a few seconds.

At lengths $5,6,7,10,12,14$ enumerate the two pieces in
[[theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/_proof|Section 4 of the proof]]
before competitor exclusions. Compare the counts with the
rotation bounds, test the entire height restriction, and
match suffixes to prefixes to check the overlap bound
at every lag. Length five includes an overlap of three
gaps. For lengths through seven, enumerate all lists of
total at most $2k+2$, check injectivity at each total,
and test the suffix class and size at the cut on competing
lists with a maximum above one. Quick mode uses lengths
five and six.

At depths two through six (through three in quick mode)
compare (1) at exponent one with a direct minimum over
the three extended rows for a nonconstant vector. For
$(b,k)=(1,1),(2,2),(3,1)$, start a transfer from a density
coupling low binary and ternary digits. Compare its ternary
projection after $b+k+1$ steps with the forward fair gap law.
When pulling back, average the three lifts after division.
For single gaps $g>b$,
the binary argument is constant in $g$, so folding the
geometric tail by the period $2\cdot 3^k$ is exact. Quick
mode uses only the first pair.

No finite check certifies the asymptotic exclusions, the
probability bounds, or the loss for all tables.
