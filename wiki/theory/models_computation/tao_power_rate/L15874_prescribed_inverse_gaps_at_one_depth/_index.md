---
name: theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth
desc: |
  At one depth a prescribed final sequence of inverse gaps
  and one ternary class suffice for two reciprocal maxima.
  One detects extra cycles and the other also detects escape.
  Their required upper bounds are open.
tags: []
sources: []
id: L15874
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, binary log, theta=log 3,
  gamma=1-theta/2, c=ln(4/3), D_t twice the odd count before t
  minus t, M_t=max_(0<=i<=t) D_i. Components group paths
  meeting at possibly unequal dates. Let d_C be the natural
  density of component C. In each escaping E fix o_E and
  let y_(E,j) be its site before first reaching D=j+1, j>=0.
  Write W_t(x) for the product of 3u/(3u+1) at odd departures
  before t. For e=0,1 let L_(E,e) be the limit of
  sum_(x<=X in E) W_infty(x)^e/x divided by ln X. These exist,
  L_(E,0)=d_E and 20d_E/29<=L_(E,1)<=d_E.
  For odd y>0 and h,m>=0 of equal parity put V=m+(log y-
  theta h/2)/gamma. Let A_e sum W_m(x)^e/x over first visits
  from x to y at m including time zero with M_m=D_m=h.
  Uniformly as V tends to infinity, sqrt(pi V/2) A_e equals
  (c/2)L_(E,e)(exp(-(j-h)^2/(2V))-exp(-(j+h+2)^2/(2V)))
  plus o(min(1,(h+1)/sqrt V)), using zero main term off y_(E,j).
  For n>=1 let N_n(y) count integer lists 0=s_0<s_1<...<s_n=2n-1
  with s_i<=2i-1 for i>=1 and y=sum_(i=1..n) 3^(i-1) 2^(-s_i)
  mod 3^n. Set u_0=y, u_i=(2^(s_i-s_(i-1)) u_(i-1)-1)/3,
  z=u_n. Read gaps in order from z, last difference first.
  Filter y by T^i y != y for 1<=i<=2n. As n tends to infinity,
  uniformly on filtered y, n(3/4)^n N_n(y)/y equals
  c L_(E,1) (j/sqrt n) exp(-j^2/(4n))/(8 sqrt pi) plus o(1)
  on y_(E,j), o(1) elsewhere. Its supremum tends to
  (c/8)sqrt(2/(pi exp(1))) max_E L_(E,1), even restricting
  y<=(3/2)^sqrt(2n). Set g=floor(beta n), fixed 0<beta<2gamma.
  Restrict N_n to first gap g from z and z in one class mod
  3^b, integer 0<=b=O(ln n), obtaining N'. Use
  V_s=2n+(log y-g-2+theta(s+1))/gamma. Over filtered odd
  y<=(3/2)^g the maximum of sqrt(pi V_1/2) 2^(g+1)3^b
  (3/4)^n N'/y tends to (c/4)max_E L_(E,1).
  Now take g=floor(n/4) and all odd y<=(3/2)^g without filter.
  Prescribe the first s>=1 gaps from z, total g, first l
  summing to at least 2l for each 1<=l<=s, and one class
  for z mod 3^b, b>=0, s+1+b<=10^(-7)n. Use common s across
  targets. Patterns and classes may depend on n,y. Set
  B_n(y)=2^(g+1)3^b sum_lists 1/z with these restrictions.
  Then max_y B_n(y) tends to c max_C d_C/Delta_C over cycle
  components other than the basin of one, Delta_C the excess
  per least period. The maximum of sqrt(pi V_s/2) B_n(y)
  tends to infinity if such a cycle exists and to
  (c/2) max_E d_E otherwise. Empty maxima are zero.
  For s=floor(10^(-7)n)-1, b=0, if positive Collatz fails,
  for all large n some such y gives raw reciprocal sum
  >>2^(-g)/sqrt(n) for every pattern with gaps at least two.
  With an extra cycle the bound improves to >>2^(-g).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13856, L13889, L14133, L15869]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/_proof|_proof]]: Resolve the signed first-visit source by date and height.
