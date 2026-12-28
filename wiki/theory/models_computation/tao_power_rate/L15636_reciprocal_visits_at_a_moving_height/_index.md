---
name: theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height
desc: |
  Reciprocal first-visit sums with a barrier have a uniform
  profile as the target grows. Only escaping rays can give
  nonzero limits. On each such ray the current deficit below
  the maximum fixes the threshold. The estimates allow a
  moving input cutoff and leave the existence of escape open.
tags: []
sources: []
id: L15636
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2. Count odd departures
  in i steps by J_i and put D_i=2J_i-i, M_i=max_(0<=j<=i) D_j.
  For integer y>=1 let t be the first visit date from x to y,
  zero allowed, infinity on a miss, d(y) the natural density
  of visitors. For integer a>=0 and B in [0,infinity] let
  C_a(y,B) sum 1/x through 2^B with t finite, M_t=0 and D_t=-a.
  These sums are uniformly bounded. Set c=ln(4/3),
  gamma=1-(log_2 3)/2 and F(v)=2 Pr(Z>=sqrt(gamma/v)) for
  standard normal Z, F(0)=0, F(infinity)=1. For fixed y as
  a tends to infinity, C_a(y,B)=c d(y) F(B/a^2)+o(1) uniformly
  in B. Components are defined by paths meeting at possibly
  unequal dates. Choose one ray from o_E in each escaping
  component E of natural density d_E. At y=T^i o_E put
  q=M_i(o_E)-D_i(o_E), k=max(1,a+D_i(o_E)). As y tends to
  infinity uniformly in a,B the sum is
  c d_E [a>=q] F(B/k^2)+o(1) on these rays and o(1) elsewhere.
  The limit points at a=0, B=infinity are zero and c d_E over
  escaping E, even restricting to odd targets. Let P fix odd x
  and take even x to (3x+2^(v_2(x)))/4. Write p for its terminal,
  U(y)=sum_(p(x)=y) 1/x. In escaping E take y_j=p(2^j o_E) and
  for j>=1 let S_j be all odd z with p(2z)=y_j except y_(j-1).
  Then U(y_j) and sum_(z in S_j) U(z) tend to c d_E while
  sup_(z in S_j) U(z) tends to zero, empty supremum zero.
  [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13778, L13856, L14132]
created: 2026-12-26T23:00:50Z
updated: 2026-12-26T23:00:50Z
---

# theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/_proof|_proof]]: Integrate an exact recursion over log size. The occupation
kernel becomes a first passage probability. On a common
escaping tail the relevant heights differ by bounded shifts.

[[theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/evidence/_index|evidence/]]: Compare integrated first-visit sums with their reflected
walk expansion. Check the parent sum and cancellation
of height shifts on shared finite paths.

***

**The difference between the current odd excess and its
running maximum determines which heights retain reciprocal
mass at large targets.**

## Statement

On positive integers let $T(2u)=u$, $T(2u+1)=3u+2$. Let
$J_i$ count odd departures before date $i$, $D_i=2J_i-i$
and $M_i=\max_{0\le j\le i}D_j$. For target $y\ge1$ let
$t=t_y(x)$ be the first visit date from $x$ including zero,
with infinity on a miss. Write $d(y)$ for the natural density
of visitors. For integers $a\ge0$ and real $B\ge0$ put
$$
 C_a(y,B)=\sum_{\substack{x\le2^B,\ t<\infty\\
                           M_t=0,\ D_t=-a}}\frac1x .
$$
Allow $B=+\infty$ for no cutoff. Put $c=\ln(4/3)$,
$\gamma=1-(\log_2 3)/2$ and for standard normal $Z$ use
$$
 \mathcal F(v)=2\Pr(Z\ge\sqrt{\gamma/v}),\qquad
 \mathcal F(0)=0,\qquad \mathcal F(+\infty)=1 .
$$
The sums $C_a(y,B)$ are uniformly bounded over all three
parameters. For each fixed $y$, as $a\to\infty$ uniformly in
$B$,
$$
                C_a(y,B)=c\,d(y)\mathcal F(B/a^2)+o(1).        \tag{1}
$$

Group paths meeting at possibly unequal dates into components.
Choose $o_E$ in every escaping component $E$, of natural
density $d_E$. At $y=T^i o_E$ put
$$
       q_y=M_i(o_E)-D_i(o_E),\qquad k=\max(1,a+D_i(o_E)).
$$
As $y\to\infty$ uniformly over $a,B$,
$$
 C_a(y,B)=
 \begin{cases}
 c\,d_E[a\ge q_y]\mathcal F(B/k^2)+o(1)&
                       \text{on the chosen rays},\\
 o(1)&\text{elsewhere}.
 \end{cases}                                                   \tag{2}
$$
The limit points of $C_0(y,+\infty)$ are exactly zero and
the numbers $c\,d_E$ for escaping components, even when $y$
is restricted to odd integers.

Let $P$ fix odd $x$ and send even $x$ to
$(3x+2^{v_2(x)})/4$. Write $p$ for its terminal map. In
an escaping component set
$$
 U(y)=\sum_{p(x)=y}1/x,\qquad y_j=p(2^j o_E),\qquad
 \mathcal S_j=\{z\text{ odd}:p(2z)=y_j,\ z\ne y_{j-1}\}
 \quad(j\ge1).
$$
Here $y_0=p(o_E)$. Then as $j\to\infty$,
$$
 U(y_j)\to c\,d_E,\qquad
 \sup_{z\in\mathcal S_j}U(z)\to0,\qquad
 \sum_{z\in\mathcal S_j}U(z)\to c\,d_E,                       \tag{3}
$$
with empty supremum zero.

## What it says

The criterion $C_0(y,+\infty)\to0$ along odd targets is
equivalent to absence of escaping paths. On any escaping
ray each parent other than the preceding record has
uniformly small mass, while together they contribute the
same limiting mass as that preceding record.

## What it does not give

The estimate for individual parents supplies no vanishing
upper bound on their sum. The criterion for escape permits
additional cycles.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857]]
already gives (1) at one via powers of two and also controls
variation in the exponent.
[[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/_index|L15553]]
treats first visits along an orbit at exact dates. Here the
dates are summed under a restriction on the entire maximum
and the final excess. The target, height and input cutoff
may move together.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library cards were searched for first
visits with barriers or odd excess, moving targets and
height, $M_t$ with $D_t$, weak ballot, terminal exponent,
record sites and decreasing map. The comparison concerns
the corpus. No outside search was made.

## Standing

Proved, tier 0. A Codex (GPT-6) working argument supplied
the unrestricted reciprocal profiles, the parent comparison
and the cutoff on successive records. The Codex (GPT-6)
card author read those arguments and derived the formulas
here, including the extension to simultaneous moving targets,
heights and cutoffs. A separate Codex (GPT-6) reader,
independent of the writer and card author, checked the
source arguments for the unrestricted laws and the proof
here including the moving cutoff. No independent verification
record is filed.

**Dependency roles.** All inputs are tier 0.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
gives the trit estimate used in the uniform integrable
error.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives existence of the fixed visitor densities. No estimate
in general residue classes is used.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives positive component densities summing to one. The
author checked the inputs at these scopes without deriving
the trit and density estimates.

## How to verify

In the [proof](_proof.md) check the unique eligible allowance,
the factor two in (3), the cutoff removal in (6) and both
maxima on the common tail in (9).
The [[theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/evidence/_index|finite checks]]
compare the integrated sums and first passage kernel with
direct counts, including exact first visits and odd parents.

## Roadmap

A bound forcing the sum over the other parents in (3) to
vanish would exclude every escaping component.
