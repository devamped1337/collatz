---
name: theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/_proof
desc: |
  Sum signed rows along a path for the upper bounds. For
  the single start use the maximum site for one trial and
  distribute the value among all sites for the other.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/_proof

***

Use the notation of the [[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/_index|statement]].
The upper bounds are elementary. The constructions use
the centered sums and the affine operator of L15442,
a uniform residue bound, and strict arrivals. Only the
[lower bound with all smaller starts](paths.md) uses
the [short interval estimate](occupation.md).

## 1. A certificate from two adjacent levels

Take any simple path from $m$ to one for (1), or to a
smaller start for (3). Write $x\in\Gamma$ for the indices
of its edges. We claim
$$
 t\ll_C\frac NQ\sum_{x\in\Gamma} x+
         \sum_{\substack{x\in\Gamma\\ x\le Q/6}}x|R_{n-1}(x)|.
                                                                    \tag{4}
$$
If some $x>Q/6$, the first term suffices. Otherwise every
vertex is at most $Q/3$, since $Tx\le2x$. Write $r=n-1$,
$q=Q/3$, and $F(v)=vU_r(v)$ for these vertices.
Consistency gives
$$
              U_{r+1}(v)=U_r(v)+O_C(N/Q),
$$
since each unused lift exceeds $q$. For even $x$ the
odd-branch subscript is $(3x+1+3q)/2$, at least $3q/2$.
For odd $x$ the even-branch subscript is $(x+q)/2$,
at least $q/2$. These terms are $O_C(N/Q)$. Using
$|z|\le1$, we obtain in either case
$$
            \frac{x}{d(x)} R_r(x)
              = F(x)-F(Tx)+O_C(xN/Q).
$$
In particular the odd multiplier on $U_{r+1}(Tx)$ after
scaling is $3x/(2d(x))=Tx$. Sum with the traversal signs.
At $m$ replace $F(m)$ by $t$, and at the other end replace
$F$ by zero. Their errors are absorbed by the first term of
(4) since each endpoint is at most twice its incident
edge index. This proves (4).

On the path to the first one use each row at most once and
bound the residual term by $P_m C n^2/q$. This gives the upper
bound in (1). For (3), average (4) before taking absolute
budget costs. The expected second term is at most
$$
            (\max_x xp_x)\sum_{x\le q}|R_r(x)|.
$$
Minimizing gives the upper bound in (3). A component of the
undirected graph contains at most one cycle, including a pair
of parallel edges. Indeed every finite subgraph has at most
as many edges as vertices by counting tails. Thus there are
at most two simple paths between two given vertices. The
minimization is finite dimensional when there is a path.

## 2. Centering the integer data uniformly

Let $0\le f\le1$ vanish at one and change on only finitely
many edges. Use the Haar probability $H$, affine operator
$P$, and adjoint $K$ of
[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_index|L15442]].
Write $b_f$ for the natural mean of $f$. Put
$$
 \begin{aligned}
 U^f(\phi)&=\lim_{Y\to\infty}\sum_{x\le Y}
            \frac{f(x)}x(\phi(x)-H\phi),\\
 e(x)&=\frac{d(x)}x(f(x)-f(Tx)).
 \end{aligned}
$$
Both limits exist by that claim applied with $w=f/x$,
$h=-\kappa b_f$, and
$\sigma(x)=(1-d(x))f(x)/x+e(x)$. Indeed $\sup x^2|\sigma(x)|$
is finite for each such $f$, and existence of the mean
precedes the choice of $h$. Thus
$$
 U^f(\phi-K\phi)=-\kappa b_f H\phi+
       \sum_{x\ge1}\left((1-d(x))\frac{f(x)}x+e(x)\right)\phi(x).
                                                                    \tag{5}
$$
We need the entry estimate with an absolute constant even
as the finite set of changes grows. We show
$$
              U^f_r(i)=f(i)/i+O((1+r)/3^r)                       \tag{6}
$$
in either of the following two cases.

- $f$ is a finite nonnegative combination of visitor indicators
  $p_y(x)={\bf1}_{\{\exists j\ge0:\,T^jx=y\}}$ with total
  coefficient at most one.
- For $D=Q/N$, some $\delta_x\ge0$ with $\sum_x\delta_x\le N^2/Q$
  satisfy
  $|f(x)-f(Tx)|\le x(1/D+\delta_x)$, with equality of the
  two values of $f$ for $x>4D$.

