---
name: theory/g0_cycles/L14701_rational_cycles_of_either_sign/evidence
desc: |
  Exact tests of every clause on the cycles of all primitive
  parity words of length at most 16 and on the integer cycles of
  3y + c for odd |c| at most 199, with the sign rule, the product
  identity, both ceilings and the convergent clause.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14701_rational_cycles_of_either_sign/evidence

[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|..]]

[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14701_rational_cycles_of_either_sign/evidence/main.py
~~~

The full run takes under a minute. With `--quick` the words stop
at length 10 and the shifts at $|c|\le29$, and the run takes about a
second. The program uses Python integers and fractions and the
repository checker, and needs no external data. Logarithms are
enclosed between two rationals by the series of
$2\operatorname{atanh}(1/3)$ and $2\operatorname{atanh}(1/5)$.

It checks:

* for every primitive binary word of length $n\le16$ with $K\ge1$
  ones, that $\rho(w)/(2^n-3^K)$ is a cycle of $T$ with that parity
  word, and on each such cycle the sign rule, the bound $-1/3$ on
  negative odd points, the product identity, the sign of $\Lambda$
  and $(3\mu-s)|\Lambda|<K$;
* for every odd $c$ with $1\le|c|\le199$, the same facts for
  $x=y/c$ and the ceilings of (c) and (d) with all three constants
  on the nonzero cycles of $y\mapsto y/2,\ (3y+c)/2$ detected
  from $1\le|y|\le1000$ within $10^5$ steps, stopping if
  $|y|>10^{40}$;
* on both families, that the enclosures decide whether
  $2K^2\le(3\mu-s)\ln2$, and whenever this holds, that $n/K$
  is a convergent of $\alpha$ on the side the sign predicts;
* that $(3\mu-s)|\Lambda|/K$ stays below one over all these cycles.
  The largest value, about $0.863$, occurs on the cycle $\{1,2\}$.

These are tests of the statement on small cycles. The
[proof](../_proof.md) does not use them; its only finite inputs are
those of L14700 and of Corollary 6.2 of L13505.
