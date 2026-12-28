---
name: theory/g2_divergence/L16036_large_peaks_before_first_contact
desc: |
  Some odd starts m climb past m^(log_2 3) times a growing
  factor before any smaller start reaches their path. A
  signed first-visit estimate gives nearly the extra factor
  (log m)^(log_2 3-1). The smaller visitor has no deadline.
tags: []
sources: []
id: L16036
statement: |
  Write log=log_2, theta=log 3, d=H_2(1/theta) for binary
  entropy H_2. On positive integers T halves evens and sends
  odd x to (3x+1)/2. Let tau(m) be the least t>=0 such that
  T^t m=T^s a for some positive a<m and s>=0, infinity for
  absence. Put P(m)=sup({1} union {T^t m/m: 0<=t<tau(m)}).
  Use the uniform upper bound of L14135.
  (a) For positive odd u, any N>=4 consecutive integer h
  starting at or above N, and any positive integer orbit,
  at most O(N/sqrt(log N)) of the values 3^h u-1 occur
  on the orbit, uniformly.
  (b) Along odd integers m tending to infinity, the limsup
  of P(m) divided by m^(theta-1) (log log m)^(1/d)
  (log log log m)^(1/2) is infinite.
  (c) Using also the signed arrival count of L14213 at
  c=-1,z=1, the limsup of P(m) divided by m^(theta-1)
  (log m)^(theta-1-epsilon) is infinite for every fixed
  0<epsilon<theta-1, again over odd m. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14213]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16036_large_peaks_before_first_contact

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16036_large_peaks_before_first_contact/_proof|_proof]]: Choose many high sites which merge after a short delay.
A congruence excludes earlier visits between them. The
least positive ancestors give the required peaks.

[[theory/g2_divergence/L16036_large_peaks_before_first_contact/evidence/_index|evidence/]]: Exact contacts for three starts, short separation on
blocks of powers, and four signed trajectories whose
affine lifts merge on the same binary class.

***

**An odd start $m$ can reach more than $m^{\log_2 3}$ times
a growing factor before any smaller start can share a site
with it.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers, binary
logs, $\theta=\log 3$, and
$$
 d=H_2(1/\theta),\qquad H_2(t)=-t\log t-(1-t)\log(1-t).
$$
Put
$$
 \begin{aligned}
 \tau(m)&=\inf\{t\ge0:T^t m=T^s a,\ 1\le a<m,\ s\ge0\},\\
 P(m)&=\sup\big(\{1\}\cup\{T^t m/m:0\le t<\tau(m)\}\big).
 \end{aligned}
$$
Starts and dates are integral. An empty infimum is infinity.
Use the upper bound of L14135 as specified under Standing.

**(a) Visits along one orbit.** For all positive odd $u$,
integers $H\ge N\ge4$, and positive integers $a$,
$$
 \#\{H\le h<H+N:3^h u-1=T^i a\text{ for some }i\ge0\}
       \ll N/\sqrt{\log N}
$$
with an absolute constant.

**(b) A peak using only the meeting estimate.** We have
$$
 \limsup_{\substack{m\to\infty\\m\ {\rm odd}}}
 \frac{P(m)}
 {m^{\theta-1}(\log\log m)^{1/d}(\log\log\log m)^{1/2}}
 =\infty .
$$

**(c) A peak using signed arrivals.** With the additional
input from L14213 below, for every fixed $0<\epsilon<\theta-1$,
$$
 \limsup_{\substack{m\to\infty\\m\ {\rm odd}}}
 \frac{P(m)}{m^{\theta-1}(\log m)^{\theta-1-\epsilon}}
 =\infty .
$$

## What it says

The visitor may take arbitrarily many steps and reach
arbitrary heights. The constructed peaks occur on finite
prefixes. Even a search allowed to follow edges in either
direction between $m$ and a smaller start would have to
exceed the corresponding height bound for some $m$.

## What it does not give

Neither limsup proves that a first contact ever fails or
that any of these starts eventually descends. Neither
requires a convergence assumption for the rule with odd
step $(3x-1)/2$. The two estimates use different inputs.

## What was on file and what is new

[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_index|L14059]]
counts starts at moving thresholds for $P$ and includes a
count with a subsequent descent.
[[theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_index|L14538(1)]]
estimates the time before contact. Here we construct individual
large peaks by forcing distinct targets to merge shortly
after their visits. The comparison is limited to the named
results.

## Standing

The GPT-6 card author read the working argument on peaks,
derived the [proof](_proof.md), and checked finite examples.
Part (c) uses a direct count for the signed map. This is an
author record. The following two inputs are taken as stated.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the probability of unequal sites or adjusted counts
at a common deadline for $x,3^g x+I$. It supplies the uniform
bound (1) in all three parts.
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213, the sum of (7) over clock pairs]]
supplies first arrivals at one for $c=-1$, in a class modulo
$8\cdot3^i$, with both clocks in the ranges (3) of that card.
Only (c) uses it.

## How to verify

Check the periodic case in Section 1, the finiteness of
each equivalence class in Section 2, and the order of
choosing the number of targets and the congruence length.
For (c) check that first arrivals separate the summed counts.
The [finite checks](evidence/_index.md) test the separation,
signed lifts, and a simultaneous merger.

## Roadmap

The estimates are proved on the stated inputs. Controlling
the height of a common visit for every start would require
an upper bound.
