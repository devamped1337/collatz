---
name: theory/models_computation/tao_power_rate/L16137_central_parity_continuations/evidence
desc: |
  Certify the seven-trit recursion on every unit state
  and the two entropy inequalities on their full ranges.
  Compare continuation counts with the affine formula.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16137_central_parity_continuations/evidence

[[theory/models_computation/tao_power_rate/L16137_central_parity_continuations/_index|..]]

[[theory/models_computation/tao_power_rate/L16137_central_parity_continuations/evidence/main.py|main.py]]: ...

***

Run with the repository environment from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16137_central_parity_continuations/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16137_central_parity_continuations/evidence/main.py --quick
```

Allow a few seconds in either mode. The program uses the
standard library and the repository checker. Both modes
include the full finite part of the [proof](../_proof.md).

## Seven trits

The numerical iteration in `proposal` only chooses a vector.
It proposes integer entries by evaluating trial functions
of the form $(1,1,x)$ for each three-point kernel and
rounding after 32 iterations. No convergence or accuracy
of the trial search is assumed. The program checks the
integer signs and then uses only exact arithmetic.

For each unit $y\bmod 3^7$ and digit $d$ the program takes
all $1\le g\le32$ for which $2^g(y+d3^7)-1$ is divisible
by three. The quotient modulo $3^7$ selects the entry
multiplied by $77\cdot23^{g-1}100^{32-g}$.
The omitted tail costs at most $23^{32}\max z$ in the
same units. Divide by $100^{32}$ rounding up, and use
the floor of $1.0187z(y)$ on the other side.

For each of 1,458 states the program expands (13) by the
multinomial rule. It multiplies coefficient $i$ by
$i!(70-i)!$ to obtain the transformed Bernstein coefficients
times $70!$. Midpoint subdivision uses successive adjacent
sums, rescaling the two child vectors by the same power
of two. On each leaf the minimum is strictly positive.
Any unresolved interval at depth 16 fails the test.
The run used 5,316 leaves. The number of leaves is not
an input to the certificate.

## Scalar comparison

For each positive rational logarithm reduce by a power
of two to $1\le x\le2$ and put $t=(x-1)/(x+1)$. The sum
of $2t^j/j$ for odd $1\le j\le35$ bounds $\ln x$ below,
with tail at most $2t^{37}/(37(1-t^2))$. Divide by the
corresponding bounds for $\ln2$ and round outwards to
16 decimal places. These bounds prove
$1.5849<\log_2 3<1.585$ and $1.0187<3^{.01687}$.

The program starts at the whole $q$ interval and each of
the two $s$ ranges in Section 3. It checks the six
coefficients of (7), splitting both intervals in half
whenever necessary and failing if unresolved at depth 16.
The positive covers have 19 and 298 rectangles.

## Finite comparison

For each $1\le m\le10$ (quick through six), $x_0=1,2^{80}+14$
and stride $1,3,27$, the program visits every sample start.
It compares the complete histogram by odd count and
residue after $m$ steps modulo $2^{\lfloor .70244m\rfloor}$
against the one obtained by reconstructing the start of
every parity word. It also checks the affine offset bound.

The comparisons give no estimates of asymptotic error.
The program does not verify the imported results or the
infinite arguments connecting the certificates to the
continuation counts.
