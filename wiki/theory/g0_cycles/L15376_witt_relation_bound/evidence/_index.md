---
name: theory/g0_cycles/L15376_witt_relation_bound/evidence
desc: |
  Certify scalar parameter margins by integer polynomial expansion
  and test degree identities for a Witt matrix row at small depths.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15376_witt_relation_bound/evidence

[[theory/g0_cycles/L15376_witt_relation_bound/_index|..]]

[[theory/g0_cycles/L15376_witt_relation_bound/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15376_witt_relation_bound/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15376_witt_relation_bound/evidence/main.py --quick
```

Both modes run the complete check in a few seconds or less.
The program uses the shared tools package and python-flint
with exact integer polynomials. It needs no input files.

The [[theory/g0_cycles/L15376_witt_relation_bound/_proof|relation argument]]
assumes the Witt vanishing and one-coordinate elimination
implications. Neither implication is tested here. The program
checks scalar inequalities and finite polynomial identities.
It does not construct the auxiliary polynomial, assess a
valuation chain or certify the relation theorem.

## Parameter inequalities

Write $k=16+t$. After clearing positive denominators, the checker
requires each margin polynomial in $t$ to have positive constant
term and no negative coefficient. This proves those inequalities
for all $k\ge16$. Increasing costs in $r$ are bounded at $k$.
For the width comparison alone the expansion is in $r-2$.

Use $N=2^{64}k^5$, $m=N-1$, $B=2^{32}k^3N$,
$E=1/\eta=2^{28}k^2$ and $G=J/\gamma=2^{20}k^2$.
The checks include the following reductions.

* For $Y=B^{N+3}$, use $\log_2 B\le32\log_2 k$.
  The coefficient of $\log_2 k$ needed to bound
  $2^{40}(20k^2)N\log_2 Y$ is at most $2^{179}k^{12}$.
  For the separate height margin use
  $\log_2(16000k^2)\le14+2k$.
* For the simultaneous choice, check $4kE<B$ and
  $40kE^2+256k^3<N$. For each multiplier exponent use
  $B((k+1)B+2mk)$ as an upper bound.
* With a lattice loss of $\gamma/16$, the clearing margin
  after using $1/B\le1$ reduces to
  $43B>1024G(k+2mk+1)$. The Taylor test uses at most
  $k-2$ exceptional rows and the exact increment $B/(16k)$.
* For elimination, the base $N(rB_1+1)+2$ is below $B^2$.
  Thus $\kappa\le B^{2m+6}$. Compare the losses with
  $\Delta=B^{2m+8}$ after dividing by $B^{2m}$ and rounding
  the smaller terms up. For the graph term use
  $\Delta\ge B^8$. The last comparison uses
  $h_w\le\gamma/100$, $h_z\le2^{4k}D$ and
  $2^{12k}D<\gamma/1000$.

## Degrees of a row

For the formal Witt expression $AX+BY$, solve each ghost
equation over the integers, checking exact division by
$\ell^j$ at coordinate $j$. Use depth three at primes 2 and 3
and depth two at primes 5 and 7. Give digit $i$ weight
$\ell^i$. After reduction modulo $\ell$, the four separate
degrees $(a,x,b,y)$ of every surviving monomial must obey
$$
 a=x,\qquad b=y,\qquad a+b=\ell^j.
$$
The checker requires both extreme degree patterns to occur.
This tests the paired degree accounting used when column
weights may be negative. The general identity for arbitrary
depth and row length is a proof obligation.

At the same primes and depths the checker lifts a vector $z$
of zero head with indeterminate later digits. In characteristic
$\ell$ its power $z^N$ must vanish in depth $N$, while
$z^{N-1}$ must survive in the last digit. This tests the
truncation used in the division estimate (2).
