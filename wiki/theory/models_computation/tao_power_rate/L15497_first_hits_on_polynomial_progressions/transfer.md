---
name: theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/transfer
desc: |
  Keep the residue weight in polynomial exponential sums.
  After the exact lift the low bits have a uniform density
  bound off small exceptional sets. Delayed comparisons
  preserve both clocks through the sparse projection.
tags: []
sources: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/transfer

***

This part of the [proof](_proof.md) works on one regular product
box as specified there. It extends the word and count estimates
of `paper/parts/p02_two_starts/polynomial_samples.tex` (P) and
`paper/parts/p02_two_starts/erased_digits.tex` (E). Use
$w_*=\min w_j$, $D_0$ an ordinary total degree bound and
$$
 R=\lceil N^{2/3}\rceil+16\max_i|j_i|.
$$
A maximal ordinary degree coefficient after substitution is
its original value times $\prod q_j^{\alpha_j}$. Hence
$H_i=o(N)$, $R=o(N)$ and $R/\sqrt N\to\infty$.

## 1. Power saving before conditioning

For a positive even start $t$ and even length $l$, put
$c_t=3^{t/2-R}2^{-t}$ and
$W_{t,l}(Q)=\lfloor c_t Q(\mathbf n)\rfloor\bmod 2^l$.
Use fixed subdivisions with lengths and positive gaps proportional
to $N$ up to bounded rounding. For each monomial join touching
selected cells into runs and count repeated requests once.

Here is the needed conditional version of P,
`prop_sparse_polynomial_words`. Fix $0\le b<w_*$ and
$\xi,\omega>0$. Keep the bin of $(n_j/X^{w_j})_j$ on a grid
of side $X^{-b}$. For each run on a monomial of weight $d>0$
require
$$
 \xi N-O(1)\le\gamma t\le(d-b-3\omega/4)N+O(1).
$$
For sufficiently small fixed $c>0$ and total requested length
at most $cN$, on the prescribed class one may replace all the
words by independent fair words independent of the bin in total
variation up to $o(1)$. A fair word is uniform modulo $2^l$.
One can also observe the fraction $\{c_t Q(\mathbf n)\}$ in
a partition into $2^{o(N)}$ intervals depending on its run word,
using independent uniform fractions in the replacement.
For runs of **one fixed polynomial** of top weight $D$ one has
the same result without the bin, with $b=0$ and upper bound
$(D-\omega)N+O(1)$. A run gives the constituent cell words
by multiplying the word plus fraction by $3^{a/2}2^{-a}$ at
each offset $a$, then flooring and reducing. At most one
fraction cut per offset is needed. Conditional on the fraction
and earlier bits the next bits are permuted by an odd slope.

We give details of the saving. Before conditioning retain
residues modulo $q=\operatorname{lcm}(q_1,\ldots,q_\ell)=X^{o(1)}$
also for the single polynomial. Choose
$$
 0<\zeta\le\min(w_*-b,\omega,\xi)/200,\qquad
 0<c<\zeta/2^{D_0+10}.
$$
For each fixed subdivision choose $0<\beta<c$ with $\beta N$
below half every positive gap and $\sum(l+\beta N)\le2cN$.
Use frequencies $|h|\le2^{l+\beta N}$ on the circle variables
$2^{-l}c_t Q(\mathbf n)\bmod1$.

For each selected monomial combine its nonzero terms $u=h2^{-l}c_t$.
For a single polynomial combine all runs, then use a nonzero
leading coefficient. For each resulting active monomial of
weight $d$ in the first case and each leading one in the second
the coefficient $A$ of the phase satisfies
$$
 X^{-d+b+10\zeta}<|A|<X^{-50\zeta}.
