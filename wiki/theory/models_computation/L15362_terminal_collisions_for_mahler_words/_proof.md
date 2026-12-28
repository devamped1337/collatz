---
name: theory/models_computation/L15362_terminal_collisions_for_mahler_words/_proof
desc: |
  Separate sums of independent blocks at finer binary precision.
  Convolution gives a collision exponent at the original precision.
  Two finite graphs count exact equalities, with a bound on the
  cost of repairing a word from the outer graph.
created: 2026-12-26T09:32:49Z
updated: 2026-12-26T09:32:49Z
---

# theory/models_computation/L15362_terminal_collisions_for_mahler_words/_proof

***

For [[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|L15362]]
we use the interval dynamics, elementary probability, power
series, and finite Fourier sums. Section 6 uses exact integer
comparisons. No separation theorem for linear forms is needed.

## 1. The lifts

Iterating $qM_{i+1}=pM_i-\sigma w_i$ gives
$$
 q^n M_n=p^n M_0-\sigma C(w).
$$
Conversely the congruence in (a) fixes the first digit modulo
$q$, since $p$ is a unit and $0,1$ are distinct. Subtract its
contribution and divide by $q$. This gives the same congruence
on the remaining word for the integer $M_1$. Induction proves
both existence and uniqueness of the word for its residue.
In particular, for any family of words the integer count over
a complete period $q^n$ equals the family size.

For $\xi>0$ let $g_i=\lfloor\beta^i\xi\rfloor$ and
$y_i=2\{\beta^i\xi\}$ with $\beta=3/2$. Two consecutive tests
give $0\le y_i,y_{i+1}<1$, so
$$
 2g_{i+1}-3g_i=\beta y_i-y_{i+1}
 =\lfloor\beta y_i\rfloor=g_i\bmod2 .
$$
Thus $g_{i+1}=\lceil\beta g_i\rceil$. The backward recursion
is increasing in its terminal value, so a real passing the tests
gives a strict word. For a nonnegative lift $g_0$, the recursion
from terminal value zero realizes the tests by
$\xi=g_0+y_0/2$. If $g_0=0$, only the all-zero word is possible,
and $0<\xi<\beta^{-n}/2$ realizes it. For a fixed floor the
allowed initial width is at most $\beta^{-n}/2$, proving the
infinite assertion. In particular the real set is countable
and has Hausdorff dimension zero.

For the shortcut, the triples $101,110$ respectively give
$8x'=9x+7$ and $8x'=9x+5$. Requiring $x'$ odd forces $x$ to be $9,11$
modulo $16$, respectively. Conversely substitution into the
three steps verifies their parities and odd endpoints. Under
$M=(x+7)/2$ the two classes become $0,1$ modulo $8$ and the
equations become $8M'=9M-w_i$. Thus (a) applies at every
boundary. Omitting the last odd endpoint can lose one triple
from the correspondence.

## 2. Digits, returns, and word counts

Consider $y\mapsto\beta y-\lfloor\beta y\rfloor$ on $[0,1)$.
For a fixed prefix the possible current values form an interval
$[0,b_j)$, initially $j=0$. Indeed, the digit $P_j$ takes the
corresponding part of this interval onto $[0,b_{j+1})$. When
$P_j=1$, choosing zero instead gives the whole interval $[0,1)$.
Larger digits are impossible. No endpoint $b_j$ vanishes since
its reduced denominator is $2^j$, by induction on the odd
numerator. There are infinitely many ones in $P$, since an
eventual string of zeros would multiply a positive remainder
by unbounded powers of $\beta$.

Every factor of a strict word is strict, by starting at its
own current value and using the backward test. A forbidden
factor of (b) fails when started at state zero. Conversely any
failed transition exhibits such a factor starting just after
the last return to zero, or at the beginning. This proves the
description in (b). Every strict word extends by zeros. In
contrast, the unrestricted ceiling recurrence permits every
finite bit string by (a). For instance floor three starts
with $11$, which is forbidden.

