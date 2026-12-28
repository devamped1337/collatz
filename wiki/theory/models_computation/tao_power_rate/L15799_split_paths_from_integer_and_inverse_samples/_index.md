---
name: theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples
desc: |
  Neighbor and power tests recover three Brownian motions
  on a short initial interval of integer paths. For random
  rational predecessors of a fixed integer, integrality
  tests give a backward reflection from the lower endpoint.
tags: []
sources: []
id: L15799
statement: |
  On Z[1/3] use T(x)=x/2 for even numerator and (3x+1)/2
  otherwise in reduced form. J_j counts odd departures
  before j. Let L=lim E|J_j(u+1)-J_j(u)| on fair low
  bits, gamma=1-(log_2 3)/2. On rows a_-,a_+ write
  y_j^s=T^j(a_s), P_j^s=J_j(a_s), D_j=P_j^+-P_j^-.
  At i=floor(Nt) take Y_N^s=(P_i^s-i/2)/sqrt N,
  C_N^s=number of probes y_j^s+1 at j<i disagreeing
  with parent s, divided by sqrt N, and M_N=Y_N^- plus
  the number of probes 3^k y_i^- at i agreeing with
  a_- for 1<=k<=D_i, divided by sqrt N.
  (a) Assume the rational Subspace Theorem at infinity,
  two and three for mark tests. For x uniform on the
  positive integers through X, B=log_2 X, integer N
  tending to infinity with N=o(B), order x,x+1 by
  increasing count at N, ties arbitrary. Use a visit
  to five through absolute date floor(5B), or a fixed
  binary mark invariant outside a finite set without
  deadline. Require the natural mark frequency p without
  deadline to satisfy 0<p<1. Condition on different
  marks. Read each probe from insertion including that
  date. Compare with the original mark from date zero.
  The event has probability asymptotic to
  4p(1-p)L sqrt(gamma/(pi B)).
  Alternatively without that theorem, require different
  (site,count) at h=floor(B/2), probability asymptotic
  to 2L/sqrt(pi h), and compare there with probe count
  initialized to the parent count plus the inserted
  exponent (zero for neighbors).
  In both cases (Y_N^-,Y_N^+,C_N^-,C_N^+,M_N) tends to
  (Y,Z,2L R_-,2L R_+,W) on compact time intervals.
  For independent Brownian motions B_-,B_+,W from zero
  of variance rate 1/4 set R_-=running sup(B_- - W),
  R_+=running sup(W - B_+), Y=B_- - R_-, Z=B_+ + R_+.
  (b) Fix z a positive integer, v=(2z-1)/3 except
  v=(4z-1)/3 for z=2 mod 3. Starting at v take N fair
  independent inverse T steps to u. Use u,u+1 in this
  order. Keep u>0, D_N>0 and y_N^+ in a fixed union
  of meeting components of positive natural density p
  (possibly all). Probability is asymptotic to
  L p H(v)/sqrt(pi N), H the real offset distribution
  function of L15792. Agreement means matching the
  parent's integrality after the remaining steps to N.
  On [0,1] bias (Y,Z) by sqrt(pi)/(2(Z(1)-Y(1))).
  Use these outer limits, replacing W by a fresh motion
  of rate 1/4 reflected backward from Y(1) between them
  and R_s(t) by its inward push at side s during the
  reverse traversal of [0,t]. Both limits are joint,
  uniform topology after interpolation for the first
  four paths and finite-dimensional only for M_N.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14131, L14132, L14135, L14401, L15792, L15796, L15797, L15798]
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/_proof|_proof]]: Compare the whole integer prefix with a weighted pair.
On inverse words first sample a uniform terminal rank,
then move it to one using the atom of counted agreement.

[[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/evidence/_index|evidence/]]: Compare rational terminal sites with integer counts
for every parity word at the chosen length. Test all
insertions on two integer lifts.

***

**Two odd counts, changes at their neighbors and a
list of powers of three reveal a third random path.**
Two ways of sampling give different laws. On an initial
interval of integer paths one recovers three independent
Brownian motions. On the full interval of rational
predecessors one obtains a reflection started at a
specified end of the final gap.

