---
name: theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/_proof
desc: |
  Determine optimal gap laws from the expected traffic on a circle.
  Cancel closed slot cycles to count exact routes, then test when
  the resulting permutation must satisfy the integer equations.
tags: []
sources: []
created: 2026-12-27T11:47:29Z
updated: 2026-12-27T11:48:42Z
---

# theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/_proof

***

For [[theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/_index|L16207]]
we keep the total duration and two residue histograms.
The shortcut is $T(x)=x/2$ at even $x$ and $(3x+1)/2$ at odd $x$. Use the positive
odd sites $x_i$ in time order, with
$$
 2^{g_i}x_{i+1}=3x_i+1,\qquad g_i\ge1,\qquad
 S=\sum_{0\le i<N}g_i .
$$
One record contains $N$ gaps. It can be a primitive lap or an open path. A
positive integer trajectory with no repetition leaves every finite set, by
finiteness and determinism.

Use $\lg=\log_2$, $m=3^{k-1}$ and $h_2(u)=-u\lg u-(1-u)\lg(1-u)$. In all entropy
sums set $0\lg 0=0$. At precision $k\ge1$ keep only

* the histogram of the $N$ departures modulo $3^{k-1}$,
* the histogram of the $N$ arrivals modulo $3^k$,
* the single integer $S$.

Erase the pairing, local durations and time order. Even the two histograms can be
read from a single list of odd labels on a lap. For counting, index the source
tokens individually, including equal residues. A route assigns a positive gap to
each token, with the given total, producing the given arrival histogram by the
native congruence. There is no labelling of equal arrival residues.
The native congruence is $y\equiv(3x+1)2^{-g}\pmod{3m}$.
Use the indexing proved in
[[theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/_index|L16206]].
Position $t\bmod L$ denotes $2^{-t}\bmod 3^k$ for $L=2m$.
The position $u$ of $(3x+1)/2$ runs bijectively through odd positions
as $x\bmod m$ varies. A gap $g$ takes this entry to $u+g-1$.
The reference law gives $g$ probability $2^{-g}$ independently of $u$.

With the duration fixed, traffic $c_t$ and stop counts $d_t$ give the
total Kullback-Leibler (KL) cost $A_k$ of selecting any particular
feasible route from the optimal independent laws, and the number
$R_k$ of routes, as follows.
$$
 A_k=\sum_t c_t h_2(d_t/c_t),\qquad
 R_k=\prod_t {c_t\choose d_t}-\prod_t {c_t-1\choose d_t}.                 \tag{1}
$$
An empty position contributes zero entropy and sets the second product to zero.
The subtraction removes closed circulations with no source. These are histogram
statistics.

## 1. A circle with injection and stopping

Let $e_t$ count entries and $d_t$ count arrivals, with both totals $N>0$. An
arrival outside the units fails immediately. A token visits its entry at cost one
shortcut step, then visits the next position at each continuation until it stops.
Count visits with multiplicity, even after wrapping. A feasible traffic vector
must satisfy
$$
 c_t=e_t+c_{t-1}-d_{t-1},\qquad c_t\ge d_t,\qquad \sum c_t=S.       \tag{4}
$$
All positions are cyclic. The first relation determines a vector up to addition of
one common constant. The zero sum of increments guarantees consistency. The last
relation fixes the constant. For routes demand integrality. For example, starting
with unknown $c_{L-1}$, accumulate $e_t-d_{t-1}$ from position 0, then take the
unique shift matching the sum. Section 2 proves sufficiency in integers.

### Entropic optimization

Allow each labelled source $i$ its own probability law $P_i$ on positive gaps.
Require the expected stop histogram $d$ and, initially, expected total duration
$S$. Costs are summed over tokens. Under the fair reference the total KL is
$S-\sum_i H(P_i)$. Here and below entropy is $-\sum P\lg P$. Nonnegativity of KL
follows from $\ln t\le t-1$ applied to likelihood ratios, with equality only at
identical laws. The same bound on countable alphabets follows by summing the
inequality on the positive support, the negative part of KL being summable by that
inequality. A finite mean gives finite entropy by comparison with $2^{-g}$.

With feasible real traffic define
$$
 a_t=d_t/c_t,\qquad b_t=1-a_t
$$
at occupied positions. Set $a_t=1,b_t=0$ at empty ones. The unique optimizer
visits successive positions, stopping at each with probability $a_t$ conditional
on reaching it. Its gap law $P_i^*$ from entry $u$ is
$$
 P_i^*(g)=a_{u+g-1}\prod_{s=0}^{g-2} b_{u+s}.
