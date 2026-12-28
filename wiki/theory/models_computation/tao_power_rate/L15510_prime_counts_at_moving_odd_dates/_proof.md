---
name: theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_proof
desc: |
  One unused piece of the word permits reading all selected
  sites from the two ends. Sieve the remaining primes for
  each short valuation record. A covariance calculation then
  gives the normal laws and the empirical distribution.
tags: []
sources: []
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_proof

***

For [[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_index|L15510]] use the tilted row of
[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]]. Sections 6–7 of its
[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_proof|proof]] compare disjoint outcomes
given by residues of the start and the divided carry.
We work first on a single row.

## 1. Locating an unused piece

At a cut $a$ between pairs, the initial profile gives $J_a$.
An intermediate odd index $j$ has its departure in $[a,b)$
precisely if $J_a\le j<J_b$. Thus the first unused piece is
determined by $(\Pi,G)$ since $k$ indices occupy at most $k$
pieces. The initial departure may lie in it. For each candidate
piece refine the profile deterministically by keeping only
its own pairs. Each refinement has a paired interval of length
$\gg m$ with bounded spacing. For each exact gcd value and
refined profile restrict to cases selecting that piece, then
sum over the $k+1$ choices. This treats exterior bits as joint
data, with no division by the mass of any exterior string.

The revealed letters locate the selected departures on both
sides by counting from either end. Each corresponding site
before the piece is an affine function of the start, and each
after it is an affine function of the endpoint by inversion.
All slopes are units at primes $p\ge5$. Given the model word
and all $C_p$, (15) in L15508 shows that each selected site
is affine with unit slope in $X_p$. The same is true of $L_p$
unless $v_p(G_*)<v_p(D)$, when it is a unit for every $X_p$.
Here the power weighting leaves the $X_p$ independent and uniform.

## 2. Transferring the complete valuation record

Put $b=k+3$ and first truncate every valuation at a fixed
integer $H\ge2$. At primes $5\le p\le\min(Z,2b)$ keep the
truncated data unconditionally. Among $2b<p\le Z$ call a prime
active if it divides any one of the $b$ variables. Record the
truncated data at active primes and a blank elsewhere. Given
the carries and word, the model activation probability is at
most $b/p<1/2$. Hence by Section 5 of L15508's proof the model
expectation of $\sum_{\rm active} H\log p$ is $O_b(H\log(2Z))$.
Choose $h_m=o(m)$ with $h_m/\log(2Z)\to\infty$ and for now
keep only records with this sum at most $h_m$. The discarded
model probability is $o(1)$ by Markov's inequality.

Fix a proposed active set $A$. Impose blanks off $A$ by (3) in
[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_proof|Section 1 of the proof of L15509]],
taking the integer $s\to\infty$ slowly enough that $s\log(2Z)=o(m)$.
The grouped bounds there apply given the local data on $A$
and the small primes, after conditioning on all carries and
the word. In particular their gap in model mass is $o(1)$ times
the exact mass of each record, uniformly.

For a term of either bounding polynomial let $B$ be the
additional set required active by that term. Let $q$ be the
product of $p^H$ over $A\cup B$ and the small recorded primes.
Then
$$
 \log q\le O_{b,H}(1)+h_m+4H(s+1)\log(2Z)=o(m).
$$
For a given refinement and $G=l$, all data for this term are
functions of $x\bmod q$ and $C/l\bmod q$ by (15) in L15508
and the affine maps of Section 1. Given also the latter
residue, at most $b$ classes of $x\bmod p$ can be active,
even for $p\mid D$. The resulting records on $A$ and the
small primes are disjoint. Thus the last bound in Section 7
of L15508's proof gives a summed absolute error at most
$$
                O_F(m^{-F})\prod_{p\in A\cup B} b/p
$$
over all records on these sets, profiles, and gcd values.
The residue maximum in that bound permits the classes to depend
on the observed data. The finitely many candidate refinements
only change the constant.

In each product of the sieve bound a given pair $A,B$ occurs
at most once. The sum of the products of $b/p$ over their
possible choices is bounded by
$\prod_{2b<p\le Z}(1+2b/p)$, polynomial in $m$ by Section 5
of L15508's proof. The number of sieve products is $O(\log(2m))$.
Choosing $F$ large gives $o(1)$ total transfer error. Bracket
the probabilities of individual records, then sum. The model
gaps have total $o(1)$ by the relative estimate. Since both
laws have mass one, the remaining actual records also have
total probability $o(1)$.

The model chance of some valuation reaching $H$ is at most
$b\sum_{p\ge5}p^{-H}$ by the same slopes. The truncated law
comparison gives this bound up to $o(1)$ in the actual sample.
Letting $H\to\infty$ gives total variation convergence for the
untruncated valuations.

Conversely, suppose $\log Z\ge\alpha r$ on a subsequence for
fixed $\alpha>0$. A positive integer at most $e^{C_0r}$ cannot
have $n>2C_0/\alpha$ distinct prime divisors in
$(e^{\alpha r/2},e^{\alpha r}]$. The model number of such prime
divisors of the start has probability generating function
$$
 \prod_{e^{\alpha r/2}<p\le e^{\alpha r}}
       (1+(t-1)/p)\longrightarrow e^{(t-1)\log 2}
