---
name: theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/_proof
desc: |
  Combine bounded-distance counts with a uniform state bound. A
  logarithmic gap estimate controls bounded denominators for every
  period at exponents at least four.
tags: []
sources: []
created: 2026-12-26T19:33:26Z
updated: 2026-12-26T23:01:27Z
---

# theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/_proof

***

We prove
[[theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/_index|L15621]].
We partition the cycles by distance and its ratio to the length. The
bounds for the two sparse regimes come from
[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_index|L15620]]
and
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_index|L15601]].
Only the extension to every length for the unrestricted count needs
the two logarithmic gap estimates.

Fix a mixed binary comparison word B with primitive root U of length
l. Put $h=k(U)/l$ where $k(U)$ counts ones, and write
$\beta=\max(\log2,h\log3)$. Use natural logarithms. Consider all
cycles of least period n and odd fraction h of the shortcut map on
rationals with odd denominator, $x\mapsto x/2$ for even numerator
and $x\mapsto(3x+1)/2$ for odd numerator. Let b be the reduced
denominator and d the smallest number of individual insertions,
deletions and substitutions taking some rotation of the parity word
to a power of B. Define
$$
Z=\frac{d\log b}{\beta n}.
$$
For $\tau>0$ and $\eta=\eta(n)>0$ tending to zero let
$N_n(\tau,\eta)$ count these cycles up to rotation with
$|Z-\tau|\le\eta$. There is no restriction on d. We use the
following elementary consequence of the prescribed odd fraction. All
cycles under consideration at large n satisfy $b\gg_B n/\log n$.
Indeed, writing the distinct states as $a_i/b$, their signs are
constant. A negative cycle has every state at most $-1$, since a
state in $(-1,0)$ increases until it exits that interval or forever,
with no return. The zero cycle is irrelevant here. Multiplying the
successive ratios gives
$$
n|\log2-h\log3|
=\left|\sum_{i:\,a_i\ {\mathrm{odd}}}\log(1+b/(3a_i))\right|
\ll b\sum_i 1/|a_i|\ll b\log n .
$$
The left coefficient is nonzero. Hence bounded Z forces
$d=O_B(n/\log n)$, with the constant also depending on the cost
bound.

## Two fixed thresholds

Consider either count, with or without the odd fraction prescribed.
At bounded distance use
[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_index|L15620]]
separately for each distance. This yields the upper exponent
$\lfloor\tau\rfloor-1$ for $\tau\ge1$ and excludes each irrational
target because any infinite sequence would have that irrational
limit.

Take $A>\beta\tau$ sufficiently close to retain
$\lfloor(\sqrt{A/\beta}-1)^2\rfloor$ if $\tau\ge4$, and otherwise
take $A<4\beta$. The cost is eventually at most A. When both d and
$n/d$ exceed a sufficiently large fixed threshold, use the uniform
bound in
[[theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/_proof|the last section of L15601]]
based on
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]].
Below four there are no such words. Otherwise their count is at most
$n^{\lfloor(\sqrt\tau-1)^2\rfloor+o(1)}$. This exponent does not
exceed $\lfloor\tau\rfloor-1$. Under the prescribed fraction the
case of bounded $n/d$ is already excluded. This proves the upper
bounds for that count.

## Attaining the integer exponents

Fix an integer $k\ge2$ and use $\log(1/\eta)=o(\log n)$. Write
$n=m l$ with $|B|\mid n$. Put $L=\lfloor m\eta^2\rfloor$, so
$L=n^{1-o(1)}$. Use the first L copies of $U^m$ and choose k copy
indices in disjoint separated fixed subintervals of $(0,1)$ after
division by L. For even k perform $k/2$ pairs of opposite
substitutions, first changing a zero to one, then a one to zero in a
later copy. For odd k begin with an insertion of zero, an upward
substitution and a deletion of one in three different copies,
followed by $(k-3)/2$ opposite pairs. Fix the location within each
copy for each type. The modified prefix has the original length and
weight.

