---
name: theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/evidence
desc: |
  Generate a nonnegative potential and test its residual
  on all 4,782,969 lifts. Recompute the merger classes by
  following parities and the inverse sums by individual gaps.
tags: []
sources: []
created: 2026-12-25T05:54:34Z
updated: 2026-12-25T05:54:45Z
---

# theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/evidence

[[theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/_index|..]]

[[theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/evidence/main.py|main.py]]: ...

***

Run [the checker](main.py) from the repository root with
the repository's NumPy and a C++17 compiler named `c++`
supporting `-ftrapv` and 64-bit signed `long long`.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/evidence/main.py
~~~

A full run including compilation took about seven seconds.
It found $247921$ classes, potential values from $8165900$
to $2068233358$, and minimum residual $16$ at residue
$1754864$ among all $4782969$ lifts. The residual required by
[(4) of the proof](../_proof.md) is at least $16$.
Neither mode tests an instance of a nonempty invariant
set missing one. The passage to sums on such a set is
in the proof.

Append `--quick` for the small comparisons only. Both modes
test the savings table at count bound six and date bound
twelve against the two actual shortcut paths from $x,x-2$
for all odd $4096<x<8192$. A class stopping at $t$ is kept
once, at its representative with $4096<x<4096+2^t$.
Both modes also compare the split parent sums on every
residue modulo $3^7$ with direct integer arithmetic on a
varying potential near its allowed maximum.

## Generating the potential

The checker builds the [C++ search](util/potential.cpp)
in a fresh temporary directory. The search splits each class
$a+2^t k$ on the low bit of $k$, starting at $a=1,t=1$
with outputs $2,-1$. The second formal output is signed
at this representative. The test in Section 2 of the proof
ensures positivity on each reconstructed pair. At a tie
the congruence $a+2^tk\equiv2\bmod3$ fixes $k\bmod3$.
This gives the common output modulo $3^{i+1}$. Halving
this residue repeatedly gives the rows for (2).

To describe the search, let $E_r$ take the minimum over
all lifts of a given residue modulo $3^r$. Start $h=80N$
on twelve digits. With $b,A,N$ as in the proof, form
$$
 v=A+E_{13}b+\widetilde K h,\qquad
 p=E_{12}(A+b+\widetilde K v).
$$
Here $\widetilde K$ is a finite lower sum for $K$. For a
given $y=3i+1$ or $3i+2$ the first parent is $4i+1$ or
$2i+1$ respectively. Each subsequent parent is $4x+1$
from the preceding $x$, with factor $4^{-s}$. For the
input modulus the search follows the inverse of this
permutation twice around its checked single cycle. Starting
at zero, each step multiplies the running sum by the factor
and adds the value at the new residue. Multiply the resulting sum by the first parent
coefficient. There are no parents at residue zero modulo
three. The search rounds coefficients down at scale $10^8$
and takes the floor after each multiplication.

The middle vector $v$ keeps all thirteen digits until
the second parent sum has been evaluated on fourteen.
Until the comparison succeeds, replace $h$ by the
pointwise minimum of $h$ and $p-100$, stopping with
failure if negativity would result or the iteration cap
is reached. The search obtains $\min(p-h)=11$.
Only $V=h+v$, lifting $h$ to thirteen digits, enters
the check below. The proof uses no bound on the quality
of the search.

## Direct verification

The Python calculation reconstructs (2) without using
the binary representatives in the search. At date $t$ let
$$
 R=3^j T^t x-3^i T^t(x-2).
$$
Start $t=i=j=C=1$, $R=9$. Choose the first parity $p$ in
$\{0,1\}$. The second parity is $q=(R+p)\bmod2$. The
new counts are $i+p,j+q$, and substitution gives
$$
 2R_{\rm new}=3^{p+q}R+p3^{j+q}-q3^{i+p},\qquad
 C_{\rm new}=3^p C+p2^t.
$$
A tie occurs precisely when $i=j$ and $R=0$. Discard
a class when either count passes thirteen. For each tie
use (2) directly with the modular inverse of $2^g$.
Repeated row indices accumulate every term. This checks
the savings independently of the search.

For the parent sum use gaps $1$ through $48$ directly.
For each admissible pair $(g,y)$, reducing $2^gy$ modulo
$3^{14}$ and taking the integer quotient by three gives
the parent residue modulo $3^{13}$, since the remainder
is one. The checker verifies every floor
$w=\lfloor D(3^i/2^g)^{8/7}\rfloor$ by testing
$$
          w^7 2^{8g}\le D^7 3^{8i}<(w+1)^7 2^{8g}
$$
with Python integers. The scales are $D=10^8$ for the
savings and $D=10^{12}$ for the parent sum.

## Integer sizes

The search traps signed overflow. For the separate
verification the vector operations use signed 64-bit
integers. The bound on $C/2^t$ in the proof also holds
for $C'/2^t$. Thus through one extra count before
discarding a child we have
$$
 C\le2^{26}(3/2)^{14},\qquad
 |R|\le 4\cdot3^{14}(3/2)^{14}.
$$
The second bound follows by canceling $x$ in the two
affine expressions and using $i,j\le t$. Modular products
of reduced residues are below $3^{28}$. Since $i\le\min(g,13)$
in the savings, each coefficient before scaling is at most
$(3/2)^{104/7}<500$. The total before dividing by ten is
at most $247921\cdot22\cdot500\cdot10^8$.

The checker requires $0\le V\le2500000000$ and writes
$V=10000u+v$ with $0\le v<10000$. Each parity series of
parent coefficients has sum less than three, since
$(3/2)^s<2$ and $4^{-s}<1/4$. Thus the two integer sums
$U=\sum wu$ and $L=\sum wv$ are bounded respectively by
$750000D$ and $30000D$. Recombine them as
$$
 10000\lfloor U/D\rfloor+
 \left\lfloor\frac{10000(U\bmod D)+L}{D}\right\rfloor.
$$
This takes just one floor of the full scaled sum and
keeps every intermediate within the signed range.
