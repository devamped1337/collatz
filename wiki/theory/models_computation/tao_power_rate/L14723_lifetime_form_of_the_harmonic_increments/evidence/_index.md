---
name: theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/evidence
desc: |
  Exact tests of the law, the transport identity for the offsets
  1, -1 and 5, the inverse sites and the partial fractions.
  Double precision tests of every identity of the statement to
  depth 15 and on the odd starts below 2*3^15, with the computed
  values quoted on the card.
tags: []
sources: []
created: 2026-12-27T06:56:47Z
updated: 2026-12-27T06:56:47Z
---

# theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/evidence

[[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/_index|..]]

[[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/evidence/main.py --quick
~~~

The full mode takes about ten seconds in the repository
environment and the quick mode about five. Both use a little
over one gigabyte of memory, for the law at depth $15$. Neither
mode reads input files or writes a file. Both print 35 checks. The first fourteen use
exact rational arithmetic. The other twenty-one use double
precision, with NumPy and SciPy. Section numbers below are those
of the
[[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/_proof|proof]].

**The law from its definition.** For $j\le3$ the program
enumerates the gaps modulo the order $2\cdot3^{j-1}$ of $2$
modulo $3^j$, with the exact weights of the classes, and forms
$R_j$ on all residues. It checks $R_1=(0,1,2)$,
$R_2=(0,8,16,0,11,4,0,2,22)/7$, mean one, and that $R_j$ vanishes
on the multiples of $3$. It also checks two values that item 9
of the open leads reports, $u_2(5)-u_0(5)=-3/35$ and
$u_3(13)-u_1(13)=13576/126217$, which are the values $r(5)$ and
$r(13)$ of that item.

**Transport, Sections 1 and 7.** For the offsets $d=1,-1,5$, with
$R_j^{(d)}(y)=R_j(y/d)$, and $j\le2$, it checks on every residue
$y$ modulo $3^{j+1}$ the formula
$R_{j+1}^{(d)}(y)=3\sum_g2^{-g}R_j^{(d)}((2^gy-d)/3)$, the sum
over all $g\ge1$ with $3\mid2^gy-d$, summed exactly over the
period of $g$. For odd $y<400$ and $g\le40$ it checks that every
integer $(2^gy-d)/3$ is odd, that a positive one has gap $g$ and
image $y$, and that the only nonpositive one is $-1$, at $d=5$,
$y=1$, $g=1$. For every odd $x\le6000$ it checks that $x$ is the
inverse site of its image. It checks
$b_m(x)=3^mx/(2^{H_m(x)}S^mx)$ for odd $x<1000$ and $m\le8$.

**Partial fractions, Section 3.** The two decompositions are
checked at 26 rational points, more than the degree of either
identity.

**The laws in double precision.** The program computes $R_j$ for
$j\le15$ by the half-step form of the transport identity. On the
units modulo $3^{j+1}$,
$R_{j+1}(y/2)=R_{j+1}(y)/2+\tfrac32[y\equiv1\bmod3]R_j((y-1)/3)$,
which is (1.1) with the gap $1$ split off. Along the cycle
$y=2^{-s}$ this is a linear recursion with ratio $1/2$. It checks
agreement with the exact laws for $j\le3$ and mean one at every
depth. The sums $G$, $D_j^{(d)}$ and $Q_m$ are then finite sums
over the odd representatives below $2\cdot3^j$, with the sum over
all periods expressed through digamma values.

**Closed forms and increments.** It checks the value of $D_0$ in
(3.1), the value of $G(R_1)$ in (3.2), and (3.3). It checks the
increment identity of L15049 for $d=1$ at $j<15$ and for $d=-1$
and $d=5$ at $j<10$ ($j<7$ in quick mode), the last with the
term $(3/2)R_j^{(5)}(-1)$. This is a test of the input, not of
the claim.

**The bounds of clause (c).** For $m\le15$ it checks
$-1\le G(R_m)-Q_m\le3/2$ and $Q_m\le m\lambda/2+1$. It checks
$Q_1=-1/3$ exactly and $Q_m$ against exact values for $m\le3$.
It checks the inequality
$u_j(y)(1-b_K(y))\le K\lambda/2+G(R_j)-G(R_{j+K})$ at the sites
$1,5,7,27,31,91,395$ for all $0\le j<j+K\le15$, with $b_K(y)$
computed exactly.

**Computed values.** It checks that $\lambda/2-D_j$ is negative
for $j\le12$, that its values at $j=13,14,15$ and the values of
$Q_{14}$ and $Q_{15}$ have the nine decimals quoted on the card,
that $D_{13}$ lies in $[0.143172,0.143173]$ and that
$\lfloor10^6Q_{13}\rfloor=-1292457$. It prints $D_j$,
$\lambda/2-D_j$, $G(R_j)$ and $Q_j$ for $j\le15$.

**Sums over starts.** For the odd starts $x<2\cdot3^{15}$ and
$m\le8$ ($x<2\cdot3^{12}$ and $m\le5$ in quick mode) the program
follows the forward orbits and forms the sums of the statement.
The bound is a multiple of $2\cdot3^3$, so the signed sums run
over whole periods of their weights.

- Clause (a): the sum of $(1-b_m(x))/x$ over the starts is at
  most $\sum_{j<m}D_j$, up to rounding, and within $5\cdot10^{-4}$
  of it ($10^{-3}$ in quick mode). The same test is made for
  $\sum_xu_2(x)(1-b_K(x))$ against
  $K\lambda/2+G(R_2)-G(R_{2+K})$.
- Clauses (b) and (c): the signed sums with the weights
  $\epsilon\,b_n$, $\epsilon\,\Lambda_m$ and
  $(R_{k+1}-R_k)\Lambda_{m-k}$ for $k=1,2$ agree with
  $\lambda/2-D_n$, $G(R_m)$ and $G(R_m)-G(R_k)$ to $10^{-5}$.
- Clause (d), offset $-1$: both sides of the identity are
  negative, the sum over the starts is at least the sum over
  sites, and the two agree within the same tolerance, relative to
  the size of the sum. The formula for $G$ is tested in the same
  way.
- Clause (d), offset $5$: the identity with the source term holds
  within the tolerance, as does the formula for $G$. Without the
  source term the two sides differ by $15/16$ at $m=2$.

**What the tests do not reach.** The tail of an unsigned sum over
starts is not bounded by the program. The tolerance is a stated
allowance for the starts above the bound, and the one-sided
comparison is the part of the test that the identity forces. In
full mode the observed difference for clause (a) grows from
$6\cdot10^{-9}$ at $m=1$ to $7\cdot10^{-5}$ at $m=8$, and the
largest difference observed in any unsigned test is about
$2\cdot10^{-4}$, at the offset $5$ and $m=8$. The signed limits are tested
at one bound only. No test reaches a depth above $15$, any limit
in the depth or the uniform bound sought in item 9.
