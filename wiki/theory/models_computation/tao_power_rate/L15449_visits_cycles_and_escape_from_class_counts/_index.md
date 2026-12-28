---
name: theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts
desc: |
  The decay of improved counts in nested binary classes
  distinguishes visits to one, another cycle and escape. The
  split proportions detect cycle periods on moving windows.
  The distinctions are asymptotic.
tags: []
sources: []
id: L15449
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers.
  H is the first visit to 1 from date 0, infinite on a miss,
  rho the density of visitors. Logs are binary. For bits xi_i
  of departures, put J_i=sum_(j<i)xi_j, D_i=2J_i-i,
  C_i=2^D_i, P_k=sum_(i<k)C_i, theta=log 3,
  gamma=1-theta/2, c=sqrt(2 gamma/pi).
  For odd q>=81 put B=q+1, v=log B. Let W_q be the greatest
  nonnegative vector on 1,...,q capped by 1/B at 1 and 1/d
  at d>1 with W_q(d)<=W_q(d/2)/2+2W_q((3d+1)/2) at every
  label, using modular division and q for zero.
  Let N_k=N(q,a,k) count 2<=d<=q with d=a mod 2^k and
  d W_q(d)<1. Take eta of L15448. Uniformly for 1<=k<=eta v,
  -log(N_k/N_0)=k+max_(i<k)D_i(a)+O(log(2k)).
  At fixed k the ratios tend to cylinder masses of a probability
  sigma on 2-adic integers with parity law U dmu/I0 of L15448.
  The same log estimate holds for sigma at every k>=1.
  For fixed positive integer a and k tending to infinity in range,
  k 2^k sqrt(v-gamma k) N_k/(B log k) tends to 2 c rho/(9 C_H(a))
  on a visit and 0 on a miss. The excess -log(N_k/N_0)/k-1
  tends to 0 on a visit and 2s/p0-1 in (0,delta) on eventual
  entry to another cycle of period p0 with s odd sites.
  On escape it has lower limit >=delta=2/theta-1.
  Put Deltak=2 N_(k+1)/N_k-1 and n=floor(eta v/5).
  For each fixed positive integer p the maximum absolute
  difference of Deltak and Delta(k+p) on n<=k<=4n tends to
  zero for a visitor. On another cycle after any transient its
  limit is zero exactly for multiples of p0. On escape the
  lower limit is >=b/p with absolute b>0. This holds also
  with sigma masses. On [n,lambda n] for n tending to infinity,
  floor(lambda n)+p+1<=eta v, lambda>1/delta suffices,
  or lambda>1 on subexponential escape, with b depending on lambda.
  The same alternatives hold taking the lower limit in q over
  K<=k, k+p+1<=eta v and then K to infinity.
  For sigma the split has sign (-1)^xi_k and magnitude comparable
  to 1/log(2+P_k/C_k) for k>=1, asymptotic to 1/log k on visits.
  Parity cylinder masses decrease strictly under 0 to 1 and
  01 to 10 anywhere. On visitors the mass of the depth k class
  is asymptotic to 2 log k/(9 I0 C_H(a) k 2^k).
  For 0<=d<=1 the sets of local dimension
  1+d and of upper local dimension >=1+d both have Hausdorff
  dimension H2((1+d)/2) in the binary metric. H2 is binary entropy.
  Sigma is singular and has local dimension 1 almost everywhere.
  If m is the least miss, put e=2/log(3+1/m)-1. Its normalized
  count above is O_m(k^2 2^(-e k)/log k), both neighbors have
  positive limits and 1-rho is bounded below by a constant/m.
  Its lower local dimension is >=1+e. The first two misses m,m'
  eventually have the largest two weights 1/m and 1/m'.
  For each L, at least half of 1<=h<=L have P_(k_h)<=2^(h+1)/e
  where k_h is the first date of D_i(m)=h. At those levels as h
  tends to infinity, k_h<=eta v, N_(k_h) is comparable with
  constants depending on m to rho B/(2^(k_h+h) sqrt(v)).
  Improved d there above 2^(k_h) require d<B/(3*2^h).
  For absolute t>0 at least e l/2-O(1) splits Deltak with
  0<=k<l are below -t as l tends to infinity with l<=eta v.
  The same holds for sigma splits.
  For odd m>=3 with T^i m>=m through K>=1 and integer N>=1
  with v2(N)<=K, positive nonintegral rationals x arbitrarily
  close below m can share these K parities and m mod N,
  have denominator prime to 6N, Tx periodic, T^i x>x for i>=1
  and local dimensions tending to 2/theta. Use numerator parity.
  At an escaping least miss one may also impose the same
  inverse words through L steps, on the same denominator,
  at all K+1 sites, with ancestors >=x, if 3^L divides N.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13795, L14150, L14438, L15447, L15448]
created: 2026-12-26T08:14:18Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/_proof|_proof]]: The root decreases strictly under two changes of a parity
word. Bounds on the split ratios at first records give a
period test on a moving window. Periodic rationals pass
arbitrary finite minimum and congruence tests.

