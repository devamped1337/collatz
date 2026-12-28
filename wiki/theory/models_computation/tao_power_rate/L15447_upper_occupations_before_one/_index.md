---
name: theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one
desc: |
  Count visits to one under a ceiling on the excess of odd
  steps. The law retains the initial bits and the sum of
  powers along the path, uniformly in a prescribed ternary
  class. It gives no rate for the density of visitors.
tags: []
sources: []
id: L15447
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers.
  H is the first visit to 1 from date 0, infinite on a miss,
  rho the density of visitors. Logs are binary. For bits xi_i
  of departures, put J_i=sum_(j<i)xi_j, D_i=2J_i-i,
  C_i=2^D_i, P_k=sum_(i<k)C_i, theta=log 3,
  gamma=1-theta/2, c=sqrt(2 gamma/pi).
  On words let S_i=D_i and R_n=max_(0<=i<=n) S_i.
  For each integer K>=0 use the measure mu_K with mass
  2^(-n)[R_n<=K] (K+1-S_n) on each n-bit cylinder.
  The measures increase to mu, with unit mass per all-time
  maximum, and Z=sum_(i>=0)2^S_i has integral <=24*2^K
  under mu_K. For A>0 let e_A=1/(16*12^ceil(3(A+4))).
  At integer d tending to infinity, take the record consisting
  of D_d, R_d, the counts of dates 0<=i<d at R_d-j for
  0<=j<=h, and the first L bits. For h+L<=2 d^(1/3) its joint
  law with T^d a for a uniform start on (b,b+X], b>=0,
  X>=2^(2d), changes by O_A(d^(-A)) in total variation upon
  restriction to any class modulo 3^ell, ell<=e_A d.
  Take a uniform positive start through 2^w in any class
  modulo 3^ell, ell<=e_64 w/4. Uniformly as real w tends to
  infinity, on visits the ratio R_H/sqrt(w) has limiting
  subprobability law rho times the law of the absolute value
  of a standard normal divided by sqrt(gamma).
  Pr(6w<H<infinity)=o(1). Set M=R_H on visits.
  For integer 0<=K=o(sqrt(w)),
  Pr(H finite, M<=K) ~ rho c (K+1)/sqrt(w).
  For fixed K the joint law there of any fixed initial bits,
  P_H and C_H, multiplied by sqrt(w), converges weakly to
  rho c times the law of those bits, Z and 0 under mu_K.
  If K tends to infinity then (P_H,C_H)/2^K tends to (0,0)
  in probability conditional on that event.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13856, L14131]
created: 2026-12-26T08:13:37Z
updated: 2026-12-26T09:12:48Z
---

# theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_proof|_proof]]: A compressed walk record survives the replacement of input
trits. A restart at a low height and a killed walk estimate
then give the joint law at a fixed or growing ceiling.

[[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/evidence/_index|evidence/]]: Check word records across every cut, gap recovery,
reflection and exact endpoint classes on a translated
interval.

***

**Even when few visitors stay below a ceiling on excess odd
steps, their initial bits and upper occupations have a joint
limiting law in each allowed ternary class.**

## Statement

Use $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers. Count
the first visit $H$ to one from date zero and write $H=\infty$
on a miss. Write $\rho>0$ for the natural density of visitors.
All logarithms are binary. Put $\xi_i=T^i a\bmod 2$ for the
departure bit at date $i$ from a start $a$ and write
$$
 J_i=\sum_{j<i}\xi_j,\quad D_i=2J_i-i,\quad
 C_i=2^{D_i},\quad P_k=\sum_{i<k}C_i,\quad
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad c=\sqrt{2\gamma/\pi}.
$$

On words put $S_i=D_i$, a walk from zero, and
$R_n=\max_{0\le i\le n} S_i$. For each integer $K\ge0$ use
the finite measure $\mu_K$ on infinite words giving each
length $n$ prefix mass
$$
 2^{-n}[R_n\le K]\,(K+1-S_n).
$$
Its total mass is $K+1$. These measures increase to a measure
$\mu$ with mass one at each possible nonnegative integer
all-time maximum. For $Z=\sum_{i\ge0}2^{S_i}$,
$$
 \int Z\,d\mu_K\le24\cdot 2^K .
