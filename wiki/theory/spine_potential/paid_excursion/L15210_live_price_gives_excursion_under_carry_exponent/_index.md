---
name: theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent
desc: |
  A coefficient price at live times, with exponent A, bounds whole
  orbits by a power of the start when the carry on distinct segments
  is at most K Y^delta, Y the largest value, and (A+1) delta < 1. The
  range is sharp among walks with prescribed 3x+1 steps. For 3x+1,
  delta = 1/9, so L9002 with A < 8 gives an excursion bound without
  the count of distinct states; for 5x+1, A < 23/2. No price is
  proved, and L15001 already covers every A for 3x+1.
tags: []
sources: []
id: L15210
statement: |
  Let a>1 and b be real. An (a,b)-system is a set Z with maps
  T:Z->Z, x:Z->[1,infinity) and w:Z->{0,1} such that x(Tz)=x(z)/2
  if w(z)=0 and x(Tz)=(a x(z)+b)/2 if w(z)=1. For z in Z put
  z_i=T^i z and x_i=x(z_i), let O_t be the number of i<t with
  w(z_i)=1, put lambda_t(z)=a^(O_t)/2^t, and let Pi_t(z) be the
  product of 1+b/(a x_i) over the i<t with w(z_i)=1. A time u>=0 is
  live for z if lambda_v(z)>=1 for 1<=v<=u. For K>=1 and delta>=0
  let U(K,delta) say: Pi_L(z)<=K Y^delta for every z in Z and L>=0
  with z_0,...,z_L pairwise distinct, where Y=max(x_0,...,x_L). For
  C>=1 and A>=0 let P(C,A) say: lambda_u(z)<=C(x(z)+1)^A for every
  z in Z and every live time u of z with z_0,...,z_u pairwise
  distinct. (a) If U(K,delta) and P(C,A) hold on an (a,b)-system and
  e=1-(A+1)delta>0, then for every z in Z and t>=0,
  x(T^t z)+1<=((C K^(A+1))^(1/e)+1)(x(z)+1)^((A+1)/e). (b) Let
  A>=0, delta>=0, (A+1)delta>=1, and let x_0>=2^120 be real. There
  is a sequence x_0,x_1,x_2,..., each x_(t+1) being x_t/2 or
  (3x_t+1)/2, such that the (3,1)-system Z={0,1,2,...}, T(t)=t+1,
  x(t)=x_t satisfies U(16,delta) and P(3*2^A,A), while x_t tends to
  infinity. If delta<1, lambda_t(0) is unbounded in t; if delta>=1,
  lambda_v(t)<=6 for all t,v>=0. If x_0 is irrational, the x_t are
  pairwise distinct. Hence, for given A,delta>=0, the following
  holds if and only if (A+1)delta<1: every (a,b)-system on which
  U(K,delta) and P(C,A) hold for some K and C has reals C' and gamma
  with x(T^t z)+1<=C'(x(z)+1)^gamma for all z in Z and t>=0. Clause
  (b) uses the effective irrationality measure of L328. (c) Let a>=3
  and b be odd integers with b>=-(a-2), and let T(x)=x/2 for even x
  and (ax+b)/2 for odd x on the positive integers, an (a,b)-system
  with x the identity and w the parity. If b<0, U(1,0) holds. If
  b>0, let b_1 be b with every prime factor of a removed and J the
  number of prime factors of b/b_1 with multiplicity; let R be the
  set of odd r in [1,2a) prime to a, N(r) the number of elements of
  R that are at most r, phi Euler's function, and g the sum of
  phi(a)/(2a) and the maximum over r in R of N(r)-phi(a)r/(2a).
  Then U(K,delta) holds with delta=b_1 phi(a)/(2a^2) and
  K=(1+b/a)^J exp(b_1(g+1/3)/a). For 3x+1 this is delta=1/9 and
  K=exp(4/9), for 5x+1 it is delta=2/25 and K=exp(23/75). Hence, if
  0<=A<8, C>=1 and lambda_u(m)<=C(m+1)^A for every positive integer
  m and every live time u of m under the shortcut 3x+1 map (for
  A>=1 this is L9002 with the constants C and A), then
  T^t(n)+1<=((C exp(4(A+1)/9))^(9/(8-A))+1)(n+1)^(9(A+1)/(8-A)) for
  every n>=1 and t>=0. If 0<=A<23/2, C>=1 and the same price holds
  under the shortcut 5x+1 map, then for that map T^t(n)+1<=
  ((C exp(23(A+1)/75))^(25/(23-2A))+1)(n+1)^(25(A+1)/(23-2A)) for
  every n>=1 and t>=0.
  [map: shortcut (ax+b)/2, which is shortcut T at (a,b)=(3,1)]
