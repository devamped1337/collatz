---
name: theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts
desc: |
  Two odd counts bracketing a threshold set by the input
  sample the law of the tilted minimum. Three ranges of
  input size recover the masses reaching one, entering
  other cycles, and escaping. The limits do not exclude
  either type of failure.
tags: []
sources: []
id: L15695
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2. Write
  J_n(x) for the number of odd departures before date n.
  Set c=ln(4/3)/2, b(x)=ceil(ln x/c), alpha=log_3 2,
  xi=2 alpha/(1+2 alpha). For each integer n>=2 let
  A_n consist of all positive integers x satisfying
  J_(n-2)(x)<=b(x)<=J_n(x), including both equalities.
  Give x in A_n mass 1/(2cx). Let Z(x) be the site at the
  earliest minimum of 2^(i/16) T^i x over i>=0, and varpi
  its limiting law on uniform inputs through X as X tends
  to infinity. The masses grouped by Z differ from varpi
  in sum of absolute errors by O(n^(-1/2)).
  For sufficiently large n use three ranges for b(x),
  below 53n/100, from 53n/100 inclusive to xi n-n^(2/3)
  exclusive, and at least xi n-n^(2/3). Their masses tend
  respectively to the natural densities of reaching one,
  entering another cycle, and escaping to infinity. The
  mass assigned to a range other than the one for the
  actual outcome tends to zero. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13889, L14130]
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/_proof|_proof]]: At a fixed prefix imbalance, the suffix lengths of one
parity give consecutive intervals for the correction.
Freezing the Gaussian at a date set by the actual suffix
recovers the full mass at each head.

[[theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/evidence/_index|evidence/]]: Test the two inclusive count inequalities by exact
products and the partition by each suffix parity.
Include two even departures and a zero-length suffix.

***

**Two counts through a single observation date give three
positive sums that separate the possible orbit outcomes.**
Only the starting size and the departure parities enter the
test.

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Put
$$
 J_n(x)=\#\{0\le i<n:T^i x\text{ odd}\},\qquad
 c=\tfrac12\ln(4/3),\qquad b(x)=\left\lceil\frac{\ln x}{c}\right\rceil.
$$
Equivalently $b(x)$ is the least integer $b\ge0$ with
$3^b x^2\le4^b$. For each integer $n\ge2$ put
$$
 A_n=\{x\ge1:J_{n-2}(x)\le b(x)\le J_n(x)\},\qquad
 M_n(B)=\sum_{x\in A_n\cap B}\frac1{2cx}.
$$
Both equalities count, even when the last two departures
are even. No additional cutoff is needed since $x\le e^{cn}$
on $A_n$.

Let $Z(x)$ be the site at the first minimum of $2^{i/16}T^i x$
over all $i\ge0$. Write $\varpi(z)$ for the limiting probability
of $Z(x)=z$ for uniform positive integers through $X$ as
$X\to\infty$. As $n\to\infty$,
$$
 \sum_{z\ge1}\left|M_n(\{x:Z(x)=z\})-\varpi(z)\right|
       \ll n^{-1/2}.                                              \tag{1}
$$

Write $E_1,E_2,E_3$ for the sets of starts reaching one,
entering a cycle other than $\{1,2\}$, and tending to infinity,
respectively. Let $d_i$ be their natural densities. Put
$\alpha=\log_3 2$, $\xi=2\alpha/(1+2\alpha)$.
For sufficiently large $n$ partition the inputs by
$$
 \begin{aligned}
 I_{1,n}&=\{x:b(x)<53n/100\},\\
 I_{2,n}&=\{x:53n/100\le b(x)<\xi n-n^{2/3}\},\\
 I_{3,n}&=\{x:b(x)\ge\xi n-n^{2/3}\}.
 \end{aligned}
$$
Then
$$
 M_n(I_{i,n})\longrightarrow d_i\quad (1\le i\le3),
 \qquad \sum_{i=1}^3 M_n(I_{i,n}\setminus E_i)\longrightarrow0.     \tag{2}
$$

## What it says

For any set $E$ with $x\in E$ exactly when $Tx\in E$,
(1) estimates its density by $M_n(E)$ with an absolute
$O(n^{-1/2})$ error. For the three outcomes, (2) removes the
need to determine membership by following the orbit further.
A subsequence with $M_n(I_{3,n})\to0$ would exclude escape.
The same test on the union of the upper two ranges would
imply that every positive start reaches one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date/_index|L15030]]
selects a strict arrival date using the path after landing
and a fixed total count.
[[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_index|L15527 (3)]]
recovers cycle moments by positive weights on one balanced
count at even dates.
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]]
separates the two types of failure by signed endpoint sums.
Here the count threshold varies with each starting integer.
For each central prefix imbalance, the two inclusive
inequalities partition the correction range by the time
remaining after the tilted minimum.

## What it does not give

The error in (1) concerns the actual minimizing site. It
does not give a rate for the size classification in (2).
The proof uses fixed sites before exhausting the limiting
law and assumes no uniform bound on the time to a cycle.
It supplies no vanishing upper bound for either failure mass.

## Standing

Proved at tier 0, recorded by Plasma AI. The working text
*Two counts at a logarithmic threshold* supplied the
selection, the three ranges, and the strict arrival argument.
Two readers using GPT-6.3 Astra, independent of the writer
and of the card author, checked the three masses and the
classification error from the strict rows and the stated
inputs. Their readings covered the Gaussian comparison
and the sum over imbalances for the unshifted threshold
used here. The card author derived (1) and (2), including
the contributions of short suffixes and of multiples of
three. A separate GPT-6.3 Astra reader checked the summed
error in (1) and the classification without a rate in (2).
These readings take the upstream estimates as inputs.
No verification tier is claimed from them.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
identifies the limiting law at tilt $1/16$, its support,
and the densities of invariant sets.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction product on escape. Both are used
at tier 0. In
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
the estimates `strict_bands_measure`, `strict_bands_variation`,
and `strict_size_law` give the offset measure, its summable
errors, and the normalization of its mass.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/_proof|proof]]
check the endpoint at $J_{n-2}$ and why the Gaussian sum
uses all integer imbalances. The
[[theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/evidence/_index|finite checks]]
compare the selection with strict arrivals and test the
partition of the correction intervals.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/evidence/main.py
~~~

## Roadmap

Can the mass in the upper two ranges be shown to tend to
zero on some sequence of dates?
