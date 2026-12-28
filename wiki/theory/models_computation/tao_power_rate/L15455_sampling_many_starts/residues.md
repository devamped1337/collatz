---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/residues
desc: |
  An empirical law for a residue class of any size, its
  entropy for base labels and joint limits for several
  classes of one random integer.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/residues

***

This uses the macroscopic case of
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]]. For integer $X$ take $x$
uniform in $[1,X]$, $Q\ge1$ integral, $M$ the number
of eligible starts in its class modulo $Q$ and
$\Pi=\mathcal L(\Lambda(x)\mid x\bmod Q)$. Let $Z_i$ be
independent samples of the limiting augmented law $\mu$
and $\widehat\mu_m=m^{-1}\sum_{i=1}^m\delta_{Z_i}$.
Give the comparison $M$ its exact law independently of
these samples. For $X=lQ+r$, $0\le r<Q$, the size is
$l+1$ with probability $(l+1)r/X$, and $l$ otherwise.

## A single modulus

Uniformly in $Q$ we can couple
$$
 (M,\Lambda(x),\Pi),\qquad(M,Z_1,\widehat\mu_M)
$$
with probability of any mismatch in the first two entries
plus expected total variation of the last entries tending
to zero. When $X/Q$ stays bounded the entire triples
converge to each other in total variation.

Indeed for bounded class sizes represent a class by its
least positive member $y$. At fixed size $m$ this member
is uniform on its interval, either $[1,r]$ or $[r+1,Q]$
where nonempty, and the observed index is independent
uniform among the $m$ members. If $Q>X$ simply take
$m=1$. Intervals of length $o(X)$ have negligible mass,
and on intervals of length comparable to $X$ the ordered
labels at $y+iQ$, $0\le i<m$, converge to independent
draws. Pass to convergent scaled endpoints, discarding
an arbitrarily short initial strip at zero. Put the
observed label first by exchangeability.

When $Q=o(X)$ redraw $x'$ uniformly in the class.
Replacing each class weight $1/M$ by $Q/X$ costs
$O(Q/X)$ in total. Shifts of magnitude below
$\epsilon X$, including repeats, cost $O(\epsilon+Q/X)$.
For larger differences the two-row result gives the
product label masses times the eligible interval length,
up to $o(X)$ per difference by the same endpoint argument.
Summation over $O(X/Q)$ differences and then
$\epsilon\downarrow0$ gives product labels. Applied to
the same atom twice, this proves that its posterior mass
approaches its natural mass in mean square. Finite
truncation and marginal tails now give
$\mathbb E\|\Pi-\mu\|_{\rm TV}=o(1)$. The corresponding
empirical expectation tends to zero by the law of large
numbers and truncation. Since $M$ is determined by the
residue, couple the first two entries with error $o(1)$,
then use the triangle inequality through $\mu$ for the
third. Subsequences give uniformity.

## Entropy

For base labels, or when all clock quotient orders are
bounded by a fixed constant, this implies
$$
 H(\Lambda(x)\mid x\bmod Q)=\mathbb E h_M+o(1),\qquad
 h_m=\mathbb E H(\widehat\mu_m)
$$
uniformly in $Q$. Use any fixed logarithm base. The proof
also holds on the integers of $XI$ as in the statement,
with the actual class size law. On a consecutive interval
the same sampling arguments use its own length and least
eligible representative in each class.

Here are details of the tail step, following the entropy
argument in §8 of
[[theory/models_computation/tao_power_rate/L14122_fixed_lists_of_prescribed_shifts/_proof|the fixed-list comparison]].
Let $P(x)$ be the site at the first minimum of
$2^{t/128}T^t x$. Its law converges to $\pi$ by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]],
also on scaled intervals by subtraction.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814 §6]]
gives $P(2x)=P(x)$, an $O(Y/z)$ bound on odd starts
through $Y$ with $P(x)=z$, and
$\sum_{z>D,\ P(z)=z}1/z\ll D^{-\beta}$ for some $\beta>0$.
Sum over initial powers of two to get the uniform atom
bound $O_I(1/z)$. Thus the entropy of the tail above $D$
is $O_I(D^{-\beta}\ln(2D))$ by summing dyadic intervals,
for the sample and for $\pi$.

The head determines the component. Keep the labels of
$F$ and all components containing a head at most $D$,
lumping all other labels together. The lost entropy,
also after conditioning on the residue, is bounded by
the head tail entropy plus tail mass times the log of
the clock order bound. Indeed on the discarded event
the head determines the base label, and that event
requires a head above $D$. For the limiting law couple
the head and base label by a joint subsequential limit,
which exists by marginal tightness. For the empirical
entropy use independent samples of these pairs and
choose a uniform slot. Conditional on the samples its
label has the empirical law, so the same unconditional
tail bound controls the expected loss. Continuity on
the finite simplex now gives the formula by the coupling.

## The path for nested classes

Take $X=d^R$ with fixed integer $d\ge2$. For $0\le j\le R$
let $\Pi_R(j)$ be the posterior from $x\bmod d^{R-j}$
and extend the path constantly thereafter. Then
$$
 (\Pi_R(j))_{j\ge0}\ \Longrightarrow\
          (\widehat\mu_{d^j})_{j\ge0}
$$
in the supremum total variation metric on convergent
sequences of probabilities. Use **one** sequence of draws.
For fixed $K$ the largest class through $K$ has $d^K$
elements with independent limiting labels, its least
representative uniform independently of the observed
index. List first the observed element and then the
new elements at each enlargement in a deterministic
order given that index. This preserves the independent
limit and gives the first $d^j$ samples at each $j$.
Thus every finite prefix converges in total variation.
Read the remaining path backwards from $R$ to $K$.
The distance to $\mu$ is a nonnegative submartingale by
convexity, so the chance of a maximum above $\epsilon$
is at most $\epsilon^{-1}\mathbb E\|\Pi_R(K)-\mu\|_{\rm TV}$.
Its upper limit tends to zero as $K$ grows. The empirical
limit itself tends almost surely to $\mu$ in variation by
truncation. Approximation by paths equal to $\mu$ beyond
$K$ proves the assertion.

## Several sizes without divisibility

For any fixed finite list of positive integers $m$ take
$Q_m=\lfloor X/m\rfloor$. The joint law of the observed
label and corresponding posteriors converges in total
variation to that of
$$
 \left(Z_0,\left(\frac1m\sum_{j=0}^{m-1}
                          \delta_{Z_{j/m}}\right)_m\right)
$$
with independent draws indexed by $\mathbb Q/\mathbb Z$.
Discard strips of width $\epsilon X$ at the endpoints
and at each $jX/m$. On each remaining interval the
allowed shifts are $tQ_m$ for a fixed run of $m$
consecutive integers $t$. The limiting displacements
$t/m$ across all lists lie strictly within an interval
of length one, since adding them to a fixed interior
scaled point gives values strictly between zero and
one. Distinct values modulo one are macroscopically
separated and coincident ones differ at finite $X$
by $O(1)$ in the integer shifts. For bounded differences
apply the pair bound through $\lfloor(\log_2 X)/2\rfloor$
steps on the interval, before a visit to $F$, to give
label agreement including phases with probability
$1-o(1)$. Keep one row per distinct value and apply
the macroscopic law after translating by the smallest
displacement. Send $\epsilon$ down to zero.
