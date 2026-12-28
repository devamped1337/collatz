---
name: theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations
desc: |
  Bounded swaps preserve odd gaps and parent counts. A fixed
  map with a positive density of escapes is a limit of maps
  sending every start to one. Entire inverse levels at one
  agree to increasing depth. A separate comparison with the
  shortcut keeps the swaps above an arbitrary floor.
tags: []
sources: []
id: L16043
statement: |
  On positive integers let T halve evens and take odd x to
  (3x+1)/2. Use L13795 at modulus one, the convergence part
  of L13806, and L13897 (1),(2) at fixed odd moduli. Use
  binary logs. Write d(W) for the natural density reaching
  one and B_n(W) for the reciprocal sum over all odd starts
  first reaching one after n odd departures. Take
  h(i)=100(sqrt(M+i)-sqrt(M)) with M=10^6, or, on L14700(a)
  with its stated inputs, h(i)=p log(1+i/M) for any fixed
  p>=98/19 and M=ceil(100p). Put R_i=2^h(i).
  For every sufficiently large Y there are maps F_0,F and
  G_j for unbounded positive integers j. Each exchanges T
  outputs on disjoint odd pairs (u,v), 3 not dividing u,
  3 dividing v, u<v<=u+3*2^18, of equal gap to the next
  odd site. Each has O(X^(1-eta)) changed inputs through
  X for some eta>0. All preserve every odd gap and every
  one-step parent count by parity and odd parent count by gap.
  F_0 uses just pairs (u_i,v_i), i>=0, with u_i comparable
  to Y R_i and v_i-u_i<169. F uses them all, G_j just those
  with i<j, in each case adding all disjoint pairs from a
  common list of repairs. F and F_0 have successive odd
  sites u_i from u_0, gaps one or two and limiting odd
  frequency log_3 2 on this escape. Every F orbit reaches
  one or joins it. F_0 creates no cycle. Every G_j orbit
  reaches one and G_j tends pointwise to F.
  With rho=d(T), there is c>0 with rho/2<=d(F_0)<=rho-c/Y
  and rho/2<=d(F)<=1-c/Y. For all these maps including T,
  B_n(W) tends to ln(4/3)d(W)/2 as n tends to infinity.
  Through odd depth floor(log(Y R_j)/2000) F and G_j have
  identical inverse trees at one including integer labels
  and durations. The same holds for F_0 and T with j=0.
  On positive odds let U_W be odd return and
  K_W f(y)=sum_(x>1:U_W x=y) (y/x)f(x), norm_*(f)=sum_y |f(y)|/y.
  Then norm_*((K_(F_0)-K_T)1)=O(Y^(-2)), and for l>=1
  sup_(|f|<=1) norm_*((K_F^l-K_(G_j)^l)f)
  =O(4^l sum_(i>=j) 1/(Y R_i)). Constants may depend
  on the schedule. [map: shortcut T and bounded swaps of odd outputs]
status: proved
tier: 0
depends_on: [L13795, L13806, L13897, L14700]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/_proof|_proof]]: Pair each permanent minimum with a nearby multiple of three.
Override these repairs along a rounded escaping orbit.
Use sparse first hits to select infinitely many places
to stop, and sum the odd-parent difference by octave.

[[theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/evidence/_index|evidence/]]: Certify the finite descent bound and the supply of
repair partners. Replay polynomial escape prefixes and
check ordinary continuations at finite truncations.

***

**A fixed map with a positive density of escapes can be
approximated by maps sending every start to one, even with
exact agreement on more and more inverse levels at one.**

## Statement

