---
name: theory/g2_divergence/L15322_translated_images_for_every_offset/evidence
desc: |
  Exact integer tests of the class translation on random and
  exhaustive cases, the case of multiples of q, and the finite
  comparisons behind the two image inequalities.
tags: []
sources: []
created: 2026-12-25T23:18:13Z
updated: 2026-12-25T23:25:19Z
---

# theory/g2_divergence/L15322_translated_images_for_every_offset/evidence

[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|..]]

[[theory/g2_divergence/L15322_translated_images_for_every_offset/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15322_translated_images_for_every_offset/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L15322_translated_images_for_every_offset/evidence/main.py --quick
~~~

Each mode takes about a second in the repository environment.
Both use exact integer arithmetic, a fixed random seed and no
input files.

The offsets are $q=\pm1,\pm5,\pm7,11,-13,25,-35$ and
$\pm(10^{30}+1)$. For 4,000 random cases (400 in quick mode)
with dates $0\le p\le64$, a random class, $|n|<2^{80}$ and $c$
moved by a random multiple of $2^p$ below $2^{40}$ in size, the
program checks the identity of clause (a) at every date
$i\le p$, the equality of parities before $p$, and the class of
$X$ modulo $3$ used in clause (c). As a control it checks that
at date $p$ the parities differ exactly when $h$ is odd, and
that odd $h$ occurs.

On every class of the intervals $(b,b+N]$ with $b=-70,-8,0,37$,
$N=16,64$, dates $p\le8$ and $q=\pm5,\pm7,11,-13,25,-1$ it
chooses $c$ so that every $X$ is positive, checks that the values
of $X$ are consecutive, and compares every state of $T_q$ with
the relabeled state of $T$: 23,040 starts in full mode and 1,280
in quick mode. It checks that the number of states of $T_q$ on
the interval is at most the sum over classes. It checks
$T_q^i(qX)=qT^iX$ for 100 steps at 2,000 random $X$ (200 in
quick mode). For $k=2$ and small $m\ge e$ it checks, on 45
intervals (18 in quick mode), that $T$ on $(b,b+2^m]$ and $T_q$
on its multiples by $q$ have the same number of states at date
$2m$, and no more than $T_q$ has at date $m+e$ on the covering
interval of $2^{m+e}$ integers. One case is pinned in full:
$q=-5$, $p=6$, class $3$, $n=11$ give $c=25$, $h=-2$, $x=-52$,
$X=36$, $T_q^6x=-31$ and $T^6X=17$, each with three odd steps.

The program does not test the bound of L15072, the residue
estimate T1, or any asymptotic count.
