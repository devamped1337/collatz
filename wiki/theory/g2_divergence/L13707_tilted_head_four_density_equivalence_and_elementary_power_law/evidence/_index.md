---
name: theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence
desc: |
  Exact integer, 60-digit mpmath.iv, and archived zero-float C verification
  suite for L13707 checking Clause (a) F(z) > B counterexamples and s08/rotation
  controls, the complete 4-D Pade cell certificate (1,874 vertices, 873 cells),
  exact depth-12 binary H_3(f), five-block graph checks, Base-3 comparison
  (48372880 at depth 8), 32-term rational log saving > 0.056032, live
  carry-automaton replays and obstructions for 3x+d and 5x+1, and 4-map
  control counts.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-27T08:48:49Z
---

# theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|..]]

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/main.py|main.py]]: Primary verification driver for L13707 (runs all pure-Python and archived C certificates live).

***

The verification driver [main.py](main.py) runs exact integer/rational checks,
60-digit `mpmath.iv` interval arithmetic, and the archived C certifier
[util/base3_cubic_cert.c](util/base3_cubic_cert.c) to verify:

1. **Clause (a) regression & auxiliary bounds:** verifies that
   `z = 704623, 837799` (`3x+1`, $F(z) = 1$), `z = 25` (`3x-1`, $F(25) = 17$),
   and `z = 251` (`3x+5`, $F(251) = 187$) are genuine $1/16$-tilted heads with
   $F(z) < z$ (confirming $F(z) > B$ is mandatory in $S_c(B)$); verifies the
   renewal contraction $\rho = (4/3)^\alpha (3/5) < 19/20$ ($U < 45$), the
   7-step irrational rotation gap $2\alpha - 3 < 1/4$, and `s08` prefix ratios.
2. **Clause (b) certificates and finite tests**
   - $1/\ln 2 \in (1.44268, 1.44271)$;
   - sample Padé pairs for the order $(u + n + 1)$, nonvanishing determinant at $x = -8$, and
     Lucas odd-prime divisibility;
   - **complete 4-D Padé cell certificate** (`1,874` distinct vertices, `873`
     accepted cells `(0, 42, 92, 55, 134, 148, 181, 173, 48)` across depths
     `0..8`, minimum margin `// D_* == 5`, and all 6 exact rational
     $\lfloor 10^5 \log_2 x \rfloor + 1$ inequalities);
   - **exact depth-12 binary cubic pair-correlation energy** $H_3(f)$
     ($n = 4096$, $H_3(f) \bmod 2^{64} = \texttt{7901d800145eaa01}$, quotient bit
     length `19`) and the small-depth $H_3(f) = \sum P_f(v, w)^2$ identity;
   - **five-block agreement** for every start in $I_{13}$ and $I_{14}$,
     $t=6$, every $t\le i\le h-t$ and all three offsets. These short
     blocks test the combinatorial argument without a tilt restriction.
     The check partitions by the two interior words, the split in $Y$
     and the odd counts. It checks the congruence (G1), the spacing
     of $d\,\Delta C$ at good cuts and the triple multiplicity and
     Cauchy–Schwarz bounds in (G2). Each map and cut must include a
     triple with three distinct values on each side at a good cut.
   - **ternary comparison** for the twisted difference laws in (T1)–(T4).
     The driver compiles [util/base3_cubic_cert.c](util/base3_cubic_cert.c)
     with `cc -O3`. The full run checks the upper ratio
     $\Lambda=48372880/10^8$ at depth eight. The `--quick` run checks
     $48842236/10^8$ at depth six and uses the recorded depth-eight
     rate for the scalar calculation.
   - **32-term rational log bounds** on $v,C_0,E_0$. The upper bounds
     have floors `-528704823041, -330528299253, 949964598940` after
     scaling by $10^{12}$. A lower bound checks $C_0>-1.994/6$.
     The driver also checks $v+\alpha/3<0$, both exceptional savings
     $>0.030 t$, and the final saving
     $\ge 56032561249/10^{12}>0.056032$ ($>15{,}980\times$ Nashida).
3. **Clause (c) full live escape & carry-automaton checks:** exact binomial
   entropy and irrationality-measure inequalities for `3x+d` ($C < 9/2$) and
   `5x+1` ($C < 5^{31}/2^{69}$, $C = 63/8$), **live exact carry-automaton
   replays** for $(3, 316, 501, 182, 4)$ and $(5, 4307, 10000, 2802, 14)$
   (0 non-two nonzero transfers; bit lengths `83, 3294`; residues
   `390938541, 268281850` mod $10^9 + 7$), both explicit carry obstructions
   ($53/84$ and $H = 2817$), and the 4-map control `(367, 367, 367, 1916)` on
   $[8192, 16384)$.

## What the run cannot show

The full run checks the finite certificates used in (b). The general
prime estimate, interpolation from the cells, induction on the
correlation laws and summation over all starts are proved on
[the proof page](../_proof.md). The finite tests do not establish the
entropy-route inputs in (a) or the irrationality measures in (c).

Run from the repository root with a C compiler.

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/main.py
```
