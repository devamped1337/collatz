---
name: theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets
desc: |
  Weighted levels have a common exponential rate through
  odd weight three at every positive target prime to three
  of subexponential size. Two extensions above this boundary
  test first visit times and the time to cycles. Neither
  test decides the cycle question.
tags: []
sources: []
id: L15430
statement: |
  For T(2x)=x, T(2x+1)=3x+2 on positive integers let J_n
  count odd departures in n steps, W_n(p,y) sum
  (3p)^J_n (1-p)^(n-J_n) over T^n x=y, theta=log_2 3,
  r=1/theta, f(v)=H_2(v)-theta v with binary entropy.
  For 0<p<=1/2 uniformly W_n(p,y)<=y^alpha 2^o(n),
  alpha=max(0,ln(3p)/ln(3/2)). At 3 not dividing y,
  ln y=o(n), k/n=v in compact subsets of (0,1/2], the
  count with J_n=k is 2^(n f(v)+o(n)), with exponential
  concentration of fixed pattern frequencies about
  independent bias v. The nth root of the sum of t^J_n
  tends to 1+t/3 for fixed 0<t<=3. These include first
  visits from starts prime to six. At a fixed such y,
  if all first visits take O_y(ln(2x)) steps the count
  and pattern laws extend to some P>1/2. Otherwise for
  each k_n/n->v in (1/2,r) the upper limit of the log_2
  count per step is 1-theta v, and for each p in (1/2,1)
  limsup W_n(p,y)^(1/n)=2p^r (1-p)^(1-r).
  For 1<s<2 set F(s)=limsup_n ln(sup_y y^(-s)
  W_n(1-2^(-s),y))/n. The limit of F(s)/ln((2^s-1)3^(1-s))
  as s decreases to 1 is 1-c_* if c_*<=1-r and 0 otherwise,
  c_* the supremum of c with n-J_n(x)>=cn-K ln(2x)
  uniformly for some K. Zero is equivalent to F(s)=0
  somewhere in (1,2), and to finitely many cycles with
  every start entering a cycle within O(ln(2x)) steps.
  At the least site m of any positive component the count
  of x<=mR at graph distance <=A log_2 R for fixed A>0 is
  R^(min(A,1/(1-theta/2)) f(p_A)+o(1)) uniformly in m,
  p_A=(1-1/A)/theta clipped to [1/4,1/2].
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14148, L14301]
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|_proof]]: A real height bound controls blocks of arbitrary length.
The largest mass of a ternary residue controls runs of short
blocks. Small changes of the weights detect parity patterns.

[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/evidence/_index|evidence/]]: Short words test the integer lift, the height partition
and the split into a guarded prefix and a constrained tail.

[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/pressure|pressure]]: The rates at a fixed target detect long first visits.
A separate normalization at moving targets tests the
time to cycles and the best uniform even fraction.

***

**Each positive target prime to three has the same count
exponent through odd fraction one half.**

## Statement

On positive integers take $T(2x)=x$, $T(2x+1)=3x+2$.
Write $J_n(x)$ for the count of odd departures in the
first $n$ steps. Set
$$
 \begin{aligned}
 W_n(p,y)&=\sum_{x:T^nx=y}(3p)^{J_n(x)}(1-p)^{n-J_n(x)},\\
 \theta&=\log_2 3,\qquad r=1/\theta,\qquad
 f(v)=H_2(v)-\theta v .
 \end{aligned}
$$
Here $H_2$ is binary entropy in bits. Let $p_*$ be the
positive zero of $f$. A first visit to $y$ in $n$ steps
means $T^i x\ne y$ for $0\le i<n$.

### Positive targets

For $0<p\le1/2$ and $y\ge1$, uniformly,
$$
 W_n(p,y)\le y^{\alpha(p)}2^{o(n)},\qquad
 \alpha(p)=\max(0,\ln(3p)/\ln(3/2)).
$$
Now let $y$ be prime to three with $\ln y=o(n)$. One may
use the full set of starts, the first visits from starts
prime to six, or any set in between.

* For $J_n=k$ and $p=k/n$ in a compact subset of
  $(0,1/2]$, the number of starts is $2^{nf(p)+o(n)}$.
  Under uniform sampling at this count, any fixed parity
  pattern has the frequency for independent bits of bias $p$
  to any fixed tolerance, simultaneously on every interval
  of length at least any fixed positive fraction of $n$,
  except with probability exponentially small in $n$.