To see this, take $X=2^j$, $j\ge0$. In the first case use
$k=\lfloor j/4\rfloor$. Replacing $f(x)$ by $f(T^kx)$ on
$[X,2X)$ costs at most $2^k/X$ on average. Each indicator can
change only for sites visiting its target before date $k$,
at most $\sum_{a<k}2^a$ sites.

In the second case use
$$
            k=\left\lfloor
          \min(j,|j-\log_2 D|)/10\right\rfloor.
$$
For $X<D$ the average cost is
$$
              O(2^kX/D+4^kN^2/Q).
$$
Indeed $T^a x\le2^a x$, and each value of $\delta$ occurs
at most $2^a$ times at date $a$. For $X>D$ and $k\ge1$ all
sites through date $k$ exceed $4D$ by $T^a x\ge2^{-a}x$.

Write $M=3^r$. For $k\ge1$ and $M\le2^{\eta k}$, with
$\eta>0$ small and absolute, both average errors multiplied
by $M$ are $O((1+k)^{-3})$. For the second case use
$X/D\le2^{-10k}$ below $D$ and $D\ge2^{10k}$ there,
with $N=O(1+\ln D)$. We have, uniformly on such octaves,
$$
 \sup_{X\le Z\le2X}
 \frac1X\left|\sum_{X\le x<Z}
         f(x)(M{\bf1}_{x\equiv i\bmod M}-1)\right|
             \ll (1+k)^{-3}.                                    \tag{7}
$$
Indeed after the replacement split into full blocks of
$2^k$ consecutive starts. On each block apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
to the endpoint test with step one, time $k$, and exponent
three. The class count differs from $2^k/M$ by at most
one, costing $O(M/2^k)$ after scaling. A final short block
costs $O((2^k+M)/X)$ by counting.

Partial summation against $1/x$ bounds each such octave
by $O((1+k)^{-3}/M)$ in the centered sum. Each $k$ arises
on a bounded number of octaves. On the other $O(1+r)$
octaves isolate the term $f(i)/i$ and pay $O(1/M)$ each
for the rest. Indeed every later term of the class has
index at least $M$, and the ordinary harmonic sum on one
octave is bounded. The isolated term occurs among these
octaves since $M<X$ in (7). This proves (6).

## 3. From (5) to feasible tables

A signed functional $D'$ on depth $n$ tests is usable if it
vanishes on constants, its cylinder entries at depths $r\le n$
are $O((1+r)/3^r)$, and at depths at most $n-1$ it gives
$$
 D'(\phi-K\phi)=-\sum_x e(x)\phi(x)
          +(\kappa b_f-z)H\phi+E(\phi),\qquad
 |E(\phi)|\ll(N^2/Q)\|\phi\|_\infty .                            \tag{8}
$$
The constants must be absolute. Take $U=U^f+D'$. A class
test in (5) gives exactly the two modular subscripts of the
program, as in Section 1 of the
[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_proof|functional calculation]].
Subtracting $(1-d(i))U_r(i)$ and adding $z/q$, we get
$$
 \sum_i |R_r(i)|\ll
     \frac{1+r}{q}\sum_{i\le q}\frac1i+
     \sum_{x>q}x^{-2}+\frac{N^2}Q\ll(1+r)^2/q.
$$
Here $1-d(i)\le1/(3i)$, and the class errors from $E$ sum
in absolute value to at most its norm by testing their signs.
For the last term use $(n+1)/(r+1)\le1+n-r$.
The entry estimates follow from (6). Thus for sufficiently
large $C$ any such construction with $f(m)=t$ and with the
required zeros works.

## 4. A supply of visitors

Call an arrival at $y$ at time $H_0$ strict when
$T^{H_0-j}x>2^{j/16}y$ for $1\le j\le H_0$. For each
$3\nmid y$ and all sufficiently large $R$, uniformly in $y$,
there are $\gg R$ starts in $(3Ry/8,Ry]$ congruent to one
modulo three arriving strictly at $y$ at a time
$$
 H_0=\frac{\log_2 R}{\gamma}+O(\sqrt{\log_2 R}),\qquad
 \gamma=1-\tfrac12\theta,\quad\theta=\log_2 3.                   \tag{9}