status: proved
tier: 0
depends_on: [L328, L9002]
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/_proof|_proof]]: Apply the price at the last minimum of the coefficient, bound the
value there by the carry exponent, and absorb the maximum. For
sharpness, a walk in phases that raises the coefficient once per
phase and closes each phase just below its starting level. For
integer maps, a harmonic sum over odd integers prime to a.

[[theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/evidence/_index|evidence/]]: Exact checks of the constants, of finitely many phases of the walk in
(b) at five pairs (A, delta), of the carry bound on orbits of
thirteen maps, and of (a) on finite closed sets of integer orbits.

***

**A coefficient bound that holds only at live times, before the
coefficient first falls below one, bounds the whole orbit by a power
of its start, as soon as the carry of a segment of distinct states is
at most a small enough power of the largest value; and the condition
on that power is exact for walks with prescribed $3x+1$ steps.**

## Statement

Let $a>1$ and $b$ be real. An *$(a,b)$-system* is a set $Z$ with maps
$T:Z\to Z$, $x:Z\to[1,\infty)$ (the *value*) and $w:Z\to\{0,1\}$ (the
*branch*) such that

$$
x(Tz)=\frac{x(z)}2\ \text{ if }w(z)=0,\qquad
x(Tz)=\frac{a\,x(z)+b}2\ \text{ if }w(z)=1 .
$$

For $z\in Z$ put $z_i=T^iz$, $x_i=x(z_i)$, let $O_t$ be the number of
$i<t$ with $w(z_i)=1$, and define the *coefficient* and the *carry*

$$
\lambda_t(z)=\frac{a^{O_t}}{2^t},\qquad
\Pi_t(z)=\prod_{i<t,\ w(z_i)=1}\Bigl(1+\frac b{a\,x_i}\Bigr).
$$

A time $u\ge0$ is *live* for $z$ if $\lambda_v(z)\ge1$ for
$1\le v\le u$. Two properties of a system are used.

- **U$(K,\delta)$**, with $K\ge1$ and $\delta\ge0$, the *carry bound*:
  $\Pi_L(z)\le K\,Y^\delta$ for every $z\in Z$ and $L\ge0$ with
  $z_0,\dots,z_L$ pairwise distinct, where
  $Y=\max(x_0,\dots,x_L)$.

- **P$(C,A)$**, with $C\ge1$ and $A\ge0$, the *live price*:
  $\lambda_u(z)\le C\,(x(z)+1)^A$ for every $z\in Z$ and every live
  time $u$ of $z$ with $z_0,\dots,z_u$ pairwise distinct.

**(a) The transfer.** If U$(K,\delta)$ and P$(C,A)$ hold and
$e=1-(A+1)\delta>0$, then for every $z\in Z$ and $t\ge0$

$$
x(T^tz)+1\le\Bigl(\bigl(C\,K^{A+1}\bigr)^{1/e}+1\Bigr)
\,(x(z)+1)^{(A+1)/e}.
$$

**(b) The range is exact.** Let $A,\delta\ge0$ with
$(A+1)\delta\ge1$, and let $x_0\ge2^{120}$ be real. There is a
sequence $x_0,x_1,x_2,\dots$, each $x_{t+1}$ being $x_t/2$ or
$(3x_t+1)/2$, such that the $(3,1)$-system $Z=\{0,1,2,\dots\}$,
$T(t)=t+1$, $x(t)=x_t$ satisfies U$(16,\delta)$ and P$(3\cdot2^A,A)$,
while $x_t\to\infty$. If $\delta<1$, then $\lambda_t(0)$ is unbounded
in $t$. If $\delta\ge1$, then $\lambda_v(t)\le6$ for all $t,v\ge0$.
If $x_0$ is irrational, the $x_t$ are pairwise distinct.

