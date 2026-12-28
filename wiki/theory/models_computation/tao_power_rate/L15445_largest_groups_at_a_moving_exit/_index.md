---
name: theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit
desc: |
  The largest group of starts with the same endpoint and odd
  count has an extended limit after scaling. First visits and
  repeats separate escape from extra cycles. Decimal classes
  preserve the peak. No small upper bound on the limit follows.
tags: []
sources: []
id: L15445
statement: |
  On positive integers use T(2y)=y, T(2y+1)=3y+2. Let J_L count
  odd departures through L steps. Put theta=log_2 3, g=1-theta/2,
  kappa=g ln 2, c0=kappa sqrt(2g/pi), u=log_2 K, V=sqrt u.
  Group starts 1<=y<=K by (T^L y,J_L(y))=(x,k), with probability
  p(x,k)=size/K. For integers K tending to infinity and L with
  (L-u/g)/V tending to +infinity take x>=3 and no count cap.
  Let H and R be the largest sizes after splitting each group by
  distinct sites through L or a repeat respectively. Let G be the
  largest unsplit size. Use zero for empty extrema.
  Multiply 3v/(3v+1) over odd departures before first visiting x,
  or forever on an escape. Denote the limiting laws on visitors
  to x and on each escaping component E by mu_x and sigma_E,
  using mass 1/K per start. Components use meeting at any dates.
  Write F_nu(s)=2^(-s) integral over D<=2^s of D dnu(D).
  At any periodic site x put P=least period, Q=odd count per lap,
  d=P-theta Q and B_x(s)=sum over integer r of F_mu_x(s+rd).
  Put A=sup over E,s of F_sigma_E(s), B=sup over periodic x>=3
  and real s of B_x(s). Then V(H,R,G)/K tends to
  c0(A,B,max(A,B)), allowing infinity. The same first two limits
  hold sorting whole groups by absence or presence of a return
  of x in the next ceil(V) steps. A is finite. It is positive iff
  there is escape. B is positive iff there is an extra cycle.
  B is finite iff d_C/(d ln 2) is bounded over cycles C of basin
  density d_C, equivalently iff the coefficients c_x of L14146
  are O(x). For c_*=inf of c_x over x prime to three, kappa d_C
  is at least (35/34)c_* times the sum of 1/(3v+1) over odd v on
  C, hence at least (735/731)c_* d ln 2 on each extra cycle.
  Put s=u-log_2 x-L+theta k. For all dates L>=0, all periodic x
  and counts k, every a>0 and 0<e<1, Vp<=c0 B_x(s)
  (1+O_(a,e)(u^(-1+e)))+O_(a,e)(u^-a), and
  p<=(1+o_a(1))d_C(c0/V+ln(3)/P)+O_a(u^-a). At fixed periodic
  x and the late dates above, uniformly in k, Vp=c0 B_x(s)
  exp(-Z^2/2)+o(1) for Z=2g^(3/2)P(k-u/(2g)-Q(L-u/g)/P)/(dV).
  For m=10^h, 3<=h=O(ln u), on any joint event at those late
  dates write p for its probability and p_b for m/K times its
  size in class b mod m. Optionally require y+1<=K with the
  same joint state when b=4 mod 8. Put D_b=2J_h(b)-h using
  positive representatives. Uniformly for every fixed a>0,
  |p_b-p|<<p(ln u)^(3/2)/V+u^-a. Classes with equal D_b agree
  up to O_a(u^-a). For p>=u^-a and q=ln(2/p), the relative
  error is O_a(|D_b|sqrt(q/u)+(h+D_b^2)q/u). At a fixed cycle
  site for bounded Z, balanced classes D_b=0 have relative
  bias gh(1-Z^2)/(2u)+o(h/u) and the largest absolute relative
  bias is h sqrt(g)|Z|/V+o(h/V). G has the same scaled limit
  with group sizes replaced by m times the least class count.
  At K=3t+1, L=ceil(theta K), b=floor u, h=floor((log_15 b)/2),
  restricting to 3<=x<=K, 0<=k<=K-2b gives limit c0 B for both
  sizes, also requiring x prime to three or taking just the
  paired classes. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14146, L14147, L14316]
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_proof|_proof]]: Hold the cut site fixed when summing over laps. This keeps
the accumulated error independent of the cycle gap. A
conditional binomial comparison handles decimal classes.

