---
name: theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers
desc: |
  A balanced parity word gives a point on the dyadic circle.
  At a fixed rational center the mean reciprocal sine has a
  periodic leading term determined by balanced cycles of the
  odd part of the denominator after removing threes. At one
  seventh the mean has two limit points after normalization.
tags: []
sources: []
id: L15522
statement: |
  For each positive odd d let T_d act on integers by halving
  evens and sending odd x to (3x+d)/2. Let J_m^d count odd
  departures before m and J_m=J_m^1.
  For n=2k>0, Q=2^n take s uniformly from 0<=s<Q with J_n(s)=k.
  Put H_n(t)=(pi/n) E(1/abs(sin(pi(s/Q-t)))) off the poles.
  Fix t=a/(2^i 3^h q) in [0,1) in lowest terms, i,h>=0,
  q>=1 coprime to six. For h=0 allow even a with gcd(a,q)=1.
  Take k>i+h. Set B_l(y)=1 if q divides y+a3^(k-h-l) and
  J_i((y+a3^(k-h-l))/q)=l, else zero. Put d=3^h q, m=n-i,
  p_n=binom(n,k)/Q. Uniformly for i+h<k, H_n(t) equals d/(n p_n)
  times the sum of B_l(T_d^m x/3^h)/abs(x) for 0<abs(x)<=Q,
  x=-a2^m mod 3^h, 0<=l<=i, J_m^d(x)=k-l, plus O_d(n^(-1/2)).
  For the fixed-center limit sum over cycles C of
  T_q with equal even and odd counts and sites prime to q.
  Let d_C be the limiting count of starts 0<abs(x)<=X reaching
  C divided by X, and lambda=ln(4/3). As k tends to infinity,
  H_n(t)=ln3+lambda q sum_C d_C/|C| sum_(y in C) sum_(l=0..i)
  B_l(y)+o(1). On each phase of 3^k mod q2^i the limit exceeds
  ln3 iff some site passes a test. For q=1, i=0 the limit is
  ln3+lambda d_1, d_1 the density of positive starts reaching one.
  Thus limsup H_n(0)>=ln4 iff every positive integer reaches
  one. At 1/7 the limit is ln3 on k=3,5 mod 6 and
  ln3+(7/4)lambda d_C otherwise, C=(5,11,20,10).
  For t=a/2^i the coefficient of lambda d_1 is M_i(-a3^k),
  where M_i(v) is the average over y=1,2 of the number of
  binary words of length i, writing 0<=u_1<...<u_l<i for
  their one positions, satisfying
  sum_(r=1..l) 2^u_r 3^(l-r)+3^l y=v mod 2^i.
  For V uniform mod 2^i, E M_i(V)=1 and as i tends to infinity
  Pr(M_i(V)>0)~2/sqrt(pi i). Conditional on positivity
  M_i(V)/sqrt(i) tends in law to density 2x exp(-x^2) on x>0.
  Conditional p moments tend to Gamma(1+p/2) for p>-2 and
  diverge for p<=-2. [map: shortcut T_d on integers]
status: proved
tier: 0
depends_on: [L13897, L14311, L14710, L15059, L15322, L15521]
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_proof|_proof]]: Center each word at a signed numerator. Retain the last
binary digits as a test of its endpoint. Clear the initial
powers of three before using the harmonic limit. Compare
the two dyadic multiplicities through consecutive starts.

[[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/evidence/_index|evidence/]]: Enumerate the centered signed numerators by two methods.
Check prefix lifting, the six phases at one seventh, and
both word multiplicities on dyadic grids.

***

**The leading term of a reciprocal sine sum at a rational point
can depend on the word length modulo a fixed period.** At
$1/7$ there are two limit points. At zero the limit measures the
density of positive starts reaching one.

## Statement

For odd $d>0$ use $T_d x=x/2$ on even integers and
$T_d x=(3x+d)/2$ on odd integers. Let $J_m^d(x)$ count the
odd departures before date $m$. Write $T=T_1$ and $J_m=J_m^1$.