Hence, for given $A,\delta\ge0$, the following holds if and only if
$(A+1)\delta<1$: every $(a,b)$-system on which U$(K,\delta)$ and
P$(C,A)$ hold for some $K$ and $C$ has reals $C'$ and $\gamma$ with
$x(T^tz)+1\le C'(x(z)+1)^\gamma$ for all $z\in Z$ and $t\ge0$. Clause
(b) uses the effective irrationality measure of $\log_23$ in L328.

**(c) Integer maps.** Let $a\ge3$ and $b$ be odd integers with
$b\ge-(a-2)$, and let $T(x)=x/2$ at even $x$ and $(ax+b)/2$ at odd $x$
on the positive integers, with $x$ the identity and $w$ the parity.

- If $b<0$, then U$(1,0)$ holds.

- If $b>0$, let $b_1$ be $b$ with every prime factor of $a$ removed,
  and $J$ the number of prime factors of $b/b_1$, with multiplicity.
  Let $R$ be the set of odd $r\in[1,2a)$ prime to $a$, $N(r)$ the
  number of elements of $R$ that are at most $r$, $\varphi$ Euler's
  function, and
  $g=\frac{\varphi(a)}{2a}+\max_{r\in R}\bigl(N(r)-\frac{\varphi(a)r}{2a}\bigr)$.
  Then U$(K,\delta)$ holds with
  $\delta=\frac{b_1\varphi(a)}{2a^2}$ and
  $K=(1+\frac ba)^J\exp\bigl(\frac{b_1}a(g+\frac13)\bigr)$.

For $3x+1$ this is $\delta=\frac19$ and $K=\exp(4/9)$. For $5x+1$ it is
$\delta=\frac2{25}$ and $K=\exp(23/75)$.

Hence, if $0\le A<8$, $C\ge1$ and $\lambda_u(m)\le C(m+1)^A$ for every
positive integer $m$ and every live time $u$ of $m$ under the shortcut
$3x+1$ map (for $A\ge1$ this is
[[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|the open price L9002]]
with the constants $C$ and $A$), then for every $n\ge1$ and $t\ge0$

$$
T^t(n)+1\le
\Bigl(\bigl(C\,\exp(4(A+1)/9)\bigr)^{9/(8-A)}+1\Bigr)
\,(n+1)^{9(A+1)/(8-A)} .
$$

If $0\le A<\frac{23}2$, $C\ge1$ and the same price holds under the
shortcut $5x+1$ map, then for that map, for every $n\ge1$ and $t\ge0$

$$
T^t(n)+1\le
\Bigl(\bigl(C\,\exp(23(A+1)/75)\bigr)^{25/(23-2A)}+1\Bigr)
\,(n+1)^{25(A+1)/(23-2A)} .
$$

## What it says

**What the carry bound does.** The value of a state is the start
times the coefficient times the carry. A live price controls the
coefficient only from a state onward and only until it falls below
one. So the coefficient at time $t$ is split at its last minimum, and
the price is applied to the state reached there. That state is at most
the start times the carry, and the carry may grow with the largest
value $Y$ of the segment. The price then returns $Y^{(A+1)\delta}$,
which the left side $Y$ absorbs exactly when $(A+1)\delta<1$. The
bound does not depend on the length of the segment.

**For $3x+1$.** L9002 with exponent $A<8$ gives the excursion bound
EXC$(\gamma)$ of
[[theory/spine_potential/L8951_packet_excursion_implications/_index|L8951, which names EXC(gamma) for T^t(n)+1 <= C(n+1)^gamma]],
with $\gamma=9(A+1)/(8-A)$, from the arithmetic of odd integers prime
to three alone. At $A=1$, near the exponent that
[[research/spine_potential/paid_excursion/source_budget|the page on source budgets expects from a random model]],
$\gamma=18/7$.

**For other maps.** For $5x+1$ no bound $cX^\beta$ with $\beta<1$ is on
file that holds for the states up to $X$ of every segment of distinct
states. The count on file,
[[theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion/_proof|in the proof of L9001]],
needs every coefficient of the orbit to lie between 1 and a constant.
The carry exponent $2/25$ needs only distinct states. For $3x+b$ the
exponent is $b_1/9$: a factor of three in $b$ costs nothing, so $3x+3$
and $3x+9$ have the range $A<8$ of $3x+1$.

