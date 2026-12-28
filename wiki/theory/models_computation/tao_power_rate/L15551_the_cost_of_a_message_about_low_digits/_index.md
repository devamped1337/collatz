---
name: theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits
desc: |
  One message about the low digits of a start has a sharp
  mean square error for predicting a Boolean mark when the
  remaining digits are known. A reader starting from the low
  end in base two or three needs exponentially many states
  even for small fixed mean error.
tags: []
sources: []
id: L15551
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. Fix
  Boolean f with f(Tx)=f(x) off a finite set and natural
  mean p in (0,1). Put V=p(1-p), theta=log_2 3. There is an
  absolute delta>0 with the following property. For integers
  a,b>=0 let k=a+b tend to infinity with k<=delta U, U real.
  Set A=2^a 3^b, H=theta(b+a/2), 0<=R<=H. Sample integers
  r,u independently and uniformly in [0,A), [2^U,2^(U+1)).
  An encoder sees r and sends one of q messages. A decoder
  sees this and u and predicts f(Au+r) by a real number.
  Allow random coins independent of inputs, possibly shared.
  Every sequence with log_2 q<=R+o(k) has mean squared
  error at least (2V/pi) arcsin sqrt((H-R)/(U+H)) minus
  o(1). For k=o(U) the lower bound is
  (2V/pi) sqrt((H-R)/U) minus o(sqrt(k/U)).
  A deterministic code with q<=(a+1)2^floor(R) attains
  both up to their respective errors. Consequently there
  are c,e>0 such that for all sufficiently large N a
  one-pass reader from low to high in base two or three with at
  most 2^(cN) states has mean squared error at least e on
  uniform canonical N-digit inputs and on uniform padded
  N-digit words, f(0)=0. Only the state is retained. Rules
  may depend on length and position and use such coins.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L15549]
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_proof|_proof]]: Reveal the low odd count and resample within a message.
The amount left unspecified forces many moves of the
count gap. Sending a rounded endpoint matches the
resulting lower bound at one cut.

[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/evidence/_index|evidence/]]: Check the mixed carry and the message variance identity.
Reverse short pairs by active stretches and compare the
gap with a lazy walk using exact second differences.

[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/moves|moves]]: On fair bits, few dates with unequal counts or a move
permit few translations for a fixed first input. For
a short translation a lazy walk bounds increasing
functions of the absolute gap.

***

**A message retaining the odd count and a rounded endpoint
attains the leading error of the best possible prediction
from the low block and the remaining digits.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Fix a Boolean mark $f$ with $f(Tx)=f(x)$ except at finitely
many $x$ and natural mean $0<p<1$. Write $V=p(1-p)$,
$\theta=\log_2 3$, and $\gamma=1-\theta/2$.

For integers $a,b\ge0$ let $k=a+b\to\infty$ and set
$$
 A=2^a3^b,\qquad H=\theta(b+a/2),\qquad 0\le R\le H.
$$
Draw integers $r,u$ independently and uniformly from
$[0,A)$ and $[2^U,2^{U+1})$ respectively, with $U$ real.
An encoder sees only $r$ and sends one of $q$ messages.
A decoder sees the message and $u$ and predicts $f(Au+r)$
by a real number. There is no computation limit on either
side. The tables may depend on all parameters. Random coins
independent of the inputs may be shared.

There is an absolute $\delta>0$ such that along every
sequence with $k\le\delta U$ and $\log_2 q\le R+o(k)$ the
mean squared error is at least
$$
          \frac{2V}{\pi}\arcsin\sqrt{\frac{H-R}{U+H}}-o(1).
                                                          \tag{1}
$$
When $k=o(U)$ it is at least
$$
          \frac{2V}{\pi}\sqrt{\frac{H-R}{U}}
                        -o(\sqrt{k/U}).                    \tag{2}
$$
One deterministic code using at most
$(a+1)2^{\lfloor R\rfloor}$ messages attains these expressions
up to the respective errors.

In particular there are $c,e>0$ depending on $f$ such that,
for every sufficiently large $N$, any reader in base two
or three with at most $2^{cN}$ states has mean squared error
at least $e$ on uniform canonical $N$-digit inputs. The
same holds on uniform padded words, setting $f(0)=0$.
The reader makes one pass from the least significant digit
to the most significant. Only the state carries over. The
rules may depend on length and position and use random
coins as above.

## What it says

For a Boolean answer squared error equals classification
error. Even a small fixed error requires linear storage in
bits in this reading order. The result applies to visiting
$5$ and, given a start missing $1$, membership in its
component by the
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|positive variance examples of L15549]].

## What it does not give

At $R=0$ the upper bound still allows the count, which can
cost $\log_2(a+1)$ bits. At $R=H$ the formulas give no
next-order term. The linear range here may be very small.
The decoder may use the true mark table at a single cut.
This gives no algorithm for reaching the stated error in
one pass. Neither example supplies a contradiction to the
existence of a miss.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_index|L14510]]
optimizes messages about a fixed number of leading digits
and bounds readers with fixed state and pass counts.
[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_index|L14139]]
studies prediction from the residue alone. Both use the
finite-place rational Subspace Theorem. Here the message is
about a growing low block, and the decoder also knows the
high block.

[[theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/_index|L14666]]
counts shifts with small fair distance by a comparison
of the two parity words.
[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667]]
gives the typical distance and the typical survival law.
A message can select atypical differences. The proof here
bounds the probability of having too few active dates
under any message and obtains a matching upper estimate
for the rounded endpoints. This comparison needs only
differences in a bounded range for each input length.
For the other reading direction
[[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_index|L15550]]
uses exact equality on every binary continuation.

**The search behind "new".** On 2026-12-26 a search of
the ledger, theory, research, and library pages covered
low digits, leading digits, mark prediction, messages,
rate-distortion, states and passes, one pass, affine
sections, and the arcsine and coalescence laws for shifts.
The comparison is with the corpus. No outside literature
search was made.

## Standing

Author-recorded at tier 0. An Astra writer proposed both
formulas, the conditional sampling argument, and the rounded
code, using translation estimates as inputs. Two Astra
readers independent of the writer and the card author read
the working text. One examined the rate argument in detail
and identified a bounded translation argument. The other
checked the example of visiting five and the mark comparison.
The card author derived the coding bounds, the direct count
conditional on the first input, and the comparison with a
lazy walk used here. The cited claim and manuscript estimates
are inputs, without a new derivation of their proofs. No
independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|L15549]]
supplies the examples and the
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|two normalized row estimates]]
for the reduction to fair bits.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives survival after restarting from a small normalized
intercept. These are tier 0 inputs. The
[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/moves|fair-bit calculation]]
uses the manuscript pair chain for the wait at a nonzero gap
and adapts its block argument for moves. It uses the expected
departure bound specified in the row estimates.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_proof|proof]]
check the mass of each typical endpoint and the single factor
of $q$ when summing over messages. Check why the lower bound
uses a deterministic interval of walk times, and why for
the upper bound inactive dates help the comparison.
The [[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/evidence/_index|finite checks]]
cover the lifts, conditional variance, and parts of the
fair-bit calculation.

## Roadmap

Both bounds and their attainment at one cut have no remaining
step in the stated range.
