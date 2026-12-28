---
name: theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/evidence
desc: |
  Check translations of cell maps, a projection onto two separated
  blocks, signed frequency truncation and a geometric error budget.
created: 2026-12-26T09:56:41Z
updated: 2026-12-26T09:56:41Z
---

# theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/evidence

[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/_index|..]]

[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/evidence/main.py --quick
```

Both modes run all seven checks with the shared tools package
and exact integer and rational arithmetic. Allow five seconds.

## Resampling

Set $R=3$. For lengths $2,4,6,8$ enumerate every word in the
extended cell map. At inputs $-11,-3,0,5$ verify the centered
binomial increment law and translation by $-9,-3,0,1,7$. For
negative shifts pair the two words by multiplication in reverse
order, independently of the modular inverse used by the map.

Take six independent two-bit cells. Start at exponent zero and
return $+1$ for a nonnegative final exponent and $-1$ otherwise.
Use cells zero and three as blocks in zero-based order. Each
block is followed by two cells shared by both copies. Resampling
one block gives disagreement after its gap with probability
$7/16$ from every entering state between $-3$ and $3$.

For all 4096 word lists compute the terminal test. Extract the
squared norms of its components by subtracting contributions of
proper subsets from the squared norms of conditional means.
Sum over supports meeting both blocks. Independently fix the
gap words and subtract the row and column means of the resulting
four by four table, adding back the overall mean. The mean square
of this residual and the selected mass both equal
$$
 1085/8192 \le (2\cdot 7/16)^2 < 1.
$$

## Truncation and scales

Use $T=655680$, $B=640$ and two-date cells. Slots have width
$1024.5$. Runs cross a slot boundary, begin exactly at a boundary
and include a zero multiplier whose slot still counts. Check the
six marked slots and cut at slot 577, the first empty one wholly
in the last tenth. Three groups remain. Check their widths,
separation, grouped numerator against direct denominator clearing
and binary orders with gaps at least $T/(2B)$. Bound the omitted
absolute sum by $2^{-1-0.17T}$ and check the local product margin
with one extra bit per multiplier. This tests the arithmetic
assuming the indicated scale, without asserting that the full
frequency is exceptionally small.

Separately take $m=3$, $J=1024$, $L=2^{16}$, $B=2^{2000}$,
$\rho=1/8$ and a test value $C_0=2^{664}$. Check the discarded
slot allowance and light-window thresholds for six supports.
With $n=1000BL^J/\rho$, $\tau=1/(200m)$ and
$r=\lceil J/(4m)\rceil$, the program squares the bound to check
$$
 mn2^J\left((4C_0/\tau)\sqrt{L/B}\right)^r < 2^{-100}.
$$
Only the counts are needed. This check concerns the geometric
term alone. It does not certify a value of the pair constant,
reach the required number of scales for separation or compute
a cutoff for the
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/_proof|effective comparison]].
