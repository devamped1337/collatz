---
name: theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/evidence
desc: |
  Verify the numerical saving and constants, compare signed record
  cells with ordinary counts, and test odd progressions and grids.
created: 2026-12-26T10:13:31Z
updated: 2026-12-26T10:13:31Z
---

# theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/evidence

[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_index|..]]

[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/evidence/main.py --quick
~~~

Both modes run the full check in a few seconds with integers,
fractions and the shared tools package. No data files are needed.

## Constants and record counts

For the slope $93/148$ the checker compares $3^{256\cdot93}$
with $2^{255\cdot148}$. It clears the powers in the binomial
bound for saving $6/125$ and verifies the constants used for
the trit iteration, prediction, record correction, signed
imbalance, strips and final shells.

On each complete binary period through date 12 the program
computes the two affine numerator means. It finds ordinary
records by testing every nonempty suffix for positive tilted
displacement. Each such word contributes to one terminal
class modulo $3^j$, where $j$ is the count. Separately, for
$$
 q\in\{-1,1,5,7,\pm9,\pm15,\pm25\},\qquad -9\le y\le9,
$$
it builds the predecessor sets of $y$ one step at a time,
requiring positive tilted displacement at each extension.
It compares their sizes with the sums of ordinary counts
over all solutions of $qz\equiv y\pmod{3^j}$. This covers
all $0\le j\le t\le12$, including empty cells and date zero.
The code checks the correction on the actual predecessors
and the signed recurrence when adding a step.

## Spacing and grids

For the same offsets the checker takes each possible stride
$D=\gcd(q,3^j)$ and each length $0\le l\le10$. Starting at
$-421D$, it checks all $2^l$ consecutive multiples for the
parity bijection and counts the words with $W_l\le l/256$,
where $W_l=\log_2 R_l$.

A separate grid example uses the 17 integers from $-11$ to 5,
with deadline $n=1047$. For $a=\pm3,\pm5,\pm9$ and
$q=1,5,7$, take $u$ modulo $|a|$ so that $z=(x+2^nu)/a$
is integral. Direct iteration checks equal departure parities
and the relation
$$
 T_{aq}^i x=aT_q^i z-3^{J_i(z)}2^{n-i}u\qquad(0\le i\le n).
$$
The classes have unequal sizes. This is a finite illustration
of parity transfer. The
[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_proof|proof of the explicit bound]]
uses the signed record identity. No tested width makes the
stated exceptional fraction smaller than one. The estimates
at all widths and the density conclusion require that proof.
