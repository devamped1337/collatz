---
name: theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target
desc: |
  A stretched exponential moment of visitor delays gives the exact
  upper rates for two changes of bias at one fixed integer. A
  relative count holds for each prescribed initial word and class
  on moving rows. Shifting both indices along one actual orbit
  separates escape from eventual periodicity.
tags: []
sources: []
id: L15433
statement: |
  Use positive T(2v)=v,T(2v+1)=3v+2, J_H its odd count, S the
  odd return and H_n the duration of n returns. At a fixed y
  prime to three use all visits or first visits, consistently.
  Set N(H,j)=3^j # {x:T^H x=y,J_H=j}/binom(H,j). For odd y
  put W(n,p)=sum_(x odd,S^n x=y) (3p)^n (1-p)^(H_n(x)-n).
  Use the earliest minimum of 2^(t/16) T^t x through the first
  visit to y or, on a cycle, through the last site outside it,
  omitting cycle starts. Let L be the possible minimum sites z,
  k_z the odd count from z to the first y. For 0<tau<1 put
  A=sup{b>=0:sum_(z in L) exp(b k_z^tau)/z<infinity}.
  A>0 iff the first times on visitors are O_y(ln(2x)^(1/tau)).
  N and W tend to the same positive finite constant for
  0<=1/2-j/H<=C H^(-a) and 0<=1/2-p<=C n^(-a) respectively,
  for any fixed a,C>0. The N limit also holds at
  abs(j-H/2)<=C sqrt H. For s=-log_2(1-p) tending to one
  from above with n^(1-tau) ln((2^s-1)/3^(s-1)) -> u>0,
  limsup ln W/n^tau=max(0,u-A). For 0<a<1/2, tau=(1-2a)/(1-a),
  g=1-log_2(3)/2 and j=H/2+(u+o(1))H^(1-a), u>0, the limsup
  of ln N/H^(1-2a) equals sup_(t>=0) (4g u t-2g^2 t^2-A t^tau),
  using just zero if A=infinity. The fair limits hold respectively
  for u<A and for strict negativity at all t>0. At
  abs(j-H/2)<=C H^(1-a) allow moving y prime to three with
  some visitor of log size ln(2v)<=C H^(1-2a) and first time
  <=C H^(1-a). Prescribing any initial word of length l=o(H^a)
  and class modulo odd P<=exp(H^a) multiplies either count by
  (1+o(1))/(2^l P) uniformly. Separately fix odd m, take i,M
  tending to infinity independently, j=M/2+O(sqrt M), and an
  initial word of length l with r ones. For some c>0 and all
  classes modulo odd P with 3^r P<=2^(cM), count starts in that
  class with that word reaching S^i m at duration l+M+H_i(m),
  count r+j+i, allowing repeats. Multiply by P 3^(r+j)/binom(M,j)
  to get V. On escape V tends uniformly to a finite positive
  constant depending only on m. On eventual periodicity
  ln V >>_m min(i,M), with ln V/i tending to
  (period/odd count per period) ln 2-ln 3 if i=o(M).
  [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L13897, L14147]
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof|_proof]]: Split strict inverse words into blocks with exponentially small
long tails. A Taylor polynomial in the bias then controls the
absolute errors of the binomial recurrence. Restoring each
visitor's actual suffix gives the two thresholds.

[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/evidence/_index|evidence/]]: Enumerate the cuts into the known cycle and other small targets.
Check the signed recurrence at two rational biases and the exact
class after every short initial word.

[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/initial_words|initial_words]]: A relative estimate for each starting class allows a prescribed
parity word. On an escaping orbit, shifting both the duration
and the count gives a finite limit at every relative speed.

***

**The delay of visitors to a fixed integer determines how far
the central count estimate extends on its upper side.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Write $J_H(x)$ for the number of odd departures before time
$H$ and $t_y(x)$ for the first time at $y$, zero allowed.
For odd $x$ put $Sx=(3x+1)2^{-g(x)}$,
$g(x)=v_2(3x+1)$, and $H_n(x)=\sum_{i<n}g(S^ix)$ with
$i$ starting at zero. A unit here means prime to three,
with either parity.