On positive integers put $T(2x)=x$, $T(2x+1)=3x+2$. For a map
$W$ halving evens let $U_W$ be its return on positive odds.
The gap at an odd site is the number of $W$ steps to that
return. Let $\tau_W$ count odd departures before first hitting
one, starting at time zero, with infinity on a miss. Put
$$
 d(W)=\lim_{X\to\infty}\frac{\#\{x\le X:\tau_W(x)<\infty\}}X,
 \qquad B_n(W)=\sum_{\substack{x\ {\rm odd}\\ \tau_W(x)=n}}\frac1x .
$$
Use the ordinary-map inputs in **Dependency roles** below.
Use binary logs and choose one schedule, with $R_i=2^{h(i)}$.

* Take $h(i)=100(\sqrt{M+i}-\sqrt M)$ with $M=10^6$.
* Assuming also L14700(a) on its stated inputs, one can
  take $h(i)=p\log(1+i/M)$ for any fixed $p\ge98/19$
  with $M=\lceil100p\rceil$.

For every sufficiently large $Y$ there are maps $F_0,F$ and
$G_j$ for an unbounded set of positive integers $j$ as follows.
Constants may depend on the schedule. A unit means an integer
prime to three.

**Swaps.** Exchange the $T$ outputs of disjoint odd pairs
$u<v\le u+3\cdot2^{18}$, with $u$ a unit and $3\mid v$.
The two original gaps in a pair are equal. Thus every odd
input keeps its gap, and every target keeps its numbers of
parents of each parity. Each odd target keeps its number
of odd parents for every gap. Each map changes
$O(X^{1-\eta})$ inputs through $X$ for some $\eta>0$.

The pairs of $F_0$ are $(u_i,v_i)$, $i\ge0$, where
$u_i\asymp Y R_i$ and $0<v_i-u_i<169$. The map $F$ uses
these pairs and $G_j$ uses just the first $j$ of them,
indexed from zero. Each adds every pair from a fixed list
of repairs disjoint from the pairs it uses, meaning that
an individual repair is added if neither input is taken.

**Orbits.** Under $F_0$ and $F$ the orbit of $u_0$ escapes
with successive odd sites $u_i$, gaps in $\{1,2\}$, and odd
frequency $\log_3 2$ on the shortcut clock. All cycles of
$F_0$ are cycles of $T$. Every $F$ orbit reaches one or
meets this escape. Every $G_j$ orbit reaches one, and
$G_j\to F$ pointwise.

**Loss.** With $\rho=d(T)$, some $c>0$ gives
$$
 \rho/2\le d(F_0)\le\rho-c/Y,\qquad
 \rho/2\le d(F)\le1-c/Y .
$$
All these densities exist. For each of these maps, including
$T$ and each fixed $G_j$,
$$
               B_n(W)\longrightarrow \tfrac12\ln(4/3)\,d(W).
$$

**Inverse data.** Put $H_j=\lfloor\log(Y R_j)/2000\rfloor$.
The inverse trees at one for $F,G_j$ coincide through $H_j$
odd steps, including starting integers, intermediate sites,
and durations. So do those of $F_0,T$ through $H_0$. On
positive odds define
$$
 K_W f(y)=\sum_{\substack{x>1\\ U_W x=y}}\frac yx f(x),
 \qquad \|f\|_*=\sum_y\frac{|f(y)|}{y}.
$$
Then
$$
 \|(K_{F_0}-K_T)1\|_*\ll Y^{-2},\qquad
 \sup_{|f|\le1}\|(K_F^\ell-K_{G_j}^\ell)f\|_*
     \ll 4^\ell\sum_{i\ge j}\frac1{Y R_i}\qquad(\ell\ge1).
$$

## What it says

For fixed $F$, the second error tends to zero even for
$1\le\ell\le H_j$. Yet the limiting reciprocal row at one
stays below that of every $G_j$ by a fixed positive amount.
In the comparison of $F_0$ with $T$ the error on the constant
test is of smaller order than the density loss. Only $F_0$
is asserted to make all changes above a prescribed floor.

## What it does not give

The odd correction $2W(x)-3x$ is positive on units, but
the compensating swaps have negative corrections on some
multiples of three. The maps change the exact odd arrow.
The construction can use sets of unknown computability.
It gives no escaping trajectory for $T$ and does not
determine $\rho$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape/_index|L14416]]
diverts visitors to an eventually odd escape under growing
displacement bounds and stronger local congruence tests.
[[theory/g2_divergence/L14349_rotation_offsets_from_crossings/_index|L14349]]
preserves gaps and prescribes crossing laws with subpower
displacements.
[[theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps/_index|L14415]]
studies the optimal density gain from swapping whole lift
families under its stated hypothesis. Here the displacements
are absolutely bounded, and a single escape at critical
frequency admits arbitrarily long convergent truncations.

**The search behind "new".** The internal comparison covered
the claim lists and related theory and research pages for
odd swaps, displacement, gap preservation, first visits,
and sparse changes. No outside priority search was made.

## Standing

Author-recorded at tier 0. The rounding, repair, and truncation
arguments come from working texts by research writers.
The GPT-6 card author rederived the construction, allowed a
repair to be displaced by a ray pair, and derived the reciprocal
limit directly from the one-step difference. The stated inputs
were read for their scope and used without a new audit. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at modulus one gives positive lower density for visits to the
seed and to one.
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
gives total variation convergence for labels with sparse
defects.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1) and (2)]]
remove fixed residue constraints and bound the error in the
reciprocal rows. Only polynomial growth uses
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
for separation, including its finite and published inputs
through that result.

## How to verify

In the [proof](_proof.md), check the choice of repairs in
Section 1, the uniform separation in Section 2, and the
order of the two selections in Sections 3 and 4. In Section 5
check both partners of a removed repair. In Section 6 take
the summable octave differences before summing in the row
index. Run the [finite checks](evidence/_index.md).

## Roadmap

The fixed-map discontinuity is for bounded changes of the
odd rule. An argument for the original map needs information
beyond these inverse tests or control of the limiting error
uniform in the depth.
