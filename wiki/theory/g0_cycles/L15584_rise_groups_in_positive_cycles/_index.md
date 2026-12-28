---
name: theory/g0_cycles/L15584_rise_groups_in_positive_cycles
desc: |
  On a positive cycle count only maximal odd runs of length
  at least two. Their number grows at least as the four-thirds
  power of the log odd period divided by a cube root of a
  second logarithm. Few geometric windows can concentrate
  three quarters of their rises in a fixed number of groups.
  On a finite path one can count only groups above a chosen
  length and charge the remaining rises to the initial height.
tags: []
sources: []
id: L15584
statement: |
  Use binary logs. Let x_i be a positive odd cycle of least
  period p>1 for 2^a_i x_(i+1)=3x_i+1 with a_i>=1. Write
  t=floor(log p), L(v)=ceil(log(2v)), alpha=log 3, g=alpha-1.
  A rise has a_i=1. Let m count maximal cyclic groups of
  consecutive rises. Thus m counts maximal shortcut odd runs
  of length at least two. Number rises from one starting at
  the least site.
  (a) For K>=2 integral, t>=512 K^3 L(K) implies m>Kt/3.
  Always m>t^(4/3)/(14 L(t)^(1/3)), with 13 replacing 14
  for t>2^19.
  (b) Fix integers rho>=2 and K>=3 and a real fraction
  1-1/alpha+g/((rho-1)alpha)<theta<=1. Take powers J of rho
  with J>=2^(t/100), rho J<=p/4. Count windows of rises
  J+1 through rho J in which at most K-2 groups can cover
  at least a theta fraction of the rises, clipping groups
  to the window. The count is O_{rho,theta}(K^3 L(K)).
  (c) For rho=4 let n be the number of groups in a window.
  If in at least a fixed fraction eta>0 of these windows at
  most C n^gamma groups cover three quarters of the rises,
  C>=1 and 0<gamma<1 fixed, then
  m >>_{eta,C,gamma} t^(1+1/(3gamma))/L(t)^(1/(3gamma)).
  (d) Write k_min,k_max for least and greatest group
  lengths. For R>0, beta>=0, if k_max<=R k_min^beta then
  m>2^t/(4R(13(t+3))^beta). If between successive groups
  every sum of a_i-alpha on the intervening falls is at
  most p^(1-z), 0<z<=1, then
  m>min(2^t/(104(t+3)),2^(zt/2)/sqrt(8)).
  Parts (a) to (d) use L14700(a) for the minimum.
  (e) On a finite path x_0,...,x_N of odds >=3 under the
  same rule with distinct targets x_1,...,x_N, number P>=1
  rises from one. Take groups maximal within the path. Fix
  an integer k>=1. Write b_k for the number of groups with
  length >=k (long groups), R_k for any upper bound on the
  number of rises in shorter groups, H=log(x_0+1), and
  v=floor(log(P/(H+1+R_k))). For v>=1 and integral K>=2,
  v>=1024 K^3 L(K) implies b_k>Kv/3. Also
  b_k>v^(4/3)/(19 L(v)^(1/3)), with 14 above 2^23 and 13
  above 2^25. For k=1 the bounds of (a) hold with v,b_1.
  (f) Among powers of four J>=300H with 4J<=P, at most
  floor((1400 L(K)+4231)K^3/2) windows J+1 through 4J
  admit <=K-2 groups covering >=9J/4 rises (K>=2 integral).
  Use 4000 for K>=27. If on at least a fixed fraction eta>0
  of all these windows <=C n^gamma long groups cover that
  many rises, n counting long starts at J+2 through 4J,
  C>0 and 0<gamma<1 fixed, the bound of (c) holds for
  b_k with t replaced by floor(log(P/(H+1))) sufficiently
  large. Determine length before clipping to each window.
  (g) Under the length condition of (d), b_1>=P/(R H^beta),
  strictly for beta>0. If each fall block has sum of
  a_i-alpha at most P^(1-z), 0<z<=1, then
  b_1>min(P/(2 log(x_N+1)),P^(z/2)/sqrt(2)).
  (h) On a least lap write S=sum a_i, y_i=sum_{j<i}a_j-iS/p
  and ell=ceil(log(2p)). In each cyclic component above a
  common level between min y inclusive and max y exclusive,
  take a highest point through the first exit. The segment
  b_k counts sum to at most the cyclic long group count.
  At a global profile maximum, H<min(14 ell+26,7 ell+52)
  using L14700(a) for the minimum.
  [map: positive odd returns of 3x+1]
status: proved
tier: 0
depends_on: [L14700]
created: 2026-12-26T20:35:17Z
updated: 2026-12-26T20:35:17Z
---

# theory/g0_cycles/L15584_rise_groups_in_positive_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_proof|_proof]]: Encode each selected rise window by positive integers with
large total weight at three places. Match derivatives of
polynomials across the places and cut in one degree box.