[[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/evidence/_index|evidence/]]: Compare first visits plus full laps with direct counts.
Check the phase shift, prefix likelihoods and the six-state
inequality for the basin bound.

***

**One maximum over the joint endpoint and odd count tests
whether every positive start reaches one.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Let $J_L(y)$ count odd departures at dates $0,\ldots,L-1$.
Put
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 \kappa=\gamma\ln2,\quad c_0=\kappa\sqrt{2\gamma/\pi},
 \qquad u=\log_2 K,\quad V=\sqrt u.
$$
Take integers $K\to\infty$ and integer dates $L=L(K)$ with
$$
 (L-u/\gamma)/V\longrightarrow+\infty.                          \tag{1}
$$
For example $L=\lceil5\log_2 K\rceil$ works. Group all
$1\le y\le K$ by $(T^L y,J_L(y))=(x,k)$ and let $p(x,k)$
be the group size divided by $K$. For the maxima take
$x\ge3$ with no other restriction. Set $G_K$ equal to
the largest group size. Within each group separate the
starts with all sites through date $L$ distinct from those
with a repeat. Let $H_K,R_K$ be the respective largest
sizes after this split. Empty extrema below are zero.

A component consists of starts whose paths meet, allowing
different dates. Without a cycle all its paths escape to
infinity. Let $d_E$ denote the density of an escaping
component $E$ and $d_C$ the density of the entire basin
of a cycle $C$. Use the product of $3v/(3v+1)$ over odd
departures $v$ before the first visit to $x$, or forever
on an escape. Write $\mu_x,\sigma_E$ for the respective
weak limits of the measures of these products on visitors
to $x$ and on $E$, using mass $1/K$ per start through $K$.

For any such measure define
$$
 F_\nu(s)=2^{-s}\int_{D\le2^s}D\,d\nu(D),\qquad
 \mathcal V(\nu)=\sup_{s\in\mathbb R}F_\nu(s).
$$
At a periodic site $x\in C$ let $P$ be its least period,
$Q$ the odd count per lap and $d=P-\theta Q>0$. Put
$$
 B_x(s)=\sum_{r\in\mathbb Z}F_{\mu_x}(s+rd),\qquad
 \mathcal A=\sup_{E\ {\rm escaping}}\mathcal V(\sigma_E),
 \qquad
 \mathcal B=\sup_{x\ge3\ {\rm periodic}}\max_{s\in\mathbb R}B_x(s).
$$
Then in the extended nonnegative reals,
$$
 \frac{V}{K}(H_K,R_K,G_K)\ \longrightarrow\
 c_0\big(\mathcal A,\mathcal B,\max(\mathcal A,\mathcal B)\big).
 \tag{2}
$$
The first two limits also hold if one sorts **whole groups**
by absence or presence, respectively, of a return of $x$
to itself in the next $\lceil V\rceil$ steps.

The escape supremum is finite and attained if positive.
It is positive exactly when there is escape. The cycle
supremum is positive exactly when a cycle besides $1,2$
exists. The functions $B_x$ are continuous, $d$-periodic
and translates on the same cycle. Their mean is
$d_C/(d\ln2)$. Thus one site per cycle suffices.
Finiteness of $\mathcal B$ is equivalent both to boundedness
of these means and to $c_x=O(x)$, with $c_x$ the fixed
inverse coefficients of [[theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_index|L14146]] extended
by zero on multiples of three. For
$c_*=\inf_{3\nmid x}c_x>0$ and $m_C=\min C$,
$$
 \kappa d_C\ge\frac{35}{34}c_*
  \sum_{x\in C,\ x\ {\rm odd}}\frac1{3x+1}
 \ge\frac{35}{34}\frac{6m_C}{6m_C+1}c_*\,d\ln2.                \tag{3}
