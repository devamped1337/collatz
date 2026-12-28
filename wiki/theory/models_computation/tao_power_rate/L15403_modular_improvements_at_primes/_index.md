---
name: theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes
desc: |
  A strict improvement of a modular weight can be rare even
  after prescribing the binary prefix. Conditional on prime
  and integer estimates, the prime count uses the logarithm
  of the reduced scale. A separate mean estimate on primes
  suffices to couple entire weight functions on ordinary
  samples. Neither comparison decides convergence.
tags: []
sources:
  - "Corvaja and Zannier (2005), rational Subspace Theorem on page 741"
id: L15403
statement: |
  Use T(2u)=u, T(2u+1)=3u+2, J_i the odd count before i,
  D_i=2J_i-i, C_i=2^D_i, H first visit to 1. Use W_q and
  the root rho of L14438 for odd q>=81. Put B=q+1, V=log_2 B,
  c=1/200, e=1/100000. For odd a mod 2^k, 1<=k<=eta_0 V
  at fixed 0<eta_0<e/10, take P=sum_(i<k) C_i(a), Y=B/P,
  r=P/C_k(a), S=2^(-k)Y min(1,(1+log_2^+r)/sqrt V).
  Let N_I,N_P count integers, primes respectively in [2,q]
  in the class with x W_q(x)<1. Assume the Subspace Theorem
  and dyadic Mangoldt estimate (D) of L15402. Assume uniformly
  N_I>=constant*S with positive constant and
  lim_(lambda down to 0) limsup_(q to infinity) sup_(a,k)
  (N_I(q_+)-N_I(q_-))/N_I(q)=0, using the same classes and
  q_+ +1, q_- +1 nearest even to (1+lambda)B, (1-lambda)B.
  Then N_P~2N_I/ln Y and the sum of ln p over counted primes
  is asymptotic to 2N_I, uniformly. On the two counted samples
  the joint laws of x mod 2^floor(eV/4), the starting interval
  among <=B^(c/10), H,J_H and both strips on [0,H] differ by
  o(1) in total variation. Strips keep all dates, scores D_i
  and departure bits within o(sqrt V) of either extremum.
  Separately let N=log_2 X, gamma=1-log_2(3)/2, 0<=alpha<gamma.
  Assume P(alpha) of L15400, the short interval prime estimate
  in mean at each exponent in (alpha,1). For fixed alpha/gamma
  <b<1, n=floor(bN), 0<eta<1-alpha, compare uniform primes
  and integers on (X,2X]. For fixed many affine rows
  z=Ax+I comparable to AX with positive integer A<=X^o(1)
  and integral I, keep site and count at n, first entrance
  date, site, count in [1,K] or absence, the starting interval
  among <=X^(1-alpha-eta), K<=X^(1-alpha-eta), strips of
  width o(sqrt N) on [v_2(A),n] and fixed many subintervals
  of length >=delta N, and counts and next o(N) bits at fixed
  many dates >=delta N for fixed delta>0. Joint total variation
  is o(1). A coupling matches the records with probability
  1-o(1) and maximum score discrepancy through n is o_P(sqrt N).
  For the row x alone there is a coupling of p,y prime and
  integer such that for each prescribed r_N tending to infinity
  with r_N=o(sqrt N), with probability 1-o(1), visitor status
  agrees, H,J_H agree on visitors and |W_q(p)/W_q(y)-1|<=2^-r_N
  simultaneously at all odd q>=max(p,y), with the same bound
  on |rho(p)/rho(y)-1| for visitors. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14438, L15400, L15402]
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/_proof|_proof]]: A walk ceiling selects candidate prefix classes before
comparing the two laws. Two nearby moduli then bound
the mass on which matched records can give different
improvement decisions.

[[theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/evidence/_index|evidence/]]: Test the walk ceiling for improving labels, compare
prefix counts with reflection, and verify that one
coupling attains maximal overlap at every strip width.

[[theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/peaks|peaks]]: Compare exact extrema before one logarithm of the input
by short translations and a Fourier approximation on
integers. Match a nested sequence of records to compare
all later modular weights on one pair of starts.

***

**For improving labels in an odd binary class, the prime
count has a conditional asymptotic with a logarithm that
depends on the prescribed prefix.**

## Statement

Use $T(2z)=z$, $T(2z+1)=3z+2$ on positive integers,
$J_i$ the number of odd departures before date $i$,
$D_i=2J_i-i$ and $C_i=2^{D_i}$. Let $H$ be the first
visit to one, infinity on a miss. On a given interval of
dates an upper or lower strip records every date $i$, score
$D_i$ and outgoing bit $T^i x\bmod 2$ within the prescribed
width in score of the respective extremum. Width zero
includes all ties.

