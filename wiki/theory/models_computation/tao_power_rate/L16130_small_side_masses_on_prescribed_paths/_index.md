---
name: theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths
desc: |
  Prescribed parity segments with very little incoming
  side mass can carry almost the entire visitor density of
  a fixed predecessor tree. Longer copies can match a
  whole local graph. Lifts of one fixed seed obey a
  different test, which still leaves escape open.
tags: []
sources: []
id: L16130
statement: |
  For positive shortcut T (halve evens, send odd x to
  (3x+1)/2), let P(v) be the positive starts visiting v
  including time zero, lambda(v) its density, Q(v)=v lambda(v).
  Write x_i=T^i x and S(x,L)=lambda(x_L)-lambda(x).
  A unit is prime to 3. Logs are binary.
  (i) Put n=floor(log X/log log X). For some absolute a,b>0,
  uniformly for any parity word of 1<=L<=a log n departures,
  in P(v) for every fixed nonperiodic unit v one can choose a
  finite family of paths x through x_L with this word in
  [X 2^(-3n),X 2^(3n)],
  with x_L odd, P(x_L) pairwise disjoint, S(x,L)<=n^(-b)lambda(x),
  max lambda(x_L)<=X^(-1+o(1)), and sum lambda(x)=lambda(v)-o(1).
  The same holds for all ones with L=floor(alpha log n) and any
  fixed 0<alpha<1, 0<b<(1-alpha) log(3/2).
  For either case all but O_D(X n^(-D)) starts in (X,2X] for
  any fixed D>0 contain such a segment of nonperiodic sites
  between dates n and 2n, requiring just the individual word,
  size, odd terminal, and mass conditions. On almost every inverse
  ray from v choosing predecessor u with probability lambda(u)/
  lambda(Tu), every finite word occurs in forward order arbitrarily
  far out with arbitrarily small S(x,L)/lambda(x).
  (ii) For absolute tau,eta>0 let t=X^tau, r=floor(eta log X),
  L=12r. For each fixed invariant set E (membership unchanged
  by T) of density d>0, uniformly over words of length L, the
  number of x in E intersect (X,2X] with that word, t<Q(x)<=2t,
  all sites through x_L nonperiodic, and each other predecessor
  of x_i of mass <=X^(-eta) lambda(x) for 1<=i<=L, is
  (3Kd/4+o(1)) X/(2^L t^2), K as below. For E the basin of one,
  given a unit u whose undirected radius-r ball about u_r
  contains no periodic vertex, some such path has a subsegment
  of length 2r with isomorphic centered ball preserving arrows,
  distinguished path and residues mod 6^r. Summed over its copied
  ball, reciprocals are O(X^(-1+14eta)) and visitor densities off
  this subsegment are <=(r+1)L X^(-eta) lambda(x).
  (iii) On ternary integers put W(z)=lim_j R_j(z)/(ln(4/3)/2),
  R_j the sum of products of 3/2^g over admitted inverse lists
  of j positive gaps z -> (2^g z-1)/3, K=lim_(t to infinity) t^2 Pr(W>t)
  in (0,infinity) under Haar. Extend parity to rationals with denominator prime
  to six by numerator parity. For a fixed odd unit seed u in
  this domain put A_i=3^(odd count through i steps)/2^i.
  Let s_i be the other predecessor of u_i if present, with
  h_i=1/2 if even, 3/2 if odd, and zero term if absent.
  Sample x uniformly in E intersect (X,2X] congruent to u
  mod 2^N 3^q for N,q>=1, N+q<=epsilon log X for some absolute
  epsilon>0. If u is a positive integer and N,q tend to infinity,
  set B_i=W(u_i)/A_i, b_0=B_0, b_i=B_i-B_(i-1)=h_i W(s_i)/A_i,
  m_0=Q(x), m_i=x (lambda(x_i)-lambda(x_(i-1))) for 1<=i<=N.
  Then sum_(i=0)^N abs(m_i-b_i)/B_N tends to zero in probability.
  The total x lambda(x_N) is bounded in probability iff u escapes.
  On escape the padded vector converges in probability in l^1
  to (b_i). Otherwise B_N grows exponentially.
  For any fixed word of length l beginning with one and slope
  A_l>1 take u its rational periodic point, q=1, N=k l.
  As j and k-j tend to infinity, x_(jl) S(x_(jl),(k-j)l)
  tends in probability to sum_(i=1)^l h_i W(s_i)/A_i divided
  by (1-1/A_l), finite positive. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814, L14028, L14132, L14315, L16092]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/_proof|_proof]]: Transfer simultaneous tests of predecessor densities from