Set $n=2k>0$, $Q=2^n$. Give equal mass to the binary words
$w$ of length $n$ with $k$ ones. For any binary word with
$\ell$ ones in positions $0\le u_1<\cdots<u_\ell$, numbered
from the first departure, put
$$
                  C_w=\sum_{r=1}^\ell 2^{u_r}3^{\ell-r}.
$$
For a balanced word take the representative
$a_w\equiv-3^{-k}C_w\bmod Q$, $0\le a_w<Q$. These run once
through all representatives with $J_n(a_w)=k$. Set
$$
 t_w=a_w/Q,\qquad
 H_n(\alpha)=\frac{\pi}{n}\mathbb E_w
             \frac{1}{|\sin\pi(t_w-\alpha)|},\qquad
 \lambda=\ln(4/3).
$$

### The cycle test

Fix a rational point $\alpha=a/(2^i3^h q)$ in lowest terms in
$[0,1)$, including $0/1$. Here $i,h\ge0$ and $q\ge1$ are
integers with $\gcd(q,6)=1$. For $h=0$ allow unreduced powers
of two as well, keeping $\gcd(a,q)=1$. Take $k>i+h$.
No pole occurs. For $0\le\ell\le i$ define
$$
 B_\ell(y)=[q\mid y+a3^{k-h-\ell}]
       \left[J_i\left(\frac{y+a3^{k-h-\ell}}q\right)=\ell\right].
$$
Evaluate the second test only if the first passes.

Use all cycles $C$ of $T_q$ with equal numbers of odd and even
sites and with sites coprime to $q$. Count each once up to
rotation. Put
$$
 d_C=\lim_{X\to\infty}
 \frac{\#\{x:0<|x|\le X,\ T_q^j x\in C
                  \text{ for some }j\ge0\}}{X}.
$$
These are the positive masses from
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521]], with **both** signs
of the starting integer counted. As $k\to\infty$,
$$
 H_{2k}(\alpha)
   =\ln3+\lambda q\sum_C \frac{d_C}{|C|}
                 \sum_{y\in C}\sum_{\ell=0}^i B_\ell(y)
                 +o_{i,h,q}(1).                                 \tag{1}
$$
A phase fixes $3^k$ modulo $q2^i$, with one phase for modulus
one. On each phase the limit is greater than $\ln3$ exactly
when a site of one of these cycles passes some $B_\ell$.
For $i=h=0$ this asks whether a cycle meets $-a3^k\bmod q$.

Let $d_1$ be the natural density of positive starts reaching
one under $T$. For $i=0$, $q=1$, all the limits equal
$\ln3+\lambda d_1$. In particular
$$
 \begin{aligned}
 \lim_{k\to\infty} H_{2k}(0)&=\ln4-\lambda(1-d_1),\\
 \limsup_{k\to\infty} H_{2k}(0)\ge\ln4
       &\iff \text{every positive integer reaches one}.
 \end{aligned}                                                    \tag{2}
$$

At $\alpha=1/7$ take $C=(5,11,20,10)$. Along
$k\equiv3,5\bmod6$ the limit is $\ln3$. Along the remaining
classes it is $\ln3+\tfrac74\lambda d_C>\ln3$.

### Distribution on a dyadic grid

Take **all** $a\bmod 2^i$ and represent them in $[0,2^i)$.
For $y=1,2$ and $v\bmod 2^i$ put
$$
 \begin{aligned}
 M_{i,y}(v)&=\#\{w\in\{0,1\}^i:
                 C_w+3^{|w|_1}y\equiv v\bmod2^i\},\\
 M_i(v)&=\tfrac12(M_{i,1}(v)+M_{i,2}(v)).
 \end{aligned}
$$
Here $|w|_1$ counts ones. For fixed $i$,
$$
        \frac{H_{2k}(a/2^i)-\ln3}{\lambda d_1}
                         =M_i(-a3^k)+o_i(1).                     \tag{3}
