---
name: theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/_proof
desc: |
  Transfer survival to a fixed date and count early power stops
  by their parity words. Root degrees and a uniform bound on
  each nonperiodic tree then separate the component masses.
tags: []
sources: []
created: 2026-12-26T23:00:50Z
updated: 2026-12-26T23:00:50Z
---

# theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/_index|L15635]].
We use the input digit bound of
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
and the terminal and record laws of
[[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/_index|L15634]].
Use the notation of the latter. Logs are binary except $\ln$.

## Counting deep vertices

Write $H(x)$ for the number of non-loop $P$ steps from $x$
to $p(x)$. Let $m=2n$, with $n=\lfloor(N-N^{2/3})/2\rfloor$,
and set $R=N-m\sim N^{2/3}$. Here $B=\log X$, $\theta=\log3$,
$\gamma=1-\theta/2$, $N=B/\gamma$. We prove for every $A>0$
$$
   \#\{x\le X:H(x)\ge n\}
        =X\,2^{-m}\binom{m}{n}+O_A(XN^{-A}).                    \tag{1}
$$

Use $D_i=2J_i-i$ and $M_i=\max_{t\le i}D_t$ with date zero
included. Put $W_m=[M_m=0]$. If the terminal is odd,
the first forbidden odd departure with initial allowance
zero starts at date $2H(x)$. Indeed each of the $H(x)$
previous odd departures applied a non-loop step and the
excess just before the forbidden departure is zero.
For a terminal $2^j$ with $j\ge1$ there is never a forbidden
step. Thus $H(x)\ge n$ implies $W_m=1$, and the only possible
discrepancy has a power terminal.

### A fixed-date transfer

Use the fair walk $h_i$ from zero with steps $+1,-1$,
$w_i=B-\gamma i-\theta h_i/2$, killed at $\tau$ on reaching
$-1$. Stop at $\sigma$ on first reaching $w_i\le L$ with
$L=28\gamma R/25$. On a live stop,
$L-1<w_\sigma\le L$. Let $G$ be the event that the stop
is live and that the height never exceeds $N^{11/20}$
through the stop. The probability of discarding a high live
prefix is $O_A(N^{-A})$ for every $A$, by a binomial tail
and a union bound through $\lceil N\rceil$. On $G$ put
$r=m-\sigma$. Then
$$
 r=3R/25+O(N^{11/20}),\qquad r/L\longrightarrow 3/(28\gamma)
                           \in(1/2,13/25).
$$
For the numerical inequalities use $2^{11}<3^7$ and
$3^{46}<2^{73}$. In particular $(r+h_\sigma)/2\le13L/50$
eventually.

For $|g|\le1$ and $E_w$ as in L15634,
$$
 \begin{aligned}
 E_B\big(W_m(x)g(D_m(x),T^m x)\big)
   &=\mathbb E\left[\mathbf 1_GE_{w_\sigma}
       \left([M_r(y)\le h_\sigma]\,
         g(D_r(y)-h_\sigma,T^r y)\right)\right]\\
   &\quad+O_A(N^{-A}).                                        \tag{2}
 \end{aligned}
$$
Indeed at date $i$ the remaining test requires $M_{m-i}\le h_i$
with final excess translated by $-h_i$. Split into even and
odd starts as in the transfer of
[[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/_proof|L15634 (2)]].
Killing contributes zero. The new odd scale is
$w'=w_i+\theta-1$. Before the stop,
$$
 m-i=\frac{w_i}{\gamma}-R+\frac{\theta h_i}{2\gamma}
           \ge \frac{w_i}{2}
                   +\left(\frac{3}{25}-\frac{14\gamma}{25}\right)R .