$$
uniformly for $|t|\le1$ by the reciprocal prime sum and the
vanishing sum of $1/p^2$ there. Its probability of exactly
$n$ therefore tends to $(\log2)^n/(2n!)>0$ for fixed integral
$n$. The valuation record distinguishes the two laws.

## 3. Conditional normal limits

Take $\log Z=r/(\log r)^{1/4}$. Each actual odd site is at
most $2^r x$ and $0<L\le y$. With the upper height bound, the
omission of primes above $Z$ costs at most $O((\log r)^{1/4})$
distinct divisors per integer. Omitting two and three costs at
most two. Both errors vanish after division by $\sqrt{\log r}$.

Work in the model conditional on the whole auxiliary word and
$G_*$. Discard the primes dividing $D$. On a given side of
the unused piece, for any two of the observed sites in temporal
order the second is the image of the first by
$$
                        v\longmapsto(3^a v+d)/2^n
$$
with $d>0$, $\log d=O(m)$. Indeed the intervening bits are
known and the initial bit is one. This includes $x$ on the left
and $y$ on the right. Discard also the prime divisors of all
these $d$. Their product together with $D$ has log size $O_k(r)$.
For any such positive integer $A$,
$$
 \sum_{p\mid A}1/p\le\sum_{p\le r}1/p+\frac{\log A}{r\log r}
                       \ll_k 1+\log\log r .
$$
Each count at a discarded prime has probability at most $1/p$
by the conditional slopes. Their contribution divided by
$\sqrt{\log r}$ vanishes in mean, uniformly even at extreme
values of the model gcd.

At the remaining primes $X_p,Y_p$ are independent uniform
residues, independently across primes. Conditioning on $G_*$
only constrains carries at $p\mid D$. On the same side two
sites have disjoint roots and their divisibility indicators
have covariance $-1/p^2$. Opposite sides are independent.
The form $(Y_p-X_p)/G_*$ has a unit coefficient on each
variable, so its divisibility test is pairwise independent
of each single-site test. Every success probability is $1/p$.
Thus all means and variances are
$\log r+O_k(1+\log\log r)$ by Section 5 of L15508's proof,
and the off-diagonal covariances sum to $O_k(1)$.

For a fixed vector $t$ take the dot product with each centered
vector of indicators, divided by $\sqrt{\log r}$. These independent
terms have absolute values $\ll_t1/\sqrt{\log r}$ and total
variance tending to $\|t\|_2^2$. Taylor expansion of their
characteristic functions gives product tending to
$e^{-\|t\|_2^2/2}$, since the sum of third absolute moments
is $o(1)$. This proves the normal limit by the continuity
theorem. All estimates hold along every sequence of conditional
values, hence the bounded Lipschitz test means converge uniformly
in those values.

For the truncated counts multiply the centered test by any
function of $(\Pi',G)$ of modulus at most one. Its expectation
transfers with error $o(1)$ by Section 2. The supremum over
such multipliers is the mean absolute conditional error,
by choosing its sign. Restoring the omitted primes via the
Lipschitz bound gives (3) of the card.

The difference between $\omega(L)$ and
$\omega(y-x)-\omega(G)$ is the number of primes dividing
both $L$ and $G$. These lie among the discarded primes or
the deterministically negligible tails. The same argument
thus handles the replacement. At $z=0$,
$\mathbb E_*\omega(G_*)=\sum_{p\mid D}1/p\ll1+\log\log r$.
Markov's inequality and total variation transfer show that
$\omega(G)/\sqrt{\log r}\to0$ in probability. Halving $y-x$
changes the count by at most one, proving the last replacement
using boundedness of the test.

## 4. Actual starts and the empirical distribution

Use [[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_index|L15509]] with consecutive
odd starts and keep only $\mathcal N_r$. Sections 4 and 5
of its proof discard failures of the multiplier condition and
durations with $\theta r-m>(\log r)^2$ at vanishing conditional
cost. On the other durations the law on the multiplier event
is the row law with $K=\ell=z=0$. Use any fixed compact row
interval ending at $\theta$ and choose the original paired
interval to be the full word with successive disjoint pairs.
For the prescribed $k$ shrink $\epsilon$ so that the length
condition for the refinements holds. The row limits are uniform
on the retained rows and in the chosen dates. Averaging gives
(1) of the card, with no restriction needed on the values of
the test at exceptional starts other than boundedness.

Choose $\epsilon$ small enough for both $k=1$ and $k=2$.
For fixed $t$, the mean of the empirical distribution function
at $t$ tends to $\Phi(t)$ by the one-date assertion. Its second
moment tends to $\Phi(t)^2$ by the two-date assertion since
the diagonal and terms involving endpoints have proportion
$O(1/r)$. These tests use continuity sets of the Gaussian
laws. Convergence in probability holds simultaneously on
every fixed finite grid of normal quantiles. By monotonicity
the supremum error, including both tails, is bounded by the
maximum grid error plus the largest spacing in probability.
Taking the spacing arbitrarily small proves (2).