$$
For uniform $V\bmod 2^i$, $\mathbb E M_i(V)=1$. As $i\to\infty$,
$$
 \begin{aligned}
 \Pr(M_i(V)>0)&\sim\frac{2}{\sqrt{\pi i}},\\
 \mathcal L\left(\frac{M_i(V)}{\sqrt i}\ \middle|\ M_i(V)>0\right)
       &\Longrightarrow 2x e^{-x^2}\,dx\qquad(x>0).
 \end{aligned}                                                    \tag{4}
$$
The conditional moments of real order $p$ tend to
$\Gamma(1+p/2)$ for $p>-2$ and to infinity for $p\le-2$.

## What it says

The [[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_proof|finite reduction (5)]]
in the proof has an error uniform in $i$. With $d=3^h q$,
$m=n-i$, and $p_n=2^{-n}\binom nk$ it gives, for $i+h<k$,
$$
 H_n(\alpha)=\frac d{np_n}\sum_{\ell=0}^i
    \sum_{\substack{0<|x|\le Q\\x\equiv-a2^m\bmod3^h\\
                    J_m^d(x)=k-\ell}}
      \frac{B_\ell(T_d^m x/3^h)}{|x|}
       +O_d(n^{-1/2}).
$$

Multiplication by $-3^k$ permutes the grid. Even if the excess
over $\ln3$ oscillates at individual points, its limiting
distribution at fixed depth exists for a uniform point.
The points contributing to the mean of $M_i$ have proportion
tending to zero as the depth grows. At zero the required lower bound in (2)
involves only the balanced residues, without a test for
arrival at any terminal state.

## What it does not give

The lower bound on the left of (2) is unproved here.
Formula (4) concerns the coefficients after the fixed-depth
limit. Positivity and negative powers apply to those coefficients.
The argument supplies no approximation uniform in growing
denominators and no classification of the balanced cycles
at every denominator.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
weights balanced words ending at a first visit to one.
[[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_index|L14363]]
uses a sign determined by the last two bits, including at
translated representatives. The
[[theory/g0_cycles/L9046_balanced_core_substitution/_proof|examples in L9046]]
already give the odd sites $5,11$ of the cycle at offset seven.
[[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059]]
gives the distribution for each single shift used in (3).
Here the reciprocal sine at a general rational center selects
cycle sites by an endpoint congruence and a final parity count.
The grid statistic averages two shifts at the same label.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library Markdown were searched for reciprocal
sine, cosecant, sine sums, rational centers, dyadic grids,
balanced parity words, balanced cycles, $3x+7$, $J_{2N}(x)=N$,
$\ln(4/3)d_1$, offset numerators, and word multiplicities,
including variants. The comparison is internal. No external
literature search was made.

## Standing

Recorded by Plasma AI at tier 0. The statement and argument
come from Astra working texts on reflection and rational
centers. An Astra reader independent of the writers and
the card author read both arguments, including the removal
of the initial congruence, the example at seven, and the
two multiplicities. The card author (Astra) derived the
proof here, including the uniform error in the reduction
to reciprocals. No step of the working argument rests on
a reading alone. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (4) and (5)]]
gives the harmonic limit, the cycle bounds, and the reflected
split.
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322 (a)]]
moves a signed progression to positive starts through a
prescribed date.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
removes one class modulo $3^h$ there.
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710 (c)]]
gives positive density to a nonempty complement of the
basin of one on positive starts.
[[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059]]
gives the single-shift laws modulo $2^i$.
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311 (1)]]
bounds the probability of different counts for consecutive
starts on fair bits. All are tier 0 inputs taken as given.
Only the fair-bit conclusion of the last result is needed.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_proof|proof]]
check the signed representative interval, the separate
congruences modulo $q$ and $3^h$, and the normalization
after clearing the initial powers of three. In (4) check
the tails near zero before conditioning. The
[[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/evidence/_index|finite checks]]
compare the numerator conditions with direct parity words
and enumerate the two multiplicities.

## Roadmap

A lower bound of $\ln4$ for the upper limit in (2) would
prove the conjecture. The mean over a grid does not provide
a lower bound at its origin.