[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/boxes|boxes]]: Bound coefficient heights and count perturbed intersections
with multiplicity in a box of individual degree bounds.
The degrees can grow by an arbitrary common factor.

[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/counts|counts]]: Count exceptional powers from the separation estimate.
Sum over group thresholds and check the constants at every
size, using finite intervals and an algebraic tail.

[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence/_index|evidence/]]: Check the height, probability and scale constants with
rational arithmetic. Test the three-place product on
all selections of groups in short integer paths.

***

**Even after discarding all singleton odd runs, the number
of remaining runs grows faster than the logarithm of the odd
period. The bounds below are effective.**

## Statement

Write $\log=\log_2$, $\alpha=\log 3$, $g=\alpha-1$ and
$L(v)=\lceil\log(2v)\rceil$. Consider positive odd integers
in a cycle of least odd period $p>1$ with
$$
 2^{a_i}x_{i+1}=3x_i+1,\qquad a_i\in\mathbb Z_{\ge1}.
$$
Put $t=\lfloor\log p\rfloor$. Call $a_i=1$ a **rise**.
It increases the site. All other steps decrease it.
Let $m$ count the maximal cyclic groups of consecutive rises.
Equivalently, under the shortcut map that halves even inputs
and takes odd inputs to $(3x+1)/2$, count maximal odd runs
of length at least two. Number rises from one in the lap
starting at the least odd site.

**(a) Number of groups.** For every integer $K\ge2$,
$$
 t\ge512 K^3 L(K) \quad\Longrightarrow\quad m>Kt/3 .
$$
For all $t\ge1$,
$$
             m>\frac{t^{4/3}}{14 L(t)^{1/3}} .
$$
One may replace $14$ by $13$ for $t>2^{19}$.

**(b) Concentration in windows.** Fix an integer $\rho\ge2$
and a real $\theta$ with
$$
                 1-\frac1\alpha+\frac{g}{(\rho-1)\alpha}
                  <\theta\le1.
$$
Use powers $J$ of $\rho$ with $J\ge2^{t/100}$ and
$\rho J\le p/4$. Each window consists of rises numbered
$J+1$ through $\rho J$. Count groups after intersecting
them with the window. For every integer $K\ge3$, at most
$$
                        O_{\rho,\theta}(K^3 L(K))
$$
windows admit a choice of at most $K-2$ groups containing
at least a fraction $\theta$ of the window's rises.
The groups need not be adjacent.

**(c) A consequence.** Use $\rho=4$. Fix $0<\eta\le1$,
$C\ge1$ and $0<\gamma<1$. Suppose in at least a fraction
$\eta$ of these windows, with $n$ groups in the window,
at most $C n^\gamma$ groups contain at least three quarters
of its rises. Then
$$
     m\gg_{\eta,C,\gamma}
         \frac{t^{1+1/(3\gamma)}}{L(t)^{1/(3\gamma)}} .
$$

**(d) Two other restrictions.** If the least and greatest
rise group lengths satisfy $k_{\max}\le R k_{\min}^\beta$
for $R>0$, $\beta\ge0$, then
$$
                m>\frac{2^t}{4R(13(t+3))^\beta}.
$$
If between each group and the next the sum of $a_i-\alpha$
over the intervening falls is at most $p^{1-z}$, $0<z\le1$,
then
$$
          m>\min\left(\frac{2^t}{104(t+3)},
                       \frac{2^{zt/2}}{\sqrt8}\right).
$$

**(e) Long groups on a finite path.** Now take any finite
path $x_0,\ldots,x_N$ of odd sites at least three under the
same rule with distinct targets $x_1,\ldots,x_N$. This allows
a simple segment or one least lap from an arbitrary site.
Number its $P\ge1$ rises from one. Form maximal groups of
consecutive rises within the path, without joining the ends.
For an integer $k\ge1$ call a group long if it has at least
$k$ rises. Write $b_k$ for the number of long groups and
$R_k$ for any upper bound on the number of rises in shorter
groups. Set
$$
 H=\log(x_0+1),\qquad v=\left\lfloor\log\frac P{H+1+R_k}\right\rfloor.
$$
For $v\ge1$ and integers $K\ge2$,
$$
 v\ge1024K^3 L(K)\quad\Longrightarrow\quad b_k>Kv/3,
 \qquad b_k>\frac{v^{4/3}}{19 L(v)^{1/3}}.
$$
In the second bound use $14$ for $v>2^{23}$ and $13$ for
$v>2^{25}$. For $k=1$ both bounds of (a) hold with $v,b_1$
in place of $t,m$.

**(f) Fourfold windows on the path.** Use all powers of four
$J\ge300H$ with $4J\le P$. For every integer $K\ge2$ at most
$$
               \left\lfloor(1400L(K)+4231)K^3/2\right\rfloor
$$
windows of rises $J+1$ through $4J$ admit at most $K-2$
groups covering at least $9J/4$ rises. Replace $4231$ by
$4000$ for $K\ge27$. Count covered rises inside the window,
but decide which groups are long before clipping them.

