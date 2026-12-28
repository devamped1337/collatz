---
name: theory/g0_cycles/L15820_common_disagreement_sets_for_rotations
desc: |
  Bound the measure of dates close to disagreements
  for every offset in a cluster at once. Give sharper
  bounds for small offsets and distinguish four
  readings of a cycle.
tags: []
sources: []
id: L15820
statement: |
  Assume the finite-place rational Subspace Theorem.
  Use binary logs, theta=log 3, gamma=theta-1, b=2-theta,
  u=2 theta-3, rho=u/(4-theta). On a positive integer cycle
  take one least lap of N letters with N tending to infinity.
  For a nonzero offset d modulo N let E_d consist of i/N on
  the unit circle where letters at i,i+d differ. For any
  nonempty family of offsets in an arc of o(N) steps, the
  intersection of the fixed epsilon neighborhoods of E_d,
  epsilon>0, has measure at least the first listed bound
  minus o(1). If every offset is within o(N) of zero use
  the second bound. The same lower bounds hold for the
  intersection in any Hausdorff limit of families.
   Departure parity of T(2v)=v,T(2v+1)=3v+2:
   1/theta^2, 1/theta.
   Departure parity of ordinary 3x+1 and halving:
   (1+b^2/theta)/(1+theta), 1-2 gamma/(theta(1+theta)).
   Odd-return gaps: b/theta, 1/theta.
   Partial steps P(w)=9w/8 at 8|w and R(w)=(27w+11)/128 at
   w=47 mod 128, reading P,R: only second, 1-u(1-rho)/(2 theta).
  On positive rational shortcut laps of odd denominator q
  the same shortcut bounds hold if log q=o(N). For k=O(1)
  disjoint intervals each matching one such shift, with
  L unmarked dates, theta L+k log q is at least N/theta-o(N)
  and N-o(N) respectively. On N-step positive integer paths
  of initial log o(N) with no repeated departures through
  the comparison, for positive shifts of maximum o(N), the
  neighborhood bounds on [0,1] are 1/theta for the three
  Collatz readings, 1-u/(2 theta) on the partial steps,
  and 1/(1+g) on a fixed shortcut escape of log speed g.
  [map: shortcut T, ordinary, odd returns and partial pair map]
status: proved
tier: 0
depends_on: [L15818, L15819]
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15820_common_disagreement_sets_for_rotations

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/_proof|_proof]]: Compare different phase paths after trimming the
right ends of marked intervals. For short offsets
use separate periodic references. Pass from a finite
partition to a common set of dates.

[[theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/evidence/_index|evidence/]]: Test trimming, cells in a cluster, extremal one-odd
laps and rational bounds for the constants.

***

**Take a whole family of rotations of one cycle.
If their offsets lie in any arc of sublinear length,
a positive fraction of dates are close to disagreements
for every rotation in the family at once. Short offsets
give stronger bounds.**

## Statement

Use binary logs, $\theta=\log 3$, $\gamma=\theta-1$ and
$b=2-\theta$. Assume the finite-place rational Subspace
Theorem. Consider a positive integer cycle in any one of
the following readings. In each case take its least lap,
of length $N$ in that reading. Read the departing letter
before each step.

- Shortcut steps $T(2v)=v$, $T(2v+1)=3v+2$. Read parity.
- Ordinary steps $z/2$ at even $z$ and $3z+1$ at odd $z$.
  Read parity.
- Odd returns $(3z+1)/2^{g(z)}$ on odd $z$. Read the gap
  $g(z)=v_2(3z+1)$.
- The two partial steps $P(w)=9w/8$ for $8\mid w$ and
  $R(w)=(27w+11)/128$ for $w=47\bmod128$ on positive
  integers. Read $P$ or $R$.

Let $N\to\infty$. Let $D_N$ be any nonempty family
of nonzero offsets modulo $N$. Use $E_d$ for the set
of dates on the unit circle,
$$
           E_d=\{i/N:\text{letters at }i,i+d\text{ differ}\}.