**What fails at the threshold.** For $\delta<1$ the walk of (b) raises
its coefficient once in each phase to about $Y^{1-\delta}$, which a
live price of exponent $\frac1\delta-1\le A$ just allows, and that one
high point pays for the carry of the next phase. Its carry $\Pi_t$
grows without bound, by a factor between 2 and 4 in each phase. At
$\delta\ge1$ even the price at all times, with $A=0$, does not bound
the orbit.

## What it does not give

- **No price is proved.** L9002 is open, and clause (c) is an
  implication from it. Nothing here proves
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].

- **For $3x+1$ and $A\ge1$, no new range and a larger exponent.**
  [[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) takes L9002 with (C,A) to EXC(A+1), for every A >= 1]],
  with the constant $C\,C_1^{A+1}+1$ and $10^{67}<C_1<10^{68}$. The
  exponent here is $9/(8-A)$ times larger: at $A=1$ it is $18/7$
  against $2$, at $A=4$ it is $45/4$ against $5$, and it tends to
  infinity as $A\to8$. For $A\ge8$ this claim says nothing about
  $3x+1$. The gain is that the count of distinct states behind L15001
  (L6000, through L3924) is not used and that $\exp(4/9)<8/5$ stands in
  place of $C_1$. At $A=1$ and $C=1$ the bound here is the smaller one
  for all $n+1\le10^{233}$. The card of L15001 notes that
  $\exp(200/3)<10^{29}$ would serve in place of $C_1$, by
  [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150 (tier 0), another count of distinct states]].
  Against that constant the bound here is the smaller one, at $A=1$
  and $C=1$, for all $n+1\le10^{100}$. For $A<\frac7{11}$ the exponent
  here is below 2, the exponent L15001 states at $A=1$, its least $A$.
  Its clause (a) with
  [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924, the comparison of a distinct term with its coefficient]],
  would give the smaller exponent $A+1$ there too.

- **Nothing for small $A$.** The price is false for every $C$ if
  $A<\log_2\frac32=0.584...$ for $3x+1$, or if
  $A<\log_2\frac52=1.321...$ for $5x+1$, so the last two implications
  of (c) are vacuous there. For $3x+1$ the start $m=2^k-1$ has $k$ odd
  steps, all live, so $\lambda_k(m)=(\frac32)^k=(m+1)^{\log_2(3/2)}$.
  For $5x+1$ let $m$ be the least positive integer with $2^k$ dividing
  $3m+1$. It has $k$ odd steps, all live, and $m+1\le2^k$, so
  $\lambda_k(m)=(\frac52)^k\ge(m+1)^{\log_2(5/2)}$.

- **The coefficient bound loses its exponent.** Read back through
  $(n+1)\lambda_t(n)\le T^t(n)+1$, the conclusion gives a price at all
  times with exponent $(10A+1)/(8-A)$, which is $11/7$ at $A=1$.
  L15001 keeps the exponent $A$.

- **Sharpness is about prescribed branches.** The walk in (b) does not
  follow parity: its values are not all integers. If they were, the
  walk would be an orbit of the shortcut $3x+1$ map that tends to
  infinity, so its states would be distinct.
  [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 (tier 0) bounds the carry of every finite segment of distinct states by one constant]],
  while the carry of the walk at least doubles in every phase. The walk
  shows that U and P alone cannot give (a) at $(A+1)\delta\ge1$. It
  does not show that the condition is needed for $3x+1$, $5x+1$ or any
  integer map; for $3x+1$ it is not needed, by L15001. The exponent
  $(A+1)/e$ and the constant in (a) are not claimed to be best
  possible. The walk has multiplier three. For no other $a$ is a walk
  built here, so the range $A<\frac{23}2$ for $5x+1$ is not shown to be
  sharp even for prescribed $5x+1$ steps.

- **Nothing that separates $3x+1$ from its controls.** The transfer
  holds equally for $5x+1$, where unbounded orbits are expected, so
  the price is expected to fail there. For $3x-1$ it holds with
  U$(1,0)$, for every $A\ge0$ and with exponent $A+1$. There the
  restriction to times before the first repeat is needed: at the start
  $5$, on the cycle $5,7,10$, every time is live and the coefficient
  grows by $9/8$ on each lap. That map has nontrivial cycles, so the
  claim cannot bear on
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