At a fixed unit $y$ set
$$
 \begin{aligned}
 N_{H,j}(y)&=\frac{3^j}{\binom Hj}
           \#\{x:T^Hx=y,\ J_H(x)=j\},\\
 W_n(p,y)&=\sum_{x\ {\rm odd},\,S^nx=y}
                      (3p)^n(1-p)^{H_n(x)-n}\qquad(y\ {\rm odd}).
 \end{aligned}
$$
Use $0\le j\le H$, $0<p<1$. A superscript $\flat$ restricts
to first visits. Each assertion holds with either convention
unless specified.

For each visitor take the earliest minimum of $2^{t/16}T^t x$
through the first visit. If $y$ is periodic, omit starts
on the cycle and minimize only through the last site outside
the cycle. Let $L_y$ be the set of possible sites $z$ at
these minima. Use the **whole** first visit from $z$ to $y$
for $a_z=t_y(z)$ and $k_z=J_{a_z}(z)$. Define
$$
 A_y(\tau)=\sup\left\{b\ge0:
        \sum_{z\in L_y} z^{-1}\exp(bk_z^\tau)<\infty\right\},
 \qquad 0<\tau<1.
$$
Then $A_y(\tau)>0$ exactly when
$t_y(x)\ll_{y,\tau}(\ln(2x))^{1/\tau}$ for every visitor $x$.

### The two thresholds

There are constants $0<c_y^\flat\le c_y<\infty$.
For any fixed $a,C>0$ we have $N_{H,j}(y)\to c_y$
uniformly when $0\le1/2-j/H\le CH^{-a}$, and also for
$|j-H/2|\le C\sqrt H$. At odd $y$,
$W_n(p,y)\to c_y$ uniformly when $0\le1/2-p\le Cn^{-a}$.
For first visits the limits are $c_y^\flat$.

For odd $y$ take $s=-\log_2(1-p)\to1$ from above with
$n^{1-\tau}\ln((2^s-1)/3^{s-1})\to u>0$. Then
$$
 \limsup_{n\to\infty} n^{-\tau}\ln W_n(p,y)
                      =\max(0,u-A_y(\tau)).
$$
If $u<A_y(\tau)$ the actual fair limit holds.

For $0<a<1/2$ put
$\tau=(1-2a)/(1-a)$ and $\gamma=1-(\log_2 3)/2$.
For each integer sequence $j=H/2+(u+o(1))H^{1-a}$,
$u>0$, we have
$$
 \limsup_{H\to\infty}\frac{\ln N_{H,j}(y)}{H^{1-2a}}
  =\sup_{t\ge0}\{4\gamma u t-2\gamma^2 t^2-A_y(\tau)t^\tau\}.
$$
Use only $t=0$ if $A_y(\tau)=\infty$. If the expression
is strictly negative at all $t>0$ the actual fair limit
holds. As before the same statements hold for first visits.

### Initial words and moving targets

Keep $0<a<1/2$ and fix $C>0$. Suppose
$|j-H/2|\le CH^{1-a}$. Allow any unit $y$ with some
visitor $v$ satisfying
$$
       \ln(2v)\le CH^{1-2a},\qquad t_y(v)\le CH^{1-a}.
$$
Prescribing **any** first $l=o(H^a)$ departure bits and
any one class of $x$ modulo odd $P\le \exp(H^a)$ multiplies
the count by $(1+o(1))/(2^lP)$ uniformly. The original
counts are positive for large $H$.

There is a separate comparison at the two clocks of one
fixed odd $m$, which may be divisible by three. Take
$i,M\to\infty$ in any relative order and $j=M/2+O(\sqrt M)$
integral. Choose a binary word of length $l$ with $r$ ones.
Count all starts having that initial word and in a prescribed
class modulo odd $P$ with
$$
     T^{l+M+H_i(m)}x=S^i m,\qquad
     J_{l+M+H_i(m)}(x)=r+j+i .
