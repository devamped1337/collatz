---
name: theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/evidence
desc: |
  Exact tests of the binary cuts and of subtraction
  with a predictor that changes with the date and state.
tags: []
sources: []
created: 2026-12-26T08:47:35Z
updated: 2026-12-26T08:52:31Z
---

# theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/evidence

[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_index|..]]

[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.
The only dependencies are the repository environment and
the Python standard library. All calculations use integers
and rational numbers.

For [[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_proof|the proof]],
enumerate the orbits from all $X<2^n$, $X\ge0$, at
$2\le n\le10$ or through six in quick mode. Check the
bijection between shorter words and representatives.
For every $1\le j<n$ and $0\le m\le j$ check (7)'s
affine identity and (9) with $d=n-j$ by comparing
the reconstructed bits to the bits of $X$.

For (6) set $a=1/3$ and take $G$ constant. At each length
$d$ from one through six, or through three in quick mode,
let $B$ be uniform on each fixed count in turn. Take $U$
independently uniform on the singleton zero, the integers
from one through $\lfloor2^d/3\rfloor+1$, or the full set
of $d$-bit integers. At date $i$ from zero with state $s$
the bit $[i+s]_2$ receives probability $5/8$. Update $s$
by xor with the actual bit. Test both initial states and
the bound $5/8\le 2^{-2/3}$.

For $M$ words and $N$ integers, let $v_z$ count pairs
giving output $z=[Z_B-U]_{2^d}$. Let $w_B=8^d Q_B(B)$.
The program raises two to $3MN$ times both sides of
(6), giving the exact comparison
$$
 \left[\left(\frac{2^d}{MN}\right)^{MN}
              \prod_{v_z>0}v_z^{v_z}\right]^3
 \le
 \left[\left(\frac{8^d}{M}\right)^{MN}
              \left(\prod_B w_B\right)^{-N}\right]^3
 \left(\frac{2^d}{N}\right)^{MN}.
$$
Omitting the last factor must fail for $d=1$ with
$B=U=0$ and initial state zero.

These tests check finite identities and the independent
case of (6) on the stated grid. They do not check the
asymptotic entropy argument, the uniform error term,
or the Hausdorff dimension bound.