- **An empty range for large $b$.** For $3x+b$ clause (c) gives no
  admissible $A$ once $b_1\ge9$, and for $5x+b$ none once $b_1\ge13$.
  For multiplier three this is not a limit of the method. For every odd
  $b\ge1$ the carry of $3x+b$ on a distinct segment is below
  $\exp(40b(b+3))$, by
  [[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/_proof|Section 9 of the proof of L15200]].
  That section writes out, for finite segments, the count in
  [[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_proof|Step 1 of the proof of L13748, the states per dyadic shell of a 3x+q orbit that repeats no state, for every fixed odd q]].
  This is U$(K,0)$ with $K=\exp(40b(b+3))$, so (a) serves every $A$, with
  exponent $A+1$. The constant has to depend on $b$:
  [[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/_index|L15200 (tier 0) has cycles of maps 3x+b, with b varying, whose carry on one lap outgrows every fixed power of the largest value]].
  So no one pair $(K,\delta)$ gives U for all odd $b$ at once. The
  constant $K$ of clause (c) is much smaller than $\exp(40b(b+3))$, but
  its $\delta$ grows with $b_1$. For $a\ge5$ no such count is on file.

## What was on file and what is new

- [[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001(a) has the split at the last minimum]]
  for $3x+1$: $\lambda_{t'}(n)=\lambda_s(n)\lambda_{t'-s}(x_s)$ with
  $t'-s$ live for $x_s$ and $x_s\le C_1n\lambda_s(n)$. The last bound
  is the comparison L3924 for distinct terms. With a bounded carry,
  $\delta=0$, clause (a) is that argument for general $(a,b)$.

- [[theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures/_index|L15018 (tier 0) proves that the floor of the even steps at c_0 holds exactly when the orbit maximum is at most a power of the start]],
  for $3x+1$, through the bounded carry of distinct states. Like the
  step from (ii) to (iv) in L15001, it starts from a bound on the
  coefficient at every time; it treats no price restricted to live
  times and no carry that grows with the height.

- [[theory/spine_potential/L8952_finite_norm_excursion_consumer/_proof|The proof of L8952 turns a price at all times into a height bound]]
  by absorbing the maximum, through the carry bound
  $[6(t+1)]^{1/6}$ of
  [[theory/spine_potential/L13350_distinct_prefix_carry_bound/_index|L13350, stated in the length t of a distinct prefix]].
  It does not treat a price restricted to live times.

- [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_proof|The proof of L10427 has the carry bound of (c) for 3x+1]], with the
  same factor $\exp(4/9)$ and exponent $1/9$ in the largest earlier
  value, at a strict record of the orbit. It absorbs a record in the
  same way, from a bound on $\lambda_n^{1/4}/\theta_n$, where
  $\theta_n=x_n/\lambda_n$; that is a bound on the coefficient at all
  times by a power of $\theta_n$, not a live price.

- [[theory/g2_divergence/L4702_distinct_orbit_good_windows/_proof|The proof of L4702 has the exponent 1/9 in the number of odd states]],
  and names the exponent $2/25$ in the length for the map with
  multiplier five.

- [[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326 states the carry bound with exponent 1/9 for 3x+1]],
  for the odd states of an orbit with distinct values: after $k$ odd
  steps the carry is at most
  $\frac{10}9\exp(1/3)(3k-2)^{1/9}$. Its peak law has the form of U with
  $\delta=\frac19$: a window whose odd values are distinct and all at
  least 41, at most one of them divisible by 3, and whose carry is at
  least $r$, has peak at least $\frac{347}{10}r^9-5$.

