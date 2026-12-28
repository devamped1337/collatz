---
name: theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation
desc: |
  A report on each fixed block of parities can match the reports
  on a fair walk through descent if the information per bit is
  below the mean log drop. Above it, matching usually fails.
  One coupling keeps the running odd counts within three and
  retains an exact restart after a delay.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
id: L15378
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Use binary logs, theta=log 3, gamma=1-theta/2. On integers
  let T_q halve evens and take odds to (3x+q)/2 for
  q in {-1,1,5,7}. Take x uniform among integers in a half-open
  interval I of length X=2^v, v>r>=2. On its departure parities
  and separately on iid fair bits, apply the same finite channel
  Q independently on disjoint consecutive b-bit blocks from
  date zero, b>=1 fixed. For a fair block U and report Y with
  law P put L=log(Q(Y given U)/P(Y)), h=E L/b. On either word
  let J_i count ones before i, W_i=i-theta J_i. On fair bits
  put v_i=v-W_i and tau_a=min{i>0: a divides i, v_i<=r}.
  (a) If h<=gamma-eta, eta>0, some coupling matches every
  report through tau_b outside probability O_{b,eta,A}(r^(-A))
  for every A>0, uniformly in Q and its finite alphabet.
  One may match through tau_B and keep all totals at B-multiples
  through it, B a fixed multiple of b depending on b,eta.
  B=b works if the report determines its count.
  (b) Under (a)'s rate bound, stop at tau_1 in a separate
  coupling. At each s through this stop use a start x_s uniform
  on 2^(v_s-v) I given the first s fair bits, x_0=x. At the stop
  the same conditional law holds given the entire fair sequence.
  Form the word of s fair bits followed by parities from x_s,
  with independent channel reports given the first s fair bits
  and x_s. Outside the same error all stage words agree in every
  report and all B-block totals. Sites and counts from x and
  stage s agree at every n>=s+B+v_s^(1/8), simultaneously.
  For a constant report with b=1 one can use B=8192. On success
  the counts of any two stages differ by at most three at every
  date. In (a) the same bound holds on success through tau_B.
  Both bounds hold with a suitable B for fixed Q with
  h<log(28/27)/8.
  (c) Under (a)'s rate bound, on I=[X,2X) with 12<=F<X, one can
  match through the b-block of first entrance into [1,F],
  counting nonarrival as failure, with (a)'s error at log F.
  (d) For fixed Q as v tends to infinity, success tends to zero
  in every coupling when h>gamma and r=o(v) in (a) through tau_b,
  or log F=o(v) in (c). At h=gamma and log F/sqrt(v) tending
  to finite lambda in (c), the limsup is at most
  Phi(lambda sqrt(b gamma)/sigma), Phi standard normal,
  sigma^2=Var(L-W_b(U))>0. This also holds through tau_b with
  r replacing log F for deterministic reports or reports
  determining the count. Under r tending to infinity and r=o(v),
  matching to tau_b with success tending to one holds for counts
  exactly at b>=15 and for one fixed bit exactly at b>=5.
  [map: shortcut T_q]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T10:10:56Z
updated: 2026-12-26T10:10:56Z
---

# theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/_proof|_proof]]: Keep the reports in the entropy estimate for the finite
ternary offset. One more trit removes a starting class.
Preserve the same reports at every restart and test the
converse by likelihood ratios at a passage date.

[[theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/evidence/_index|evidence/]]: Check the count thresholds and guide calculations, two noisy
observation laws and the trit comparison after a raw prefix.

***

**One can match every fifth parity to fair bits through descent,
or keep the running odd counts within three at every date.**

## Statement

Use binary logarithms. Fix $q\in\{-1,1,5,7\}$ and let
$T_q$ halve even integers and send odd integers to $(3x+q)/2$.
Write $J_i$ for the number of ones in the first $i$ letters of
a binary sequence. For an integer start these letters are the
parities of its departing sites, beginning with the start. Put
$$
 \theta=\log 3,\qquad \gamma=1-\theta/2,\qquad
 W_i=i-\theta J_i .