$$

### Comparing input classes

For $A>0$ put $\epsilon_A=(16\cdot12^{\lceil3(A+4)\rceil})^{-1}$.
At integer length $d\to\infty$ take integers $h,L\ge0$ with
$h+L\le 2d^{1/3}$. Retain $D_d,R_d$, the counts of dates
$0\le i<d$ at each level $R_d-j$ for $0\le j\le h$, and the
first $L$ bits. For a uniform positive integer in $(b,b+X]$,
$b\ge0$, $X\ge2^{2d}$, the joint law of this record and
the exact site at date $d$ changes by $O_A(d^{-A})$ in
total variation upon restriction to any one class modulo
$3^\ell$, $0\le\ell\le\epsilon_A d$.

### Stopping at one

Let $w\to\infty$ be real. Draw a positive integer uniformly
through $2^w$ in any class modulo $3^\ell$,
$0\le\ell\le\epsilon w$, $\epsilon=\epsilon_{64}/4$.
The following limits are uniform in the class and precision.
On visits write $M=\max_{0\le i\le H}D_i$. The law of
$M/\sqrt w$ restricted to visits converges weakly to $\rho$
times the law of $|G|/\sqrt\gamma$ for a standard normal $G$.
Also $\Pr(6w<H<\infty)=o(1)$.

For integers $0\le K=o(\sqrt w)$,
$$
 \Pr(H<\infty,\ M\le K)\sim\frac{\rho c(K+1)}{\sqrt w}.
$$
For fixed $K$, multiply the joint law on this event of any
fixed initial bits, $P_H$ and $C_H$ by $\sqrt w$. It converges
weakly to $\rho c$ times the law of those bits, $Z$ and zero
under $\mu_K$. If $K\to\infty$, the pair $(P_H,C_H)/2^K$
tends to zero in conditional probability on the event.

## What it says

Under a fixed ceiling, each date near the walk maximum has
a large effect on $P_H$. Retaining how often the walk leaves
these levels controls the sum even at the first hit of one.
The comparison also retains enough information to test any
fixed initial segment of the parity word.

## What it does not give

The coupled fair bits need only agree in the listed observations.
No rate for the convergence of visitor density is asserted.
The allowed ternary precision is a small fixed fraction of
the height. Its optimal range remains open.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] compares one input trit jointly with the endpoint,
excess and maximum. [[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_index|L13793]] allows more trits up to an
entropy threshold while retaining the gap total. Here one
simultaneously retains occupation counts and initial bits,
allows a translated interval and obtains the comparison for a
positive fraction of the word length in trits. [[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_index|L14129]]
restarts a walk retaining the odd count and the eventual
orbit. [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]] gives a Gaussian law for landing times.
The new stopped law works on an event of probability of order
$(K+1)/\sqrt w$ and retains the sum of powers there.
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857]] and [[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]] instead sum reciprocal masses at
a prescribed terminal exponent or ballot height.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library Markdown pages were searched for upper
occupation, occupation near a maximum, odd excess, walk
survival, fixed ceilings, ternary digits and parity records.
The comparison concerns that corpus. No outside priority
is claimed.

## Standing

Author-recorded at tier 0. An Astra working text supplied
the gap argument, coupling and stopped laws. The card author
(Astra) read the text, rederived these arguments and carried
the record through a translated interval with explicit
precision constants. An Astra reader independent of both
writer and card author read the text and the reconstruction,
checking the trit budget, restart and relative tail bounds.
Earlier claims were read at the scope used below and taken
at their own standing without rederiving their proofs.
No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] supplies the positive
density of visitors. The last clause of [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
makes visits after six times the logarithmic height
negligible at a uniform restart.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_proof|proof]] check that concatenation counts each
departure once. In the digit estimate condition on both
block records before multiplying the two squared biases.
In the restart argument check the law of the next input
before conditioning on success. Divide the terminal strip
and occupation tail bounds by the survival probability.
The [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/evidence/_index|finite checks]] compare all cuts of short words,
recover reversed gaps, check reflection and count endpoints
on a translated interval.

## Roadmap

The stated laws are proved. Extending the trit range would
enlarge the family of classes available for the suffix counts
in [[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_index|L15448]].