Suppose on at least a fraction $0<\eta\le1$ of **all** these
windows at most $C n^\gamma$ long groups cover that many
rises. Here $n$ counts long groups starting at rises $J+2$
through $4J$, and $C>0$, $0<\gamma<1$ are fixed. For
$v_0=\lfloor\log(P/(H+1))\rfloor$ sufficiently large,
$$
 b_k\gg_{\eta,C,\gamma}
       \frac{v_0^{1+1/(3\gamma)}}{L(v_0)^{1/(3\gamma)}} .
$$

**(g) Endpoint bounds.** Under the length condition of (d)
on the path, $b_1\ge P/(R H^\beta)$, strictly for $\beta>0$.
If on each maximal block of falls, including terminal falls,
the sum of $a_i-\alpha$ is at most $P^{1-z}$, $0<z\le1$, then
$$
 b_1>\min\left(\frac{P}{2\log(x_N+1)},\frac{P^{z/2}}{\sqrt2}\right).
$$

**(h) Summing over a lap.** For the cycle in (a), put
$S=\sum_i a_i$, $y_i=\sum_{j=0}^{i-1}a_j-iS/p$ and
$\ell=\lceil\log(2p)\rceil$. For any
$\min y\le c<\max y$ take the cyclic components of $y_i>c$.
In each take the segment from a highest point to the
first site outside that component. For fixed $k$ the
segment counts $b_k$ sum to at most the number of cyclic
groups of length at least $k$. At a **global** maximum
of $y$ the starting height satisfies
$$
                H<\min(14\ell+26,7\ell+52).
$$

## What it says

A group with $k$ rises uses $k+1$ consecutive odd sites.
Between groups there may be arbitrarily many singleton
odd runs. Part (b) counts windows even when other groups
occur between the selected ones. In (c) the extra hypothesis
raises the exponent of $t$ above $4/3$. In (d) the case
$\beta=0$ is a fixed cap on group lengths.

In (e) one may always take $R_k=(k-1)b_1$. On a lap
cut inside a rise group, two path groups can come from
one cyclic group. In contrast, the windows in (f) count
only starts strictly after their first rise for the
summation, so no such start contributes twice.

## What it does not give

There is no existence assertion about any of these cycles.
The concentration hypothesis in (c) is additional. The
argument does not exclude cycles with sufficiently many
groups. No computational lower bound on the least site
is assumed. The bound in (e) needs enough rises compared
with the initial log height and the short rises. In (g)
the terminal log height can be large.

## What was on file and what is new

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]]
and [[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500]]
relate circuit counts to growth across height levels.
[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761(d)]]
gives a logarithmic bound counting all maximal odd runs.
[[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749(b)]]
tests concentration on a subset of whole circuits.
Here we count only the runs containing rises and test
concentration in disjoint ranges of the rise number.
The proof controls ordinary integer points on multiple
scales by cutting algebraic sets through those points.
The finite path estimates allow an arbitrary starting
height and a length cutoff even within part of a lap.

**The search behind "new".** The comparison covered the
project ledger, proposed claims on circuit counts and
growth across height levels, and related estimates on
lag sums and depth changes in residue order. No external
priority claim is made.

## Standing

Proved at tier 0, recorded by Plasma AI. Three working
texts supplied the scale and intersection estimates, the
coupled weights and the concentration argument respectively.
Source readers using the GPT-6.3 Astra model checked the
first two arguments. A further report on the third does
not specify the model. A separate Astra reader compared
the proof here with all three arguments independently of
the source writers and the card author. The card author
derived the polynomial comparison, degree estimates and
numerical bounds and used distinctness around the lap to
control the error in every window, including those with
many omitted groups. Separate finite exclusions from the
third text are not inputs.

The additional source for (e) through (g) was assigned
to Gemini Neon XHigh with a separate GPT-6.3 Astra xhigh
review. Two further Astra readings covered the transfer
to finite paths. These are source reviews. The path proof
here reuses the separation argument with distinct targets
and counts starts of long groups. Part (h) makes the
application to components explicit. No formal proof or
independent verification record is claimed.

**Dependency roles.** The only imported estimate is
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
at $n=S$, $K=p$ for the minimum in (a) through (d) and
the height bound in (h), with the prime bounds, continued
fraction results and finite calculations stated there.
The proof gives the required estimates on algebraic
sets and linear forms. Parts (e) through (g) use no
minimum estimate.

## How to verify

Read the [[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_proof|proof]],
the [[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/boxes|intersection estimates]]
and the [[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/counts|numerical deductions]].
Check that a descent containing discarded rises incurs a cost
only for those rises, that multiplicity divides both degree
and height, and that the scale bounds are fixed before any
algebraic set is chosen. The
[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence/_index|finite checks]]
cover the constants and small exact orbit examples.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence/main.py
~~~

## Roadmap

Part (c) leaves the case in which the rises are distributed
across many groups at most scales. A stronger general bound
would need control in that case as well.
