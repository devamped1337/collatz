---
name: theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_proof
desc: |
  Transfer sliding averages to aligned blocks by comparing
  two nearby powers. Match all nested block capacities in a
  single coupling and bound the mass near block boundaries.
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_proof

***

Use [[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index|the card's assumptions and notation]]. This proves (a).
The [profile calculations](profile.md) justify its endpoint and
continuity assertions. Parts (b) and (c) follow in [windows.md](windows.md)
and [relative.md](relative.md).

## 1. Two mixed moments

For $0<a<1$, take $x$ uniform on $1,\ldots,X$ and write
$$
 H_a=\lfloor X^a\rfloor,\qquad
 B_a(x)=\frac1{H_a}\sum_{0\le y<H_a} f(x+y),\qquad
 r(a)=\sqrt{a/(1-a)}.
$$
The average may extend beyond $X$. For fixed $k\ge1$ we have
$$
 \mathbb E B_a^k\longrightarrow\mathbb E Q_{r(a)}^k,\qquad
 \mathbb E f(x) B_a(x)\longrightarrow\mathbb E Q_{r(a)}^2.     \tag{1}
$$

Indeed, take the weighted form `thm_polynomial_samples` and
`def_staged_partition` in
`paper/parts/p02_two_starts/polynomial_samples.tex` as input.
The one-variable statement of L14138 gives the mark mean but
does not suffice for these samples. The manuscript law takes
independent lattice coordinates scaled by fixed powers of $X$
in a fixed bounded Jordan region, and integer polynomials with
positive top forms almost everywhere there. At each successive
positive monomial weight the particles move for the weight
increment. Only those with truncated polynomials proportional
by $2^i3^j$ can coalesce at this stage. Truncation retains
the terms at least as heavy as the current weight. At the last
stage for a particle its class receives one fresh mark of the
natural law.

For the first moment formula in (1) take the unit box in $k+1$
variables with weights $1,a,\ldots,a$, and forms $x+y_i$.
Boundary rounding costs $O_k(X^{-a})$. The leading coordinate
$x$ is positive almost everywhere. The forms are separate for
time $a$, then identical after truncation, so the particles
have independent normal positions of variance $a$ before
coalescing for time $1-a$. Rescale the latter time to one.
Given the colored partition, the probability of all ones at
the independent positions is $Q_{r(a)}^k$. For the second
formula use $x,x+y$, which have the same two stages.
Because the variables lie in $[0,1]$, polynomial approximation
now gives $B_a\Rightarrow Q_{r(a)}$.

## 2. Aligned blocks

Let $\mathcal P$ average within consecutive blocks of a common
integer length $X^{a+o(1)}$, beginning at one with the last
block possibly shorter. Put $R=\mathcal P f$. Use the uniform
probability inner product through $X$. For $0<d<a<e<1$,
$$
 \|\mathcal P B_d-R\|_2=o(1),\qquad
 \|\mathcal P B_e-B_e\|_2=o(1).
$$
On a full block the first estimate follows by shifting its sum
by at most $X^d$ and dividing by the block length. The last
block has vanishing mass. For the second, moving the start by a
block length changes the longer average by $O(X^{a-e+o(1)})$.

Thus $\|R\|_2\le\|B_d\|_2+o(1)$ and
$\langle R,B_e\rangle=\langle f,B_e\rangle+o(1)$. By (1),
$$
 \limsup_{X\to\infty}\|R-B_e\|_2^2
 \le\mathbb E Q_{r(d)}^2-\mathbb E Q_{r(e)}^2 .
$$
Test against bounded Lipschitz functions, then let $d,e$ approach
$a$ from either side. Continuity in the normal scale gives
$R\Rightarrow Q_{r(a)}$. This avoids imposing a sampling theorem
conditional on a block.

## 3. One coupling at every power

Write $p_X$ for the mean through $X$. In a block of size $m$ with
average $u$, the two marginal masses are $(m/X)u/p_X$ and
$(m/X)(1-u)/(1-p_X)$. The sum of the smaller masses is
$\mathbb E b_{p_X}(R)$. Within each block match as much as possible,
dividing atoms as needed. Use nested blocks of lengths
$1,2,4,\ldots$ from the same origin. After matching the two
children, the parent pairs their unused masses. Each block has
unused mass of at most one kind on completion, so no later match
has both ends in it. At the root the remaining total is zero.
This constructs a coupling attaining every block bound at once.

For fixed $0<a<1$ use length $2^{\lfloor a\log_2 X\rfloor}$.
Each within-block match costs at most $X^a$ in distance, and
$b_{p_X}\to b_p$ uniformly. This proves a lower limit of $M_p(a)$.
For an upper bound take the length at $e>a$. In any coupling, two
sites within $X^a$ lying in different blocks require $U$ to be
within $X^a$ of a boundary. The probability is
$O(X^{a-e}/p_X)=o(1)$. Hence the upper limit is at most $M_p(e)$.
Let $e\downarrow a$.

Both the supremum and the chosen coupling give nondecreasing
functions of $a$. Squeeze the endpoints using continuity and
then use a fixed fine mesh to obtain uniform convergence.
The distance lies between $1$ and $X$, so integrating the
complementary probabilities gives the expectation of
$\ln|U-V|/\ln X$. Replacing the distance by one plus the distance
changes this by at most $\ln2/\ln X$. The supremum bound and
the one coupling therefore give both sides of the cost formula.

For the application to a least miss, let $V$ instead be uniform
on the visitors to one through $X$. Mix this coupling with the
independent coupling to the remaining complement if nonempty,
in proportion to the two class sizes. The first weight tends to
$d(1)/(1-p)\ge d(1)>0$, where $d(1)$ is the visitor density at
one. Thus for $0<\delta<1$, using [the rare-mark bound](profile.md)
and the miss bound of the card, the upper limiting matchable probability
at distance $X^{1-\delta}$ is
$$
 \ll_\eta\min\{1,m^{-\eta}\sqrt{\ln(2m)/\delta}\}.
$$
Indeed $r\le1/\sqrt\delta$, and $p\gg1/m$ bounds the logarithm.
If $p\max(1,r)>1/2$, the displayed right side is bounded below
by a positive constant depending only on $\eta$, since
$p\ll_\eta m^{-\eta}$. Here one can use either exponent allowed on
the card, with the corresponding inputs.