$$
Its entropy sum is $A_k$ in (1). Every feasible family satisfies
$$
 \sum_i D(P_i\|P_i^*)= A_k-\sum_i H(P_i).                         \tag{5}
$$

Indeed the product of continuation probabilities on a turn is strictly below one
since $N>0$. The laws terminate with finite means. Their traffic solves
$c'_t=e_t+b_{t-1}c'_{t-1}$, with a unique solution by iterating around the circle.
Equation (4) shows it is $c$. Every feasible law has the same expected visits,
stops and continuations, so it cannot use any event assigned probability zero by
the optimizer. The total cross entropy with $P_i^*$ is exactly the sum of
$-d_t\lg a_t-(c_t-d_t)\lg b_t$, proving (5) and uniqueness. In particular a
deterministic feasible route has cost $A_k$ against the optimum, whereas the
optimum costs $S-A_k$ against the fair reference.

For positive $b_t$ let $\rho=(\prod b_t)^{1/L}$, $\psi_0=1$ and
$\psi_{t+1}/\psi_t=b_t/\rho$. The recursion is periodic and gives the explicit
scaling
$$
 \frac{P_i^*(g)}{2^{-g}}=(2\rho)^g f_u\,q_v,\qquad
 f_u=1/\psi_u,\qquad q_v=a_v\psi_v/\rho,\qquad v=u+g-1.          \tag{6}
$$
The exponential factor prices total duration. At zero continuations the direct
stopping formula still solves the problem, with no assertion of finite log
potentials on forbidden paths.

**The bridge with just two marginals.** Start with any solution of the first
relation of (4). Shift all coordinates by $z$ until
$$
 \prod_{t:d_t>0}\left(1-\frac{d_t}{c_t+z}\right)=2^{-L},
 \qquad z>\max_t(d_t-c_t).                                       \tag{7}
$$
At the left boundary some positive stop count exhausts its traffic. Indeed if a
zero-stop position is empty, (4) forces zero continuation at its predecessor.
Continue back to the first positive stop. Thus the product increases continuously
and strictly from zero to one. Equation (6) now has $2\rho=1$ and gives the
ordinary Sinkhorn potentials, including after summing gaps with each given
endpoint. To see optimality without assuming a mean, the log ratio in (6) is
bounded on the allowed endpoints and its expectation is fixed by the two
marginals. Subtraction of that expectation from any candidate's KL against the
fair reference gives its KL against the scaled law. This proves the unrestricted
assertion.

For the first seven gaps from 27 at $k=2$, the traffic and stops are
$(0,1,0,5,2,1)$ and $(0,1,0,3,2,1)$. There are ten routes. For the unconstrained
duration bridge the common addition $z$ satisfies $655297269<2^{30}z<655297270$ by
substitution in (7), which simplifies to $64z^3=(z+1)^2(z+5)$.

### Entropy of the actual record

Choosing a uniform index, write $r_i=x_i\bmod m$. Use the empirical gap law
conditional on $r_i$ as $P_i$ for every token in that class. It has the required
expected stops since a class and gap determine the destination. It has the
required total mean as well. By (5),
$$
 G_k:=N H(g_i\mid r_i)\le A_k.
$$
The difference is the sum of KL divergences in (5) for this empirical family. It
measures the loss from restricting stopping to depend only on current position.

For a native record the visits are precisely the $S$ shortcut outputs, including
each odd arrival once per occurrence. Let $Z$ be a uniformly sampled output over
these dates and $E=Z\bmod 2$. Then
$$
 A_k=S H(E\mid Z\bmod 3^k),\qquad
 A_k-A_{k+1}=S I(E;\lfloor Z/3^k\rfloor\bmod 3\mid Z\bmod 3^k).    \tag{8}
$$
Here conditional mutual information is the fall in conditional entropy after
adding the second observation. Expanding the entropies gives the mean KL between
the refined and coarse conditional laws, hence it is nonnegative. When
$3^k>\max Z$ over the sample, $A_k=0$. Summing (8) therefore identifies the whole
cost with the information supplied by higher trits about the stopping bit. This
interpretation uses integer parity at the real height cutoff.

## 2. Exact integer routes

For nonnegative integer histograms of equal positive mass on the prescribed
entries and exits, (4) with integral $c$ is necessary and sufficient. Its number
of routes is (1).

Label $w_t=c_t-d_t$ continuation slots on the edge from $t$ to $t+1$, and label
the $d_t$ stop slots. Match the $e_t$ sources and $w_{t-1}$ incoming slots at each
position bijectively to its outgoing and stop slots, in $\prod c_t!$ ways overall.
Each matching is a collection of paths and possibly cycles of slots without
sources. For a matching with no such cycle, erasing slot labels gives a route.
Every route has exactly $\prod w_t!d_t!$ such labellings by ordering its
individual continuations and stops at each position.

