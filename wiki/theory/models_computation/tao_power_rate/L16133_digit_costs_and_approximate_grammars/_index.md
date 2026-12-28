---
name: theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars
desc: |
  Sharp one-way message and one-pass state costs for
  predicting a Boolean mark in any base at vanishing error.
  The same lower bound gives sharp exponents for overlapping
  block dictionaries and approximate grammars. The lower
  bounds assume the finite-place rational Subspace Theorem.
tags: []
sources: []
id: L16133
statement: |
  Assume the finite-place rational Subspace Theorem for
  the lower bounds. On nonnegative integers take T(2x)=x,
  T(2x+1)=3x+2. Fix Boolean f with f(0)=0, f(Tx)=f(x) off
  a finite set, and natural mean in (0,1). Use binary logs,
  g=1-(log 3)/2. Costs below are sharp to leading order
  (liminf lower bound, deterministic attainment as a limit).
  For a uniform padded n-digit word in fixed base b>=2 put
  B=n log b, l=v_2(b)/log b, a=1-g l. For error probability
  o(1) predicting f of its value, log message alphabet size
  divided by B when sending from the low or high floor(t n)
  digits to the remaining digits has optimum a t or
  min(t,(a/g)(1-t)), respectively, for fixed 0<t<1. Even
  restricting the sender to any fixed positive proportion of
  strings preserves these bounds. For one pass on the full
  input, low or high first, optimal log peak state count
  divided by B is a or a/(a+g), respectively. Only state
  persists. Rules may depend on length and position. Shared
  coins independent of the input are allowed in both models.
  For length m blocks starting at 1,...,X, log X/log m
  tending to C in (1,infinity), put r=min(C,1/g). On any
  positive proportion of starts, approximating the blocks
  with mean Hamming error o(m) requires log dictionary
  size and assigned-index entropy in bits under uniform
  sampling there each at least (r-o(1))log m. Both bounds
  are attained on the full sample. For approximations to
  f(1)...f(X) with o(X) errors, the optimal log size
  divided by log X is 1-g for binary straight-line rules,
  earlier-copy phrases allowing overlap, and string
  attractors, attained simultaneously. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14125, L14135, L14401, L15409]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/_proof|_proof]]: A long common suffix permits separate changes of two
counts. Averaging over separated scales contradicts
accurate answers from too few messages. Tables indexed
by counts and small corrections attain the costs.

[[theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/evidence/_index|evidence/]]: Enumerate two small digit cuts and check each residue
update. Compare pairs generated from independent signs
with the pairs obtained by actual shortcut iteration.

***

**In base two, reading either end first costs a fraction
$(\log_2 3)/2$ of the input length in bits if the error
probability must tend to zero.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on nonnegative integers.
Take a fixed $f$ with values zero and one, $f(0)=0$,
$f(Tx)=f(x)$ except at finitely many sites, and natural
mean $p\in(0,1)$. Write $\log=\log_2$, $g=1-(\log 3)/2$.
Assume the finite-place rational Subspace Theorem for all
lower bounds. Each optimum below means a lower bound on
the limiting inferior and a sequence attaining it as a limit.

### Digits

Fix a base $b\ge2$. Choose a uniform word of $n$ digits
including leading zeros, and predict $f$ of its value with
error probability $o(1)$. Put $B=n\log b$, $\ell=v_2(b)/\log b$,
$a=1-g\ell$. Fix $0<t<1$. One party sees the first
$\lfloor tn\rfloor$ digits in the chosen order and sends one
message. The other sees the remaining digits and predicts.
Alternatively one reader makes a single pass in that order,
retaining only a state and answering from the final state.
Divide the log message alphabet size or log maximum number
of states at any position by $B$. The optima are
$$
 \begin{array}{c|cc}
  &\text{low first}&\text{high first}\\ \hline
 \text{message}&at&\min(t,(a/g)(1-t))\\
 \text{one pass}&a&a/(a+g).
 \end{array}                                                     \tag{1}
$$
The message results still hold if the sender's string is
uniform on any subset of proportion bounded below, with the
other string independently uniform. Computations are unrestricted.
Rules may depend on length and position. Both models permit
random coins independent of the inputs, including shared coins.

### Blocks and prefixes

For integers $m,X\to\infty$ with $\log X/\log m\to C$,
$1<C<\infty$, assign each start in a subset of $1,\ldots,X$
of proportion bounded below an entry of a dictionary of
binary words of length $m$. Require mean Hamming distance
$o(m)$ from the actual blocks $f(x)\ldots f(x+m-1)$ under
uniform sampling there. The optimal log size and the optimal
entropy in bits of the assigned index, divided by $\log m$,
both equal
$$
                         r=\min(C,1/g).                          \tag{2}
$$
The same log size exponent suffices to cover all but $o(X)$
starts at some radius $o(m)$. At any exponent below $r$
a radius $o(m)$ covers only $o(X)$ starts.

Approximate the prefix $f(1)\ldots f(X)$ by a binary word
with $o(X)$ substitutions. For each of the following sizes
the optimal log size divided by $\log X$ is $1-g$, attained
on the same approximating words.

* Count the rules of an acyclic grammar producing one word.
  Each rule produces a letter or concatenates two earlier rules.
* Count phrases in a left-to-right parsing into single letters
  and exact copies starting at strictly earlier positions,
  allowing overlap.
* Count positions in a string attractor. Every distinct nonempty
  contiguous factor must have an occurrence touching the set.

## What it says

At each fixed saving in exponent the error fraction is
bounded away from zero. Otherwise a subsequence would violate
one of the lower bounds. The assertion concerns symbols on
consecutive starts. The upper constructions can use tables
of values of the given mark.

## What it does not give

This gives neither the optimum at prescribed nonzero error
nor the exact cost with no errors. It bounds storage, leaving
transition table size and time unrestricted. It gives no
decision about convergence of all trajectories.

## Comparison

[[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_index|L15550]]
requires exact answers on canonical binary inputs.
[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|L15551]]
gives a mean squared error curve for a short block at the
low end. Here both blocks can occupy arbitrary fixed
fractions of the digits and the loss must vanish.
[[theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_index|L14510]]
treats fixed leading lengths and bounded state and pass
counts. The overlapping starts in (2) need no digit alignment.
These comparisons concern the stated results only.

## Standing

Proved, tier 0. A working text supplied the rates, the
two independent sequences of signs, and the table updates.
The GPT-6 card author read these arguments and derived
the proof below, combining the two high-end lower bounds
and using the count of shifts directly at the low end.
The cited estimates were read as inputs. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes one odd residue condition from two marks.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls rounding and nearby counts.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
bounds the covariance at separated scales.
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
counts translations with small disagreement. All are tier 0.
The first, third, and fourth use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem, printed page 741]]
in fixed dimensions at least two. We assume it through those
inputs, allowing the fixed odd primes of the base as well as
two, three, and infinity. The library records a statement check.

## How to verify

In the [proof](_proof.md) check the change of progression
at a restart, the conditioning on signs before changing
counts, and the information retained across successive cuts.
The [[theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/evidence/_index|finite checks]]
compare updates with iteration and both sign sequences with
the full distribution of parity pairs.

## Roadmap

The approximation problems are settled at the stated
precision under the given hypothesis.
