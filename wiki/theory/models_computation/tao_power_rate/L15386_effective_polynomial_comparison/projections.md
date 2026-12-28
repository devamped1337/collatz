---
name: theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/projections
desc: |
  Control terms of an orthogonal expansion meeting many separated
  blocks by resampling each block before a shared gap. Keep enough
  terms to compare interval tests using only selected frequencies.
tags: []
sources: []
created: 2026-12-26T09:56:41Z
updated: 2026-12-26T09:56:41Z
---

# theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/projections

***

Use the observations, single-run comparison and pair estimate
of Sections 2 and 3 of the
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/_proof|main proof]].
Each interval test can depend on all the bits of its interval.
We only ask for joint bit estimates on selected subsets
of cells.

## 1. The required comparison

Take $m$ disjoint time intervals in $[s,t_0)$ with even
endpoints, lengths proportional to $K$ and at most
$c_0K/4$. Each positive gap is proportional to $K$.
All length and gap bounds are effective at the fixed
choices. At an even length $l$ put
$$
 F_l(j,w)=j+J_l(3^{j+R}w\bmod 2^l)-l/2
$$
for every integer $j$. Use the positive representative,
inverting three for a negative exponent. For an interval
starting at $v$ read $w=W_{v,l}$.
Let $f_i$ be a test of modulus at most one of the outputs
of this map for interval $i$ on a deterministic list of
inputs $j=O(\sqrt K)$. List lengths and implied constants
are bounded in advance. For any bin test $|b|\le1$,
on either sample we have
$$
 \mathbb E\left[b\prod_{i=1}^m f_i\right]
    =(\mathbb E b)\prod_{i=1}^m\mathbb E_{\rm fair} f_i+o(1).
                                                               \tag{P}
$$
Each fair mean uses one uniform word of that interval's
length. The error has a computable modulus uniform over
the tests and lists. Use positive lower bounds on the
fixed margins, proportional lengths and every positive
proportional gap, and upper bounds on the fixed counts
and rounding errors. No joint fairness of the full words
on the actual sample is asserted.

## 2. Fair compositions

Split each interval into $n$ nearly equal even cells, with
$n$ fixed while $K$ grows. On a group of consecutive cells
of length $v$ in total, couple the uniform whole word to the
cell words by the independent fraction of Section 2 of the
main proof. The cells are independent and uniform. We first
compare the composition of their maps to $F_v$ on the whole
word, for any one input $|j|\le R/4$.

At the group start use a real argument $b_0+\phi$ with
$b_0$ the whole word plus a sufficiently large multiple
of $2^v$ and $\phi$ the independent fraction. Follow the
actual integer path from
$z=\lfloor3^{j+R}(b_0+\phi)\rfloor$.
Conditional on the fraction the low $v$ bits of $z$ are
uniform. At each cell boundary $u<v$ put
$$
 j_u=j+J_u(z)-u/2,\qquad
 b_u=\lfloor3^{u/2}2^{-u}(b_0+\phi)\rfloor .
$$
For a fixed boundary the chance of $|j_u|>R/2$ or
$U_u(z)>K^4$ is $O(K/R^2+K^{-2})$, by the binomial
variance and the square-root moment in the main proof.

Condition only on $\phi$ and the low $u$ bits of $b_0$.
These determine both bounds at this boundary. When they
hold, $j_u+R\ge0$, and $T^uz$ and $3^{j_u+R}b_u$ are
integral affine functions of the remaining quotient,
each of slope $3^{j+R+J_u(z)}$. The next $l$ bits of
that quotient are uniform, where $l$ is the next cell
length. The starts differ by at most
$K^4+1+3^{2R}$ by the two floor errors. Indeed
$3^{J_u(z)}2^{-u}\le1$ at every positive boundary for
large $K$, since $u$ is proportional to $K$ and the
count differs from $u/2$ by at most $R$. Thus their
counts agree through the next cell
except at cost $O(\sqrt{(1+R)/l})$ by the equal-slope
estimate. A union bound compares the composition with
$j+J_v(z)-v/2$. The same comparison with one whole
cell gives $F_v$ on the whole word. All errors here
are $o(1)$ at fixed mesh. This argument uses fresh bits
at each single boundary without conditioning on earlier
agreements. The single-run comparison transfers the
bounded failure event for a whole interval and a fixed
list to either sample.