$$
Multiply the count by $P3^{r+j}/\binom Mj$ to get $V$.
For some $c>0$ the following limits hold uniformly for
$3^rP\le2^{cM}$, with no further restriction on $l$.

* If $m$ escapes, $V$ tends to the positive finite constant
  in [[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/initial_words|equation (21)]].
* On eventual periodicity $\ln V\gg_m\min(i,M)$. If $i=o(M)$
  then $\ln V/i\to(P_0/Q_0)\ln 2-\ln 3>0$, where the
  ultimate cycle has $P_0$ shortcuts and $Q_0$ odd departures.

## What it says

At the stated upper count scale a bounded normalized count
for even one $u>0$ is equivalent to the visitor time bound.
If that bound fails, the upper log rate is $2u^2$ for
every $u>0$. The relative estimate for a prescribed initial
word still holds in this case. It also applies with the
target chosen along the actual trajectory of a fixed odd
start through $CH^{1-a}$ shortcuts, after at least one step.

In the last comparison one can prescribe the first $l$
bits of $m$ itself and the class of $m$ modulo $P$.
The count then concerns starts congruent to $m$ modulo
$2^lP$. The added $i$ odd departures can take arbitrarily
many steps compared with $M$.

## What it does not give

The time criterion places no constraint on nonvisitors.
A zero log rate alone gives no limit at a tie in the
variational formula. The shifted comparison permits both
additional cycles and escape. No lower speed of escape is
assumed.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_index|L14146]]
gives the full fixed-target count in a central window.
[[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_index|L14179]]
gives exponential lower bounds in prescribed classes for
a wider range of ratios.
[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
and [[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_index|L15054]]
give expansions and initial observations at almost every
ternary root. Here a growing prescribed word and modulus
have a relative comparison at a specified positive target.
The rate above the center uses the tail of its own suffix
counts. [[theory/models_computation/tao_power_rate/L15027_delay_moments_at_four/_index|L15027]]
uses power moments and the reciprocal mass at four.
The present threshold is a stretched exponential moment
and gives the rate at each of two clocks.

**The search behind "new".** On 2026-12-26 the search in
`wiki/lemmas.md`, theory, research, and the library Markdown
used `3^j/binom` and its typeset form, `(1-2a)/(1-a)`,
visitor times, strict counts and columns, moderate deviations,
off-center counts, fair and moving bias, stretched exponential
moments, prescribed initial bits, and references to L13897,
L14146, L14147, and L15027. I found no matching pair of
thresholds or comparison after shifting by both actual clocks.
This is a corpus comparison. No separate literature search
was run.

## Standing

Recorded at tier 0. Working arguments by Astra writers supplied
the renewal with a moving bias, the two rate formulas, the suffix
comparison, and the shift along one orbit. Another Astra reading
of the moving-target argument supplied the stopped recurrence
for a single class. A second Astra reader independent of the
writers and card author read the boundary and moving-target
arguments and checked the strict estimates and threshold proof.
The card author (Astra) read the arguments for these clauses and
derived the proofs here, including the individual initial word
estimate and the use of central blocks in the periodic lower
bound. No step relies on a reading alone. No independent
verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
compares a specified odd class to all starts on a short
initial segment at the fair bias.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
supplies uniform positivity at the central count. Both
inputs are recorded at tier 0. The fair recurrence and cut
argument are derived here, following the sections identified
in the proof.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof|proof]]
check the absolute error after reweighting, the possible
nonunit cuts in the series test, and the common choice of
$j(H)$ on the realizing subsequence. In the
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/initial_words|starting class calculation]]
check the last long block and the estimates uniform in
$i/M$. The [[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/evidence/_index|finite checks]]
compare the word partitions, prescribed classes, and visits
from the two directions.

## Roadmap

The formulas leave the value of the delay threshold to be
determined for a given target. The estimates here do not
decide whether the prescribed visitor bound holds.