To count matchings with no cycles, mark an arbitrary subset of their internal
cycles and give weight $(-1)$ per marked cycle. The signed sum over markings is 1
for a matching free of cycles, zero otherwise by binomial expansion. Marked cycles
together use the same number $j$ of continuation slots at every position. Choose
the $j$ slots independently on each edge. They are connected by bijections around
the circle, and the number of marked cycles is the number of cycles of the
resulting permutation on the initial $j$ slots. For $j\ge2$ the signed sum
vanishes. After fixing every bijection except the last, pair the last choices by a
transposition of two output slots. This merges two cycles or splits one. The
unused local matches are independent of this choice.

The $j=0$ term is the full product of factorials. For $j=1$ subtract
$\prod w_t(c_t-1)!$ when every $w_t>0$, and zero otherwise. Dividing by the
labelling factor gives (1), including the empty-position convention. In particular
the ratio of the subtracted term to the first is zero if any continuation is
absent, and otherwise is $\prod(1-d_t/c_t)<1$. This proves sufficiency.

We will use the quantitative bounds
$$
 \frac{A_k}{2}-\lg(1+S/N)\ \le\ \lg R_k\ \le\ A_k,\qquad
 \lg R_k\ge A_k-L\lg(S+1)-\lg(1+S/N).                             \tag{9}
$$
Indeed the subtracted proportion is at most
$1/(1+\sum_{c_t>0}d_t/c_t)\le1/(1+N/S)$ by multiplying the bounds $1-u\le1/(1+u)$.
For $0\le d\le c$ with $c>0$ the binomial probability at its mode $d$ with bias
$d/c$ is between $1/(c+1)$ and 1. This follows by comparing consecutive terms,
with endpoint cases immediate. Also $\binom cd\ge(c/d)^d$ for $d>0$ by the product
of the $d$ ratios $(c-j)/(d-j)$. Combine with the complementary inequality by
multiplication and a square root. These give (9).

At successive precisions for fixed source tokens the sets of admissible gap
assignments are nested by reduction. At sufficiently high precision on an actual
record the route is unique by (8) and (9). For the 41 odd transitions from 27 to
its first visit to 1 iteration and (1) give
$$
 R_1=6648918088649181840,\quad R_4=635040000,\quad
 R_6=768,\quad R_7=12,\quad R_8=1 .
$$
Restoring the integer route from the uniform law on the feasible assignments costs
exactly $\lg R_k$ bits of KL. This law conditions on exact histograms, whereas
Section 1 imposes expected histograms.

## 3. A finite closure test without a prescribed matching

Take a set of distinct positive odd labels with maximum $B_0$ and use the same
list at both ends. Suppose $2^S<2\cdot3^N$ and $3^k>3B_0+1$. Then (4) in integers
is feasible **if and only if** the set is a disjoint union of native odd cycles
with total duration $S$. Indeed a route pairs each $x$ to a unique label $y$ at
the specified residue. The positive integer $2^g y$ is congruent to $3x+1$ modulo
$3^k$ and hence at least $3x+1$. Any strict excess gives a ratio above two. But
$$
 \prod \frac{2^g y}{3x+1}=\frac{2^S\prod x}{\prod(3x+1)}<2.
$$
Thus every equation is exact, the odd endpoints force their valuations, and the
permutation splits into cycles by following its arrows. The converse uses the
native routes. With $\theta=\lg 3$, this duration cap includes
$S=\lceil N\theta\rceil$. The test does not determine primitivity from a coarse
residue histogram. Without a duration cap,
the singleton $\{1\}$ at modulus nine admits gap eight because
$2^8\equiv4\pmod9$, but its integer gap is two.

## 4. Finite examples and limitations

For an actual gap require an odd positive integer departure and arrival, exact
$2^g y=3x+1$, and ordinary halving between odd labels. For the **erased** test
feed the two histograms and total duration alone to (4). Rejection there rules out
even a different matching at that precision. Passing it need not validate any
specified ordering.

### Closed and finite tests

The gap strings on short laps concatenate single digits. A nonintegral result
means the required common shift in (4) is fractional. A deficit means some integer
$c_t<d_t$. A nonunit arrival fails before solving. Rational rows in the table use
integer numerators at a fixed common denominator, as explained below.

