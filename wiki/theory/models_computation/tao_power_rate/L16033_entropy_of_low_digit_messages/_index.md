---
name: theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages
desc: |
  For predicting a Boolean mark, an entropy budget on
  the low digits gives a linear error curve. Optimal
  messages for this budget or a fixed alphabet must
  preserve an estimate of the odd count. This sets
  sharp memory requirements on one-pass encoders.
tags: []
sources: []
id: L16033
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on nonnegative integers.
  Fix Boolean f, f(0)=0, f(Tx)=f(x) off a finite set,
  natural mean p in (0,1). Put V=p(1-p), a=(log 3)/2,
  b=a/(1+a) in bits. Let n tend to infinity, n=o(N).
  Sample r,m independently, uniform on padded words
  of n,N-n bits. An encoder of r sends a finite message
  M. A decoder knowing m,M predicts f(2^n m+r) by a real.
  Both may use shared coins C independent of the inputs.
  Normalize mean squared error by (2V/pi) sqrt(n/N).
  Fix R in [0,a]. For log alphabet size at most
  R n+o(n), the optimal normalized error is sqrt(a-R)+o(1).
  For H(M|C)<=R n+o(n) it is (a-R)/sqrt(a)+o(1).
  Each gives a lower bound up to o(1) and is attained.
  Either equality forces E Var(J_n(r)|M,C)=o(n), where
  J_n counts odd departures before date n. For one-pass
  encoders from the low end retaining only state S_l
  after l digits, message from final state and coins,
  the minimum peak log state count attaining the alphabet
  optimum under that budget is max(R,b)n+o(n). Under
  the entropy budget every attaining reader satisfies
  H(S_l|C)>=(R/a)a l+(1-R/a)min(a l,n-l)-o(n) uniformly
  in l and one attains equality up to o(n) throughout.
  Rules may depend on lengths and position. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15406, L15549, L16011]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/_proof|_proof]]: A small affine distance limits the number of possible
sites even after fixing the count gap. Apply this
to two draws given a message. Equality forces count
recovery and, for entropy, two limiting information
levels.

[[theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/evidence/_index|evidence/]]: Test recovery from the site residue and the end of
the word, injectivity of the ordered intercept, and
the prediction identity for visiting five.

***

**Every optimal low-digit message for a mark of positive
variance estimates the odd count to mean squared error
$o(n)$, even when the budget concerns only message entropy.**

## Statement

Use binary logs and entropies. On nonnegative integers let
$T(2x)=x$, $T(2x+1)=3x+2$ and let $J_n$ count odd inputs to
the first $n$ steps. Fix a Boolean $f$ with $f(0)=0$,
$f(Tx)=f(x)$ except at finitely many sites, and natural
mean $p\in(0,1)$. Set
$$
 V=p(1-p),\quad \theta=\log 3,\quad a=\theta/2,\quad
 \gamma=1-a,\quad b=a/(1+a).
$$
Take integers $n\to\infty$, $n=o(N)$. Draw independently
uniform integers $0\le r<2^n$ and $0\le m<2^{N-n}$.
An encoder sees $r$ and sends a finite message $M$. A
decoder sees $M,m$ and predicts $f(2^n m+r)$ by a real
number. Both may use shared coins $C$ independent of the
inputs and arbitrary tables depending on the lengths.
Divide mean squared error by $(2V/\pi)\sqrt{n/N}$ to
obtain the normalized loss.

For any fixed $0\le R\le a$ the following numbers are lower
bounds on limiting inferior normalized loss. Each is
attainable as a limit under the corresponding budget.

| Budget | Optimal limit |
| --- | --- |
| Log message alphabet size at most $Rn+o(n)$ | $\sqrt{a-R}$ |
| $H(M\mid C)\le Rn+o(n)$ | $(a-R)/\sqrt a$ |

Attaining either limit under its budget forces
$$
 \mathbb E\operatorname{Var}(J_n(r)\mid M,C)=o(n).         \tag{1}
$$

A one-pass encoder reads the $n$ bits of $r$ from the low
end including any leading zeros. Only its finite state
$S_\ell$ after $\ell$ bits carries over. Transitions may
use position and coins. The final state and coins give $M$.
The decoder remains unrestricted.

Under the alphabet budget the minimum peak log state count
for attaining the optimal loss is $\max(R,b)n+o(n)$. Under
the entropy budget, with $\alpha=R/a$, every attaining
one-pass encoder satisfies
$$
 H(S_\ell\mid C)\ \ge\
 \alpha a\ell+(1-\alpha)\min(a\ell,n-\ell)-o(n)          \tag{2}
$$
uniformly in $\ell$. There is one attaining equality up
to $o(n)$ at all cuts.

## What it says

The entropy budget allows a coin to choose between
sending the full reached site and sending only the odd
count, retaining that count on both outcomes. The
alphabet budget gives a different tradeoff. At $R<b$
a reader with peak log state count at most $Rn+o(n)$
has limiting inferior loss strictly above the alphabet
optimum even if its output uses the whole budget.

## What it does not give

The prediction table may know the mark everywhere.
The result gives no efficient decoder and does not
determine the optimal loss under a peak constraint
below $bn$. At $R=0$ the budget still allows a
sublinear number of bits.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|L15551]]
gives the alphabet curve for a high word in an octave
and also handles mixed radices and larger low blocks.
Here the high word is padded. The additional results
are the entropy curve, the count constraint at equality,
and the sharp one-pass costs. The proof keeps the
count gap in the metric estimate even for messages
that do not determine the count.

**The search behind "new".** The comparison covers
the ledger, theory, research, and library indexes for
messages, mark prediction, rate-distortion, one-pass
readers, memory, and state entropy. It addresses the
local corpus only.

## Standing

Author-recorded, tier 0. The card author (GPT-6)
reconstructed the argument from working notes on
message entropy, using an octave comparison to derive
the padded estimate for finite defects. The cited
results are inputs at the stated scope. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
gives the counts of integral intercepts, the upper
estimate on boxes, and the bound on distance above
the degree.
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|L15549]]
supplies its
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|relative comparison of two rows]]
for Boolean marks with finite defects.
[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_index|L16011]]
supplies the entropy and mass estimates at a cut,
the information forced by a count approximation,
and a reader that attains the count bound.

## How to verify

In the [proof](_proof.md) check the discarded mass
relative to the loss scale, the small-ball estimate
at a nonzero count gap, and the reconstruction using
the remaining bits in Section 5. The
[[theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/evidence/_index|finite checks]]
test the prediction identity and the recovery at a cut.

## Roadmap

The benchmark losses and the stated costs of attaining
them are determined.