At odd $q\ge81$ use the greatest feasible vector $W_q$
of [[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]].
The constraints on nonnegative $w$ are
$$
 w(1)\le\frac1{q+1},\qquad w(x)\le\frac1x\ (2\le x\le q),
 \qquad w(x)\le\frac12 w(x/2)+2w((3x+1)/2)
                         \quad(1\le x\le q),
$$
using modular division and labels $1,\ldots,q$ for the
arguments on the right. A label $x\ge2$ **improves** if
$xW_q(x)<1$. It must be a visitor. For visitors $x\ge2$
write $\rho(x)$ for the threshold in units of $q+1$,
the positive root in L14438. For $x\le q$ improvement
holds exactly when $q+1>\rho(x)$.

### Improving starts in one class

Put $B=q+1$, $V=\log_2 B$, $c=1/200$ and
$\epsilon=1/100000$. Fix $0<\eta_0<\epsilon/10$.
Take any odd class $a\bmod 2^k$ with $1\le k\le\eta_0 V$.
The first $k$ bits specify
$$
 \begin{aligned}
 P&=\sum_{i<k}C_i(a),& Y&=B/P,& r&=P/C_k(a),\\
 S&=2^{-k}Y\min(1,(1+\log_2^+r)/\sqrt V),&&&
 \log_2^+r&=\max(0,\log_2 r).
 \end{aligned}
$$
Let $N_I(q,a,k)$ and $N_P(q,a,k)$ count respectively the
integers and the primes $2\le x\le q$ in that class which
improve. Suppress $a,k$ in the notation when fixed.

Assume the finite-place rational Subspace Theorem and
estimate (D) of [[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402]]. Explicitly the
von Mangoldt sum in $(y,y+h]$ in any odd class modulo
a power of two $2\le R\le X^{8\epsilon}$ must be
$(1+o(1))h/\varphi(R)$ uniformly for $X/2\le y\le3X$
and $X^{1-c}/4\le h\le X$. Also assume the following
two integer estimates, using the same class at all moduli,
$$
 N_I(q)\gg S,\qquad
 \lim_{\lambda\downarrow0}\limsup_{q\to\infty}\sup_{a,k}
    \frac{N_I(q_+)-N_I(q_-)}{N_I(q)}=0 .                         \tag{I}
$$
The lower bound is uniform with positive constant. Round
$(1\pm\lambda)B$ to nearest even integers $q_\pm+1$
with a fixed rule for ties. The supremum uses the range
of classes at $q$.

Then uniformly in those classes,
$$
        N_P(q)\sim\frac{2N_I(q)}{\ln Y},\qquad
        \sum_{p\ {\rm counted}}\ln p\sim2N_I(q).                 \tag{1}
$$
For the uniform laws on the two counted sets, the following
joint record has total variation difference $o(1)$.

* Keep the class of $x$ modulo $2^u$ for
  $u=\lfloor\epsilon V/4\rfloor$, equivalently the first
  $u$ bits, and its interval in any partition into at most
  $B^{c/10}$ intervals.
* Keep $H,J_H$ and both strips through $H$, on $[0,H]$,
  of arbitrary widths $o(\sqrt V)$.

If $k+1\le\eta_0 V$, the proportion in either child
class modulo $2^{k+1}$ among improving primes in the
parent is asymptotic to its integer counterpart, with
relative error $o(1)$.

### Earlier extrema and the entire weight function

For these separate assertions sample uniformly among primes
or uniformly among all integers in $(X,2X]$ for integer $X\to\infty$.
Put $N=\log_2 X$, $\gamma=1-(\log_2 3)/2$. Fix
$0\le\alpha<\gamma$ and assume only $\mathsf P(\alpha)$,
the following estimate for each fixed $\alpha<a<1$
and $L=\lfloor X^a\rfloor$ with $\pi$ counting primes,
$$
 \frac1X\sum_{y=X}^{2X}\left|
       \frac{\ln X}{L}(\pi(y+L)-\pi(y))-1\right|\longrightarrow0.
$$
For example $\alpha=2/15$ is admissible under the
exceptional-set estimate in
[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]].

Fix $\alpha/\gamma<b<1$, $n_0=\lfloor bN\rfloor$,
$0<\eta<1-\alpha$ and $\delta>0$. For any fixed number
of integral rows $z=Ax+I$ with $1\le A\le X^{o(1)}$ and
$z\asymp AX$ throughout the interval, the joint laws of the
following data have total variation distance $o(1)$.

* Keep the starting interval of $x$ in a partition into
  at most $X^{1-\alpha-\eta}$ intervals.
* In each row keep the site and count at $n_0$ and the first
  date, site and count of entry to $[1,K]$, with a symbol
  for absence, for $1\le K\le X^{1-\alpha-\eta}$.