$$
For any fixed $\epsilon>0$ put
$$
   B_\epsilon=\bigcap_{d\in D_N}
       \{t:\operatorname{dist}(t,E_d)\le\epsilon\}.
$$
For the empty set take distance infinity. Use normalized
Lebesgue measure. A family is **clustered** if it lies
in some arc of $o(N)$ steps, with arbitrary center.
It is **short** if the largest circular distance of its
offsets from zero is $o(N)$. Set
$u=2\theta-3$ and $\rho=u/(4-\theta)$.

In each specified case $|B_\epsilon|$ is at least the
entry below minus $o(1)$. There is no bound on the number
of offsets in a family.

| Reading | Clustered | Short |
| --- | --- | --- |
| Shortcut | $1/\theta^2$ | $1/\theta$ |
| Ordinary | $(1+b^2/\theta)/(1+\theta)$ | $1-2\gamma/(\theta(1+\theta))$ |
| Odd returns | $b/\theta$ | $1/\theta$ |
| Partial steps | No assertion | $1-u(1-\rho)/(2\theta)$ |

Equivalently for any Hausdorff limit of the finite families
of disagreement sets, the intersection of all members
of the limiting family has measure at least the indicated
entry. Use the Hausdorff distance on nonempty compact
subsets of the circle and again on families of those
compact sets.

### Rational shortcut cycles

Use the same shortcut rules on positive rationals of odd
denominator, with the numerator determining parity.
On a least lap let $q$ be a common denominator. On at
most a fixed $k$ disjoint cyclic intervals mark dates
whose letters agree with those at a chosen nonzero
offset, allowing different offsets in different intervals.
Let $L$ be the number of unmarked dates. For clustered
offsets and for short offsets respectively,
$$
 \begin{aligned}
    \theta L+k\log q&\ge N/\theta-o(N),\\
    \theta L+k\log q&\ge N-o(N).
 \end{aligned}                                                  \tag{1}
$$
The shortcut row of the table therefore still holds
if $\log q=o(N)$. The second bound with $k=1$ has sharp
coefficient of $\log q$.

### Paths without repetitions

On $N$ steps of a positive integer path with initial log
$o(N)$ consider any family of positive offsets of maximum
$o(N)$. Require the path through all compared letters
with no repeated departing state. Use $[0,1]$ and its
ordinary distance in place of the circle. In all three
Collatz readings the lower bound is $1/\theta-o(1)$.
For the partial steps use $1-u/(2\theta)-o(1)$. In the
shortcut case, if the paths are prefixes of one escaping
orbit with $\log x_j/j\to g$, use $1/(1+g)-o(1)$.

## What it says

For example the shortcut bounds exceed $0.398$ and
$0.630$ respectively before the error. A cluster need
not be near zero or have any common divisor with the
period. The offset used to detect an interval of agreement
may be chosen separately after seeing that interval.
The partial steps describe the two allowed blocks in
[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/_index|L15350]].

## What it does not give

The neighborhood size is fixed while $N$ grows. A lower
bound for the measure of a limiting set is compatible
with a vanishing fraction of actual disagreement dates.
No bound here excludes all nontrivial cycles or all
escapes. For rational cycles the denominator term cannot
in general be dropped.

## Standing

Proved at tier 0. No independent verification is filed.

The statement and proof arose in joint work using GPT-6.3 Astra.
A separate reader using the same model examined the clock
choices, circular seams, ordinary and odd counts and denominator
restrictions independently of the writers and the card author.
The card author derived the argument here and is responsible for
its final form.

**Dependency roles.** [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]] compares the two phase paths
across gaps with sublinear clock errors. [[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index|L15819]] allows a
different periodic reference on each short-offset mark.
Both use the finite-place rational Subspace Theorem as
stated there. No growing-dimension form is used.

## How to verify

Read the [proof](_proof.md). Check trimming at a seam,
the reverse costs at ordinary steps, and
the order of limits in the assertion about all offsets.
From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