$$
Assume the rational Subspace Theorem at infinity, two, and three.

Draw $x$ uniformly among the integers of a half-open interval
$I$ of length $X=2^v$. The comparison sequence $\xi$ consists of
independent fair bits. On each side, given the input, report
independently on successive disjoint blocks of $b\ge1$ bits
beginning at date zero. Use one fixed transition matrix $Q$
to a finite alphabet. A report may itself be a list. For a
uniform block $U$ with report $Y$ of marginal law $P$, define
$$
 L=\log\frac{Q(Y\mid U)}{P(Y)},\qquad
 h=\frac{\mathbb E L}{b}=\frac{I(U,Y)}{b}.
$$
Here $I(U,Y)=H(U)-H(U\mid Y)$ is mutual information
in bits. For a deterministic report $h=H(Y)/b$. A coupling
preserves the two experiments, including the reports. Their
random choices may depend on one another.

**(a) Match to a fair stopping date.** For $v>r\ge2$, set
$$
 v_i=v-W_i(\xi),\qquad
 \tau_a=\min\{i>0:a\mid i,\ v_i\le r\}.
$$
Suppose $h\le\gamma-\eta$ with $\eta>0$. A single coupling
matches every report up to and including $\tau_b$, except with
probability
$$
                   O_{b,\eta,A}(r^{-A})\qquad(A>0).
$$
The estimate is uniform in $I$, the matrix, and the finite
alphabet. For some fixed multiple $B$ of $b$ depending only on
$b,\eta$, one can match through $\tau_B\ge\tau_b$ and match
the counts at all $B$-boundaries through that date. If the
report determines the count, take $B=b$. In this case the
two passage dates agree on success and the same error bounds
total variation for the stopped reports, including nonarrival.

**(b) Match with a restart.** Under the information bound of (a),
stop at $\tau_1$ in a separate coupling. At each stage
$0\le s\le\tau_1$ there is a start
$x_s$, with $x_0=x$. Given the first $s$ fair bits, $x_s$ is
uniform among the integers of $2^{v_s-v}I$. At the stop the
same law holds given the entire fair sequence. Stage $s$ uses
the first $s$ fair bits then the parities from $x_s$. Given
the prefix and $x_s$, its reports have the specified independent
laws. These conditional laws hold before restricting to success.

Outside the error in (a), every stage agrees with stage zero
in all reports and at every $B$-boundary in count. Also, for
all stages simultaneously, writing $J_s(\xi)=A_s$,
$$
 \begin{aligned}
 T_q^n x &=T_q^{n-s}x_s,\\
 J_n(x)&=A_s+J_{n-s}(x_s)
 \end{aligned}
 \qquad(n\ge s+B+v_s^{1/8}).
$$
The continuation after $\tau_1$ uses the restarted orbit.
The unused fair bits play no part in it.

For a constant report on single bits one can take $B=8192$.
On success in (b), the counts of any two stages differ by at most
three at **every** date. On success in (a), the actual and fair
counts differ by at most three through $\tau_B$. These additional
bounds are available for any fixed channel with
$h<\log(28/27)/8$, allowing a larger $B$ and constants
depending also on the margin in this inequality.

**(c) Match to physical entrance.** On $I=[X,2X)$ let
$12\le F<X$. Under the information bound of (a), there is a
coupling matching all reports through the block containing
the first step into $[1,F]$. Nonarrival or mismatch has
probability $O_{b,\eta,A}((\log F)^{-A})$ for every $A>0$.
In fact in (a) on this interval with $M=2^r$, outside
the same order of error as in (a),
$$
 \min_{0\le i\le\tau_B} T_q^i x\ge M2^{-B-1},
 \qquad T_q^{\tau_B}x\le3M.
$$
With the count discrepancy at most three, the sites are
then within a factor of $54$ of $x2^{-W_i(\xi)}$ throughout.

