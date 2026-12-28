---
name: theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_proof
desc: |
  Count cosets and phases in the reduced series, restrict the periods
  when balance is available, then divide by the number of regular
  states per primitive word.
tags: []
sources: []
created: 2026-12-26T19:32:53Z
updated: 2026-12-26T23:01:27Z
---

# theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_proof

***

We prove
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|L15601]].
We use
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
to restrict periods below the square root scale and
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]]
to bound the number of independent parameters on both sides of that
scale.

Let $T(x)=x/2$ for even numerator and $T(x)=(3x+1)/2$ for odd
numerator, on rationals of odd denominator. A binary word W of
length n and weight k gives a periodic point
$$
x_W=\frac{\sum_{i:w_i=1} 2^i3^{\sum_{j>i} w_j}}{2^n-3^k},
\qquad b=b(W)=\operatorname{den}(x_W),
$$
where the first exponent index is zero and the denominator is taken
in lowest terms. The fixed point equation modulo two, followed by
rotation, gives the required parities. Distinct primitive words up
to rotation correspond to distinct cycles of least period n, and b
is constant around the cycle.

Fix a mixed binary word B. Let U be its primitive root, $l=|U|$,
$h=k(U)/l$, and
$$
\beta=\max(\log 2,h\log 3).
$$
Use natural logarithms. Let $d=d_B(W)$ be the least number of
single-letter substitutions, deletions and insertions turning a
cyclic rotation into a power of B, including the empty power. Write
$C_B(W)=d\log b/n$. Fix $A\ge4\beta$ and put
$$
J=1+\left\lfloor(\sqrt{A/\beta}-1)^2\right\rfloor .
$$
For $D=D(n)\to\infty$ and $D\ll\sqrt n$ the number of cycles of
least period n with $D\le d\le2D$ and $C_B(W)\le A$ is
$$
\ll n^{-1+o(1)}(n/D)^J .
$$
If $A<9\beta$, then among all cycles with $d\to\infty$ and $d=o(n)$
of cost at most A one has $d=O(\sqrt n)$.

## Counting the possible states

**Proof.** We give the deduction from the formal series and the
separated edit argument, making the uniform counting step explicit.
Set $F=n/d_U(W)$, so $F\asymp n/D$, since $0\le d_B-d_U\le |B|$.
Write
$$
g_0=\gcd(l,k(U)),\quad a=l/g_0,\quad c=k(U)/g_0,
$$
$$
q=A_0/B_0=\min(2^a/3^c,3^c/2^a),\quad
D_j=B_0^j-A_0^j .
$$
Thus $\log B_0=a\beta$. By
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]],
$k/n=h$ eventually. Indeed $|lk-k(U)n|\ll_B D=O(F)$ and
$\log b\le AF$. In particular $a\mid n$ and
$$
b\mid D_{n/a}.   \tag{1}
$$

Choose a fixed small $\varepsilon>0$, to be specified below. Use the
minimizing tiling and optimal alignment to U from
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof|the marked origin in L15600]].
There are $\gg_{\varepsilon,B}n$ different tile boundaries
satisfying the origin bounds of that lemma. Its proof gives a
positive fraction of starting letters by the two maximal
inequalities, and moving to the next boundary costs multiplicity at
most l. We fix the constants in these bounds. Each of the resulting
states has $|x-x_U|\le1$ for large n by the regular run and
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the boundary estimate (6) of L15512]].
They are distinct by primitivity.

Consider an arbitrary sequence of such states from the words under
consideration, with $n,D\to\infty$. The next arguments take place on
a subsequence. Write $z=x-x_U$. We use the reduced series $\mu_+$
and its evaluation z of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|the zero-slope argument of L15512]]
in the notation of
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof|L15600]].
The groups i are indexed by a primitive lattice direction v and a
rational root exponent $k_i$. The positive integer representing v is
$U_v\asymp F$ and $w_v=\lim aU_v/F>0$. The corresponding polynomial
$P_i$ has degree $e_i$ and divides $1-q^{-t_0 k_i}Y^{t_0}$, for a
fixed common positive integer $t_0$ clearing all root exponents and
root-of-unity orders. Put $u_i=e_iw_v$. By
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof|the degree and group bounds in L15600]],
$$
\#\{i\}\ge2,\qquad \lim \log b/F=\beta\sum_i u_i\le A .   \tag{2}
$$

## Counting the cosets