Every accepted prefix of length $n$ has an interval of initial
values and the map on it has slope $\beta^n$. Hence the sum of
the image lengths over the prefixes is $\beta^n$. Each length
is at most one and a split needs length greater than $1/\beta$.
Consequently the number of words is at least $\beta^n$ and at
most $1+\sum_{i<n}\beta^{i+1}\le3\beta^n$.

Iterating the endpoint relation gives $f(r)=1$. The first
returns are exactly the words of (b), with one choice at
each allowed length. The final unfinished part has one choice
of each length, including zero. Thus
$$
 \sum_{n\ge0}|\mathcal A_n|z^n=\frac1{(1-z)(1-f(z))}.
$$
Here $f$ is analytic on the unit disk. For $|z|\le r$ the only
solution of $f(z)=1$ is $r$, by the triangle inequality and the
nonzero linear term. It is simple since $f'(r)>0$. Subtract
$1/((1-r)r f'(r)(1-z/r))$ from the right side. The remainder
is analytic on a disk of radius greater than $r$, by isolation
of zeros. Cauchy's coefficient bound gives the limit in (b).
In particular no finite deterministic graph with a designated
initial state and accepting states recognizes the strict words.
Its generating function would be an entry sum of
$(I-zA)^{-1}$ for an integer adjacency matrix $A$. A pole at
$r$ would force a nonintegral rational root $3/2$ of a monic
integer polynomial.

In the symbolic metric, cylinders of length $n$ have diameter
at most $q^{-n}$. The word counts give the stated dimension
upper bounds. The image of uniform length on $[0,1)$ under
the greedy code gives each such cylinder mass at most
$\beta^{-n}$ on the strict tree. Fair bits give mass $2^{-n}$
on the other tree. A set of nonzero diameter $q^{-n}$ lies in
a single length-$n$ cylinder, and points have mass zero.
Summing the mass estimates over any cover gives the reverse
bounds. By (a) the same metrics result from the largest
common residue precision of the lifts.

## 3. Binary series with separated partial sums

All logarithms in this section are base two. Put $Q_n=\|\mu_n\|_2^2$
and $d_0=-\log\|\pi\|_2^2/l$. If $l$ divides $n$, fix the
first $n/l$ symbols. The low $n$ bits are then known. The
next $t$ bits have the law of a translate of $u^{n/l}\mu_t$,
where multiplication by a unit means the image law. This
translation includes the carry from the fixed prefix. Given
only the low residue, the law is a mixture of these translates.
By convexity of squared norm,
$$
 Q_{n+t}\le Q_n Q_t .
$$
Thus $-\log Q_n/n$ tends along multiples of $l$ to its supremum
there, by division into blocks of any fixed such length.
Refining a residue into two children cannot increase $Q_n$,
so the same limit $d$ holds at all lengths. Cauchy's inequality
gives $Q_n\ge2^{-n}$ and matching entire symbols gives
$Q_n\ge2^{-d_0n}$ at multiples of $l$. Hence $d\le\min(1,d_0)$.

### A uniform gain from convolution

Suppose $d<1$ and fix $0<\epsilon<1$. For some $c>0$, every
probability $\nu$ on $\mathbb Z/2^n\mathbb Z$ with
$\|\nu\|_2^2\le2^{-\epsilon n}$ satisfies, for all large $n$,
$$
 \|\mu_n*\nu\|_2^2\le 2^{-cn} Q_n. \tag{1}
$$
This will also hold after multiplying $\mu_n$ by any odd unit,
by applying the inverse unit to both summands.

Read a sample of $\nu$ from its low end. At bit $j$, use the
conditional law given the preceding $j$ bits. Call the date
balanced if both probabilities are at least $\tau$. We choose
$a,\tau>0$ so that, except with exponentially small probability,
at least $an$ dates are balanced.

Indeed, specify a most likely bit at each prefix, breaking ties
deterministically. If there are fewer than $an$ balanced dates
and fewer than $an$ choices of the other bit at unbalanced
dates, the sample is determined by the positions of at most
$2an$ exceptions to the most likely bit. For $0<z<1$ there
are at most $z^{-2an}(1+z)^n$ such sets. Choose $z$ small
and then $0<a<1/4$ small to bound this by $2^{\epsilon n/2}$.
Their total probability is at most $2^{-\epsilon n/4}$ by
Cauchy. At specified unbalanced exceptions, successive
conditioning costs at most $\tau$ per date. The union bound
for at least $an$ of them is $2^n\tau^{an}$. Choose $\tau$
small enough to give exponential decay.

Take $K$ independent samples from $\nu$, independent also
of the binary series. The integer $K$ will be fixed after a
block length $D$, a large multiple of $l$. Outside an event
of exponentially small probability all $K$ samples have the
balance property. Counting incidences, at least $an/2$ dates
then have at least $aK/2$ balanced samples. Group these dates
by their residue modulo $D$, dropping at most $D-1$ dates too
late to start a full block. For all large $n$ one grid has at
least $an/(3D)$ such starts.

Fix a grid and a specified subset of its full blocks of at
least this size. At the start of each specified block require
at least $aK/2$ samples balanced there. These tests are made
in time order, keeping the restricted mass without normalization.
We give bounds for the sum of all $K+1$ variables at one
block conditional on the individual histories.

For a block starting at bit $j$ let $j+s$ be the next multiple
of $l$ at or after $j$. Reveal the series symbols with shifts
below that boundary before the block, and the $D/l$ symbols
starting at the boundary during it. Since $D$ is a multiple
of $l$, this reveals fresh independent symbols in each block.
Earlier symbols are fixed, even when they contribute to later
bits. The fresh contribution to the block, up to a unit, has
the law of $2^s$ times a sample of $\mu_{D-s}$. None affects
earlier bits. Each noise sample reveals its $D$ current bits
conditional on its own past. Carries from low bits are known.
Convolving with the noises is averaging translates. Thus the
conditional norm of the block sum is at most
$$
 B_D=\sqrt{Q_{D-l}}=2^{-dD/2+o(D)}.
$$

At a specified block passing its test the bound improves to
$2\cdot2^{-D/2}$ for $K$ large enough in terms of $D,a,\tau$.
Indeed for a balanced sample and a nontrivial character of
the block group, two independent draws of opposite parity
have phases separated by at least $2\pi/2^D$ on the circle.
Their probability of opposite parity is at least $2\tau^2$.
Consequently the squared modulus of the conditional character
average is at most
$$
 1-2\tau^2(1-\cos(2\pi/2^D))<1 .
$$
The averages multiply over the independent samples at this
history. Choose $K$ so that the sum of the squared moduli over
all nontrivial characters is at most one. Orthogonality gives
the asserted bound.

To multiply the bounds, work backwards. For each individual
history, bound the norm of the restricted suffix law by the
product for the remaining blocks. A failed test gives zero.
Otherwise, for current output residue $v$, take the mixture
over extended histories giving $v$. By the triangle inequality
its suffix norm is at most the suffix bound times the current
probability of $v$. Sum squares over the disjoint residues
$v$. This multiplies the suffix bound by the current block
bound, proving the induction. Partial blocks at the ends cost
at most one. This step never conditions a block on a future
test.

There are at most $D\,2^{1+n/D}$ grids with marked subsets.
The good samples are covered by the corresponding restrictions,
so positivity and the triangle inequality allow that factor in
norm. Relative to $\sqrt{Q_n}$, the log norm after this cost is
at most
$$
 \left(-\frac{a(1-d)}6+\frac1D+o_D(1)\right)n+o_n(n).
$$
Indeed there are $n/D+O(1)$ full blocks and each mark saves
$(1-d)D/2+o(D)$ in the log bound. Here the coefficient error
tends to zero as $D$ grows and the last error is for fixed
$D,K$. Choose $D$ first to make the coefficient negative.
The exceptional event involves only the noises, so its norm
contribution is at most its probability times $\sqrt{Q_n}$.

We have proved exponential decay of
$\|\mu_n*\nu^{*K}\|_2^2/Q_n$. By finite Fourier orthogonality
this is the weighted mean of $|\widehat\nu|^{2K}$, with
weights proportional to $|\widehat\mu_n|^2$ and transforms
given by character sums. Convexity bounds it below by the
$K$th power of the corresponding single-noise ratio. Since
$K$ is fixed, this proves (1).

### Separation forces the rate

Suppose $d<\min(1,d_0)$ and take a large multiple $n$ of $l$.
Resolve just the first $n/l$ symbols to precision $Hn$. The
low $n$ bits have masses $b_x=\mu_n(x)$. For $b_x>0$ let
$\nu_x$ be the conditional law of the next $t=(H-1)n$ bits
of this partial sum. By separation, two such partial sums
agree at full precision precisely for identical symbol lists.
Consequently
$$
 \sum_x b_x^2\|\nu_x\|_2^2=2^{-d_0n}.
$$
Choose $0<\epsilon<1$ with $\epsilon(H-1)<(d_0-d)/2$. The
residues with $\|\nu_x\|_2^2>2^{-\epsilon t}$ have total
squared low mass at most $2^{-d_0n+\epsilon t}$. Add the
independent tail, distributed in these high bits as a unit
multiple of $\mu_t$. For that exceptional part, use the norm
bound $\sqrt{Q_t}$ on the conditional convolution. For the
other residues apply (1). This gives
$$
 Q_{Hn}\le Q_t\left(2^{-d_0n+\epsilon t}+2^{-ct}Q_n\right).
$$
Both terms on the right decay exponentially faster than
$2^{-dHn}$ by the definition of $d$. This contradicts the
same limit at $Hn$, proving (c).

## 4. From exact equality to residues

Use $p=3,q=2$. Take any binary language closed under taking
factors and containing words of every length. Write $a_n$ for
its number of words and use $E_n,R_n$ for its two counts.
An integer equality of pair sums forces the sums of the bits
in each column to agree. Indeed the last column sum is in
$\{0,1,2\}$ and its coefficient $2^{n-1}$ is a unit modulo
three. Recover it, subtract, divide by three, and continue.
The converse is immediate. Splitting at any cut therefore
gives
$$
 E_{s+t}\le E_s E_t,\qquad a_{s+t}\le a_s a_t .
$$
By division into fixed length blocks the respective $n$th
roots tend to their infima $\lambda$ and $\alpha$. For
residues, exact equality and Cauchy's inequality give
$$
 R_n\ge\max(E_n,a_n^4/2^n). \tag{2}
$$
The column argument alone gives no reverse inequality.

Fix $l$ and first allow independent length-$l$ words with
no restrictions across cuts. Form the symbol law $\pi$ by
choosing two independent uniform words $v,w$ of this length
and returning
$$
 D=\frac{C(v)+C(w)}{3^l},\qquad
 \|\pi\|_2^2=E_l/a_l^4 .
$$
Equal values are combined into one symbol. For a multiple
$n$ of $l$, concatenating the two lists of words gives a
pair sum divided by $3^n$. It is the partial sum in (c) for
$u=3^{-l}$, since appending $w$ to $v$ gives
$C(vw)=3^{|w|}C(v)+2^{|v|}C(w)$. Exact equality recovers
all the column sums, hence the individual symbols. Two
different symbol lists have difference with denominator
$3^n$ and nonzero numerator of magnitude at most
$2(3^n-2^n)<2^{3n}$. Thus $H=3$ suffices for (c).

Modulo $2^n$ these partial sums have law $\mu_n$. The enlarged
count is $a_l^{4n/l} Q_n$, since $3^n$ is a unit. By (c)
its $n$th root tends, with $l$ fixed, to
$$
 \max(E_l,a_l^4/2^l)^{1/l}.
$$
For a final remainder of length $s<l$, reduce the congruence
at length $n+s$ modulo $2^n$ and cancel $3^s$. Allowing all
four remainders costs at most $16^s$. The enlarged model
covers every original word because all its factors belong
to the language. Taking the upper limit in length first and
then sending $l$ to infinity gives, with (2),
$$
 \lim_{n\to\infty}R_n^{1/n}=\max(\lambda,\alpha^4/2).
 \tag{3}
$$
On the strict tree $\alpha=3/2$ by (b), giving $81/32$.
Section 6 compares this with $\lambda$.

## 5. The graph error

At outer depth $k$, the longest suffix that is a proper prefix
of a forbidden word suffices as a state, including the empty
prefix. All shorter candidates are suffixes of this one.
Check all forbidden endings on each transition, then keep the
longest remaining candidate. All surviving states accept.

For the inner graph, stop the reader of Section 2 at state
$m-1$, retaining only the reset on zero there. A rejection
exhibits either a forbidden factor of length at most $m$ or
the prefix $P_0\cdots P_{m-1}$. Conversely this graph accepts
only strict words and cannot read that prefix from any state.
Indeed, if the prefix begins at state $j>0$, a first reset
while reading it would require digit zero opposite a one of
the endpoint string starting at $j$. Until then the two
digit strings have agreed. This is impossible since $b_j<1$
and with equal preceding digits its orbit is strictly below
the orbit from one. Without a reset the string reaches the
forbidden advance before completion, also when $j=0$. This
proves the factor description. In particular Section 4 applies
to both graphs.

### Repairing a word

Read a $G_k$ word from state zero in the inner graph. Change
each attempted advance on one at state $m-1$ to zero, marking
the interval of $m$ letters ending there. Earlier rejection
is impossible. Since the most recent return, the letters are
unchanged, so an excessive digit would exhibit an outer
forbidden factor in the original word. Each marked interval
starts at zero and returns to zero after repair. These intervals
are disjoint, and each repaired interval has the same word
$P_0\cdots P_{m-2}0$. For fixed marked ends the map is injective
and translates $C$ by a fixed amount.

For a family $B$ of length-$n$ words put
$$
 S_B(t)=\sum_{w\in B}\exp(2\pi i t C(w)).
$$
Its fourth power integral $\int |S_B|^4$ counts the integer
energy under uniform measure on the circle, and the modular
energy under uniform measure on $t=j/2^n$, $0\le j<2^n$.
This follows by expansion and orthogonality. The translation
above preserves either fourth norm.

In a quadruple from the same repaired family with $j$ marked
intervals, use the same replacement on words one and three,
and independently on words two and four. For each choice in
each interval take $\lfloor m/3\rfloor$ blocks from $000,100$
and fill with zeros. Both triples are returns to state zero
since $P_0P_1P_2=101$ and $m\ge3$. The replacements preserve
$\Delta$, and the resulting quadruple determines the choices
and the original repaired quadruple when the ends are fixed.
Thus each collision in the family yields
$2^{2j\lfloor m/3\rfloor}$ distinct inner collisions. Its
fourth norm is bounded by
$$
 2^{-j\lfloor m/3\rfloor/2} F_k^-(n)^{1/4}
$$
for either count $F$. Sum the norms of the original families
using the triangle inequality. At most $\binom nj$ sets of
ends are possible. The binomial theorem proves (e).

By the odd numerator of $b_m$ and the zeros through index
$k-1$ after the last one,
$$
 1>b_k=\beta^{k-m}b_m\ge\beta^{k-m}2^{-m}.
$$
Hence $m>(1-\log_3 2)k$. Taking $n$th roots in (e) gives
exponential convergence of the two graph rates to the strict
rate for each count.

### Why finite outer graphs overcount

The outer word rate is at least $\beta$ and at most
$|\mathcal A_k|^{1/k}$, by cutting into blocks of length $k$.
The languages are nested, so their rates converge down to
$\beta$. For strictness, at each $k$ some word $w$ in $G_k$
is not strict, since otherwise the graph would recognize the
strict language, contrary to Section 2. From every state
$0^k w0^k$ is allowed and ends at the initial state. Indeed
forbidden words end in one, and every nonempty prefix tracked
by the reader begins with one.

The same path on all four copies is allowed in the graph
counting exact pair equalities by columns. Consider a uniform
accepted path of length $n$ in the one-copy or four-copy graph,
counting distinct letter choices. Put $t=2k+|w|$. Given any
past with at least $t$ columns left, the displayed path has
conditional probability at least $16^{-t}$. It ends at the
initial state, from which all suffixes permitted at any other
state are possible by forgetting the past. There are at most
$16^t$ possible next segments. Strict paths must avoid that
choice on each disjoint segment of length $t$. Thus the
strict count is at most the outer count times
$(1-16^{-t})^{\lfloor n/t\rfloor}$. This proves strictness
of both the word and exact energy rate comparisons.

## 6. The two numerical bounds

The [[theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/_index|integer certificate]]
uses $k=63$. The endpoint digits through index 62 are

```text
101000001001001010000000001000000100001000000100100101000000000
```

The last one gives $m=54$. The suffix calculation of Section 5
gives the following outer transitions, numbering the states by
prefix length $j=0,\ldots,62$. At $j<62$ use the endpoint rule
of Section 2. At $62$ allow only zero, returning to zero.
For example, the one-copy rate is the unique $r_+>1$ solving
$$
 \sum_{i=0}^{61} P_i r_+^{-i-1}+r_+^{-63}=1.
$$
The left side is strictly decreasing and the finite check puts
$r_+$ strictly between $3/2$ and $3/2+10^{-11}$. To see the
rate, set $v_{62}=1/r_+$ and
$v_i=(P_i+v_{i+1})/r_+$ backwards. The equation gives $v_0=1$,
so $v$ is a positive right eigenvector. Comparing the vector
of ones with multiples of $v$ proves the rate.

For the inner graph remove the advance from state 53 on one,
discarding the unreachable states. In either graph start at
four zero states. For each allowed ordered bit column with
equal pair sums, append an edge to its successor tuple. Sort
the two states within each pair and then the two pairs.
These permutations give bijections of continuations by the
same permutations of the columns. Keep every edge with its
multiplicity, even when several columns have the same sorted
successor. With rows indexed by reachable tuples, the entry
at the root of $A^n\mathbf1$ for the resulting adjacency
matrix $A$ counts precisely the **integer** energy.

The two matrices $A_-,A_+$ have $6034,8505$ rows respectively.
All-zero columns allow continuation at every row. For the
positive vectors $v_\pm=A_\pm^{179}\mathbf1$, the certificate
checks on every row
$$
 \begin{aligned}
 257222225720195\,v_-&<10^{14} A_-v_-,\\
 10^{14} A_+v_+&<257222225722566\,v_+ .
 \end{aligned}
$$
The minimum ratio $(A_-v_-)_i/(v_-)_i$ bounds the inner rate
from below, and the maximum ratio for $A_+$ bounds the outer
rate from above. This follows by iterating the inequalities
and comparing positive vectors with $\mathbf1$. Finitely many
strict comparisons keep both bounds strict. Inclusion gives
the interval in (d) for $\lambda$. Its lower endpoint exceeds
$81/32$, so (3) transfers the interval to the modular rate.
The strict upper bound on the limiting root gives the asserted
big-O estimate after increasing its constant for finitely many
initial lengths.