ternary digits. Force repeated finite tests in independent
parity blocks and use disjoint strict arrivals to retain
density. At a specified seed, compare cylinder means with
pointwise counts of inverse words.

[[theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/evidence/_index|evidence/]]: Partition finite visitor sets by first minima, check
the side branches and copied balls, and test ternary
precision in the lift and the inverse gap recursion.

***

**Almost the full density of a predecessor tree can pass
through disjoint copies of the same word with arbitrarily
little mass entering from the sides.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Let $P(v)$ contain all starts visiting $v$ at some date,
including zero. Write $\lambda(v)$ for its natural density,
$Q(v)=v\lambda(v)$, $x_i=T^i x$, and
$$
                    S(x,L)=\lambda(x_L)-\lambda(x).
$$
On a path of nonperiodic sites this sums the visitor
densities of the other immediate predecessors at steps
$1,\ldots,L$. A word records departure parities. A unit
means prime to three. Write $\log=\log_2$.

### Cuts in a fixed tree

Put $n=\lfloor\log X/\log\log X\rfloor$. There exist absolute
$a,b>0$ such that for every fixed nonperiodic unit $v$
and each word of length $1\le L\le a\log n$ one can
choose a finite family of paths $x,\ldots,x_L$ in $P(v)$
with that word, with all sites in $[X2^{-3n},X2^{3n}]$,
odd terminals, and pairwise disjoint $P(x_L)$, satisfying
$$
 \begin{aligned}
 S(x,L)&\le n^{-b}\lambda(x)\quad\text{on every path},\\
 \max_x\lambda(x_L)&\le X^{-1+o(1)},\qquad
           \sum_x\lambda(x)=\lambda(v)-o(1).
 \end{aligned}                                                     \tag{1}
$$
Errors are uniform over the words. For the all-one word
one may also take
$$
  L=\lfloor\alpha\log n\rfloor,\quad 0<\alpha<1,\qquad
                     0<b<(1-\alpha)\log(3/2)                      \tag{2}
$$
with fixed parameters.

For each case, except for $O_D(X n^{-D})$ starts in
$(X,2X]$ for any fixed $D>0$, a segment occurs wholly
between dates $n$ and $2n$ meeting the word, size, odd
terminal, and individual mass tests, with all sites
nonperiodic. This assertion has no $P(v)$ restriction.
On almost every inverse ray out of $v$, choosing predecessor
$u$ with probability $\lambda(u)/\lambda(Tu)$, every finite
word occurs in forward order arbitrarily far out with
arbitrarily small $S(x,L)/\lambda(x)$.

### Longer prescribed words and local graphs

Fix an invariant set $E$ of natural density $d>0$, meaning
$x\in E$ exactly when $Tx\in E$. For some absolute
$\tau,\eta>0$ put $t=X^\tau$, $r=\lfloor\eta\log X\rfloor$,
$L=12r$. For each word of length $L$ count $x\in E\cap(X,2X]$
with that word, $t<Q(x)\le2t$, all sites through $x_L$
nonperiodic, and every other predecessor of $x_i$ of mass
at most $X^{-\eta}\lambda(x)$ for $1\le i\le L$.
Uniformly over words the count is
$$
                    (3Kd/4+o(1))\,X/(2^L t^2),                    \tag{3}
$$
where $K$ is given below.

Take $E$ to be the basin of one. Given a positive unit
$u$ whose undirected radius-$r$ ball about $u_r$ contains
no periodic site, there is such an $x$ for a suitable word
with a segment of $2r$ steps matching $u,\ldots,u_{2r}$.
The balls of radius $r$ about the two midpoints are isomorphic
preserving arrows, distinguished segments, and corresponding
residues modulo $6^r$. In the copied ball the reciprocal sum
is $O(X^{-1+14\eta})$. The sum of visitor densities off
the copied segment is at most $(r+1)LX^{-\eta}\lambda(x)$.

### Lifts of a fixed seed

For ternary $z$ let $R_j(z)$ sum the products of $3/2^g$
over all admitted lists of $j$ positive gaps, each replacing
$z$ by $(2^g z-1)/3$ when integral in $\mathbb Z_3$. Put
$$
 c=\tfrac12\ln(4/3),\qquad W(z)=\lim_j R_j(z)/c,\qquad
 K=\lim_{t\to\infty} t^2 m(W>t),
