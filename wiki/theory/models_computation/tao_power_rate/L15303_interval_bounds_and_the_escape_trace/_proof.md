---
name: theory/models_computation/tao_power_rate/L15303_interval_bounds_and_the_escape_trace/_proof
desc: |
  Cancel whole blocks at a common date and count the possible
  endpoints of cut blocks. Truncate the summable sources in
  the row differences. Cycles give a finite-rank term and
  escaping paths give a banded Toeplitz matrix.
tags: []
sources: []
created: 2026-12-25T05:55:26Z
updated: 2026-12-25T05:55:26Z
---

# theory/models_computation/tao_power_rate/L15303_interval_bounds_and_the_escape_trace/_proof

***

For [[theory/models_computation/tao_power_rate/L15303_interval_bounds_and_the_escape_trace/_index|L15303]]
use the joint residue estimate of L13897 and the source
decomposition in the proof of L14170 at frequency zero.
Write $Lf(y)=\sum_{Sx=y}f(x)$ and $h(x)=1/x$. Then
$D=Lh-h$. At gap $g\ge1$ a parent exists exactly when
$2^g y\equiv1\pmod3$ and contributes $3/(2^g y-1)$.
In particular $Lh\le6h$ and $|D|\le7h$, so the series at
each fixed date and target is absolutely convergent,
even with no cutoff. Replacing each denominator by
$2^g y$ costs $O(2^{-2g}y^{-2})$ per term. The allowed
gaps are absent, even, or odd for residues 0, 1, or 2
respectively. Summing the geometric series gives
$$
 D(x)=\frac{(x\bmod3)-1}{x}+O(x^{-2}).                           \tag{4}
$$

## 1. A common date for each octave

Restrict source intervals to $[2^m,2^{m+1})$ and write
$U(j,y)$ for the resulting supremum. Take $m$ large,
$t=\lfloor m/16\rfloor$, and $d=2^{\lfloor t/32\rfloor}$.
We first show that for every $b>0$,
$$
                   \sum_y U(t,y)\ll_b (1+m)^{-b}.                \tag{5}
$$
All sites, including one, enter (5).

Partition the odd inputs into blocks of $d$ consecutive
odd integers, possible since $d$ divides $2^{m-1}$.
For a whole block $B$, let $x=2v+1$ with $v$ uniform on
the corresponding $d$ consecutive positive indices.
Use the record $(T^t x,J_t(x))$, where $J_t$ counts
odd departures in $t$ shortcut steps. This record
determines $S^t x$. The odd part of $T^t x$ is
$S^{J_t(x)}x$ since taking the odd part finishes any
incomplete return. Perform the remaining $t-J_t(x)$
odd returns.

By [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]],
the joint law of $v\bmod3$ and the record differs
in first norm by $O_b(t^{-b})$ from the product of
uniform residue and the record law. Use step two,
offset one, modulus three, $c=1$, and exponent $b$.
Indeed $t\ge\log_2 d\asymp t$, and $6\le d^\delta$
eventually for the resulting $\delta>0$.
The numerator of the main term in (4) averages to zero
on the uniform residue. Replace $1/x$ by $1/\min B$
and group by the resulting odd target. The product
law contributes zero, so
$$
 \sum_y\left|\sum_{x\in B,\ S^tx=y} D(x)\right|
 \ll_b d2^{-m}t^{-b}+d^2 2^{-2m}.
$$
The last term bounds the variation of the reciprocal
and the error in (4). For any choices of interval per
target the contribution from whole blocks is bounded
by summing this estimate over all blocks.

At most two partial blocks remain per target. First
remove inputs with $J_t>3t/5$. Even if every one
appears in its own target's partial blocks, each
contributes at most once. Their entire absolute
weight is exponentially small in $t$. Indeed the
octave of all integers comprises complete residue
systems modulo $2^t$. Departure words of length $t$
are in bijection with these residues. Two starts
congruent modulo $2^t$ have equal words by induction,
and equal words give an endpoint difference of
$3^{J_t}$ times the initial difference divided by
$2^t$, proving the converse. Weighting words by
$(3/2)^{J_t}$ shows that the fraction with high
count is at most $((5/4)(3/2)^{-3/5})^t$, with base
less than one. Use $|D(x)|\le7\cdot2^{-m}$.

On the remaining inputs the affine recurrence gives
$$
 T^t x\le 3^{3t/5}(2^{m+1-t}+1),
$$
since the addition at step $i$ contributes at most
$3^{J_t}2^{i-t}$ for $0\le i<t$. Thus there are at
most $O((t+1)2^m(3^{3/5}/2)^t)$ records and hence
at most that many odd targets. For each, the two
partial blocks cost $O(d2^{-m})$. Their sum is
exponentially small since $2^{1/32}3^{3/5}<2$
by raising to power 160. This proves (5).