[[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/evidence/_index|evidence/]]: Enclose infinite roots on test words and compare them
after each bit change or swap. Check first records and
a periodic rational example.

***

**Counts in nested binary classes distinguish a fixed visitor,
a start entering another cycle and an escaping start by their
limits. The successive proportions also detect a cycle's least
period.**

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

For odd $q\ge81$ put $B=q+1$ and $v=\log B$. Among
nonnegative vectors on $1,\ldots,q$ take the coordinatewise
greatest $W_q$ satisfying
$$
 W_q(1)\le1/B,\quad W_q(d)\le1/d\quad(d>1),\qquad
 W_q(d)\le\tfrac12W_q(d/2)+2W_q((3d+1)/2)\quad(1\le d\le q).
$$
Use modular division in the arguments, representing zero by $q$.

For $k\ge0$ let $[a]_k$ denote the class of $a\bmod 2^k$ and
put
$$
 N_k=N(q,a,k)=\#\{2\le d\le q:d\in [a]_k,\ dW_q(d)<1\},\qquad
 \Delta_{q,k}(a)=2N_{k+1}/N_k-1 .
$$
Throughout take $\eta$ as in [[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_index|L15448]] and let odd
$q\to\infty$. The counts are positive for all classes with
$k\le\eta v$ for sufficiently large $q$. Uniformly for
$1\le k\le\eta v$,
$$
 -\log(N_k/N_0)=k+\max_{i<k}D_i(a)+O(\log(2k)).
$$

### A fixed positive integer

Hold $a$ fixed and take $k\to\infty$, $k\le\eta v$. Then
$$
 \frac{k\,2^k\sqrt{v-\gamma k}}{B\log k}N_k
 \longrightarrow
 \begin{cases}
  2c\rho/(9C_H(a))&H(a)<\infty,\\
  0&H(a)=\infty .
 \end{cases}
$$
Put $\delta=2/\theta-1$ and $n=\lfloor\eta v/5\rfloor$.
For each fixed positive integer $p$ set
$$
 E_{q,k}=-\log(N_k/N_0)/k-1,\qquad
 R_{q,p}=\max_{n\le j\le4n}|\Delta_{q,j+p}(a)-\Delta_{q,j}(a)|.
$$

* For a visitor $E_{q,k}\to0$ and $R_{q,p}\to0$ for every $p$.
* For eventual entry into another cycle with least period
  $p_0$ and $s$ odd departures per lap,
  $E_{q,k}\to2s/p_0-1\in(0,\delta)$. The limit of $R_{q,p}$
  exists and is zero exactly when $p_0$ divides $p$.
* On escape to infinity,
  $\liminf E_{q,k}\ge\delta$ and $\liminf R_{q,p}\ge b/p$
  for an absolute $b>0$.

The split test also holds on $[n,\lambda n]$ for
$n\to\infty$, $\lfloor\lambda n\rfloor+p+1\le\eta v$,
with a constant depending on $\lambda>1/\delta$. On escape
with $\log T^i a=o(i)$ any fixed $\lambda>1$ suffices.
Equivalently for the three tests of period $p$, one can
use the limit as $K\to\infty$ of the lower limit in $q$
of the maximum over $K\le j$ with $j+p+1\le\eta v$.

### The least miss

If there is a least miss $m$, put
$\delta_m=2/\log(3+1/m)-1$. The normalized count in the
first display for a fixed integer is
$O_m(k^2 2^{-\delta_m k}/\log k)$ there, while both neighbors
have positive limits. Also $1-\rho\gg1/m$. The least two
misses $m,m'$ eventually give the top two weights
$1/m,1/m'$. At the first
date $k_h$ of $D_{k_h}(m)=h$, at least half the levels
$1\le h\le L$ for each $L$ have $P_{k_h}\le 2^{h+1}/\delta_m$.
Along these selected levels as $h\to\infty$, $k_h\le\eta v$,
$$
 N(q,m,k_h)\asymp_m\frac{\rho B}{2^{k_h+h}\sqrt v}.
$$
All improvements in that class above $2^{k_h}$ require
$d<B/(3\cdot2^h)$. For some absolute $\kappa>0$,
$l\to\infty$, $l\le\eta v$,
$$
 \#\{0\le k<l:\Delta_{q,k}(m)<-\kappa\}
 \ge \delta_m l/2-O(1).
$$

### Limiting mass and order of the two children

Identify binary residue classes with parity words by the
prefix bijection. At each fixed length $k$ the share $N_k/N_0$
tends to the mass $\sigma([a]_k)$ of a probability on the
$2$-adic integers, with $\sigma([a]_k)=2^{-k}I(\nu)/I_0$
for the corresponding length $k$ parity word $\nu$. Its law
in parity coordinates is $U\,d\mu/I_0$ with the notation of
[[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_index|L15448]]. The logarithm estimate holds for this mass
at all $k\ge1$, and the period test holds with
$$
 \Delta_k(a)=2\sigma([a]_{k+1})/\sigma([a]_k)-1