## Observations

On $\mathbb Z[1/3]$ take parity from the reduced numerator.
Use $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd ones.
Write $J_j(x)$ for the number of odd sites before date $j$.
With $u$ sampled on fair binary digits put
$$
 L=\lim_{j\to\infty}\mathbb E|J_j(u+1)-J_j(u)|,
 \qquad \gamma=1-\tfrac12\log_2 3.
$$
Thus $L=F(1)>0$ in the fair translation metric.

For two ordered starts $a_-,a_+$ put
$y_j^s=T^j a_s$, $P_j^s=J_j(a_s)$, $D_j=P_j^+-P_j^-$.
Insert a probe at a specified date by adding one to the
parent site or multiplying it by $3^k$. Agreement is
defined below for each experiment. For $i=\lfloor Nt\rfloor$
use
$$
 \begin{aligned}
 Y_N^s(t)&=(P_i^s-i/2)/\sqrt N,\\
 C_N^s(t)&=\frac1{\sqrt N}\sum_{0\le j<i}
    {\bf1}\{y_j^s+1\text{ disagrees with parent }s\},\\
 M_N(t)&=Y_N^-(t)+\frac1{\sqrt N}\sum_{1\le k\le D_i}
    {\bf1}\{3^k y_i^-\text{ agrees with the lower parent}\}.
 \end{aligned}
$$
The last sum is empty for $D_i\le0$. The lower parent
always means $a_-$, regardless of the current order.
Take $N$ integral tending to infinity. All limits are
joint in distribution. Use linear interpolation and
the uniform topology on each specified compact interval
for $Y_N^\pm,C_N^\pm$. For $M_N$ take any finite list
of fixed times.

## (a) Uniform positive integers

Choose $x$ uniformly from $1,\ldots,\lfloor X\rfloor$,
put $B=\log_2 X$, and let $N=o(B)$. Order $x,x+1$ by
increasing count at date $N$, breaking ties arbitrarily.
Keep this order. Use any of the following experiments.

* Mark a visit to five by $H=\lfloor5B\rfloor$. A probe
  inserted at $j$ includes its initial site and has
  $H-j$ more steps. Its mark is compared with the mark
  of its parent from date zero.
* Use a fixed binary function $f$ with $f(Tx)=f(x)$
  except on a finite set of positive integers. Evaluate
  it on the probe at insertion and on the parent at
  date zero. There is no deadline.
* Compare the site and count at $h=\lfloor B/2\rfloor$.
  Start the count of a probe at the parent's count at
  insertion, adding $k$ for multiplication by $3^k$.
  Agreement requires equality in both coordinates.

Retain the starts if their two readings differ. In the
first two experiments assume the rational Subspace
Theorem at infinity, two and three. Write $p$ for the
natural frequency of ever visiting five or of $f=1$,
respectively, and require $0<p<1$. This holds for five.
The last experiment requires no Subspace Theorem.
The retention probabilities are
$$
 4p(1-p)L\sqrt{\gamma/(\pi B)}\,(1+o(1))
 \quad\text{for either mark},\qquad
 \frac{2L}{\sqrt{\pi h}}(1+o(1))
 \quad\text{for the counted test}.                            \tag{1}
$$

Take independent Brownian motions $B_-,W,B_+$ from zero
with variance rate $1/4$. Set
$$
 R_-(t)=\sup_{s\le t}(B_-(s)-W(s)),\qquad
 R_+(t)=\sup_{s\le t}(W(s)-B_+(s)),
 \qquad Y=B_- -R_-,\quad Z=B_+ +R_+.
$$
On every fixed compact interval from zero,
$$
 (Y_N^-,Y_N^+,C_N^-,C_N^+,M_N)
 \ \Longrightarrow\ (Y,Z,2L R_-,2L R_+,W).                  \tag{2}
$$
In particular adding $C_N^-/(2L)$ to the first count
path and subtracting $C_N^+/(2L)$ from the second
recovers the two independent outer drivers jointly
with the middle one.