- [[theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope/_proof|Section 2 of the proof of L9016 has the split of (a) on one lap of a positive 3x+1 cycle]].
  It takes the least coefficient between the minimum $M$ and the
  maximum $X$, bounds the state $x$ there by $x+1\le(M+1)/l$, with $l$
  the lap coefficient, and records that L9002 applied to that state
  gives $X+1\le C\bigl(\frac{M+1}l\bigr)^{A+1}$.
  [[research/spine_potential/paid_excursion/primitive_rank/supplier_forms|The page on supplier forms]]
  repeats this display. Section 3 of the proof bounds $l$ below by
  $\frac89\bigl(\frac{M+1}{X+1}\bigr)^{1/9}$ on a nontrivial cycle and
  absorbs $X$. It does so for the rank price L9005, which it charges at
  $X$. Putting that bound for $l$ into the L9002 display gives
  $X+1\le C'(M+1)^{8(A+1)/(8-A)}$ for $A<8$. So on cycles the range
  $A<8$ is implicit there, with a smaller exponent. The same section
  carries this out for
  [[theory/spine_potential/paid_excursion/L8996_calibrated_linear_source_price/_index|the open price L8996, which has source exponent 1 and a clock factor]]:
  with $C$ its constant and $p$ the period of the cycle,
  $X+1\le\bigl(\frac{27}8C\bigr)^{9/7}\exp(2/M)(M+1)^{16/7}p^{369/280}$,
  whose exponent $16/7$ is $8(A+1)/(8-A)$ at $A=1$. These arguments use
  the cycle equation, and they bound no orbit off a cycle.

- [[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 removes a clock from a uniform price]]
  with an occupation pair, a bound $cX^\beta$ on the distinct states up
  to $X$. Its proof takes a price $P(v+1)^\theta$ at the live times
  $v$ divisible by four of a start $m$. For $u$ before the first repeat
  and the first dip it bounds every state $x_j$, $j\le u$, by
  $\frac{27}8PQm(u+1)^\theta$, with the bounded carry $Q=\exp(200/3)$
  of $3x+1$. The occupation pair then bounds $u$. For multiplier five
  no pair with $\beta<1$ that serves every segment of distinct states
  is on file;
  [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_proof|the proof of L6000 notes that its method has no threshold there]].

- [[theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion/_index|L9001 (tier 0) covers every odd multiplier a >= 3, with b=1]]:
  if every time is live for a positive start, its coefficients are
  unbounded. So for $5x+1$ as for $3x+1$, a live price of any exponent
  $A$ gives every start a first time with coefficient below one: with
  every time live, the price at the start $m$ would bound all
  coefficients by $C(m+1)^A$. The card of L9002 records this for
  $3x+1$. The proof of L9001 counts distinct states. If all coefficients
  of an orbit lie in $[1,M]$, the first $H$ states lie below some
  $X=O_{a,M,m}(H)$, and $H-\lfloor\log_2X\rfloor\le C_{a,M}X^h$ with
  $h<1$ the binary entropy of $\log_a2$, which is $0.9860...$ for
  $a=5$. L9001 bounds no state after the first dip and states no
  excursion bound.

- [[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_index|L9030 bounds the first dip from a rank price at the live times of one start]].
  The price is $q^{N_j}\le C(x_j+1)$ with $q>\frac32$, where $N_j$ is
  the number of primitive factors of the prefix and
  $\lambda_j\le(\frac32)^{N_j}$. Its proof bounds the states of a
  live prefix without a repeat by $H_m=B_m[C(B_m+1)]^r$, where
  $r=\ln\frac32/\ln\frac{2q}3$ and $B_m/m$ is the carry bound of
  L6000, which does not grow with the height.
  [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/run_payments|The page on run payments uses this bound for every live state, repeated ones included]].
  Neither bounds a state after the first dip.

- Walks with prescribed $3x+1$ branches are used as controls in
  [[theory/spine_potential/paid_excursion/L9028_relaxed_unbounded_record_shadow/_index|L9028]]
  and in
  [[theory/g2_divergence/L4901_formal_tail_minimum_transfer_failures/_index|L4901]].
  The rule that takes an odd step exactly when the coefficient is below
  twice its level is the balanced block in the proof of L9028. Its
  carry stays bounded there, and its orbit is not tested against a
  price. A prescribed walk with unbounded carry is on file:
  [[theory/g1_tower/L3185_slow_formal_h1/_index|L3185 (tier 0) follows a fixed word in the coordinate x+1, and its product over the even steps diverges]].
  Its coefficient tends to infinity. So from the last minimum of the
  coefficient on, every time is live with unbounded coefficients, and
  the walk satisfies no live price.

New are clause (a) for $\delta>0$ on every orbit, a live price giving
an excursion bound when the carry is only known to be at most a power
of the height; the exact range in clause (b); and in clause (c) the
carry exponent for general odd $a$ and $b$, with common factors
removed. The carry bound for $3x+1$, the split and the absorption of
the maximum are not new.