$$
The bracket is positive, so the next test still has at least
$k=\lfloor w'/2\rfloor$ steps. It is a function of
$(D_k,M_k,T^k y)$, using the remaining maximum after that
date as well. Earlier crossings give zero without any
exception. Thus L13856 (1) removes the odd image residue,
paying $O_H((w')^{-H}+2^{-w_i})$ with rounding. Summing
over $O(N)$ dates with $w_i>L$ gives the stated error.
One can stop transferring at the first high fair prefix and
bound the remaining normalized test by one there.

For $g=1$, the parity words in the remaining $r$ steps
under $E_{w_\sigma}$ have first-norm discrepancy
$O(2^{r-w_\sigma})$ from fair bits. Each word occurs in
one residue class modulo $2^r$. Inductively the two lifts
of a prefix differ at the next parity since the endpoint
difference is a power of three. The discrepancy
bound follows by counting each class. It is exponentially
small in $L$. Hence the left side of (2) agrees up to
$O_A(N^{-A})$ with fair survival through $m$, namely
$2^{-m}\binom{m}{n}$ by reflection.

### Early power terminals

Let $b(z)$ be the odd count before the first visit to one,
infinite if there is no visit. When $W_m=1$ and $H(x)<n$,
$$
                     J_m(x)+b(T^m x)\le n.                      \tag{3}
$$
If the visit to one is by $m$, then $T^m x$ is one or two
and $J_m\le n$. Otherwise the terminal is a power, and all
odd departures before reaching one count toward $H(x)$.
Once the represented input is a power the actual site is a
power of two as well, so no further odd departure is needed
to reach one. This also treats fixation after date $m$.

Use (2) to count (3), since $J_m=(m+D_m)/2$. At the stop
we require
$$
 b(y)\le J_r(y)+b(T^r y)\le(r+h_\sigma)/2\le13L/50 .
$$
For $y\le2^L$ with $b(y)=j$ let $s$ be its first time at one.
Multiplication along this path gives
$$
 s=\log y+\theta j+\sum_{i<s,\ T^i y\ {\rm odd}}
                       \log(1+1/(3T^i y)).
$$
All odd sites here are distinct, so the last sum is
$O(1+\log(1+j))$. Since $\theta<8/5$, we have
$s\le(354/250)L+O(\log L)$ and $j\le(65/250)L$.
Each word ending at one gives at most one start by inversion.
The number of words summed over these lengths and counts
is at most $2^{(49/50)L+O(\log L)}$. Indeed the largest
binomial bound uses the upper length and count, and the
binary entropy bound there follows from
$$
                  354^{354}<2^{245}65^{65}289^{289}.
$$
As $w_\sigma>L-1$, the residual proportion is exponentially
small in $L$. This proves (1). In particular the total number
of deep vertices is asymptotic to $Z=c_0 X/\sqrt N$ with
$c_0=\sqrt{2/\pi}$.

## Which roots carry the mass

For each terminal $v$ write $a_v$ for its deep count, setting
it to zero if absent. All starts with $p(x)\le2^{N^{3/5}}$
and $x>X2^{-N^{3/5}}$ are deep eventually, since
$$
     \frac{x}{p(x)}\le(4/3)^{H(x)},\qquad
     H(x)\ge \frac{B-2N^{3/5}}{2\gamma}>n.
$$
Apply L15634 at this cutoff. For each fixed component the
entire range $j\le R_0\sqrt N$ of its list lies below it
eventually, for every fixed $R_0$, by $r_C(j)\le 2^j o_C$.
Consequently the limiting total there is $Z$ in the sense
of asymptotic equivalence. By (1) the deep mass outside the
cutoff is $o(Z)$. L15634 thus gives the full deep measure
in first norm after normalization. Powers carry $d_1$ in
the limit. The masses $a_v/Z$ on the periodic points of
$F$ converge in first norm to $d_C/\ell_C$ for each
$v\in\mathcal A_C$. Indeed each fixed cycle has this limit
and their tails are controlled by the summable $d_C$.
The chosen escaping lists carry the sum $d_\infty$ of
their densities in the limit.

Two stronger consequences of the single-site bound of
L15634 are useful. Uniformly off the periodic points of $F$,
$$
                N a_v/X\le 4\ln(4/3)\sqrt{2/(\pi e)}+o(1)<1
                                                                  \tag{4}
$$
for large $X$, by the maximum of $f$ and the upper bound
for $\Psi_C$. Uniformly on escaping lists,
$$
         N a_{r_C(j)}/X=f(j/\sqrt N)\Psi_C(B-j)+o(1).            \tag{5}
$$
Indeed on a finite selection and compact positive ranges of
$j/\sqrt N$ the small-terminal comparison above loses at
most $N2^{-N^{3/5}}$ after this normalization. Outside these
ranges use the raw upper bound in L15634, the decay of $f$
at zero and infinity, and $d_C$ uniformly small outside a
large finite selection. Nonperiodic odd points greater than
one off these lists have $N a_v/X=o(1)$ uniformly.

For a root $v=2^s u$ with $u$ odd, all even solutions of
$P(x)=v$ are
$$
 x=(4v-2^j)/3,\qquad 1\le j\le s+1,\qquad
                      2^{2-j}v\equiv1\pmod3 .
$$
Here $2^{2-j}v$ is an even integer, so $x/2^j$ is odd.
Conversely the conditions follow by solving at valuation
$j$. In any tree containing deep vertices all these solutions
are present eventually, since $X\ge(6/5)^n v$ and $x<4v/3$.
At an odd root there is at most one child, hence exactly one
if the count is positive. For $v=2^s$, $s\ge1$, the possible
$j$ have the parity of $s$ and $j=s$ gives the loop. Thus
the number of children is $\lfloor(s-1)/2\rfloor$. Only
$8,16$ can be powers with one child and positive deep count.
Both have negligible mass by (4).

It follows that roots with two or more children give the
limiting mass $d_1$. For roots with one child, (4) puts
every nonperiodic root below the threshold $X/N$ eventually.
Each fixed periodic root exceeds the threshold eventually,
and the omitted periodic tail can be arbitrarily small by
first-norm convergence. This gives the other two masses.
The same argument proves that the largest $K$ single-child
counts carry limiting mass $d_{\rm other}$ whenever
$K\to\infty$ and $K=o(\sqrt N)$. They contain at least the
mass of any fixed finite selection in the limit and capture
at most $KX/N=o(Z)$ nonperiodic mass.

## Counting escaping components

Fix $\epsilon>0$ and count the roots with one child and
$a_v\ge\epsilon X/N$. Periodic points of $F$ contribute
$o_\epsilon(\sqrt N)$ such roots. For any $\delta>0$ a fixed
finite set leaves at most $\delta Z$ of periodic mass for
all sufficiently large $X$. This bounds the count outside
that set by $c_0\delta\sqrt N/\epsilon$. Let $\delta$ tend
to zero. The possible two power roots are harmless.

By (5) and the uniform bounds off the lists only finitely
many escaping components need be considered, since
$\Psi_C\le4\ln(4/3)d_C$. In each such list we need only
a compact positive interval of $j/\sqrt N$. Together
$j/\sqrt N$ and $B-j\bmod d$ sample Lebesgue measure times
normalized circle measure after dividing counts by $\sqrt N$.
This follows for rectangles by the irrational rotation
argument in the proof of L15634, then for sets with null
boundary by approximation. The boundary
$f(u)\Psi_C(s)=\epsilon$ is null since $\Psi_C$ is continuous
and $f$ takes each positive value at most twice. Sandwiching
(5) between nearby levels therefore gives for the count
$J_X(\epsilon)$
$$
 \lim_{X\to\infty}\frac{J_X(\epsilon)}{\sqrt N}
     =\sum_{C\ {\rm escaping}}\frac1d
       \int_0^d\int_0^\infty
         [f(u)\Psi_C(s)\ge\epsilon]\,du\,ds.                   \tag{6}
$$

For each fixed escaping component the inner length is
asymptotic to $\sqrt{2\ln(1/\epsilon)}$ uniformly in $s$
as $\epsilon\downarrow0$. The lower endpoint tends to zero.
The upper endpoint satisfies
$u^2/2-\ln u=\ln(1/\epsilon)+O_C(1)$ by the two-sided
bounds on $\Psi_C$. Sum over the components if finite,
or take every finite subsum for a lower bound otherwise.
This proves the iterated limit including infinity.