* For fixed $0<t\le3$ the $n$th root of $\sum t^{J_n(x)}$
  tends to $1+t/3$. With probabilities proportional to
  these weights and $t<3$, the same pattern concentration
  holds at bias $t/(3+t)$ without fixing the count.

More generally let $Z_p$ sum the indicators of a fixed
pattern at every possible start, each centered by its
independent bias-$p$ mean and multiplied by an arbitrary
deterministic coefficient in $[-1,1]$. In each concentration
assertion $\Pr(|Z_p|\ge\eta n)$ is exponentially small for
every fixed $\eta>0$, uniformly in the coefficients.

### Weighted estimates at ternary addresses

Read bits $e_i$ in inverse order from $Y\in\mathbb Z_3$,
using $Y\mapsto2Y$ at zero and $Y\mapsto(2Y-1)/3$ at one
when ternary integral. Write $k_i$ for the count of ones
through $i$, $a_i=i-\theta k_i$, $a_0=0$,
$A=\max_{i\le n}(-a_i)$ including zero, and
$W_p=(3p)^{k_n}(1-p)^{n-k_n}$. At a positive integer target
$A\le\log_2 y$. At **any** address,
$$
                    \sum W_p2^{-\alpha(p)A}\le2^{o(n)}
                    \qquad(0<p\le1/2)
$$
uniformly over addresses and biases. The exact count and
pattern estimates in the first bullet also hold at every
ternary unit with any prescribed nonnegative sublinear
allowance on $A$, including $A=0$.

Fix $0<\sigma<1-\theta/2$, $\rho=(1-\sigma)/\theta$.
For $1/2<P<\rho$ satisfying
$$
 \rho\log_2(2P)+(1-\rho)\log_2(2(1-P))
                       \le\sigma(1-H_2(\rho)),
$$
the sum of $W_p$ on words with $a_i\ge\sigma i$ throughout
is at most $2^{o(n)}$ uniformly at every address and
$0<p\le P$. On these words at every ternary unit the
exact count and pattern estimates hold on compact subsets
of $(0,P]\cap(0,p_*)$. This includes the further restriction
at positive $y$ prime to three to starts prime to six with
$T^i x>2^{\sigma(n-i)}y$ for all $0\le i<n$.

Two versions with prescribed probabilities will be useful.
For $0<a\le B\le1/2$, $(3B)^r(1-a)^{1-r}\le1$, let
$p_i\in[a,B]$ and $v_i=p_i-\xi$ for $0\le\xi\le a/2$.
Use $W_{\mathbf v}=\prod_i(3v_i)^{e_i}(1-v_i)^{1-e_i}$
and center $Z_{\mathbf v}$ at the independent probabilities
$v_i$. For some $c,C>0$ depending only on the interval and
pattern, at any address,
$$
  \sum W_{\mathbf v} e^{t Z_{\mathbf v}-C A}
        \le\exp(Ct^2n+o(n))\qquad(|t|\le c\xi).
$$
Separately, fix $0\le\sigma<1-\theta/2$ and take $p_i$
in a compact subinterval of $(0,\min(p_*,(1-\sigma)/\theta))$
with integral sum. At every ternary unit the words with that
exact count and $a_i\ge\sigma i$ throughout contain a set
of log size $\sum_i f(p_i)+o(n)$ in bits with
$\sum_i|\Pr(e_i=1)-p_i|=o(n)$ under its uniform law.
One may require strict arrivals as above at positive $y$.
The [proof, Section 6](_proof.md) gives the additional
endpoint and offset restrictions.

### The alternatives at a fixed target

Fix $y$ prime to three. Both alternatives below apply to
the full sets and to first visits from starts prime to six.

* Suppose all visitors reach $y$ within $O_y(\ln(2x))$
  steps. Then the exact count and pattern estimates extend
  to compact subsets of $(0,P]$ for some $P>1/2$ **without**
  imposing any guard. Also $W_n(p,y)^{1/n}\to1$ for
  $1/2\le p\le P$, with pattern concentration at $p=1/2$
  under the weights $W_p$.
* Otherwise for every $k_n/n\to v\in(1/2,r)$, the upper
  limit of $1/n$ times the binary log of the count at $k_n$
  is $1-\theta v$, using $\log_2 0=-\infty$. For every
  $1/2<p<1$,
  $$
           \limsup_n W_n(p,y)^{1/n}=2p^r(1-p)^{1-r}.
  $$
  The expression exceeds one precisely for $1/2<p<3/4$.
  At $p=1/2$ exponential concentration of the odd fraction
  under $W_p$ fails.

### A normalization for moving targets