**The search behind "new".** Run on 2026-12-24 over the ledger
`wiki/lemmas.md`, the research pages, the theory pages and the library
cards, by fixed strings: `live price`, `live-time`, `live coefficient`,
`live prefix`, `carry exponent`, `carry growth`, `carry product`,
`distinct-prefix carry`, `^(1/9)`, `exp(4/9)`, `EXC(`,
`polynomial excursion`, `last minimum`, `without L6000`,
`without L3924`, `census-free`, `prescribed branch`, `chosen branch`,
`free walk`, `greedy branch`, `balanced block`, `bounded coefficient`,
`multiplier five` and `five-map`, and by regular expressions for a live
bound beside a height or excursion bound, and for multiplier five
beside a count of distinct states. The pages that cite L9001, L9002,
L9005 or L9030 were read at the matching lines, and so were the lines
that match
`live coefficient`, `live-time`, `live prefix`, `carry exponent`,
`census-free`, `multiplier five` and `five-map` in the theory pages of
the spine potential and divergence areas. Three claims found there
derive a height bound from a price at live times: L15001 on every
orbit, and L15002 and L9030 on the live prefix before a repeat. The
proof of L9016 has such bounds on cycles, from L9002 with the lap
coefficient left in it and from L8996 with the period in it. L9001
turns a live price into a finite first dip, for every odd multiplier
with $b=1$. L15001, L15002 and L9030 use a carry factor that does not
grow with the height, and L9016 uses the cycle equation. For the live
prefix such a bound is also noted on
[[research/spine_potential/paid_excursion/consumer|the research page on the conditional maximum]].
The claims L15013 to L15038 and
[[research/consequences_of_joined_claims|the research page of statements that follow by joining claims]]
were read for prices, carries and height bounds. Of these, L15018
relates a coefficient floor to a height bound, L15017 transfers a
height bound from one progression to every start, and neither uses a
live price. A last search by `git grep` for `carry exponent`,
`live price`, `live-time price`, `price at live`,
`power of the height`, `power of the largest` and
`polynomial in the height` found nothing further on the subject.
No page read states a threshold in the carry exponent. No search of the
literature was made.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claims; no review under `docs/verification.md` is filed. Clause
(a) and the carry bounds of clause (c) use no claim. Clause (b) uses
L328 in one place, the bound on a waiting time.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) supplies the effective irrationality measure of log2(3) with exponent 14.3 and constant 360]],
for all $p$ and all $q\ge1$. It is used in Lemma 1 of the proof, which
serves (b), and in no other clause. L328 derives the measure from
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's 1987 Proposition on p. 160, the lower bound H^(-13.3) for a linear form in 1, ln 2 and ln 3]],
which the library holds with its claims checked and its proof not
verified; the L328 card also records a Lean proof of the measure that
does not use the Proposition.
[[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|L9002 (open) is the hypothesis of the 3x+1 statement in (c)]]
for $1\le A<8$: its times "before the first native shortcut-three
coefficient dip" are the live times here. Nothing here assumes that it
is true.

## How to verify

Read the [proof](_proof.md). Then run the evidence from the repository
root:

```sh
nice -n 19 uv run --no-sync python \
    wiki/theory/spine_potential/paid_excursion/L15210_live_price_gives_excursion_under_carry_exponent/evidence/main.py
```

The full run takes about half a minute of processor time and `--quick`
a few seconds, and longer at low priority on a busy machine. The
[evidence page](evidence/_index.md) says what is checked. The checks of
(b) reach finitely many phases from a small start, and the price over
all integers is open, so neither the infinite walk nor the last two
sentences of (c) are tested as such.

## Roadmap

- [ ] Review under the verification contract.
- [ ] Prove
  [[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|the open price L9002]]
  with some exponent $A<8$. Clause (c) would then bound every orbit,
  which gives
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]],
  without L6000.
- [ ] For $5x+1$, decide whether a live price of exponent
  $A\ge\frac{23}2$ gives an excursion bound. By
  [[theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion/_index|L9001]]
  a live price of any exponent already gives every start a finite first
  dip, and the same at the state reached there, and so on. What is
  missing is one bound on the whole orbit, across all its dips. By (b),
  an argument that uses only U and P and holds for every $(a,b)$-system
  cannot prove it.
  The walk in (b) takes $3x+1$ steps, so whether prescribed $5x+1$
  branches allow such a walk is not treated here.