For two inputs in $[-R/4,R/4]$ the single whole-word maps
have slope ratio $3^{j_1-j_2}$ and zero intercept difference
after scaling. By the pair estimate, the probability that
the two compositions differ is at most
$$
            C\frac{1+|j_1-j_2|}{\sqrt v}+o(1).              \tag{1}
$$
The leading constant is absolute. In fact (1) holds on
all of $\mathbb Z$. For each integer $h$ we have
$$
 F_l(j+h,w)=h+F_l(j,3^h w\bmod 2^l).
$$
Multiplying every independent cell word by the indicated
unit preserves the joint law and the formula leaves a
common shift at the end of the composition. Translate
the two inputs to zero and
their difference if $|j_1-j_2|\le R/4$. For larger
differences (1) is trivial since $v\le K$.

## 3. Simultaneous resampling

In one interval let $G$ be its terminal test of the list
after composition, evaluated on independent cell words.
For a block $I$ of cells let $E_I$ average its words and
write $D_I=1-E_I$. The singleton projections commute.
Expanding the product of $E_{\{i\}}+D_{\{i\}}$ over the
cells gives $G=\sum_S G_S$ where $S$ consists of the
indices taking $D_{\{i\}}$. These components are mutually
orthogonal, each depending only on its indexed cells.
Their squared norms sum to at most one.

Take ordered disjoint blocks $I_1,\ldots,I_r$ of whole
cells. Each has a following gap of whole cells before
the next block or the end. Let $u_j,v_j$ be block and
gap lengths in dates, all positive and proportional to
$K$. Then
$$
 \sum_{S:\ S\cap I_j\ne\varnothing\ \forall j}\|G_S\|_2^2
 \le \prod_{j=1}^r \left(C_0\sqrt{u_j/v_j}\right)+o(1).
                                                               \tag{2}
$$
Here $C_0$ depends only on the list bound and the absolute
pair constant. It is independent of the mesh and $r$.

Indeed start two copies at any common vector of exponents,
read independent block words of total length $u$, then the
same gap words of total length $v$. Each scalar increment
on a fresh cell is centered binomial, for every entering
state. Hence the mean absolute difference per coordinate
after the block is at most $\sqrt{u/2}$ by variance.
Use (1) with the fresh gap and sum over coordinates. The
probability $p$ of a different vector after the gap is
at most $(C_0/2)\sqrt{u/v}+o(1)$ after increasing $C_0$.

The left side of (2) equals $\|\prod_j D_{I_j}G\|_2^2$.
Proceed backwards with a function $f(z,V)$ of the entering
state $z$ and the independent future words $V$. Track
$M=\sup_z\mathbb E_V |f(z,V)|^2$. Unused transitions
cannot increase $M$. For a block and its gap let $Y,Y'$
be the two outputs just described at a fixed entering
state. Applying $D_I$ gives squared norm
$$
          \tfrac12\mathbb E|f(Y,V)-f(Y',V)|^2\le2pM
$$
by conditional variance. On disagreement integrate the
future first, using its independence of both outputs.
On agreement the integrand vanishes. Later projections
already applied leave a function of the state and future
alone. This proves (2) by iteration, since $r$ is fixed
when taking the errors. No independence between successive
disagreement events is used.

## 4. Keeping enough light windows

Use the slots in
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/scales|the frequency bound, Section 2]].
Choose rational $\rho$ there and set
$$
 \beta=\frac1{200m},\qquad L>100/\beta
$$
with $L$ a power of two. Next choose an integer $B>100L$
so large that
$$
 Q=\frac{4C_0}{\beta}\sqrt{L/B}<(4L)^{-4m}.
$$
Take $J$ large as required in the frequency bound, to be
increased below, and $n=\lceil1000B L^J/\rho\rceil$.
For large $K$ each cell is shorter than $T/(100B)$ for
every window length $T$.

Retain $S$ for its interval if $|S|\le n^{3/4}$ and, at
every one of the $mn$ cell starts across all intervals,
fewer than $J/(4m)$ windows have more than $\beta B$
slots meeting $S$. Mark using the whole half-open cells
indexed by $S$. The union of any at most $2m$ retained
supports has at least $J/2$ light windows at every start,
since $2m\beta B=B/100$.

