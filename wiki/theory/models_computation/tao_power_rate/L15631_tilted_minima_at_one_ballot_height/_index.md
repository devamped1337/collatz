---
name: theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height
desc: |
  One exact date and ballot height sample all
  first tilted minimum sites in reciprocal weights.
  The error in first norm improves at the maximum
  of the fair height profile. No visit to one is assumed.
tags: []
sources: []
id: L15631
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2.
  Let J_t count odd departures before t, D_t=2J_t-t,
  M_t=max_(0<=i<=t) D_i. Let tau(x) be the earliest
  minimum date of 2^(j/128) T^j x for j>=0, z(x)=T^tau(x) x,
  H the heads with tau=0 and pi the limiting law of z(x)
  on natural initial intervals. Put g=ln(4/3)/2 and
  P_t(h)=2^(-t)(binom(t,(t-h)/2)-binom(t,(t-h)/2-1)),
  with invalid indices zero. For integers t,h>=0 sum
  1/x at z(x) over positive x with tau(x)=t, M_t=0,
  D_t=-h to get F_(h,t). For every A>0 there are constants
  C_z>=0 on H with sum_z z C_z^2 and sum_z (1+log z)^B C_z
  finite for every B>=0 such that
  abs(F_(h,t)(z)-g P_t(h) pi(z)) <=
  C_z (1+t)^(-3/2) (1+h/sqrt(1+t))^(-A) uniformly.
  The first norm error summed in t is O(1/(1+h)), summed
  in h is O(1/(1+t)). For n tending to infinity the first
  norm distance of F_(n,n^2)/(g P_(n^2)(n)) from pi is
  O(n^(-2)), also restricting F to z<=n^C for sufficiently
  large fixed C. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13856]
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_proof|_proof]]: Separate the odd predecessor from its average at
each date. Compare the resulting signed terms
with the killed walk and keep the variation
across all minimum sites.

[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/evidence/_index|evidence/]]: Compare the signed convolution with strict
arrivals from exhaustive inverse histories.
Use exact integer powers for the tilted test.

***

**One ballot row recovers the full distribution of
first tilted minima, including heads on orbits missing one.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Let $J_t$ count odd departures before date $t$,
$D_t=2J_t-t$, $M_t=\max_{0\le i\le t}D_i$. Write $\tau(x)$
for the first date minimizing $2^{j/128}T^j x$ over
$j\ge0$, $z(x)=T^{\tau(x)}x$, and
$\mathcal H=\{z:\tau(z)=0\}$. Write $\pi$ for the natural
limiting law of $z(x)$ through $X$ as $X\to\infty$.
For integers $h,t\ge0$ put $g=\ln(4/3)/2$ and
$$
 \begin{aligned}
  F_{h,t}&=\sum_{\substack{x\ge1,\ \tau(x)=t\\
                  M_t(x)=0,\ D_t(x)=-h}}\frac{\delta_{z(x)}}x,\\
  P_t(h)&=2^{-t}\left(\binom t{(t-h)/2}
                            -\binom t{(t-h)/2-1}\right).
 \end{aligned}
$$
Use zero for invalid lower indices and for negative
dates or heights. Thus $P_t(h)$ is the mass at $h$
of the fair walk from zero killed on first hitting $-1$.

For each $A>0$ there are nonnegative $C_z$ on
$\mathcal H$ with
$$
     \sum_z z C_z^2<\infty,\qquad
     \sum_z(1+\log z)^B C_z<\infty\qquad(B\ge0)
$$
such that for every $h,t,z$ in these ranges,
$$
   |F_{h,t}(\{z\})-gP_t(h)\pi(\{z\})|
       \le C_z(1+t)^{-3/2}(1+h/\sqrt{1+t})^{-A}.              \tag{1}
$$
In particular the first norm error summed over all
$t$ is $O((1+h)^{-1})$, and summed over all $h$ is
$O((1+t)^{-1})$. At $t=n^2$, $h=n$, as positive
integers $n$ tend to infinity,
$$
       \left\|F_{n,n^2}/(gP_{n^2}(n))-\pi\right\|_1
                                  =O(n^{-2}).                 \tag{2}
$$
The same holds on restricting $F$ to $z\le n^C$ for
any sufficiently large fixed $C$, keeping the full
$\pi$ on the right of the difference.

## What it says

The full first norm controls every bounded test of the
minimum site at once. For example, taking a union of
components recovers its natural density with the error
in (2). The improvement comes from the vanishing
derivative of $u e^{-u^2/2}$ at $u=1$.
The square estimate in (1) controls sums in which the
error at a head is multiplied by a delay at that head.

## What it does not give

The law does not bound the time from a head to one.
Even truncation at a finite set of sites does not decide
their eventual behavior.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
samples the minimum from ordinary intervals and harmonic
octaves. [[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857]]
sums reciprocal weights for a terminal power over dates.
[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]]
specifies date and ballot height for all starts in a
binary period. In (1) the date is the first tilted
minimum itself and its site is retained in first norm.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library cards were searched for
tilted head, tilted minimum, ballot, killed walk,
$P_t(h)$, $M_t=0$, and first visit. The comparison
concerns this corpus. No outside search was made.

## Standing

Proved, tier 0. The card author (GPT-6) developed the
signed head recursion and derived the normalization,
coordinate estimates, and peak improvement. A separate
reader (GPT-6), independent of the author, checked the
working argument and the use of the half-length prefix.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
supplies the natural law and the comparison of its atoms
with reciprocal weights on heads prime to three.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
compares input classes modulo three while retaining
excess, maximum, and site. The author checked the
statements and use of these tier 0 inputs and took
their proofs as given.

## How to verify

Check the exceptional early minima in Section 1 of
the [proof](_proof.md), the square sum in Section 2,
and the removal of odd predecessors which are heads
in Sections 3 and 4. The
[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/evidence/_index|finite convolution checks]]
use exact strict size comparisons.

## Roadmap

The bounds are proved. Using them to control later
arrival times requires information about the orbit
after the minimum.
