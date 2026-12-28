---
name: theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/sparse
desc: |
  Random inverse paths with widely separated odd sites give
  ordinary convergence on every residue class and a cutoff
  error of first norm at most two in the limit superior.
  This construction works for either sign.
tags: []
sources: []
created: 2026-12-26T11:48:49Z
updated: 2026-12-26T11:48:49Z
---

# theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/sparse

***

We prove the sparse comparison of [[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_index|L15556]]
to distinguish ordinary summability from the scaled moment
in (2). Use $Tx=(3x+\epsilon)/2$ on odds, $\epsilon=\pm1$.
As in the diffuse proof, finite paths reduce both roots to
odd units modulo three.

## 1. Inverse paths

Fix such a root $z$. Take $s$ uniform on $[1,2]$,
$H_0=0$, $y_0=U_0=z$. For $i\ge1$ set $t_i=100s i^2$ and
let $d_i$ be the largest factorial at most $6i^{1/4}$. Choose
$H_i\bmod d_i$ uniformly subject to
$$
             U_{i-1}-\epsilon 2^{-H_i}\equiv3\text{ or }6\bmod9 .
$$
There are $d_i/3\ge2$ choices since two has order six modulo
nine. Round $t_i$ to the two bracketing integers in that class
with probabilities giving conditional mean $t_i$, taking $t_i$
itself when possible. Use fresh draws each time. Set
$$
 g_i=H_i-H_{i-1},\quad y_i=(2^{g_i}y_{i-1}-\epsilon)/3,\quad
 U_i=2^{-H_i}y_i=(U_{i-1}-\epsilon2^{-H_i})/3 .
$$
Thus $|H_i-t_i|\le d_i$, $g_i\gg i$, and $g_i\ge4$. The $y_i$
remain positive odd units with $y_i\ge5y_{i-1}$.

The site at date $H_k\le h<H_{k+1}$ is $x_h=2^hU_k$. These
sites are distinct by their odd parts and exponents, with
$Tx_h=x_{h-1}$ for $h\ge1$. Let $J_z(x)$ be the probability
that $x$ occurs at a positive date, so $\partial J_z=-\delta_z$.
Take $j=J_v-J_m$. A site on stage $k$ determines the history
of dates to it by following $T$ to the first visit to $z$,
even when $z$ is periodic. Its probability is at most $2^{-k}$
and the stage has $O(k+1)$ edges. Hence $J_z\in\ell^r$ for
every $r>1$. Only $O(1+\sqrt{\ln Y})$ stages can reach sites
through $Y$, since $\log_2 y_k\ge H_k-O_z(k+1)$. There are
$O(i^2)$ choices of each date $H_i$ over all $s$, proving the
support bound.

## 2. Forgetting the root

Fix an odd modulus $M=3^e q$, $(q,6)=1$. Put
$l=\operatorname{ord}_M(2)$, $\ell=\operatorname{ord}_q(2)$,
taking order one for modulus one. Fix
$a\ge\max(2,e,1+v_3(\ell))$. Eventually every $d_i$ is divisible
by $D=\operatorname{lcm}(2\cdot3^a,\ell)$. Even conditional
on $s$, the state $(A,W)=(U_i\bmod 3^a,U_i\bmod q)$ then has
this transition. Draw $A'$ uniformly among units modulo $3^a$,
draw $H\bmod\ell$ uniformly among classes compatible with
$\epsilon2^{-H}=A-3A'\bmod3^a$, and set
$W'=(W-\epsilon2^{-H})/3\bmod q$.

Indeed two generates the units modulo $3^{a+1}$ by
$v_3(2^{2\cdot3^j}-1)=j+1$, from binomial expansion. Each
lift of $A$ to that modulus prescribes one date modulo
$2\cdot3^a$ for each $A'$. Changing the lift preserves the
date modulo $2\cdot3^{a-1}$, hence modulo $\gcd(\ell,2\cdot3^a)$.
The Chinese remainder theorem gives the transition and also
determines the date modulo $l$ from these data.

The uniform product law is stationary by permutation of $W$.
At fixed $A$, two-step loops in the first coordinate act by
$$
                 W\longmapsto(W-\epsilon(r_1+3r_2))/9,\qquad
                 r_i=2^{-H_i}\bmod q
$$
using the two loop dates. Differences of the constants generate
all translations. Indeed, for any prime $p\mid q$ let
$u=\operatorname{ord}_p(2)$. If $u\nmid 2\cdot3^{a-1}$, vary
one date by $2\cdot3^{a-1}$, preserving compatibility but changing
its power modulo $p$. Otherwise $b=v_3(u)\ge1$ since $p\ge5$.
Change the middle unit from $1$ to $1+3^b$. Modulo $3^{b+1}$
this fixes $A-3A'$ and changes $A'-3A$ by $3^b$. The first
date is unchanged modulo $2\cdot3^b$, while the second changes
by a multiple of $2\cdot3^{b-1}$ not divisible by $3^b$.
Thus only $r_2$ changes modulo $p$.

The finite semigroup of loop permutations contains their inverses.
Composing one loop with another's inverse realizes the translations,
so every fiber is accessible and the chain is irreducible.
Equal-length loops from a common point end in the same cyclic
class. By surjectivity their translation differences preserve
each class on the fiber. Thus each fiber lies in one class,
and a one-step loop in the first coordinate forces period one.
For $q=1$ uniformity is immediate. Some power of the transition
matrix is therefore positive. Indeed the return lengths to one
state include a finite family of gcd one, whose nonnegative
sums cover all sufficiently large integers. Route each pair
through that state. The common positive part of the rows of
this power contracts the distance between probability laws.
Thus every fixed window of states and date residues converges
geometrically in the lag from the conditioned history, uniformly
in $s$ and initial state.

