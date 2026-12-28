---
name: theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs
desc: |
  Between selected odd runs, strip every power of fixed
  odd primes from the affine costs. The exceptional
  scales are common to all starts under hyperplane
  nonvanishing. Formal words separate the two costs.
tags: []
sources: []
id: L15950
statement: |
  Assume the hyperplane nonvanishing hypothesis (H) of
  L15422. For positive shortcut T use lg=log_2. Select
  r+1 starts c_0<...<c_r of maximal odd runs on any
  orbit x_t. Set d_i=v_2(x_(c_i)+1), m_i=(x_(c_i)+1)/2^d_i,
  e_i=c_i+d_i, N=e_r-e_0, G_i=c_(i+1)-e_i for i<r.
  In y=x+1 coordinates write the G_i steps from e_i as
  y -> (3^o_i y+A_i)/2^G_i where o_i counts odd steps.
  Fix a finite odd prime set P containing 3. Let u(a)
  remove all P factors, g=gcd(u(m_0),u(A_0),...,u(A_(r-1))).
  For fixed 0<eta<=1/2 and each integer k>=1 outside
  O_(P,eta)((k+1)^7 ln(2k)) dyadic scales [2^j,2^(j+1))
  of N, j>=0 integral, all selections with 1<=r<=k and
  lg(x_(c_0)+1)<=N satisfy
  lg(u(m_0)/g)+sum_i lg(u(A_i)/g) > (1-eta)N.
  There are infinite formal parity words with designated
  runs of depths ceil(exp(i^0.9)) for all large i, with
  G_i<=29d_(i+1), lg A_i >= G_i+d_(i+1) but lg u(A_i) <= (1-c)(G_i+d_(i+1))
  between successive designated runs for absolute c>0.
  Such words cannot occur on positive integer orbits.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15422]
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/_proof|_proof]]: Positive terms in the expanded recurrence avoid every
zero prefix. Backward choices in a formal gap enforce
a large ternary divisor while preserving large slope.

[[theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/evidence/_index|evidence/]]: Test the positive expansion on selected odd runs,
divide out common factors and build large ternary
divisors in formal gaps.

***

**A power of three in a gap numerator can be removed
in full, even for very short gaps.**

## Statement

Assume the hyperplane nonvanishing hypothesis (H) of
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]].
Use binary $\lg$. On a positive integer orbit of
$T(2u)=u$, $T(2u+1)=3u+2$, select starts
$c_0<\cdots<c_r$ of maximal odd runs. Time zero may
start a run. Write
$$
 d_i=v_2(x_{c_i}+1),\quad m_i=(x_{c_i}+1)/2^{d_i},
 \quad e_i=c_i+d_i,\quad N=e_r-e_0.
$$
For $0\le i<r$ let $G_i=c_{i+1}-e_i$ and
$K_i=e_{i+1}-e_i=G_i+d_{i+1}$. Apply the $G_i$
steps from $e_i$ in $y=x+1$ coordinates, with $o_i$
odd departures, to define $A_i$ by
$$
 y\longmapsto(3^{o_i}y+A_i)/2^{G_i}.
$$
The gap may include unselected runs.

Fix a finite set $P$ of odd primes including three.
Remove all powers of primes in $P$ from $a$ to get
$u(a)$. Set $g=\gcd(u(m_0),u(A_0),\ldots,u(A_{r-1}))$.

**(a)** Fix $0<\eta\le1/2$. For any integer $k\ge1$,
outside $O_{P,\eta}((k+1)^7\ln(2k))$ scales
$[2^j,2^{j+1})$ of $N$ with $j\ge0$ integral, every
selection with $1\le r\le k$ and $\lg(x_{c_0}+1)\le N$
satisfies
$$
 \lg\frac{u(m_0)}g+\sum_{i<r}\lg\frac{u(A_i)}g
 > (1-\eta)N . \tag{1}
$$

**(b)** There exist infinite formal parity words with
designated maximal odd runs of depths
$\lceil\exp(i^{9/10})\rceil$ for all large integers $i$
and an absolute $c>0$ such that between successive
designated runs
$$
 G_i\le29d_{i+1},\quad \lg A_i\ge K_i,\qquad \lg u(A_i)\le(1-c)K_i.
 \tag{2}
$$
Here $i$ indexes the runs, not the departure times.
No positive integer orbit has such a word.

## What it says

The cost tests exact divisibility even if the orbit
repeats. The exceptional scales are simultaneous over
all choices of starts and gaps. In (2) the ordinary
numerator cost by itself pays for the full length.

## What it does not give

The bound counts scales without locating the last one.
The separation concerns the indicated marks. Other
marks may give an independent exclusion. There is no
general exclusion of growing run depths.

## What was on file and what is new

The [[theory/g1_tower/L1452_fixed_term_run_concentration/_proof|proof of L1452, (2) and (3)]]
gives the reset between selected runs and its positive
expansion. Its fixed-dimensional argument already removes
powers of three. For $P=\{3\}$ the cost in (1) is the
primitive budget in
[[theory/g1_tower/L3782_general_toll_grouping_charge/_index|L3782]]
with a separate group for each term.

[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493]]
counts lists in which every column of lengths grows,
with $2G_i<3d_{i+1}$ and additional size restrictions.
Here the test is on total cost with no ordering
requirement. Under (H), the fixed-base estimate gives a
common polynomial bound on the number of exceptional
scales as the number of selected runs grows. It applies
to any fixed $P$ as above and excludes the schedule in (2).

## Standing

Proved at tier 0 under (H), recorded by Plasma AI.
Research notes on ordered reset sums and ternary
savings supplied the expansion and backward block
construction. A separate GPT-6 Astra source reader
examined the capped discount by pruning. The GPT-6
card author derived (1) directly by the fixed-base
theorem and adapted the schedule to the polynomial
scale count. These changes have no review credit from
the earlier source reading.

**Dependency roles.**
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422(b)]]
at tier 0 supplies the simultaneous scale estimate
under (H). Its statement and prefix condition were
checked here. Its proof is taken as input.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/_proof|proof]]
check that common division preserves the terminal
congruence, and bound the cost of merging the initial
part of the schedule. The
[[theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/evidence/_index|finite checks]]
test the expansion and the backwards choices.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/evidence/main.py
~~~

## Roadmap

Both assertions are proved under (H). The scale
estimate permits too many exceptional lengths for
a conclusion about a single given window.
