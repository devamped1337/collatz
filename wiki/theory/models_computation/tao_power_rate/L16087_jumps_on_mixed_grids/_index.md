---
name: theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids
desc: |
  Balanced sine sums on grids of size two to the i times
  three to the h have two limiting profiles. Their gap
  and an adjacent comparison at the boundary both detect
  the total weight of odd integers missing one under the
  real offset density. This weight is not evaluated.
tags: []
sources: []
id: L16087
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on integers, J_n the count
  of odd departures before n. For n=2k>0, Q=2^n let s be
  uniform among integers 0<=s<Q with J_n(s)=k. For
  integers h>=0, 0<=i<=n set G_n(i,h) to the mean of
  pi/(n abs(sin(pi t))) for t=s/Q-a/(2^i 3^h), with
  independent uniform a mod 2^i 3^h and zero contribution
  when distance to the nearest integer is <=1/(2Q).
  Let d_1 be the natural density of positive starts
  visiting one, f the real density of L13786 and
  pi_1=sum 2f(z) over positive odd z visiting one.
  Put lambda=ln(4/3). As n tends to infinity with
  i/n tending to rho in (0,1), set v=1-rho. If 2h/n
  tends to u in (0,v), G_n(i,h) tends to
  ln 3+lambda(rho+d_1(1-sqrt(rho+u))+u pi_1/sqrt(rho+u)).
  If 2h/n tends to finite u>v, the limit is ln 4.
  If (2h-(n-i-1))/sqrt(n) tends to finite A>=0, set
  c_A=lambda v sqrt(v/(2 pi rho)) exp(-A^2/(2 rho v)).
  The lower and upper limits of
  sqrt(n)(G_n(i+1,h)-G_n(i,h)) lie in
  [c_A(1-pi_1)/25,2c_A(1-pi_1)]. Equality of the
  one-sided profile limits at u=v, and separately
  vanishing of this lower limit, are each equivalent
  to every positive start reaching one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13786, L13897, L15526]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/_proof|_proof]]: Count the lifts of one signed numerator. Above a height
threshold trit removal gives the integer count law.
Below it the duration and the odd numerator at a
prescribed count separate in first norm. Integrate
the terminal sign along limiting count paths.

[[theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/evidence/_index|evidence/]]: Count all balanced pairs on small mixed grids and
recover the signed adjacent numerator. Compare the
clock on signed fractions with inverse word counts.

***

**Two limits on mixed grids measure the probability of
missing one under the real offset law sampled at odd integers.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on integers. Write $J_t(x)$
for the number of odd departures before date $t$.
For $n=2k>0$ put $Q=2^n$, and take $s$ uniform among
$0\le s<Q$ with $J_n(s)=k$. For $h\ge0$, $0\le i\le n$
integral, put $P=3^h$, take $a$ independently uniform
modulo $2^iP$ and set
$$
 \begin{aligned}
 t&=s/Q-a/(2^i P),\\
 G_n(i,h)&=\frac1n\mathbb E
   \left[\frac{\pi}{|\sin(\pi t)|}\mathbf1_{\{\|t\|>1/(2Q)\}}\right].
 \end{aligned}
$$
Here $\|t\|$ is distance to the nearest integer. Define the
summand to be zero on the entire excluded interval including
poles. Both adjacent grids use this same cutoff.

Let $d_1$ be the natural density of positive integers
visiting one. Let $f$ be the left-continuous density of
the real sum $\sum_{j\ge1}3^{j-1}2^{-H_j}$, where $H_j$
are partial sums of independent positive gaps of law
$\Pr(g=l)=2^{-l}$. Put
$$
 \pi_1=\sum_{\substack{z>0\ {\rm odd}\\z\text{ visits one}}}2f(z),
 \qquad \lambda=\ln(4/3).
$$
Let $n\to\infty$ through even integers with $i/n\to\rho$
in $(0,1)$ and put $v=1-\rho$.

If $2h/n\to u>0$ finite and $u\ne v$, set $w=\rho+u$.
Then
$$
 \lim G_n(i,h)=
 \begin{cases}
  \ln 3+\lambda\big(\rho+d_1(1-\sqrt w)+u\pi_1/\sqrt w\big),
          & u<v,\\
  \ln4,   & u>v .
 \end{cases}                                                   \tag{1}
$$
Alternatively suppose $(2h-(n-i-1))/\sqrt n\to A$
for finite $A\ge0$. Put
$$
 \begin{aligned}
 Z_n&=\sqrt n\big(G_n(i+1,h)-G_n(i,h)\big),\\
 c_A&=\lambda v\sqrt{\frac{v}{2\pi\rho}}\,
                         \exp\left(-\frac{A^2}{2\rho v}\right).
 \end{aligned}
$$
Then
$$
 \frac{c_A}{25}(1-\pi_1)\le\liminf Z_n\le\limsup Z_n
                \le2c_A(1-\pi_1).                            \tag{2}
$$
The case $A=0$ allows approach through either sign. The
difference of the right and left limits of the profile
in (1) at $u=v$ is $\lambda v(1-\pi_1)$. Its vanishing
and, separately, $\liminf Z_n=0$ are each equivalent to
every positive start reaching one.

## What it says

For example take $n=4i$ and $h$ a nearest integer to
$(3i-1)/2$. A single increase in dyadic depth gives a
positive change of order $1/\sqrt n$ if any positive start
misses one, and a change $o(1/\sqrt n)$ otherwise.
The underlying average is finite at every depth.

## What it does not give

The bounds do not decide whether the two profile limits
agree. They give no evaluation of $d_1$ or $\pi_1$ and
require no limiting odd frequency on an escaping path.
No sign for the adjacent change at negative limiting
$A$ is asserted.

## What was on file and what is new

L15522 treats fixed rational centers, L15523 and L15524
dyadic grids and their differences, and L15525 moving
dyadic centers. Here both prime exponents grow linearly.
The change in the profile and the adjacent comparison
measure the mass under $2f(z)$ rather than the natural
density alone. This comparison is within the corpus.

## Standing

The card author (GPT-6) derived both estimates from working
arguments on mixed grids and the central transition.
The proof uses a direct count at signed numerators and
observes the first odd site after a prescribed count.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]] gives the density,
its sampled masses and the squared Fourier estimate in
its proof. [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] removes one trit for a
remaining count on a translated interval.
[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|L15526]] gives the
positive integer count law below the critical height,
including the density of visitors to one. The transfer
to signed ternary fractions is proved here.

## How to verify

In the [proof](_proof.md) check the law at the last retained
odd site before the denominator becomes one. Its time and
numerator must be compared jointly. The
[[theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/evidence/_index|finite checks]]
test multiplicities, the cutoff, the adjacent sign and
the two kinds of initial parity in the time calculation.

## Roadmap

The limits away from the transition and the central
bounds are proved. An independent upper bound giving
$\liminf Z_n\le0$ for any one permitted sequence would
prove convergence to the cycle of one.
