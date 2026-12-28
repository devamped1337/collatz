---
name: theory/models_computation/L15207_one_kernel_rigidity_in_base_m/evidence
desc: |
  Exact checks of the shift identity, of the classes with
  long histories, of the inverse construction on actual orbits, of
  the step from periodicity on those classes to residue types, and
  of the example. Cobham's theorem is not tested.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15207_one_kernel_rigidity_in_base_m/evidence

[[theory/models_computation/L15207_one_kernel_rigidity_in_base_m/_index|..]]

[[theory/models_computation/L15207_one_kernel_rigidity_in_base_m/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15207_one_kernel_rigidity_in_base_m/evidence/main.py
~~~

The run takes under a minute. With `--quick` it takes a few seconds
and uses smaller ranges, listed below in parentheses. The
program uses Python integers and the repository checker. The twenty
maps are positive, with $m\in\{2,3,7,8,10\}$ and $a\le21$. They
include $3x\pm1$, $3x+5$, $3x+23$, $5x+1$ and $7x+1$, maps where some
$c_r$ shares factors with $a$, and maps where the first level of
Lemma 5 is larger than 1.

**Lemma 3.** On 500 (100) sampled maps, more than half not positive,
and 30 pairs $(i,s)$ each, the iterate $g^i(m^in+s)$ is
$a^k(n+\varepsilon)+s'$ with $|\varepsilon|\le\max|c_r|$, with the
same $k,\varepsilon,s'$ at four values of $n$, and no iterate falls
below $n-\max|c_r|$.

**Lemmas 4 and 5.** For each map the sets $R_k$ are computed for all
$k$ with $a^k\le60{,}000$ ($6000$), and at least to $k=e+1$, with the
$e=w+b$ of the proof. The powers of $m$ hit every class that is 1
modulo $a^w$. Each $R_k$ with $k\ge e$ is a union of classes modulo
$a^e$. Multiplication by $m$ permutes $R_k$, $R_k$ reduces into
$R_{k-1}$, and $g(x)$ lies in $R_k$ when $x<400$ lies in $R_{k-1}$
and $m\nmid x$. For $3x+9$ the check fails if $b$ is left out of $e$.
For type $(3,11,(1,5))$ the set $R_1$ has 5 classes modulo 11 while
$R_2$ has 40 of the 55 classes modulo 121 above them. So a second
level is needed there. For $7x+1$, $R_1=\{1,2,4\}$ and $R_2$ is its
full preimage modulo 49.

**Lemma 6.** For every class of $R_k$ with $a^k\le1500$ ($130$),
11,816 (1324) classes in all, the construction gives $L$ and $s$ with
$1\le s<2m^L$, and the actual orbits of $m^Ln+s$ at $n=0,1,2,7$ end
at $a^kn+v$ after $L$ steps.

**Section 5.** On the integers up to 120,000 (30,000), joining $x$
with $g(x)$ for every $x$, and $x$ with $x+M$ only for
$x\in\mathcal R$ from 40 on, gives on $1,\dots,60$ the residue types
modulo $\gcd(M,\gamma^*)$. Here $M=a^eP$ with
$P\in\{1,2,5,6,7,15,23\}$ ($\{1,5,6\}$), for the nineteen maps with
$a^e\le300$. A finite union-find joins only relations that the
hypotheses impose, so its classes refine the true ones, and a wrong
prediction in either direction makes the check fail. The check does
not show that $\mathcal R$ is the only set on which periodicity
would suffice.

**Lemma 2.** For the listed maps with $\gamma^*>1$ the function that
sends $n$ to its residue type has at most $\gamma^*$ sections in base
$m$ and in base $a$, over all levels $i$ with $b^i\le1000$.

**Clause (c).** Below $10^6$ ($10^5$) the set $\{3\cdot2^k\}$ fails
$f(g(x))=f(x)$ under $3x+1$ only at $x=3$, and satisfies every
relation with $g(x)\ge1$ for type $(2,3,-11)$. Its sections in base 2
up to level 9, on $1,\dots,40$, are three. On $1,\dots,200$ its
sections in base 3 include a new one at each of the levels 1 to 5, in
line with (a) for $3x+1$: the function is eventually invariant and not
a type function.

**A consistency test.** If some level brings no new section, no later
level does, so a kernel is infinite exactly when every level brings a
new one. On the window $1,\dots,60$ the levels 1 to 9 in base 2 and 1
to 6 in base 3 (1 to 6 and 1 to 4) each bring a new section for the
basins of 1, 5 and 17 under $3x-1$ and of 1, 19 and 23 under $3x+5$.
This agrees with the theorem and does not prove that these kernels
are infinite.

**What is not checked.** Cobham's theorem is a hypothesis, and no
check reaches it. The two "only if" parts concern functions with a
finite kernel, and they are tested only through the lemmas above. All
ranges are finite. The proof does not use the program.