Condition on the prescribed parity prefix by comparing a
single ternary class. Sum a reflected kernel over complete
laps before integrating against the source.

[[theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/evidence/_index|evidence/]]: Compare inverse lists and all their prefixes ending in
one with forward paths. Expand reciprocal and product
weights from exact first-visit trees.

***

**Prescribing a long sequence of gaps and a ternary class
still leaves a reciprocal sum that distinguishes additional
cycles from escape.**

## Statement

Use positive $T(2u)=u$, $T(2u+1)=3u+2$, binary logarithms,
$\theta=\log3$, $\gamma=1-\theta/2$, and $c=\ln(4/3)$.
Write $J_t$ for the number of odd departures in $t$ steps,
$D_t=2J_t-t$, and $M_t=\max_{0\le i\le t}D_i$. Two starts
belong to the same component when their paths meet, allowing
unequal dates. Write $d_C$ for the natural density of component
$C$. In each escaping component $E$ choose $o_E$ and write
$y_{E,j}$ for its site just before the first step reaching
excess $j+1$, $j\ge0$. Write $W_t(x)$ for the product of
$3u/(3u+1)$ over odd departures $u$ before date $t$. For
$e=0,1$ the limits
$$
 \Lambda_{E,e}=\lim_{X\to\infty}\frac1{\ln X}
           \sum_{\substack{x\le X\\x\in E}}\frac{W_\infty(x)^e}x
$$
exist with $\Lambda_{E,0}=d_E$ and
$20d_E/29\le\Lambda_{E,1}\le d_E$. All maxima over empty
families below mean zero.

### A first visit at a specified height

Let $y$ be positive odd and $t_y(x)$ the first visit date
to $y$, including zero, infinite on a miss. For nonnegative
integers $h,m$ of the same parity put
$$
 A_e(h,m,y)=\sum_{\substack{t_y(x)=m\\M_m=D_m=h}}\frac{W_m(x)^e}x,
 \qquad V=m+\frac{\log y-\theta h/2}{\gamma}.
$$
Uniformly as $V\to\infty$,
$$
 \begin{aligned}
 \sqrt{\pi V/2}\,A_e(h,m,y)
   &=\frac c2\Lambda_{E,e}
     \left(e^{-(j-h)^2/(2V)}-e^{-(j+h+2)^2/(2V)}\right)\\
   &\quad+o(\min(1,(h+1)/\sqrt V)).
 \end{aligned}                                                  \tag{1}
$$
Use the main term at $y=y_{E,j}$ and zero elsewhere.

### Counting lists with a filter

For $n\ge1$ let $N_n(y)$ count lists of integers
$$
 \begin{gathered}
 0=s_0<s_1<\cdots<s_n=2n-1,\qquad s_i\le2i-1\quad(i\ge1),\\
 y\equiv\sum_{i=1}^n3^{i-1}2^{-s_i}\pmod{3^n}.                \tag{2}
 \end{gathered}
$$
Define $u_0=y$, $u_i=(2^{s_i-s_{i-1}}u_{i-1}-1)/3$, and
$z=u_n$. We read gaps from $z$ in forward order, beginning
with $s_n-s_{n-1}$. For the next two conclusions require
$T^i y\ne y$ for $1\le i\le2n$.

As $n\to\infty$ uniformly over these filtered targets,
$$
 \frac{n(3/4)^n N_n(y)}y=
 \frac{c\Lambda_{E,1}}{8\sqrt\pi}
         \frac j{\sqrt n}e^{-j^2/(4n)}+o(1),                 \tag{3}
$$
again using zero main term off $y_{E,j}$. The supremum tends
to $(c/8)\sqrt{2/(\pi\exp(1))}\max_E\Lambda_{E,1}$, even
restricting to $y\le(3/2)^{\sqrt{2n}}$.