**(d) Obstructions.** Fix $Q$ and let $v\to\infty$. For
$h>\gamma$ the success probability in any coupling tends to
zero through $\tau_b$ if $r=o(v)$, and in (c) if $\log F=o(v)$.
At $h=\gamma$ put $\sigma^2=\operatorname{Var}(L-W_b(U))>0$.
If $\log F/\sqrt v\to\lambda<\infty$, success in (c) has
upper limit at most
$$
               \Phi\left(\lambda\sqrt{b\gamma}/\sigma\right),
$$
where $\Phi$ is the standard normal distribution function.
For matching through $\tau_b$ the same bound applies with $r$
in place of $\log F$ if the channel is deterministic or
the report determines the count.

## What it says

When $r\to\infty$ and $r=o(v)$, the counts of successive
$b$-blocks can match independent binomial counts through
$\tau_b$ with probability tending to one exactly for $b\ge15$.
For reporting one specified bit per block the threshold is
$b\ge5$. Any fixed periodic selection of density below $\gamma$
works. The extra margin for keeping count error three permits
one bit every 153 steps, since $28^{153}>2^8 27^{153}$.

Several noisy measurements cost their joint information.
Queries within one block can even depend on earlier answers
in that block by using the entire transcript as output.
For example on each bit make independent readings that flip
the bit with probabilities $p_i$. It suffices that
$\sum_i(1-H_2(p_i))\le\gamma-\eta$, with $H_2$ binary entropy.
The number of readings may grow. Requiring identical flips
on the two sides would force identical input bits. A shared
selector is possible. For instance, select bits independently
with probability $p<\gamma$. The two experiments can share
the whole selection even on failure, with matching selected
bits up to the stop outside the error in (a). This error is
averaged over the selection.

## What it does not give

No uniform conclusion holds here for a prescribed start.
The estimates permit exceptional trajectories and do not
require that the system reach one. They do not control
arbitrary changes of the channel between blocks. The bound
three is sufficient. The proof excludes diameter one for
partitions prescribing counts at rate below $\gamma$, without
settling the best discrepancy in general couplings.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_index|L14129]]
gives the delayed restart. Its proof and the coupling in
Part I of the paper allow a running error growing as a small
positive power of the current log width. Here one comparison
preserves all block labels across the successive restarts.
This keeps the count error bounded.

[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
allows larger moduli with only the endpoint and count retained.
[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|L13839]]
bounds the entropy after adding a word numerator.
[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506]]
treats extra ternary digits at fixed duration, and
[[theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_index|L15051]]
allows boundedly many intervals of revealed bits. Here repeated
reports can take a positive fraction of the input information.
The threshold 15 also occurs in
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
for an infinite conditional offset, with general labels in
[[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]].
The present comparison requires extra digits of a finite word
and matches observations along an actual forward orbit.

**The search behind "new".** On 2026-12-26 the search covered
the ledger, theory, research, library cards, and paper for
coupling with a fair walk, block counts, information, entropy
of the offset, prescribed parities, and residue comparisons.
No separate literature survey was made.

## Standing

Proved at tier 0, recorded by Plasma AI. A supplied working
text gave the deterministic report theorem, physical entrance
below and above the threshold, and the guide of diameter three.
An anonymous report examined those arguments. Its independence
from the writer and the card author is unestablished. The card
author, an Astra reader, reconstructed those proofs and derived
the one-step restart with reports. A separate Astra reader
checked the argument and restart, and derived the noisy channel
extension, shared selector, extra guide margin, growing digit
range, and physical critical bound. The card author derived
these extensions again for this proof. No independence of
the readers is claimed.
No formal proof or independent verification record is filed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
separates the sums after replacement in fixed dimension at
infinity, two, and three. The library checked the statement and
imports the theorem. Section 9 derives the central limit
estimate for the critical bounds by replacing one summand at
a time. The linked claim cards are comparisons.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/_proof|proof of matching and its obstructions]].
Check in particular when the multiplier is averaged, how the
first incomplete block is handled, and which tape supplies the
stopping date. Run the
[[theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/evidence/_index|finite checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/evidence/main.py
```

## Roadmap

The argument does not establish sharpness at equality. At that
rate the fair-stop bound remains open here for noisy reports
that hide the count. A bound on matching stopped observations
also leaves open what happens on the exceptional starts.