| Data | Gaps or length | First rejecting $k$ | Reason |
|---|---|---:|---|
| Native 1 | 2 | none | One route at every precision |
| $3x-1$ at 1 | 1 | 1 | Nonintegral |
| $3x-1$ at 5 | 12 | 2 | Deficit |
| $3x-1$ at 17 | 1112114 | 1 | Nonintegral |
| $3x+5$ at 19 | 113 | 1 | Nonintegral |
| $3x+7$ at 5 | 13 | 2 | Nonintegral |
| $1/17$ | 25 | 3 | Nonintegral after clearing |
| $19/5$ | 113 | 1 | Nonintegral after clearing |
| $5x+1$ at 1, 13, 17 | 14, 115, 133 | 1 | Nonunit |
| $5x+1$ from 7 | 512 odd steps | 1 | Nonunit |
| 445 via 167, with the extra edit at 167 | 17 odd steps | 1 | Nonintegral |
| 445 via 83 | 17 odd steps | 1 | Nonintegral |
| 445 via 41 | 17 odd steps | 2 | Nonintegral |
| $T_M$, $M=10^{12}+3$ fixed | 1 | 1 | Nonintegral |

Here is a direct way to reproduce every finite cell. For each affine row start at
the indicated label, multiply by the indicated coefficient, add its offset and
remove all factors of two. Repeat once per listed digit or for 512 steps. Record
the two lists and sum of valuations. For each $k$ list $1,2^{-1},\ldots,2^{1-L}$
modulo $3^k$ by repeated modular halving, index the native first outputs and
supplied arrivals in this list and apply (4). For instance, at $3x-1$ from 5 the
list of sources is $5,7$. Modulo 9 the native first outputs are $8,2$ with two
steps already spent, leaving one continuation. Neither $8$ nor $2$ is a required
stop modulo 9, so one continuation is insufficient. The plus-seven offset agrees
with 1 modulo 6 and passes the first precision. The native singleton has one
positive gap of given sum, necessarily 2. The five-multiplier trace from 7 has 513
distinct odd labels including a 161-bit endpoint. No infinite behavior is
inferred.

**Rationals.** Using raw rational classes with invertible denominators makes (4)
pass at every precision. The actual rational route proves this. A feasibility test
on these residues alone therefore misses both examples. The least positive odd
lifts of a fixed nonintegral rational cannot remain bounded even on a subsequence.
Otherwise a fixed lift $z$ recurs and the difference of the numerator and $z$
times the denominator is divisible by arbitrarily large powers of three, forcing
equality. For a positive odd integer $x$, once $3^k>x$ the least positive odd lift
is $x$. At $k=6$ the numerator lists $(1,5)$ and $(19,31,49)$ at
denominators 17 and 5 give least positive odd lifts $(1115,1201)$
and $(587,881,593)$ respectively, by reduction modulo 729. For the additional
numerator experiment, clearing a common odd denominator $q$ gives actual numerator
law $2^g y=3x+q$ with integer $x,y$. The listed numerators remain coprime to the
respective denominators. The table rejects the numerator data under the unit
adder. This experiment changes coordinates and is distinct from the raw test. A
bounded integer endpoint cannot be inferred from feasibility alone.

**The 445 relation.** The native record is $445\to167$ at gap 3. Also offer 83 at
gap 4 or 41 at gap 5, using first images $664,656$ respectively and then halving.
Continue natively. For a third closed test take the native exit to 167 and also
replace the next odd record by $167\to125$ at gap 2. The latter is a separate
edit. Otherwise $167$ goes to 251. Each specified return has 17 odd records and 27
shortcut steps, hence ten extra halvings. The single values of $2^g y-3x-1$ off
zero are respectively $-8,-24,-2$ in this description. Following the specified
steps gives distinct labels before return. The relation itself allows branching
and cannot define a unique feedback law.

**One-point change.** The trap fixes $M$ and otherwise follows the shortcut. Its
edited site has native first output $(3M+1)/2\ne M$. The original map takes $M$ to
1 in 162 shortcuts by iteration. Any change at an odd site to another positive
shortcut output followed by ordinary halvings through the next odd arrival is
visible for sufficiently high precision in the single modified odd record. Keeping
its actual gap and endpoint would require equality modulo every power of three and
hence equality as integers. A path avoiding the edit need not reveal it. A finite
deterministic edit cannot create escape in a system with no escape, since an
escaping tail eventually leaves every edited site.

**Scalar test that fails.** For sources 3 and 7, targets 1 and 55, duration 2, the
real product equality $10\cdot22=2^2\cdot55$ holds. Both gaps must be 1. The
native first outputs $5,11$ both have class 2 modulo three while the targets both
have class 1. Thus the bridge rejects even with perfect product balance.