Fix $0<\beta<2\gamma$, put $g=\lfloor\beta n\rfloor$, and
retain only lists with first gap $g$ from $z$ and $z$ in
a specified residue modulo $3^b$, $0\le b=O(\ln n)$. Call
the count $N'$. Write
$$
 V_s=2n+\frac{\log y-g-2+\theta(s+1)}{\gamma}.
$$
Then
$$
 \max_{\substack{y\le(3/2)^g\\y\ {\rm filtered}}}
  \sqrt{\pi V_1/2}\,\frac{2^{g+1}3^b(3/4)^n N'}y
       \longrightarrow \frac c4\max_E\Lambda_{E,1}.            \tag{4}
$$

### Reciprocal sums without a filter

Take $g=\lfloor n/4\rfloor$ and all positive odd
$y\le(3/2)^g$. Prescribe the first $s\ge1$ gaps
$g_1,\ldots,g_s$ from $z$ and a residue for $z\bmod3^b$,
subject to
$$
 \sum_{i\le l}g_i\ge2l\quad(1\le l\le s),\qquad
 \sum_{i\le s}g_i=g,\qquad b\ge0,\quad s+1+b\le10^{-7}n .
$$
Use positive integer gaps, integer $b$, and the same $s$
for all targets in a row. The pattern and residue can depend
on $n,y$. Put $B_n(y)=2^{g+1}3^b\sum 1/z$ over the retained
lists. For every cycle component $C$ outside the basin of one
write $\Delta_C$ for the excess per least period. Then
$$
 \begin{aligned}
 \max_y B_n(y)&\longrightarrow c\max_C d_C/\Delta_C,\\
 \max_y\sqrt{\pi V_s/2}\,B_n(y)&\longrightarrow
 \begin{cases}
 +\infty&\text{if such a cycle exists},\\
 (c/2)\max_E d_E&\text{otherwise}.
 \end{cases}
 \end{aligned}                                                  \tag{5}
$$

## What it says

Each row in (5) is finite. Already at $s=1$, $b=0$, the
lower limit of the second maximum is zero
exactly when every start enters the cycle of one. One may
also choose from exponentially many patterns. For example,
with $s=\lfloor10^{-7}n\rfloor-1$ and $b=0$, the patterns
with every gap at least two number $\binom{g-s-1}{s-1}$
by counting compositions after subtracting one per gap.
If positive Collatz fails, for every sufficiently large $n$
one target $y$ works for all these patterns simultaneously.
Its raw reciprocal sum for each is $\gg2^{-g}/\sqrt n$,
improving to $\gg2^{-g}$ if there is an extra cycle.

## What it does not give

The result supplies no estimate forcing either maximum in
(5) to vanish. The filtered count (4) detects escape alone.
The local estimate (1) always concerns first visits.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]]
treats first visits with time and odd count retained.
[[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/_index|L15553]]
gives two weighted first-visit sums along an orbit. Here a
barrier persists throughout, a prefix and residue are fixed,
and (5) allows complete final laps.

**The search behind "new".** On 2026-12-27 the ledger,
theory, research, and library were searched for prescribed
inverse gaps, inverse lists, ballot barriers, and moving
targets. This is a corpus comparison only.

## Standing

Proved, tier 0. A Codex (GPT-6) working argument supplied
the local law and the prescribed inverse branches. The
Codex (GPT-6) card author read the argument and derived the
proof here, including the small-height error and the final
lap sum. No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** All inputs are tier 0.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
bounds the signed class error with product weights.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds products before first visits to odd targets.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive component densities.
[[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/_index|L15869]]
gives the growing class comparison and the signed expansion
for all final allowances. The author checked the earlier
inputs at these scopes and derived the last one separately.

## How to verify

Check the scale $V$, the small-height binomial differences,
the weight per list, and the summed kernel on repeated laps
in the [proof](_proof.md). The
[[theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/evidence/_index|finite checks]]
compare lists with actual paths and evaluate both weighted
first-visit expansions.

## Roadmap

To settle the criterion, show the second maximum in (5) tends
to zero along a subsequence for one allowed choice of patterns.
