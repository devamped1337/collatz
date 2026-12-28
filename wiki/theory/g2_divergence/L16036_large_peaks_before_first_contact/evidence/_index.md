---
name: theory/g2_divergence/L16036_large_peaks_before_first_contact/evidence
desc: |
  Exact contacts for three starts, short separation on
  blocks of powers, and four signed trajectories whose
  affine lifts merge on the same binary class.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16036_large_peaks_before_first_contact/evidence

[[theory/g2_divergence/L16036_large_peaks_before_first_contact/_index|..]]

[[theory/g2_divergence/L16036_large_peaks_before_first_contact/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16036_large_peaks_before_first_contact/evidence/main.py
~~~
or add `--quick`. Both modes take a few seconds or less using
integers and the repository evidence helpers.

For $m=27,31,63$ close all smaller positive orbits starting
with the cycle at one, failing if a path needs more than
the allotted 200 tests. Check the triples of first contact
date, shared site, and $mP(m)$ against $(59,23,4616)$,
$(0,31,31)$, and $(8,182,728)$.

Take $N=16,32,64,128,256$ (quick through 32), $u=1,5,15$,
and $N\le h<2N$. Check the rise from $2^h-1$ when $u=1$
and the carry bound and short separation for $3^h u-1$
through $\log_2 N$ steps. Require both a merger and a
failure to merge by that deadline among consecutive pairs.

For $a=5,21$ and $3\le j\le9$ (quick through 5), use one
period of $3^h$ modulo $2^{j+4}$ starting at $h=2^j$.
Check all sixteen residues of $(3^h+a)/2^j$ modulo 16
and (6) of the [proof](../_proof.md) for $0\le i\le8$.

For $a=21$ check the following signed first visits to one
by iterating the negatives to the fixed point $-1$.

| $i$ | $H$ | $n$ |
| ---: | ---: | ---: |
| 0 | 6 | 1 |
| 2 | 17 | 6 |
| 6 | 36 | 14 |
| 8 | 63 | 29 |

At $j=128$, the exponents $r_i=j+i+n-H$ differ. Check
that the sites $3^{r_i}v-1$ at $v=59$ have equal sites
and adjusted counts after 739 further steps. Also check
translation by one period $2^{739}$ of $v$. This tests the
affine class without constructing a power of three at its
full exponent. These finite examples do not test the
asymptotic input estimates or prove either limsup.