## (b) A fixed integer beyond the inverse word

Fix a positive integer $z$. Set $v=(2z-1)/3$ unless
$z\equiv2\bmod3$, when $v=(4z-1)/3$. Thus $v$ has
exact denominator three and reaches $z$ in one or
two steps. From $v$ take $N$ independent fair choices
between $w\mapsto2w$ and $w\mapsto(2w-1)/3$ to obtain
$u$. Take $a_-=u$, $a_+=u+1$ without reordering.
Keep $u>0$ and $D_N>0$. Then $y_N^+$ is a positive
integer. Require also that $y_N^+$ belong to a fixed
union of meeting components of natural density $p>0$.
Taking all components removes this restriction. Two
positive integers belong to one component if their
forward paths intersect, allowing different dates.

Let $H(v)$ be the probability that the limiting real
offset of a fair word is below $v$, as in L15792.
Equivalently it is the distribution function at $v$
of $\sum_{i\ge1}2^{-i}\xi_i3^{\xi_1+\cdots+\xi_{i-1}}$
for independent fair bits $\xi_i$. The retention
probability is
$$
                  \frac{L H(v)p+o(1)}{\sqrt{\pi N}}.          \tag{3}
$$
Agreement means that the probe after the remaining
steps to date $N$ has the same integrality as its
parent there. Thus the lower parent is nonintegral
and the upper one integral. In particular
$M_N(1)=Y_N^-(1)$.

On $[0,1]$ use the limit in (2) with the following
changes. Bias the law of the outer paths by
$$
                    \frac{\sqrt\pi}{2(Z(1)-Y(1))}.            \tag{4}
$$
Their terminal gap now has density $2r e^{-r^2}$ on
$r>0$. Given the paths, start at $Y(1)$ and run a fresh
Brownian driver of variance rate $1/4$ backward with
reflection between them. Replace $W$ by this reflected
path in original time. Replace $R_-(t),R_+(t)$ by the
amounts of inward push from the respective boundaries
during the reverse traversal of $[0,t]$. Both endpoints
of the interval are included.

This experiment varies the predecessors. It gives no
path law from one fixed positive start. The condition
on $y_N^+$ leaves the date of first integrality and its
site unspecified.

## Standing

Proved at tier 0, recorded by Plasma AI. The source
arguments are *Observing the interlacing law on ordinary
integers* and *A whole path ending at a prescribed
integer*. A written review of the first checks the
relative deadline error and the three-row comparison.
The path audit in *Pinning both first integers and the
last square root window* checks the rank and prefix
replacements in the second under the stated inputs.
These readings concern the source deductions. They
take the underlying path laws as given. The reader
models and independence are undocumented here. The
GPT-6 card author reconstructed the transfers.
No formal verification is claimed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed both transfers, including
terminal bias and shorter prefixes of positive retained mass
from the working proofs at the stated inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
bounds late first hits after a restart.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives positive visitor densities.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
supplies exact counted merger probabilities in the
scaling limit.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the relative fair survival law and the two-label
comparison, including the delayed restart in its proof.
Only the mark comparison uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
over the rationals at infinity, two and three. Its
library record checks the statement against the journal
pages. The external proof is assumed.

[[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_index|L15792]]
gives the comparison on all but the last block of the
forward word in (b).
[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|L15796]]
gives the split measure and its prefix masses.
[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_index|L15797]]
supplies the oriented section, sign tails, translation
estimate and density approximation.
[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_index|L15798]]
supplies the joint split law, the coalescing motion
comparison and the conditional backward reflection,
with its stated probability inputs. All eight claims
are used at tier 0.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/_proof|proof]].
For (a) check the extra survival factor for a neighbor
at a moving date. For (b) subtract the mass of exact
agreement before shrinking the terminal interval.
The [[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/evidence/_index|finite checks]]
compare direct integer and rational runs on the same
prefixes.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/evidence/main.py
~~~

## Roadmap

How far can $N$ grow relative to $\log X$ in (a)?
In (b) can the middle readings be controlled uniformly
over all observation dates?
