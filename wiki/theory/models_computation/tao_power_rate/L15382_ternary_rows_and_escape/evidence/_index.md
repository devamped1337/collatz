---
name: theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/evidence
desc: |
  Recover five signed ternary rows by discounting parents, check
  three sampling strides, and realize short binary words.
created: 2026-12-26T10:14:22Z
updated: 2026-12-26T10:14:22Z
---

# theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/evidence

[[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/_index|..]]

[[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/evidence/main.py --quick
```

Both modes run the same nine checks in a few seconds with integers,
rational arithmetic and the repository's `tools` package. No external
data are needed.

## Signed rows

For trit $k=1,\ldots,5$ put $q=3^{k-1}$ and $P=2q$. Fold the
geometric law by summing the masses on each progression
$g+P\mathbb Z_{\ge0}$, $1\le g\le P$. The weights are
$2^{P-g}/(2^P-1)$. Send the old row at residue $x$ to
$(1+3x)2^{-g}\bmod 3q$ with these weights times three. Check
normalization, projection to the previous row, and the bound
$0\le R_k\le2^k$.

Compare the resulting $a_{k-1}$ to transport from the preceding
row at every odd $y\le q$. Forward the old box through the odd
return with multiplier $3x/(3x+1)$. For the omitted parents, solve
$x=(2^g y-1)/3$ and require $x>q/3$. Given $g$ modulo $P$,
integrality and $x\bmod q$ are fixed. Start at the first eligible
exponent in each progression. Its contribution
$3D_{k-1}(x)/(2^g y)$ repeats with ratio $2^{-P}$. This checks the
incoming term without cutting off large gaps.

In order of increasing trit the unique maximizing odd sites in
these boxes are $1,1,5,5,1$. The first three signed sums are
$0$, $1/7$ and $-31482/339815$. A finite signed sum can be
negative. The sign assertion in
[[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/_index|L15382 (a)]]
concerns the limiting contributions.

## Sampling and the mask

For the first 128 positive odd starts take six odd returns.
Reverse the gaps and recover the sampled sites by subtracting
each offset prefix from the terminal site and dividing by its
multiplier. For strides one, two and three compare with forward
sampling, check the reciprocal coefficient and interval endpoints,
and read back the ternary digits when the sampled sites are distinct.
The check includes paths outside the cuts in (5). Exactly 122
starts pass both cuts.

For each of the 126 binary words of length $1\le j\le6$, solve
the iterated integer equation modulo $8^j$. Since nine is odd
this specifies a residue class.
Use its representative in the next period, and compare the
whole word with the actual odd gap pairs. An intervening site
passes the mask precisely when its two adjacent digits agree.
The converse mask test also runs on every odd input through 4095.

These are finite identities. No escaping component is known on
which to test (1) or the ray description. The checks do not
establish the limiting distribution, the infinite event in (6),
or survival of any fixed binary start.