$$
in place of $\Delta_{q,k}$. For any parity prefix,
$\operatorname{sign}\Delta_k=(-1)^{\xi_k}$ and, for $k\ge1$,
$$
 |\Delta_k|\asymp1/\log(2+r_k),\qquad r_k=P_k/C_k .
$$
On visitors $|\Delta_k|\sim1/\log k$ and
$$
 \sigma([a]_k)\sim\frac{2}{9 I_0 C_H(a)}\,\frac{\log k}{k\,2^k}.
$$
The least miss has lower local dimension at least
$1+\delta_m$, and its split loss bound holds also for
$\Delta_k$.
For words of the same length, if the cumulative number of
ones increases weakly at each date and strictly somewhere,
the cylinder mass decreases strictly. This includes either
$0\to1$ or $01\to10$ anywhere in the word.

In the binary metric a class of depth $k$ has diameter $2^{-k}$.
Local dimension is the limit of $-\log\sigma([a]_k)/k$
when it exists, and upper local dimension uses the upper
limit. For $0\le d\le1$, the level set of local dimension
$1+d$ and the set of upper local dimension at least $1+d$
both have Hausdorff dimension $H_2((1+d)/2)$, with
$H_2$ binary entropy. The measure is singular to uniform
binary measure and has local dimension one almost everywhere
for its own law.

### Rational controls for finite tests

Use numerator parity on rationals of odd reduced denominator.
Suppose odd $m\ge3$ satisfies $T^i m\ge m$ through $K\ge1$.
For any integer $N\ge1$ with $v_2(N)\le K$, there are
positive nonintegral rationals $x$ arbitrarily close to $m$
from below with reduced denominator prime to $6N$, congruent
to $m\bmod N$ and sharing its first $K$ parities, such that
$Tx$ is periodic and $T^i x>x$ for every $i\ge1$. They can
be chosen with local dimensions tending to $2/\theta$.
If $m$ is an escaping least miss and $3^L\mid N$, at the first
$K+1$ sites one can match the integer inverse words through
depth $L$, requiring the rational ancestors to have the
same reduced denominator as $x$. All these ancestors are
at least $x$.

## What it says

A least miss eventually maximizes the modular weight by
[[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]]. Even so, improvements in its binary classes
become exponentially scarce relative to the neighboring
classes. There are still many at the selected first records.
The arguments apply to the same ordinary integer at all
precisions, including a transient before entry into a cycle.

## What it does not give

A single finite modulus cannot certify escape by these limits.
The rational examples vary with the finite tests and give no
ordinary integer miss. Neither an additional cycle nor escape
is ruled out.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]] studies maximizers and thresholds, and
[[theory/models_computation/tao_power_rate/L13870_least_miss_from_one_ternary_class/_index|L13870]] recovers a least miss by ternary minima.
[[theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_index|L14362]] separates cycles from escape by reciprocal masses
at strict returns. [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|L15343]] and [[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_index|L15344]] compare winners
and direct transitions at inverse levels. The tests here use
only strict improvement counts in binary classes of the
same forward start. They distinguish all three behaviors
even on a moving window of growing precisions. The order
comparison also gives quantitative signs of successive
splits. [[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|L5721]] builds nearby rational completions to fail
finite descent comparisons. Here the first image is periodic,
the rational start is a strict minimum, and one can prescribe
an odd congruence along with the parity prefix.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library Markdown pages were searched for L14438,
modular weights, binary shortages, local dimension with parity,
rational prefixes, periodic rational starts and rational
controls. The comparison concerns that corpus. No outside
priority is claimed.

## Standing

Author-recorded at tier 0. An Astra working text supplied
the shortage and split tests, dimension calculation and
rational construction. The card author (Astra) read the
text, rederived these arguments and combined the maximum and
growth bounds into the count exponent test. An Astra reader
independent of both writer and card author read the text and
the reconstruction, checking the precision restriction on
the exponent.
Earlier claims were read at the scope used below and taken
at their own standing without rederiving their proofs.
No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]] supplies the walk measure
and its first moment at each ceiling. [[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_index|L15448]] supplies
the counts and root bounds. [[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]] gives the eventual
maximizer and the necessary improvement bound. [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at ternary precision zero bounds visits to the odd target
$Tm$ prime to three. The elementary estimate of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
controls the accumulated correction on escape.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/_proof|proof]] check the derivative on the interval
between two roots, the mass at one fixed maximum and the
sum over first records. For escape check that the first
mismatch comes in time and that both compared ratios $r_k$
remain bounded in terms of $p$. In the rational construction
check the full affine slope modulo the odd part prime to
three and the trit lost on stepping back. The
[[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/evidence/_index|finite checks]] enclose roots by rational bounds,
compare word changes and follow a periodic rational control
through a whole lap.

## Roadmap

The limiting tests are proved. A uniform finite cutoff that
rules out all misses remains open.