$$
where $m$ is Haar probability and $0<K<\infty$.
Allow $W=+\infty$. Extend $T$ to rationals with denominator
prime to six using parity of the numerator. Let $u$ be
an odd unit in this domain. Use the slope
$A_i=3^{J_i}2^{-i}$ through $i$ steps of $u$ with $J_i$
odd departures. At $u_i$ write $s_i$ for the other
predecessor, with $h_i=1/2$ for an even predecessor and
$h_i=3/2$ for an odd one. Use a zero term when absent.

For an absolute $\epsilon>0$ and integers $N,q\ge1$ with
$N+q\le\epsilon\log X$, draw $x$ uniformly from
$$
           x\in E\cap(X,2X],\qquad x\equiv u\pmod{2^N3^q}.
$$
For a fixed positive integer seed $u$, let $N,q\to\infty$.
Set $B_i=W(u_i)/A_i$, $b_0=B_0$, $m_0=Q(x)$, and
$$
 b_i=B_i-B_{i-1}=h_i W(s_i)/A_i,\qquad
 m_i=x(\lambda(x_i)-\lambda(x_{i-1}))\quad(1\le i\le N).
$$
Then in probability
$$
                    \frac1{B_N}\sum_{i=0}^N |m_i-b_i|\to0 .       \tag{4}
$$
In particular $x\lambda(x_N)$ stays bounded in probability
exactly when $u$ escapes, that is, tends to infinity under
iteration. In that case $(m_i)$ padded by zeros converges
in probability in $\ell^1$ to $(b_i)_{i\ge0}$. Upon periodic
capture $B_N$ grows exponentially.

For a fixed word of length $l$ beginning with one and having
slope $A_l>1$, take $u$ to be its rational periodic point,
$q=1$, and $N=kl$. As $j,k-j\to\infty$,
$$
 x_{jl}S(x_{jl},(k-j)l)\ \longrightarrow\
             \frac{\sum_{i=1}^l h_i W(s_i)/A_i}{1-A_l^{-1}}
                         \quad\text{in probability}.              \tag{5}
$$
The limit is finite and strictly positive.

## What it says

The family in (1) has total side mass at most
$n^{-b}\lambda(v)$, even for $v=5$. For (2) the leading
constant one for the length of a run in the indicated
date window cannot be increased. A union bound gives
probability $O(n^{-\gamma})$ for a run of at least
$(1+\gamma)\log n$ ones for fixed $\gamma>0$.

For the repeated word $1$, (5) gives $W(-2)$.
Thus the side mass of a long ascent can be of order
the reciprocal of its initial site. The test (4) uses
only samples reaching one if $E$ is the basin of one.

## What it does not give

Each individual mass in (1) vanishes. No single forward
orbit with a fixed positive initial mass is constructed.
Repeated segments on an inverse ray leave the connecting
parts unrestricted. The limits in probability do not
assert convergence of expectations over integer samples.

## What was on file and what is new

L14315 follows the ancestry of a target selected for a
large visitor density. L14028 treats two large parents
over ternary Haar measure. Here the whole forward word
can be prescribed, and (1) retains almost all the mass
of one genuine tree. L16092 treats fixed inverse targets.
The samples in (4) instead follow a moving lift of a
forward path. The comparison is with the corpus.

## Standing

Recorded at tier 0. The GPT-6 card author read the working
arguments for prescribed paths, lifted charges, and disjoint
cuts and derived the proof here. The author uses the listed
inputs at their recorded standing, including the pointwise
count at a negative nonperiodic rational. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives existence, unit positivity, and zero mass on nonunits.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) and (3)]]
gives uniform strict counts at the cut and the invariant
progression law.
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315, proof Sections 3–5]]
supplies the common finite approximation and Haar tail.
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
bounds simultaneous large parent contributions.
[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index|L16092(a)]]
gives pointwise limits and the count by weight at each
ternary address. All inputs are tier 0.

## How to verify

In the [proof](_proof.md) check the change of measure in
each trial, the disjoint strict-arrival sets for the selected
terminals, and the possible accumulation of errors across
a lifted path. The
[[theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/evidence/_index|finite checks]]
test the cut decomposition and inverse words.

## Roadmap

The estimates for prescribed finite segments are proved.
Excluding escape still requires information at individual
sites or along a single infinite forward orbit.