## 2. Row and column estimates

For $j\ge t$ the row $U(j,\cdot)$ is bounded entrywise
by $L^{j-t}U(t,\cdot)$. Indeed, for each interval
group first at date $t$ and bound each of its sums
by the corresponding supremum there. The first norm
of each late row is thus bounded by (5). The sum over
late dates in any one nonperiodic column is bounded
by the same quantity, since a trajectory from any
cut site can visit that column at most once.

For $j<t$ each row has first norm $O(1)$ by the
absolute source weights in the octave. At a fixed $y$,
each list of $j$ gaps of total $l$ determines at most
one source. The relation $2^l y\le4^j x$ follows
by bounding each $3z+1$ by $4z$. Hence
$$
 \frac1x\le 2^{-m/2}2^j 2^{-l/2}y^{-1/2},\qquad
 U(j,y)\le 7\cdot2^{-m/2}\big(2(1+\sqrt2)\big)^j.
$$
Here $\sum_{g\ge1}2^{-g/2}=1+\sqrt2$, and the empty
list is included. The right side is at most
$7\cdot2^{-5m/16}$ since the base is less than eight.
This controls all early column sums by an exponentially
small quantity, even after multiplying by $t$. Each
early row's squared second norm is at most its largest
entry times its first norm.

Combining the two date ranges gives rapid decay in $m$
of the row second norms and of the nonperiodic column
sums. For the finitely many small octaves use the
absolute source mass, with one visit per source for
each nonperiodic target. All row sums are uniformly
bounded. For a nonnegative matrix with row sums at
most $a$ and column sums at most $c$, its $\ell^p$
operator norm is at most $a^{1-1/p}c^{1/p}$ by applying
Hölder in each row and summing, with the column bound
alone at $p=1$. Use any sufficiently large exponent
in (5), for example $p(b+2)$. Intersect any interval
above $X$ with successive octaves and sum the bounds
from $m=\lfloor\log_2 X\rfloor$ onwards. This proves (1).

## 3. The effect of a cutoff

Write $F(A)=I-(I+AA^*)^{-1}$, so $R=F(A)$. Every
row of $A$ has uniformly bounded second norm by (1)
at $X=1$, since $S^j1=1$ and column one is omitted.
For any other data matrix $B$ of the same shape put
$Q_A=(I+AA^*)^{-1}$ and likewise $Q_B$. Then
$$
 F(A)-F(B)=Q_A A(A-B)^*Q_B+Q_A(A-B)B^*Q_B .
$$
The operator norms of $Q_A$ and $Q_A A$ are at most
$1$ and $1/2$ respectively, the second by
$u/(1+u^2)\le1/2$ on singular values. Thus in
Frobenius norm
$$
 \|F(A)-F(B)\|_F\le\|A-B\|_F.                                    \tag{6}
$$
By Cauchy-Schwarz each normalized diagonal sum in
(2) changes by at most $\|A-B\|_F/\sqrt H$.

Replacing the cut rows by the uncut ones costs
$o(\sqrt H)$ in Frobenius norm. For fixed $M$ the
$o(H)$ exceptional rows have bounded second norms.
On every other row the difference is dominated
entrywise by the corresponding row of $U_M$.
Use (1), first letting $H$ grow, then $M$.

With one finite cutoff $X_i$ per row, omitting gaps
above $l=\lceil2\log_2(2X_i)\rceil$ costs at most
$6(1+\ln X_i)2^{-l}$ in first norm on that row.
Indeed the omitted parent mass at $x$ is at most
$6\cdot2^{-l}/x$ before routing to its unique site.
This error is uniformly bounded and tends to zero
as $X_i$ grows. The same exceptional-row argument
and (6) prove the finite rational variant once the
uncut limit is established.

## 4. The sources and their time shifts

For the uncut row at date $n$ we have $L^n D$ on
sites above one. This is $d_n(0)$ in
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|the proof of L14170]].
Use its equations (1), (2), (4), and (6), writing
$\sigma_i(x)=\sigma_i(0)(x)$ in that notation.
On all odd sites before deleting one,
$$
 \begin{aligned}
 L^nD&=\beta_{n+1}+\sum_{i=0}^n L^{n-i}\sigma_i,\qquad
 \sum_n\|\beta_{n+1}\|_2^2<\infty,\\
 &\sum_{i,x}|\sigma_i(x)|<\infty,\qquad
 \sum_{i,\ x\in C}\sigma_i(x)=\kappa d_C>0 .
 \end{aligned}                                                    \tag{7}
$$
The last sum uses only odd members of a component.
Every component has either one odd cycle or an
escaping ray, since a common shortcut tail contains
odd sites.