$$
The last coefficient of $c_*d\ln2$ is at least $735/731$
on any extra cycle.

### Uniform bounds and fixed cycles

With $s=u-\log_2 x-L+\theta k$, for every $A>0$ and
$0<\epsilon<1$, uniformly in all periodic $x$, $k$ and
**all** integer dates $L\ge0$,
$$
 \begin{aligned}
 Vp(x,k)&\le(1+O_{A,\epsilon}(u^{-1+\epsilon}))c_0 B_x(s)
                       +O_{A,\epsilon}(u^{-A}),\\
 p(x,k)&\le(1+o_A(1))d_C\left(c_0/V+\ln(3)/P\right)
                       +O_A(u^{-A}).
 \end{aligned}                                                  \tag{4}
$$
For first visits to any $x$ the first inequality holds
with $F_{\mu_x}(s)$ in place of $B_x(s)$. For each fixed
periodic $x$ at the late dates (1), uniformly over $k$,
$$
 Vp(x,k)=c_0e^{-Z^2/2}B_x(s)+o_C(1),\qquad
 Z=\frac{2\gamma^{3/2}P}{dV}
     \left(k-\frac{u}{2\gamma}-\frac QP(L-u/\gamma)\right).
 \tag{5}
$$
These formulae include the ordinary cycle.

### Decimal classes

At dates (1) take any event in the joint endpoint and
odd count and write $p$ for its full probability. For
$3\le h\le C\ln u$ integral with fixed $C$, set $m=10^h$.
Let $p_a$ be $m/K$ times the count in the event with
$y\equiv a\bmod m$. For $a\equiv4\bmod8$ one may also
require $y+1\le K$ with the same joint state as $y$.
Set $\Delta_a=2J_h(a)-h$ using any positive representative.

Uniformly for each fixed $A>0$, with constants allowed to
depend on $C$,
$$
 |p_a-p|\ll_A p(\ln u)^{3/2}/V+u^{-A}.
$$
Classes with the same $\Delta_a$ differ by $O_A(u^{-A})$.
For $p\ge u^{-A}$ and $q=\ln(2/p)$,
$$
 |p_a/p-1|\ll_A |\Delta_a|\sqrt{q/u}+(h+\Delta_a^2)q/u .
$$
At any one group on a fixed periodic site with $|Z|$
bounded, uniformly over the classes,
$$
 \begin{aligned}
 \frac{p_a}p-1&=\frac{\gamma h}{2u}(1-Z^2)+o(h/u)
                       &&(\Delta_a=0),\\
 \max_a|p_a/p-1|&=\frac{h\sqrt\gamma}{V}|Z|+o(h/V).
 \end{aligned}
$$
The limit for $G_K$ and both whole-group return tests
is unchanged on replacing each size by $m$ times the
least count over any nonempty selection of classes.

For the rows
$$
 K=3t+1,\quad L=\lceil\theta K\rceil,\quad b=\lfloor u\rfloor,
 \quad h=\lfloor(\log_{15} b)/2\rfloor,\quad m=10^h
$$
take $3\le x\le K$, $0\le k\le K-2b$. The maximum group
size times $V/K$ and the maximum least class count times
$mV/K$ both tend to $c_0\mathcal B$ as $t\to\infty$.
This holds also restricting $x$ to sites prime to three
and with either reading of the pair requirement, using
all classes or just those congruent to four modulo eight.

## What it says

Every positive integer reaches one if and only if
$G_K=o(K/V)$, even along just one unbounded sequence
satisfying (1). The split tests distinguish the two
ways this can fail. The upper estimate allows the
maximizing endpoint to change with $K$, even between
cycles with arbitrarily small gaps. No prior classification
of a finite path by its eventual behavior enters the counts.