For each i let $s_i$ count the cosets of $\mathbb Z v$ on which the
partial fractions for $P_i$ have infinite expansion. Each $s_i$ is
positive by reduction. We use the following strengthening of
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof|the separate charges in L15600]]:
$$
\sum_i s_i/u_i\le 1+\varepsilon .   \tag{3}
$$
In its proof simply keep every contributing coset instead of
choosing one per group. On each, the late coefficient sequence has
no $e_i$ consecutive zeros, giving at least $L/(e_iw_v)-O(1)$
demands through weight L. Distinct cosets of one direction are
disjoint, and nonparallel progressions meet at most once. For groups
sharing a coset, after fixing the progression index modulo $t_0$,
the nonzero late contributions are $b_i q^{-t_0 k_i J'}$ with
distinct $k_i$ and fixed nonzero $b_i$. The unit equation argument
of the cited lemma charges each of these to a different mark, after
removing the bounded initial exceptions and classes with more than H
original defects. The latter cost $O((1+L)/H)$ demands since the
finite list of cosets is fixed before H. Letting L and then H tend
to infinity gives (3).

Write $S=\sum_i s_i$. For at least two positive integral parts of S
the sum of square roots is at least $1+\sqrt{S-1}$, by merging parts
and concavity. Hence
$$
(1+\sqrt{S-1})^2
\le\left(\sum_i\sqrt{s_i}\right)^2
\le \left(\sum_i s_i/u_i\right)\sum_i u_i
\le (1+\varepsilon)A/\beta .
$$
Choose $\varepsilon$ so small that
$(1+\varepsilon)A/\beta<(1+\sqrt J)^2$. The definition of J permits
this, and implies $S\le J$.

## The allowed periods

For $V_i=t_0(U_v-k_i)$ we claim that
$$
V_i/\gcd(V_i,n/a)=O(1).   \tag{4}
$$
Indeed $E_i=B_0^{e_i U_v}|P_i(q^{U_v})|$ is an integer of
logarithmic size $e_i U_v\log B_0+O(1)$. Outside a fixed finite set
of primes, $E_i$ divides $D_{V_i}$ locally by the displayed binomial
divisibility. By the proof of
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof|the height calculation in L15600]]
its contribution at the omitted primes has logarithmic size $o(F)$,
and cancellation against the numerator of the evaluated reduced
fraction also costs $o(F)$ on the logarithmic scale. Thus
$$
\log\gcd(b,D_{V_i})\ge e_i U_v\log B_0-o(F).
$$
To see why shared factors cause no loss here, outside the omitted
primes the denominator before reduction contains the full valuation
of $E_i$, and its loss is bounded by the smaller of that valuation
and the numerator valuation. Adding $x_U$ causes no further loss
there. Combined with (1) and
$\gcd(D_{V_i},D_{n/a})=D_{\gcd(V_i,n/a)}$, this gives (4).

## Counting without the polynomial part

There is a fixed positive integer K such that
$$
z\equiv
\sum_i\sum_{j=1}^{s_i}q^{b_{ij}}
\frac{Q_{ij}(q^{U_v})}{1-q^{V_i}}
\pmod{K^{-1}\mathbb Z[1/6]} ,
\qquad |b_{ij}|\ll F .   \tag{5}
$$
Here each $Q_{ij}$ is a fixed rational Laurent polynomial. Indeed
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/directions|the univariate decomposition in L15512]]
is a finite sum of monomial translates of univariate rational
functions. Within each coset use a single representative monomial,
absorbing powers of $X^v$ and fixed constant factors in the
numerator. Partial fractions separate the $P_i$ and we can use the
common binomial denominator above. All remaining finite Laurent sums
evaluate in $K^{-1}\mathbb Z[1/6]$ for K clearing their fixed
coefficients. The representative sequences $b_{ij}$ are $O(F)$
because they are fixed combinations of the lattice basis sequences.
This proves (5). No bound for the number of monomials in the
discarded part is needed once K is fixed.

The rational coefficients, degrees, $t_0,k_i$, K, and the integer
upper bounds on $V_i/\gcd(V_i,n/a)$ and $|b_{ij}|D/n$ can all be
taken from a finite list uniformly over the states being counted. To
justify this, enumerate all finite descriptions of the form above
with $S\le J$, including these fixed bounds and data. If no finite
initial list works eventually, select a sequence of states escaping
the first j descriptions, with n and D tending to infinity. The
preceding subsequence argument supplies one description for every
sufficiently late state in a further subsequence, a contradiction.
This is an existence argument, with no effective size bound for the
list.

For fixed n there are $n^{o(1)}$ choices of the $V_i$ by (4) and the
divisor bound, hence also for the $U_v$. There are $O((n/D)^J)$
choices of the free exponents. For each choice the number of values
of z is bounded. Indeed two possibilities differ by an element of
$K^{-1}\mathbb Z[1/6]$, and since their denominators are prime to
six the difference lies in $K^{-1}\mathbb Z$. We also have
$|z|\le1$. This bounds the total number of states by
$n^{o(1)}(n/D)^J$. Distinct cycles have disjoint state sets, and
each has contributed $\gg n$ states. Division proves the claimed
bound.

If $A<9\beta$, an unbounded ratio $d/\sqrt n$ along sparse words of
growing distance would contradict
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]]
on a subsequence.

## A uniform bound without a prescribed odd fraction

For $d>\sqrt n$ consider sequences with both $d$ and $n/d$ tending
to infinity. In this case $d_U=d+O_B(1)$, so $F=n/d_U\to\infty$ and
$\log b\le AF$. Use the same positive proportion of origins with the
same fixed $\varepsilon$. Omit (1) and (4), which require balance.
Neither the height formula (2) nor the charge for each coset in (3)
assumes (1). Formula (5) follows from the partial fractions without
(4). Each direction used by a group contributes at least one coset.
Count at most J unrestricted positive integers $U_v=O(F)$, in
addition to the at most J exponents of shifts. For fixed data these
give $O(n^J)$ choices since $F=O(\sqrt n)$. The same bounded
multiplicity and distinct-state argument gives $O(n^{J-1})$ cycles.

More precisely a single finite list of descriptions, including
integer upper bounds on all implied constants and multiplicities,
works once $d,n/d$ both exceed a sufficiently large fixed threshold.
Enumerate all the possible finite descriptions. Otherwise choose a
state with $d,n/d\ge i$ escaping the first i descriptions, then
extract the subsequence above. Its one description occurs at a
finite index, a contradiction. The descriptions used above consist
only of rational data, integers and integer bounds. Include the
bounds on $U_v/F$ and $|b_{ij}|/F$ when the period restriction is
dropped. The positive density of admissible origins and their real
bound are uniform past a fixed threshold by the same sequential
contradiction. This argument applies also below the square root with
the period restriction retained. Summing the latter bounds over
dyadic D costs at most $O(\log n)$, absorbed by $n^{o(1)}$. For
$A<4\beta$ there are no words once both variables exceed a fixed
threshold, by the same sequential argument and
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]].