For each escaping component $C$ fix an odd $z_C\in C$.
For $x\in C$ odd choose $a,b\ge0$ with
$S^a x=S^b z_C$. Put $q=b-a-i$ for the source
$(i,x)$. At all sufficiently late dates $n$ its mass
is at $S^{n+q}z_C$. This determines $q$ uniquely
because the ray has no repetitions. Define
$$
 w_{C,q}=\sum_{(i,x)\text{ with label }(C,q)}\sigma_i(x),
 \qquad
 \phi(\theta)=\sum_{C\text{ escaping}}
           \left|\sum_{q\in\mathbb Z}w_{C,q}e^{\mathrm i q\theta}\right|^2.
                                                                    \tag{8}
$$
By (7) the weights are absolutely summable over all
labels. Thus $\phi$ is continuous, nonnegative, and
even, with $\phi(0)=\kappa^2\sum_{C\text{ escaping}}d_C^2$.

We show that
$$
 r_k=\int_{-\pi}^{\pi} e^{-\mathrm i k\theta}
        \frac{\phi(\theta)}{1+\phi(\theta)}
        \,\frac{d\theta}{2\pi}.                                 \tag{9}
$$

## 5. Finite source lists

Fix $\epsilon>0$. Omit $\beta_{n+1}$ and retain a
finite list of sources with omitted absolute mass
below $\epsilon$. By (7) this costs at most
$O(1)+\epsilon\sqrt H$ in Frobenius norm, uniformly
in $a_H$. Each omitted source contributes at most
its absolute mass to a row norm. Equation (6)
therefore controls the change in (2).

From some fixed date $N$ onward all retained sources
have started, the ones entering cycles are on
those cycles, and the escaping sources occupy their
positions in (8). Delete the rows before $N$ by
setting them to zero. This costs $O_\epsilon(1)$ in
Frobenius norm since there are at most $N$ such rows
of bounded norm. Only finitely many cycle columns
now occur. Deleting them changes the Gram matrix by
rank at most their number. For positive semidefinite
matrices $B,B'$ the identity
$$
 (I+B')^{-1}-(I+B)^{-1}=(I+B)^{-1}(B-B')(I+B')^{-1}
$$
preserves this rank bound. The difference of the
two inverses has norm at most one, since both lie
between zero and the identity. Each normalized
diagonal sum thus changes by at most the rank bound
divided by $H$. Indeed its numerator is a trace
against a partial shift of norm one and is bounded
by the sum of the singular values of the difference.

Let $\psi$ be (8) on the finite source list. It is
a nonnegative trigonometric polynomial. For retained
escaping sources at dates $a_H+i$ and $a_H+j$,
the two sites agree exactly when the component
agrees and $i+q=j+q'$. Thus on the late square the
remaining Gram agrees with the Toeplitz matrix
$$
 B_H(i,j)=\int_{-\pi}^{\pi}e^{\mathrm i(i-j)\theta}
                 \psi(\theta)\,\frac{d\theta}{2\pi}.
$$
The difference is supported on at most $N$ initial
rows and $N$ initial columns, hence has rank at most
$2N$. The same rank argument permits using $B_H$
on the entire square. No bound on the total number
of cycles is needed.

## 6. Evaluating the diagonals

The spectrum of $B_H$ lies in $[0,\|\psi\|_\infty]$
by integrating the squared modulus of the corresponding
trigonometric sum. For every fixed polynomial $P$,
$P(B_H)$ agrees with the Toeplitz matrix of $P(\psi)$
outside a bounded number of boundary rows. Indeed a
product of $l$ factors moves the row index by at most
$l$ times the bandwidth, and away from the boundary
each product sums the full convolution. The exceptional
rows have bounded norm. Thus the normalized $k$th
diagonal sum tends to the $k$th Fourier coefficient
of $P(\psi)$ for every fixed $k$.

The same holds for $f(u)=u/(1+u)$ by uniform
polynomial approximation on the spectral interval.
For instance with $C=1+\|\psi\|_\infty$ expand
$1/(1+u)$ as the geometric series with initial term
$1/C$ and ratio $1-(1+u)/C$. Uniform error bounds
both the matrix norm error and the change of each
Fourier coefficient. As $\epsilon\to0$, $\psi$
converges uniformly to $\phi$ by (7) and (8).
Letting $H$ grow before sending $\epsilon$ to zero
gives (9).

The nonnegative continuous function $f(\phi)$ has
mean zero exactly when it vanishes everywhere. By
(7) and (8) this is equivalent to absence of escape.
Finally multiply $f(\phi)$ by
$|\sum_{j=0}^{m-1}e^{\mathrm i j\theta}|^2/m$
and integrate with normalized circle measure.
Evenness and (9) give the triangular sum in (3).
The kernel has integral one and is $O_\delta(1/m)$
for $\delta\le|\theta|\le\pi$, by the geometric
sum formula. Continuity gives $r=f(\phi(0))$.
Inverting this expression proves (3).