* Keep both strips of width $o(\sqrt N)$ on $[\nu_2(A),n_0]$
  and on any fixed number of its subintervals of length
  at least $\delta N$. Keep the count and the next $o(N)$
  bits at any fixed number of dates $t\ge\delta N$.

All comparisons are uniform with fixed implicit constants,
bounds on the numbers of observations and rows, and prescribed
little-oh envelopes. Choices may vary deterministically.
The full strips from date zero and, on visitors, through the
first hit of one are determined too. A coupling can match
the displayed records with probability $1-o(1)$ while keeping
the maximum score discrepancy over all rows through $n_0$
equal to $o_{\Pr}(\sqrt N)$.

For the row $x$ alone there is a coupling of the prime $p$
and integer $y$ such that for every prescribed $r_N\to\infty$
with $r_N=o(\sqrt N)$, with probability $1-o(1)$,
$$
 \sup_{\substack{q\ {\rm odd}\\q\ge\max(p,y)}}
       \left|\frac{W_q(p)}{W_q(y)}-1\right|\le2^{-r_N}.           \tag{2}
$$
On the same event visitor status agrees. On visitors $H$
and $J_H$ agree and $|\rho(p)/\rho(y)-1|\le2^{-r_N}$.

## What it says

An improving start with a long prescribed prefix is
concentrated on scale $Y$. If every prescribed bit is odd,
then $P=2^k-1$. For $k$ a fixed positive fraction of $V$,
$\ln Y$ and $\ln B$ differ by a fixed fraction to first
order. The proof first removes most refinements of a class
when the permitted maximum is small, then compares the
remaining records. This lets a comparison of conditional
probability laws give relative precision on rare events.

The second conclusion uses a separate comparison before
date $N$. A common terminal site and count determine every
later summand in the modular formula. A narrow upper strip
controls the earlier summands for all allowed moduli at once.

## What it does not give

The prime estimates and (I) are hypotheses. No error rate
for the exceptional probability in (2) follows. In particular
(2) by itself need not resolve the strict improvement flag
near the cap, or give the relative asymptotic in (1).
The relative child counts do not decide the sign of a
difference tending to zero. Neither assertion determines
whether a given label misses one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]]
computes the exact threshold on a single path. Here that
formula and a logarithmic derivative bound allow comparison
at nearby moduli with two different paths. In particular
the count argument specifies which integer estimates suffice
for the prime multiplier on every odd class.

[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]]
compares sites and entrances under $\mathsf P(\alpha)$.
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402]] compares a richer record on
individual binary classes under different inputs. The
first result here selects classes before applying that
comparison. The second adds exact strip observations at
the earlier times under $\mathsf P(\alpha)$ alone and
matches all the modular weights by one coupling.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library were searched for prime
sampling, odd classes, modular weights, strict improvement,
thresholds, peaks and primes in short intervals. The
comparison includes the companion prime results and concerns
the corpus. No outside priority is claimed.

## Standing

Recorded at tier 0. Astra working notes proposed the
improvement and peak comparisons and the coupling of the
weight functions. An Astra reader independent of the
writers and card author read the arguments and checked
the integer inputs used in the transfer. The card author
derived the proofs here, isolated the two hypotheses (I),
checked the shell and denominator bounds and used the
single-run projections directly to obtain the earlier
extrema. The stronger integer asymptotic illustrated in
Section 1 of the proof was used only to identify sufficient
inputs. Its derivation and the external estimates on primes
are outside this claim. No independent verification record
is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]]
gives the weight formula, the bounds at the root and the
deadline on improvement. [[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402]] gives
the comparison inside each retained refinement in (1).
It uses the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three in fixed dimensions for phase
separation. The library holds the statement checked and
imports the proof. The earlier comparison uses only the
elementary single-run and projection arguments of that
card. [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failure of agreement for translated rows and
rounded counts. [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]]
supplies the progression sieve and the comparison criterion
using two averages under $\mathsf P(\alpha)$.

## How to verify

In the [count proof](_proof.md) check (3) before paying
an error in total variation, the distinct-site product
in (5), and the order of taking the two dilation limits.
In the [early comparison](peaks.md) check the Fourier
cost after squaring the projections, the jump count at
the terminal date, and the construction attaining maximal
agreement at every integer width. The
[[theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/evidence/_index|finite checks]] can be run from
the repository root with
`uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/evidence/main.py`
or with `--quick` added for smaller ranges.

## Roadmap

An integer estimate of the form in Section 1 of the proof
would supply both parts of (I). A quantitative comparison
near the cap would be needed to control refinements where
the two improving proportions become nearly equal.