The restricted rows in [[research/kills_and_linear_floor/open_leads|lead 5]]
see cycles alone. By (3) any extra cycle forces the limit
there to be at least $(735/731)c_*\sqrt{2\gamma/\pi}$.
Under absence of extra cycles those counts eventually
vanish, even if there is escape.

## What it does not give

The limits supply no upper bound small enough to exclude
an escaping component or an extra cycle. Even finiteness
of $\mathcal B$ remains open here. The onset of the lower
bound at a fixed site can depend on its cycle. The class
comparison alone gives no relative estimate at a count
as small as $K^{1/5}$ in the restricted rows.

## What was on file and what is new

[[research/kills_and_linear_floor/single_ray_counts|Simultaneous counts at a fixed cycle site]]
proposes the order at a fixed cycle and gives the reduction
of the restricted rows to periodic targets. The estimate
(4) allows a moving target and identifies the exact
supremum. The decimal calculation gives a uniform
comparison on joint events and the leading class bias
at any fixed cycle.

[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
considers first-visit masses at a central date.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
uses a periodic factor for first visits at a fixed target
after summing over odd counts.
[[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_index|L14079]]
detects both obstructions with endpoint ranks after
summing out the count. [[theory/models_computation/tao_power_rate/L14547_equal_counts_in_one_octave/_index|L14547]]
uses pairs of reciprocal draws from an odd octave and
requires simple paths. Here uniform starts through $K$
are grouped by **both** coordinates at a late date and
the largest single cell is measured. Each fixed cycle
contributes a finite peak with its own phase profile.
The disjoint entrances of
[[theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts/_proof|L14440, Section 1]]
already bound basin density below by a constant times
the lap gap. Inequality (3) gives an explicit factor
relative to $c_*$ by using several entrances and a
weighted sum over successive odd sites.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for
moving exits and targets, simultaneous counts, decimal
classes, joint profiles, endpoint ranks, first visits,
lap gaps, basin densities, $B_x(s)$ and $735/731$.
The comparison concerns the corpus. No outside literature
search or claim of priority is made.

## Standing

Recorded at tier 0. The statements and arguments for the
moving peak, decimal classes and cycle bound came from
Astra working notes. A separate Astra reader, independent
of the note writers and the card author, read all three
source arguments and checked the derivation here. The
Astra card author read the same sources, derived the
proof in full and extended the class bias to the entire
date range (1), using the all-date bound on the shorter
samples outside a central band. The earlier results below
were read as inputs at their stated scope. Their proofs
are not rederived here. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
erases the odd modulus with unit step after a fixed
fraction of $u$ steps.
[[theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_index|L14146]]
gives the coefficients and the predecessor comparison.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
bounds their infimum away from zero.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
gives the escaping product law and the exhaustion by
scaled visitor measures in Sections 1 and 2 of its proof.
In `paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
the inputs are `first_arrivals_uniform_size`, `first_visit_minima`,
`strict_size_law`, `strict_bands_error`, `strict_bands_measure`,
`first_arrivals_uniform_row`, `first_visit_series` and
`first_arrivals_at_one`. They give the lower support bound,
the cut and its tail, the strict counts, the marked row,
the measure decomposition and its first moment. The proof
uses the asymptotic reciprocal row only at fixed sites.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_proof|proof]] check the number of
whole laps **before** replacing any strict mass by its
limit. Then check the bounded phase lifts at the shortest
allowed dates, the removal of all cyclic components from
first visits and the uniform upper bound used before
Gaussian averaging in the decimal calculation. The
[[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/evidence/_index|finite checks]] compare
all groups by two counts and check the edge shift, the
likelihood ratios and the arithmetic in the basin bound.

## Roadmap

An upper bound below the absolute cycle threshold on a
subsequence of the restricted rows would exclude extra
cycles. An upper bound $o(K/V)$ for the groups without
a short return along (1) would exclude escape.
