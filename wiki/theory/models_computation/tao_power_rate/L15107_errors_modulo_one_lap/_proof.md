---
name: theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_proof
desc: |
  Disjoint pieces of translated first-visit laws give divergence.
  A compact arc off the limiting phases has only finitely many
  relevant endpoints. Group infinite paths by a logarithmic
  label to compare their neighborhood lengths with escape mass.
tags: []
sources: []
created: 2026-12-25T19:39:25Z
updated: 2026-12-25T19:39:25Z
---

# theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_proof

***

Use [[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|the notation of the statement]]. The inputs are
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] for the landing law, [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]] for reciprocal sums,
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]] and [[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]] for first visits, and [[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
for local lengths. We use the separation and inverse law of L14174
with the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]].
The infinite-path cover also uses [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] and [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
The single-set criterion appears in
`paper/parts/p04_backward_tree/arrival_profiles.tex`,
under “Detecting escape without the endpoints”.

## Simple paths and laps

The error adds $\log_2(1+1/(3u))$ at each odd departure $u$
and zero at even departures. On a simple path the contribution
from sites above $R$ is $O(R^{-\beta})$ for some absolute
$\beta>0$. Sum the elementary count of L14150 over dyadic
intervals with the weight $1/u$. This bound passes to an infinite
escaping path. Thus $e(x)$ exists there.

As in [[../library/burda_2026_collatz_error_spectrum/theorem_1|Burda's Theorem 1]], split a
simple path at its least site $y$. The part through $y$ is a first
visit. Its phase lies in $f(K_y)$, where $f(u)=\pi(-\log_2u)$
and $K_y$ is the closed set of first-visit marks. The suffix
errors are a bounded monotone list of simple prefix errors from
$y$, with at most one additional limit. Each $K_y$ is null and
contained in a fixed $[D_*,1]$, $D_*>0$. If the minimum tends
to infinity the whole error tends to zero. Extracting a fixed
minimum or a sequence tending to infinity shows that $\mathcal S$
lies in a countable union of translates of the compact null sets
$f(K_y)$.

Remove all complete laps after first entering a cycle. The path
left is simple, and laps through $1,2$ contribute phase zero. On
an extra cycle of period $a$ with $p$ odd departures the lap
error $b$ satisfies

$$
 0<b=a-p\log_2 3<pd ,
$$

since all odd departures exceed one. If $b/d$ were rational,
irrationality of $\log_2 3$ would imply $b/d=p$. Repeated laps
therefore give a dense set modulo $d$.

## Packing at a point

Let $\rho_y=f_*\mu_y$ for the first-visit law at $y$. Its mass
is $d(y)$, the density visiting $y$. By L15106, for any translate
$\nu$ of $\rho_y$, and any fixed finite union $G$ of open arcs,

$$
 \liminf_{\epsilon\downarrow0}
 M_\epsilon(\operatorname{supp}\nu,G)\gg\nu(G)
$$

with an absolute constant, taking the length inside the union.
Pull back each arc to the logarithmic charts on $[D_*,1]$.
There are boundedly many sheets. Use radius $c_0\epsilon$ on
the mark line with $c_0>0$ small enough for the images to have
radius at most $\epsilon$. Length distortion and overlap
multiplicity are bounded and endpoint trims lose vanishing
mass by atomlessness. The upper bound transfers to the whole
closed image of $K_y$ by the inverse charts as well.

Suppose a closed set contains the supports of a countable
family of such translates that are pairwise mutually singular.
If their masses in an open arc $I$ have divergent sum, its
normalized length there tends to infinity. Indeed take any finite
sublist. By singularity and regularity take disjoint compact
pieces in $I$ retaining at least half of each mass in $I$.
Surround them by disjoint finite unions of open arcs inside $I$.
Add the lower bounds, then increase the finite sublist.

First consider all $y>1$ prime to six reaching one. Then

$$
 \sum_y d(y)=\infty .
$$

In fact the inverse path at one in L14174 has infinitely many
odd sites almost surely. Otherwise it eventually doubles and
its limiting mark belongs to a countable set, of measure zero.
For all sufficiently large $k$ the probability of site $y$
at depth $k=t_1(y)$ is $d(y)/d(1)$. Summing over the odd
sites at these depths proves divergence by monotone convergence.

With $b_y=D_y^{(1)}$ the first-visit mark of $y$ at one, the
image of $\mu_y$ by multiplication by $b_y$ is a submeasure
of $\mu_1$, by appending the path to one. For different such
$y,z$, $b_y/b_z$ is not an integer power of $4/3$. Indeed
the factors besides $y/z$ use only the primes two and three.
The measures $\rho_y$ are therefore mutually singular: on each
pair of logarithmic lifts the comparison reduces to two different
dilates of $\mu_1$, separated by L14174. Their supports lie in
$\mathcal S$ and eventually lie inside every arc about zero.
For each fixed $R$ only finitely many of these targets can be
reached through $[1,R]$, since the members of that interval
reaching one have finite forward orbits. Use the reciprocal bound
for all other paths. Packing proves $0\in B(\mathcal S)$.

Now take an escaping unit $v$, meaning an odd site prime to
three. First visits to $v$ extend without repetition. Thus
$\mathcal S$ contains the supports of all translates of $\rho_v$
by $\pi\mathcal E_n(v)$. At successive odd sites these shifts
approach $\pi e(v)$ through eventually distinct values. The
translated measures are mutually singular, by L14174 on the
lifts. Every open arc meeting

$$
                 \pi e(v)+\operatorname{supp}\rho_v                 \tag{1}
$$

receives mass bounded below from all sufficiently late translates,
by first taking a smaller arc. Thus (1) lies in $B(\mathcal S)$.
It contains $\pi e(v)$ since $1$ belongs to the support of
$\mu_v$. The divergence set is closed by definition.

## Outside the limiting phases

Take a compact arc $J$ disjoint from $\{0\}\cup S_E$.
Simple segments from units with phases in $J$ have only finitely
many endpoints. Otherwise take endpoints tending to infinity.
The reciprocal tail forces an odd departure in a fixed finite
interval. On a subsequence use the same such site. Its path
escapes because it reaches unbounded endpoints. The portions
after that site grow in duration, so the remaining errors tend
to zero. The phases in $J$ would approach $S_E$.

Work in an open arc with closure inside $J$. Discard initial
halvings. If the first odd site is a sufficiently large multiple
of three, discard also its departure and the following halvings
up to the next odd site or endpoint. The phase changes by an
arbitrarily small amount. Ending before another odd site would
put the original phase close to zero. Otherwise the new start
is a unit and the phase lies in $J$.

This leaves finitely many endpoints, apart from finitely many
possible first odd sites. At a fixed endpoint use L15106 on the
first-visit marks. For each exceptional odd start split its list
of simple prefix errors at all departures from sites at most
$R$. There are at most $R$ splits, and the sum of lengths of
the remaining monotone pieces is $O(R^{-\beta})$. Even after
closure and projection their neighborhood length is
$O((R+1)\epsilon+R^{-\beta})$, negligible at $R=\epsilon^{-1/2}$.
Shrink the working arc once more to cover limits and neighborhoods.
This proves boundedness off $\{0\}\cup S_E$ and the claimed equality.

By L14158 each set (1) is the closure of the limiting phases
of unit visitors to $v$. It is perfect and has dimension one by
atomlessness, exact dimension, and finitely many bi-Lipschitz
charts. If there is escape, zero is a limit of the positive
remaining errors at successive odd sites. The closure of the
union of (1) over escaping units is then $B(\mathcal S)$,
which is perfect and of dimension one. Since $B(\mathcal S)$
is contained in $\mathcal S$, it is null. Together with the
lap calculation this gives the criterion.

## The measure of an escaping family

For a union $A$ as in the statement, put $D(x)=2^{-e(x)}$
on $A$. All these marks are in $[D_*,1]$, reducing $D_*$ if
needed. At each fixed $R$ choose one unit $v$ in each escaping
component meeting $[1,R]$, after the common meeting of all
its members through $R$. Choose downstream of previous choices
as $R$ increases. Keep only the representatives in $A$. The
visitor sets are disjoint and their union increases with $R$.
On each, $D(x)=D(v)D_x^{(v)}$. Thus at this cutoff the limiting
measure on the line is

$$
 m_{A,R}=\sum_v (u\mapsto D(v)u)_*\mu_v .
$$

Uniformity over $A$ at fixed $R$ is immediate since there are
only finitely many choices of subfamily. An omitted start in $A$
has its tilted minimum site above $R$, so its upper limiting
frequency is at most the tail at $R$ in L13778. This goes to
zero independently of $A$. Consequently the empirical laws
converge uniformly on intervals to the increasing limit $m_A$,
of total mass the density of $A$. It is atomless and dominated
by $m_E$. The measure $\tau_A=f_*m_A$ has the same mass. Its
support is $S_A$ by (1) and exhaustion of the unit starts.

The translated measures $f_*((u\mapsto D(v)u)_*\mu_v)$ in the
finite sum are mutually singular by the disjoint-branch assertion
in [[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_proof|the proof of L14174]], applied on the
logarithmic lifts. Packing as above gives the lower bound on
each arc at fixed $R$. It is uniform in the subfamily. A fixed
finite grid splitting the circle into arcs of arbitrarily small
$\tau_E$-mass makes the lower error uniform in the arc, by inner
approximation. Take the limit in resolution first, then let
$R$ and the grid precision tend to infinity.

## Cover on an infinite path

For the upper bound use [[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_proof|the proof of L15106]] on
the line with marks $D(z)$ for all $z\in A$. We give the changes
to each step. Put $a(z)=D(z)/z$. For each $k$,

$$
 a(z)=3^{J_k(z)}2^{-k}a(T^kz).
$$

Group the odd $z\le Q$ in $A$ by $\log_2 a(z)$ modulo one.
For each point in the union of $[D(z)-La(z),D(z)]$ in a group,
choose the smallest witness $z$. If $z,z+1$ agree in both
state and count after $k$ steps then $z+1\in A$ and
$a(z+1)=a(z)$. With $j=v_2(z+1)$ the odd part of $z+1$ is
smaller than $z$ since $z>1$. Removing the halvings multiplies
$a(z+1)$ by $2^j$, preserves its group, and gives the interval
in the proof of (1) of L15106 containing the original interval.
Hence every chosen witness fails agreement.

Fix an interval $I$ on the mark line. Among all starts in
each class modulo $2^k$ in the octave, the fraction satisfying
$z\in A$ and $D(z)\in I$ is $m_A(I)+o(1)$, uniformly in $A,I$
and the class.
Use exactly the two blocks $k,l$ of that proof and L13897.
Membership in $A$ is invariant, the discarded steps change
the mark by $O(h2^{-h+k+l})$ in octave $h$, and $m_E$ is
atomless. Use the uniform interval convergence just proved
at both ends of the comparison interval. By L14135 the group
lengths inside $I$ therefore sum to at most

$$
 O(L\sqrt{\ln Q})\,(m_A(I)+o(1)).
$$

The block argument needs no deadline. Bad sites now only fail
the parity block estimate. The residual formula follows from
the identity for $a$ above. Along an escaping path the marks
increase weakly to one. After the exclusions in L15106 the
limiting gap $1-r$ exceeds $\sqrt\epsilon$, so the first crossing
is finite. Every finite prefix has logarithmic sum at most
$\ln(1/\epsilon)$. The integral over bad sites applies by
distinctness, and the good-site transfers charge to a finite
prefix covering all blocks used before the crossing.
At each odd departure the label decreases by $\log_2 3$ modulo
one. By irrationality the bounded inputs in a successful block
supply distinct groups. Division by the same multiplicity as
in L15106 proves the upper estimate on the line. Transfer it
to $F_A$ by the bounded logarithmic charts, enlarging intervals
by $O(\epsilon)$ and using atomlessness of $m_E$. This gives
the uniform arc estimate.

## If the endpoint is retained

For each $y$ close the unrestricted phases of paths ending at
$y$ to get $E(y)$. Let $w(y)$ be the upper limit of
$M_\epsilon(E(y),I)$ on the full circle. On an extra cycle
$w(y)=\infty$. Elsewhere any returns to $y$ add zero phase,
so $E(y)=f(K_y)$ and $w(y)\asymp d(y)$ by L15106. On an
escaping orbit take a site $v$ prime to three after an odd
departure. Every later site has visiting density at least
$d(v)>0$. Conversely if no orbit escapes, the forward orbits
of $[1,R]$ form a finite set. Outside it the cut estimate
in L15106 gives $d(y)\ll R^{-\eta}$. Thus universal convergence
is equivalent to finiteness of $w$ everywhere and its decay to
zero at infinity.