For one anchor $a$ and one interval ignore slots outside
that interval. Of those meeting it discard slots not
contained in $[a+2T/L,a+T)$ or touching the last $2T/L$
of the interval or its right endpoint. This removes at most
$4B/L+6<\beta B/2$ possible marks, also when the window
straddles the interval start. If more than $\beta B$
slots met $S$, at least $\beta B/2$ remain.

Each remaining slot gives a block of whole cells in the
interval that meet it, of total length at most $2T/B$.
Choose one such slot per window in any prescribed subset
of windows at this anchor. In increasing size order the
next slot starts no earlier than $a+2T$. There is room
at the right end of the interval as well. Allowing for
the partial cells at both edges leaves a gap of whole
cells of length at least $T/(2L)$ after each block,
including the last. Each nonempty block contains a cell,
so its length has a uniform positive proportional lower
bound at fixed mesh.

For $r$ prescribed windows sample one slot independently
and uniformly among all $B$ slots in each, declaring
ignored or empty choices failures. For each support
exceeding $\beta B$ marks in all $r$ windows, the chance
of meeting all chosen blocks is at least $(\beta/2)^r$.
But for any valid choices the total squared weight meeting
all the blocks is at most $(2C_0\sqrt{L/B})^r+o(1)$ by
(2). Averaging gives weight at most $Q^r+o(1)$ for
exceeding the mark bound in every prescribed window.
For $r=\lceil J/(4m)\rceil$, summing over anchors and
subsets costs at most
$$
                     mn\,2^J Q^r+o(1).                       \tag{3}
$$
The main term is at most $m(1000B/\rho+1)2^{-J}$.
Choose $B,J$ using strict upper bounds. Computing the
cutoff does not require deciding whether an actual
cell boundary coincides with a slot endpoint.

For the size test apply (2) to each single cell and the
whole remaining interval, charging one for the last cell.
If $k$ cells follow, the leading bound is at most
$2C_0/\sqrt k$ for $k>0$. Thus
$\sum_S |S|\|G_S\|_2^2\le1+4C_0\sqrt n+o(1)$.
The squared weight lost to size is at most this divided
by $n^{3/4}$.

## 5. Transfer to the two samples

Increase $J$ until both (3) and the size loss have main
terms below any prescribed positive squared error. Also
require the largest $2m n^{3/4}$ cells together to have
length below $cK$. This holds with slack since a cell
has length at most $2K/n$ for large $K$. Only now choose
$\lambda$ small enough for all the frequency bounds and
the total budget in Section 2 of the main proof. A positive
gap after joining touching cells contains a full omitted
cell or an original positive interval gap. There are
effective lower bounds for both kinds that occur.

Write $H_i$ for the retained sum for $G_i$ in interval
$i$. Each component has modulus at most $2^n$ by expanding
the differences, and $|H_i|\le4^n$. At fixed choices,
the single-run comparison without the bin transfers
$\mathbb E|G_i-H_i|^2$ from the fair law to the actual
one with error $o(1)$. This step uses the **whole**
interval, including cells in discarded components.

In the expansion of any squared partial product
$|\prod_{i<j}H_i|^2$ every term uses at most $2m$
retained supports. Likewise for $b\prod_i H_i$.
The selected-cell comparison with bin in the main proof
therefore transfers these expectations to the law of
independent cells and independent bin with error $o(1)$.
The sum of term suprema is at most $4^{2mn}$, fixed
before taking $K$ large. In particular the actual squared
norm of each partial product is at most $1+o(1)$ by
orthogonality on the fair law.

Replace the single maps by compositions using Section 2.
Then replace $G_j$ by $H_j$ in order. Cauchy-Schwarz with
the preceding product costs at most $(1+o(1))$ times
the marginal norm of the difference, since later tests
and the bin test have modulus at most one. Finally use
the transferred product expectation. Each $H_i$ retained
the empty support, hence has the fair mean of $G_i$,
within $o(1)$ of the requested fair mean.

For target error $e\in(0,1)$ in (P), take both main losses
per interval below $(e/(10m))^2$ and then take $K$ large
for all finite expansion and composition errors. All
residual errors have effective bounds at the fixed choices.
This proves (P).