$$
In particular the strict visitors have lower density
$\gg1/y$, and all visitors have at least this lower density.

Use T4 and its corollary on small moduli
(`fa_trivial_class`) in
[the first-visit estimates](../../../../../paper/parts/p04_backward_tree/first_arrivals_uniform.tex).
Put $L=\log_2 R$. For each integer $j$ with
$|j-L/(2-\theta)|\le\sqrt L$, prescribe $j$ odd departures
and $H_0=\lfloor L+\theta j\rfloor$. Then
$|H_0-2j|\ll\sqrt j$ and $R/2<2^{H_0}/3^j\le R$.
Use no initial binary digits, the class $1\bmod3$,
$\zeta=1/4$, $\epsilon=1/2$, and $c'=1$ in T4. The modulus
three is eventually at most both $(R/2)^{1/2}$ and
$2^{\delta_4(H_0-\theta j)}$ with the fixed positive
$\delta_4$ of that corollary. Thus no general large-modulus
estimate is needed. The count is $\gg R/\sqrt L$ in the
stated interval since $y-1/4\ge3y/4$. Strict arrival is
first arrival, so the counts for distinct $j$ are disjoint.
Summing proves (9).

If $m$ misses one, the indicator of its component gives the
required tables by L15443 with $t=1$. Its density is $\gg1/m$
since the first site prime to three is at most $2m$. Indeed,
multiples of three can persist only through halvings up to
the first odd departure. Use (9) at that first unit. This
also gives (3) with the scalar floor in the no-path case.

## 5. Construction at a single visitor

For $m\ge3$ reaching one use the segment down to but excluding
its first visit to two. Its sites are distinct and nonperiodic.
They have sum $A_0=A-2\ge A/2$ and peak $P_m$. At a
nonperiodic site $y$, the visitor indicator $p_y$ vanishes at
one and $p_y(x)-p_y(Tx)={\bf1}_{x=y}$. We form $f$ as in
the first case of Section 2. Then $f(m)$ is the sum of the
coefficients $a_y$, and $e(y)=d(y)a_y/y$.

For a first trial use just the peak with coefficient
$\min(1,N^2P_m/Q)$. The source has total mass at most
$N^2/Q$, so take $D'=0$, $z=\kappa b_f$ in (8).

If this trial falls short of one, take the sites in time order,
allocating $a_y=Ny/Q$ up to total one or until they run out.
Reduce the last coefficient if necessary. The sum of the
selected sites is at most $Q/N+P_m\le2Q$, and the sources are
at most $N/Q$ each. Use [the sparse correction](corrections.md)
to remove them all in (8), retaining $z=\kappa b_f$. This trial
gives $\min(1,NA_0/Q)$. Taking the better trial yields at least
$\min(1,V/3)$.

Write $t$ for its value. If $t\le4N^2m/Q$, replacing $b_f$
by $\max(b_f,t/m)$ in the scalar costs $O(N^2/Q)$ in (8)
and keeps $z\le\kappa$. Otherwise the peak trial places no
weight on the initial multiples of three, whose heights
are at most $m$. The distributed trial places at most
$2Nm/Q<t/2$ there, by summing successive halvings.
Every selected site from the first unit onwards inherits
its visitors. Thus $b_f\gg t/m$ by Section 4.

For $m=2$ take $t=\min(1,2N^2/Q)$,
$U=(t/2)(\delta_2-H)$, and $z=\kappa t/2$. All levels
where two is visible have entry errors at most $t/(2q)$.
At every level the residual has total absolute sum $O(t)$
since the three entry maps in the row formula are each
injective on the representatives. This is admissible since
$t\le2N^2/Q$, and $t\ge\min(1,V/2)$.
For bounded $n$ omitted in the constructions, zero tables
with $t=1$ and $z=\kappa$ work on increasing $C$ by an
absolute amount, also with all smaller pins.

This proves (1). At the first rejection depth, the lower
bound forces $Q>c(NA+N^2P_m)$. The preceding depth, if
$m$ is visible there, gives the reverse comparison up to
constants by the upper bound. If it is invisible then
$Q<3m\le3A$. A rejection eventually occurs since $V\to0$
for fixed visiting $m$. The two comparisons and $P_m\le A$
give $N\asymp_C\ln(2A)$, proving (2).
The argument for (3) continues in [the path construction](paths.md).