$$
Indeed the upper bound follows termwise. For the lower bound
the valuations lie in separated intervals
$[-t-l,-t+\beta N]$ with gaps tending to infinity. In
`paper/parts/p07_machinery/separation_lemmas.tex`,
`eng_separation` (b),(d), this rules out any recurrent fixed
relation and gives
$$
 \big|\sum u\big|\ge 2^{-o(N)}\max |u|
    \left(\prod |u|_\infty |u|_2 |u|_3\right)^{-1}.
$$
Here $t/2\ge R$ eventually and clearing the power of two in
the denominators gives height $2^{O(N)}$ without changing
the product. The rational Subspace Theorem uses the coordinate
forms with one replaced by the sum at infinity, fixing support
and the maximal coordinate on a subsequence. Singletons are
immediate. The product costs at most $\prod|h|\le X^{2c}$.
The largest term has size at least
$X^{-d+b+3\omega/4-c-o(1)}$, since the buffer contributes
$3^{-R}=X^{-o(1)}$. This proves the bounds uniformly by
passing to fixed supports on any violating subsequence.

For a nonzero frequency vector let $\mathbf n^\alpha$ of
weight $d$ be a maximal-weight monomial in the phase with
coefficient $A$. Retain an arbitrary weight of modulus at most
one depending on the bin and residues. If the monomial is
$n_j$, all other terms omit $n_j$. Geometric summation on
progressions in bins gives a normalized bound
$O(X^{b-w_j}/|A|)$ since $q|A|=o(1)$.

Otherwise write $r=|\alpha|\ge2$, reserve one factor $n_j$
and use another factor $n_i$ for the first difference. Average
over translations by $qv$ in coordinate $i$ with
$1\le v\le U=\lfloor X^{w_i-b-3\zeta}/q\rfloor$. Only a
fraction $O(X^{-3\zeta})$ crosses a bin or box boundary.
Cauchy–Schwarz removes the weight and gives the first
difference with shift $q(v-v')$. Difference another $r-2$
times using the remaining factors except $n_j$. A surviving
term involving $n_j$ must have been divisible by
$\mathbf n^\alpha$, hence is the chosen term by positivity
of weights. The last coefficient of $n_j$ is
$A'(v-v')\prod z$ for the remaining shifts $z$, with
$A'=Aq\prod\alpha_i!$.