## 3. The last stage

Write $L=\log_2 Y$, $\theta=\log_2 3$, $\alpha=\log_2 z$,
$$
 B_k=-\sum_{i=1}^k\log_2(1-\epsilon/(2^{g_i}y_{i-1})),\qquad
 \log_2 x_h=h+\alpha-\theta k-B_k
$$
on stage $k$. The $B_k$ converge uniformly to a bounded limit.
Set
$$
 N=\max\{k\ge0:t_k-\theta k\le L\},\quad
 D_z+V_z=L-\alpha+\theta N+B_N,\quad D_z\in\mathbb Z,\quad
 0\le V_z<1 ,
$$
with $t_0=0$. We have $N\asymp\sqrt L$.

Modulo $l$, $L+\theta N$ tends to the uniform circle law even
against any fixed integrable weight of $s$. For each nonzero
Fourier mode the sums of $\exp(2\pi i j\theta k/l)$ are bounded
by irrationality of $\theta$. The intervals $N=k$ have endpoints
$(L+\theta k)/(100k^2)$ and the next such value, clipped to
$[1,2]$. Their lengths are decreasing before clipping by convexity
and $O(L^{-1/2})$ on the relevant range. Summation by parts
works also after clipping to any subinterval. Approximate an
integrable weight by step functions.

Thus $(D_z\bmod l,V_z)$ tends to independent uniform laws, jointly
independent in the limit of a fixed window of states and date
residues at $N$. First replace $B_N$ by $B_i$ for large fixed
$i$. Conditional on $s$ and the history through $i$, mixing
gives the common window law uniformly. Averaging the phase from
$B_i$ over that history leaves a fixed bounded weight of $s$.
The circle argument applies. Uniform convergence then restores
$B_N$, and the discontinuities of the floor map have measure
zero. The same argument retains $B_N$ itself in this joint
limit, by testing a continuous function of the fixed prefix.

Sites through $Y$ can be counted by taking the positive dates
in all earlier stages and $[H_N,D_z]$ in stage $N$, up to
$o(1)$ in expected sums against any fixed bounded test. Indeed
the actual initial log height of stage $k$ differs from
$t_k-\theta k$ by at most $d_k+O_z(1)$, and the preceding
site is $(3y_k+\epsilon)/2$. Except on
$$
       \exists k\ge1,\qquad |t_k-\theta k-L|\le d_k+C_z,
$$
a large fixed $C_z$ thus suffices for exact agreement, even
allowing any fixed number of initial dates in the last stage.
The exceptional probability is $O_z(L^{-3/8})$ by summing
$O_z(k^{1/4}/k^2)$ over $k\asymp\sqrt L$. Only one boundary
can be involved by the spacing $\gg\sqrt L$. At most
$O_z(L^{1/8})$ dates differ, also if we extend a stage test
boundedly and interpret a reversed sum by subtraction.

## 4. Periodic sums and cutoff error

Take a test $f$ of period $2^b M$. At late stages $k$, all
but the first $b$ sites are zero modulo $2^b$. At the first
$b$ dates the binary residues are $-2^i\epsilon/3$ for
$0\le i<b$, since $g_k\ge b$. Modulo $M$ the site is
$2^hU_k$. Assign binary residue zero throughout to obtain
a test $F(U_k,h)$ periodic of period $l$ in $h$. Let $A$
be its period mean and $P(u,h)=\sum_{0\le t<h}(F(u,t)-A(u))$,
extended periodically. A full stage contributes
$$
 (H_{k+1}-H_k)A(U_k)+P(U_k,H_{k+1})-P(U_k,H_k)+C(U_k,H_k),
$$
where $C$ is the bounded correction for the first $b$ sites.

In the linear term conditional on $s$ replace both dates by
their means $t_{k+1},t_k$ in expectation. For $H_k$ first
condition on the past and its chosen residue modulo $d_k$.
These fix $U_k\bmod M$ even with the extra trit for division,
and the rounding still has mean $t_k$. By Section 2 the
differences of expected full-stage sums between roots are
$O_f((1+k)\rho^k)$ for some $\rho<1$, uniformly in $s$.
Sum over $k<N$ by dominated convergence, including the finitely
many early stages separately.

For the last stage replace $H_{k+1}$ by $D_z+1$ in the formula.
Section 3 permits the full initial correction at negligible
expected cost. After the same rounding argument the linear
term has coefficient
$$
             (L+\theta N+1-t_N)+(-\alpha+B_N-V_z).
$$
The first part is common and $O(1+\sqrt L)$, so the difference
of its expected products vanishes by geometric mixing. The
remaining bounded terms have limits by Section 3. This proves
ordinary convergence.

With $a_h=1_{x_h\le Y}$ the path residual at a large cutoff is
$\sum_{h\ge1}(a_h-a_{h+1})\delta_{x_h}$. It has at most three
atoms since only one drop into an odd site can straddle $Y$,
by $y_{k+1}\ge5y_k$. Off the exceptional event it is a single
atom at $x_{D_z}$ of scaled height $2^{-V_z}$. Its binary
residue is zero and its odd residue is $2^{D_z}U_N\bmod M$.
These data have a common limiting law by Sections 2 and 3.
Subtracting the two expectations gives (3) for the fixed
tables and $\limsup_Y\|R_Y\|_1\le2$. The support bound follows
from $x/2\le Tx\le2x$ and the identity (1) follows by testing
the residual. With roots five and one the plus construction
uses no arrow out of five, since every subsequent odd site
exceeds five.