Use full sets of starts and take $1<s<2$. Set
$$
 \begin{aligned}
 F(s)&=\limsup_n n^{-1}\ln\sup_{y\ge1}
             y^{-s} W_n(1-2^{-s},y),\\
 \lambda(s)&=\ln((2^s-1)3^{1-s}).
 \end{aligned}
$$
Let $c_*$ be the supremum of real $c$ for which some $K$
gives $n-J_n(x)\ge cn-K\ln(2x)$ for all $x,n$. Then
$$
 \lim_{s\downarrow1}\frac{F(s)}{\lambda(s)}
   =\begin{cases}
        1-c_*&c_*\le 1-r,\\
        0&c_*>1-r.
     \end{cases}
$$
A zero limit is equivalent to $F(s)=0$ at some $s\in(1,2)$
and then $F(s)=0$ near one on the right. Equivalently there
are only finitely many cycles and every start enters a cycle
within $O(\ln(2x))$ steps.

### Distance to a component minimum

Take the least site $m$ of any connected component of the
undirected graph on positive integers with edges $\{x,Tx\}$.
For fixed $A>0$ set
$p_A=\max(1/4,\min(1/2,(1-1/A)/\theta))$.
As $R\to\infty$, uniformly even when $m$ is much larger
than $R$, the number of $x\le mR$ at graph distance at
most $A\log_2 R$ from $m$ is
$$
              R^{\min(A,1/(1-\theta/2))f(p_A)+o(1)} .
$$
The exponent reaches one at $A=1/(1-\theta/2)$.

## What it says

The estimate at a fixed target just above half detects a
logarithmic bound on the time to reach that target. For
example, at any $1/2<p<3/4$ an upper limit strictly below
$2p^r(1-p)^{1-r}$ in the weighted test implies that bound.
The moving-target test instead uses all positive endpoints
at each length. In the distance estimate the source cutoff
enters only through its ratio to the component minimum.

## What it does not give

The fixed-target alternatives concern visitors only.
The moving-target test permits a finite number of additional
cycles. Neither test establishes which alternative holds.
The finite counts give exponential rates. They do not
assert relative asymptotics at each fixed frequency.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
gives the weighted rate at every target prime to three
through $t=3/2$ and at typical ones in a larger range.
[[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|L15025]]
gives the uniform fixed-count pattern conclusion through
$1/3$. At moving roots of unrestricted height even the
largest count exponent changes above $1/3$. Here the height
cost yields the common rate through $1/2$ when $\ln y=o(n)$
and the pattern tests allow arbitrary deterministic weights.

[[theory/models_computation/tao_power_rate/L15016_the_slowest_visitors/_index|L15016]]
connects slow visitors at one with counts up to a source
cutoff. The fixed-target alternatives here use prescribed
durations and odd counts. The cycle condition for the
threshold $c_*>1-r$ is in
[[theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures/_index|L15018]].
[[theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_index|L14329]]
recovers the even fraction below this threshold from a
different inverse moment. The normalization here uses the
largest weighted sum into one ordinary endpoint, divided
by a power of that endpoint.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for weighted
inverse levels, strict arrivals, slow visitors, prescribed
profiles, odd fractions, inverse entropy, and graph distance
to a component minimum. The comparison is internal to this corpus. It makes no claim of outside
priority.

## Standing

Recorded at tier 0. Astra writers developed the weighted
partition argument, pattern test, visit alternatives,
moving-target normalization, and the count by distance.
A separate Astra reader checked the arguments and supplied
the direct count of possible cut sites and a simplification
using distinct sites. The author combined the proofs,
derived the strict profile construction from a finite
profile estimate, and
identified the positive slope using the optimal even
fraction. No independent verification record is filed.

**Dependency roles.** The largest-mass inequality of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
applies to runs with bounded block counts.
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
supplies strict arrivals with prescribed marginals at odd
positive targets prime to three. The comparisons with slow
visitors and inverse moments are contextual.

## How to verify

In the [weighted proof](_proof.md) check the initial piece,
the two terms of the maximum for short blocks, and the
order of choices of the two length cutoffs. The small
change of bias pays quadratic cost at a fixed count.
In the [pressure proof](pressure.md) check the two cases
for the remaining duration at the cut and the contribution
of repeated sites in the slope comparison. The
[finite checks](evidence/_index.md) test the partition
and the arithmetic of the two cuts.

## Roadmap

The common exponential rate at a given target above half
is tied to the time bound on its visitors. The proof leaves
open how far the rate extends under that time bound.