The set of mismatches at displacement l lies within bounded distance
of the k chosen positions and meets each such neighborhood. A
substitution is detected directly, while an insertion or deletion
changes the phase, as in
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_index|L15613]].
This nonempty set lies in a short arc of length $o(n)$, so its
translation stabilizer is trivial. This proves primitivity. The
mismatch locations also recover the k choices up to bounded
multiplicity. There are therefore $\gg L^k/n=n^{k-1-o(1)}$ cycles.

In fact $d=k$. Each edit has a disjoint witness interval of $l+1$
letters with unequal endpoints. Regard the alignment to a power of B
as circular, assigning any initial and terminal insertions to the
cut gap. Each witness needs an edit at a letter or in an interior
gap, even when it crosses the cut. Otherwise it maps to an unchanged
cyclic substring of the target, impossible by l-periodicity. An
empty target requires n deletions. Reversing the changes proves the
other inequality.

The full fixed-point denominator before reduction is $|2^n-3^{hn}|$.
The difference from $x_U$ has the same unreduced denominator and
numerator equal to the difference of the two prefix numerators times
$3^{h(n-lL)}$. This follows by composing the remaining identical
branches. The prefix difference is nonzero by the parity dictionary
and has size $\exp(O_B(L))$ by the affine formula. The power of
three is a unit modulo $2^n-3^{hn}$. Adding back $x_U$ costs only a
fixed factor in denominator, so $\log b=\beta n+O_B(L+1)$. Thus
$|Z-k|=o(\eta)$.

## Attaining the irrational exponents

For the specified words, even $j$, fixed irrational target and
tolerance $(\log n)^{-\rho}$ in the statement, choose $0<\alpha<1$
and $0<s<\log3-1$ with $\alpha s>\rho$. Use
[[theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/_index|L15613]]
at target $\beta\tau$. The constructed cycles have odd fraction h
and $|Z-\tau|\le\beta^{-1}(\log n)^{-\alpha s}$, which is within the
stated window for large n. This gives the matching lower bound.

## Removing the fraction requirement

The lower constructions have exactly the prescribed fraction. For
upper bounds the only remaining case has $n/d$ bounded, hence
$b\le\exp(A n/d)$ bounded.

## Bounded denominators are exceptional

For a fixed b, select one cycle of denominator b for each available
least period $2\le n\le X$. All the chosen states are distinct. The
product estimate of the fixed-fraction argument applied with the
actual odd fractions and summed over those cycles gives
$$
\sum_{n\ {\mathrm{selected}}}\|n\log_3 2\|
\ll b\sum_{\text{chosen states }a/b}|a|^{-1}
\ll b\log X ,
$$
where the norm denotes distance to an integer. There are at most
$X^2$ states and each absolute numerator occurs at most twice. For
each fixed $\delta>0$, only $O_b(\delta^{-1}\log X)$ terms can
exceed $\delta$. Fix any integer $L>1$. Choose $\delta>0$ so that
$2\delta<\min_{1\le j<L}\|j\log_3 2\|$, possible since the logarithm
is irrational. Two periods whose terms are at most $\delta$ cannot
be fewer than $L$ apart, by subtraction. Thus the upper density for
fixed $b$ is at most $1/L$. Let $L$ tend to infinity. The union for
the finitely many possible denominators has density zero, also
relative to multiples of any fixed integer. This proves the density
assertions.

## An estimate at every length

For the finitely many denominators in the remaining case use
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
with the actual count K of ones. For $n>1$ we have $1\le K\le n$.
Thus $|n\log 2-K\log 3|\ge\delta=2^{-53}n^{-79/19}$. At any fixed b
the number of these cycles, counting both signs, is by
[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]]
at most
$$
70b+400(b/\delta)^{H_2(\log_3 2)}=o(n^4).
$$
Here $H_2$ is binary entropy in bits. Indeed $\log_3 2>5/8$ by
$2^8>3^5$. Entropy decreases above one half, and $H_2(5/8)<76/79$ by
$2^{1288}<5^{395}3^{237}$, an integer comparison. Summing over
finitely many b leaves $o(n^4)$. Indeed the exponent is
$(79/19)H_2(\log_3 2)<4$. This is absorbed by the coarse bound for
every real $\tau\ge5$, in particular for integer $k\ge5$, and for an
irrational upper exponent at least four. It yields no additional
irrational lower bound.