For clarity, write $M_i\asymp X^{w_i}$ for side counts and
$L=U(\prod_h M_h^{\alpha_h})/(M_i M_j)$ where the denominator
uses the chosen first and reserved coordinates, counting both
even if equal. At each squaring, Cauchy–Schwarz in the other
coordinates and expansion on the chosen side give the sum over
$|z|<M_a$ divided by $M_a$, always normalizing by original box
size on the intersections. Zero shifts cost
$O(U^{-1}+\sum M_i^{-1})$. A nonzero product up to $L$ has
$X^{o(1)}$ ordered factorizations for fixed $r$, by the
elementary divisor bound, and each $v-v'$ has multiplicity at
most $U$. Thus after raising to $2^{r-1}$ the remaining bound
is a constant times
$$
 \frac{X^{o(1)}}{L}\sum_{u=1}^L
          \min(1,(M_j\|A'u\|)^{-1}),
$$
using distance to the nearest integer and summand one at zero.

Now $L\asymp X^{d-w_j-b-3\zeta}/q$. For
$Q_0=\lfloor LX^{w_j-3\zeta}\rfloor$ we have
$Q_0|A'|\gg X^{4\zeta}$ and $|A'|<X^{-40\zeta}/2$.
A reduced Dirichlet approximant with $Q'\le Q_0$ and
$|Q'A'-a'|\le2/Q_0$ therefore has $a'\ne0$ and
$Q'\ge X^{40\zeta}$. In successive blocks of $\lfloor Q'/4\rfloor$
terms, spacing is at least $1/(2Q')$ modulo one by comparison
with $a'/Q'$. Summing by distance gives
$O(1+Q'\ln(2Q')/M_j)$ per block. Since $L\ge U$ and
$Q'/(LM_j)\ll X^{-3\zeta}$ the displayed bound is
$O(X^{-3\zeta+o(1)})$. Taking the root, the phase mean
including translation error is $O(X^{-\zeta/2^{D_0}})$.
This argument retains $q$ even in the version with $b=0$.

Choose the weight phase separately on every bin and residue
to sum absolute discrepancies. Smoothing each circle with
the Fejér kernel of order $\lfloor2^{l+\beta N}\rfloor$
costs $O(X^{2c-\zeta/2^{D_0}+o(1)})$ for all nonconstant
terms, by their number and the unit coefficient bound. The
constant term gives independent uniform circles with the actual
bin and residue law. The kernel tail beyond $2^{-l-\beta N/2}$
costs $O(X^{-\beta/2})$ by the inverse-square bound on the
kernel. The same neighborhoods of the $2^{l+o(N)}$ word and
fraction cuts have uniform mass $X^{-\beta/2+o(1)}$. Thus
removing smoothing preserves a power saving. Restriction to
the requested system divides these errors by its box mass
$(1+o(1))/\prod q_j=X^{-o(1)}$. This completes the conditional
word estimate.

## 2. A record identity from a delay

Use the anchor and cell update
$$
 A_Q(t,j)=\lfloor 3^{t/2+j}2^{-t} Q(\mathbf n)\rfloor,\qquad
 j\longmapsto j+J_l(3^{R+j} W_{t,l}(Q))-l/2
$$
for $|j|\le R$, with the update equal to the identity outside.
Take $|j|\le R/8$ initially, a single-polynomial admissible run
of length $l+r$ including a delay $r$, and
$l+r\le\omega N/4$. Both lengths are proportional to $N$.
Round the update to $j'$ within error $a=O(\sqrt N)$ on its
covered range, or hold $j'=j$ and take $a=\sqrt l$. Except
on probability $O((1+a)/\sqrt r)+o(1)$ on coverage,
$$
 \mathcal R(A_Q(t,j))=
 \mathcal R(A_Q(t+l,j'))+(0,l,l/2+j'-j).                 \tag{1}
$$
The same bound holds with the update composed over any fixed
subdivision before rounding. Here $Q$ has leading form bounded
below by a positive constant on the box.

Here and below L14135 gives a failure bound
$O((1+d+\sqrt{\ln(2+|I|/(1+3^d))})/\sqrt r)$ for agreement
of site and adjusted count after $r$ fair bits for starts
$x,3^dx+I$ with initial counts $0,d$. The identical pair
needs no bound. Success depends only on the bits because on
count agreement both final slopes on the unread quotient
coincide. Thus one may lift to positive inputs for the estimate.

To check (1), in E, `lem_count_map_comparison` use a fair run
word $w$ and independent fraction $v$. Then the first site on the fair model
$z=3^{R+j}w+\lfloor3^{R+j}v\rfloor$ has fair low bits.
L14135 at $d=0$ removes the floor shift from its $l$-step
count with error $O(\sqrt{(1+R)/l})=o(1)$. Given $v$ and the
first $l$ bits, write $p=J_l(z)$ and
$h=p-l/2+j-j'$. The sites $T^lz$ and the next anchor $z'$
have odd slopes $3^{R+j+p},3^{R+l/2+j'}$ in the remaining
quotient. The second floor multiplies the unrounded first
argument by $P=3^{l/2+j'-j}2^{-l}<1$ since
$\log P=-\gamma l+O(R)$ outside a binomial tail.
Writing $T^lz=3^p2^{-l}z+U_l$ gives
$|T^lz-3^hz'|/(1+3^h)\le U_l+1$. Reverse the sites if $h<0$.
The fresh $r$ bits now give both equalities of E,
`erased_digits_delay`,
$$
 T^{l+r}z=T^rz',\qquad j+J_{l+r}(z)=l/2+j'+J_r(z').
$$
Indeed on the retained event $|h|\le a$ for rounding, and
$\mathbb E|h|\le\sqrt l/2$ for a hold. The offset has bounded
square-root moment since its update $(3^e U+e)/2$ uses a fair
parity $e$ and the contraction factor is
$(1+\sqrt3)/(2\sqrt2)<1$. Averaging L14135 gives the stated
error. The test needs at most $2\cdot3^{2R}=2^{o(N)}$
fraction intervals per word because the second floor adds at
most one cut per first-floor interval. Section 1 transfers it.
The two heights are at least $\omega N-O(R)$ and
$\omega N-\gamma l-O(R)$, so both prefixes avoid $F$.
Subtract their counts and use the common suffix. This proves
(1) for actual records even if successive delays overlap.

For composition, at a boundary $u$ follow the full path from
$3^{R+j}w$. Its current excess $j_u=j+J_u-u/2$ lies in
$[-R/2,R/2]$ and the offset is at most $N^4$ outside $o(1)$,
even starting with $|j|\le R/4$. Compare with the next cell
input $3^{R+j_u}\lfloor3^{u/2}2^{-u}(w+v)\rfloor$. The
slopes agree and the difference is bounded by $N^4+3^{R+j_u}$.
Use L14135 with the next cell's fresh bits and sum over the
fixed boundaries without conditioning on earlier success.
This proves composition as in E, `lem_count_map_composition`.
Comparing two full inputs on the same word gives disagreement
of the composed outputs over length $L$ at most
$O((1+|j-j'|)/\sqrt L)+o(1)$ for $|j|,|j'|\le R/4$.

## 3. Entrance and switches

For one polynomial write $P(\mathbf r+\mathbf q\mathbf v)
=P(\mathbf r)+2^H Q(\mathbf v)$. Parities agree through
$H$ departures even for signed $P(\mathbf r)$, so exactly
$$
 Y=T^H P(\mathbf n)
   =T^H P(\mathbf r)+3^{J_H(P(\mathbf r))} Q(\mathbf v).
$$
For every $\eta>0$, every $l\le w_*N/2$ and every set $E$
of low $l$-bit words,
$$
 \Pr(Y\bmod 2^l\in E)\le C_\eta |E|2^{-l}+\eta+o(1).
$$
Indeed replacing the coordinates of $\mathbf v$ by independent
uniform binary residues costs $O(\sum_j q_j2^l X^{-w_j})$.
The odd multiplier and translation permute residues. Some
coefficient of $Q$ has valuation at most one, so a partial
derivative has a coefficient of valuation at most
$1+\lfloor\log D_0\rfloor$. Uniformly in these polynomials
its valuation is below some fixed $L$ except on Haar mass
less than $\eta$. Otherwise a subsequence with that coordinate
fixed and coefficients converging in $\mathbb Z_2$ gives a
nonzero limit derivative vanishing on mass at least $\eta$
by testing each finite depth. This contradicts the zero-set
bound by induction on dimension and the univariate root bound.
Fix the other coordinates and the chosen coordinate modulo
$2^L$. For derivative valuation $d<L$, subtract the coset
base value and divide by $2^{L+d}$. The resulting polynomial
in the remaining coordinate has odd linear coefficient and
even higher coefficients. Differences preserve binary valuation,
so it permutes every residue ring. This gives $C_\eta=2^{2L}$.

For even $s$ with $\gamma s=\xi N+O(1)$ and sufficiently small
fixed $\xi$, hold from $Y$ for $s-H$ steps using
$r=\lfloor w_*N/8\rfloor$ further bits. The fair calculation
of Section 2 starts here directly from $w$ with zero fraction
and no multiplier. Since $s-H+r\le w_*N/2$, failure costs
$O_\eta((1+\sqrt s)/\sqrt r)+\eta+o(1)$. The new floor argument
is $3^{s/2+j_i}2^{-s}P(\mathbf n)$ plus a nonnegative
$O(2^{-\gamma(s-H)+O(H)})$ by the exact affine formula.
Use L14135 on both possible neighboring floors before selecting
one. The low bits of the anchor on a short positive fraction
of $N$ are asymptotically fair by Sections 1–2. All prefixes
stay above $F$ by $D_i\ge w_*$. The net record shift to
$A_P(s,j_i)$ is $(s,s/2+j_i)$ in the clocks.

Inside a stage ending at $d$ write the truncation as $2^v Q$
with some coefficient of $Q$ odd. At fixed positive distances
from the left stage boundary and $D_i$, dropped terms contribute
exponentially little to the anchor argument. Hence
$A_P(t,j)=2^v A_Q(t,j)+I$ with $-1\le I\le2^v$.
Test every such shift by L14135 on a short positive fraction of
$N$ bits. The density ratio for the multiplied anchor is bounded
by $2^v$ up to $o(1)$ by Sections 1–2. Exact halving then gives
a shift $(v,0)$, reversed on switching back. The comparison and
halvings stay above $F$ by the height margin.

## 4. Transfer of simultaneous tests

Use finitely many possibly overlapping intervals on reduced
polynomials $Q=\sum a_\alpha\mathbf n^\alpha$ as in Section 3.
Each interval must obey the whole single-polynomial allowance.
Every selected cell time must satisfy the monomial margins of
Section 1. Compare products of bounded unit tests of composed
outputs from fixed inputs $|j|\le R/8$, times any unit bin
weight. In the comparison, each cell receives fresh independent
fair words per monomial, shared across its rows. The row input
word is $\sum a_\alpha W_\alpha\bmod 2^l$. It is marginally
fair by the odd coefficient. For any tolerance, a fixed common
subdivision makes the limsup of the error below tolerance.

Here are details of P, `prop_transfer_composed_maps`, with
the new input bounds. Split a test interval into $m$ equal
groups up to bounded rounding and refine by all other cuts.
For a single fair row, increments have conditional mean zero
and variance at most one quarter the length including the
identity convention. The exit probability from $[-R/4,R/4]$
is $O(N/R^2)$. Resampling a group of length $L/m+O(1)$
changes its ending input by $O(\sqrt{L/m})$ in mean. Section 2
on the remaining groups gives squared test change in expectation
$O((m-h)^{-1/2})+o(1)$ for group $h<m$, and at most four
for the last. Thus the sum is $O(\sqrt m)+o(1)$, uniformly
in further fixed subdivisions in its leading constant.

In the orthogonal expansion over independent groups each squared
term occurs twice per group of its support in that sum. Keeping
supports of size at most $m^{3/4}$ gives root mean square error
$O(m^{-1/8})+o(1)$ and supremum at most $3^m$ by expanding
centerings, as in E, `lem_count_map_projection`. The unweighted
squared error transfers on the **conditional sample** by the
whole single-polynomial run estimate. Replace tests in turn,
choosing $m_i$ successively large to absorb the preceding
factor $3^{\sum_{h<i}m_h}$. Each expanded term requests at
most $O(Nm_i^{-1/4})$ steps per monomial for test $i$. Enlarge
the $m_i$ to fit their joint sparse allowance with room for
rounding.

Fill averaged groups with independent fair row words for each
test. On retained groups the floor of a sum can add an integer
of magnitude at most $1+\sum|a_\alpha|$ to a row word. First
compute with zero shifts. Test every possible shift at each
resulting input. A first differing output must be detected in
these tests, which use only retained words and independent
fills. In the fair experiment condition on this row's past.
The input is in range outside $o(1)$, and a shift changes the
site by $3^{R+j}I$ modulo $2^l$. L14135 gives failure
$O(\sqrt{(1+R)/l})=o(1)$. The union bound over fixed tests
transfers by Section 1, sharing each retained word exactly once.
The unshifted terms transfer with the bin weight by the same
estimate. Summing finitely many errors proves the comparison.
