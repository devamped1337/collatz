---
name: theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four
desc: |
  Offsets visiting a fixed cycle yield a Gaussian average of
  labels along powers of three, uniformly in the exponent of
  four. The local counts retain a periodic factor. The meeting
  site can depend on the offset.
tags: []
sources: []
id: L15850
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers, J_t
  the odd count before t. Fix a positive cycle of period P,
  odd count R, site y and basin density d_C. Write rho=R/P,
  theta=log_2 3, gamma=1-theta/2, beta=1-theta rho>0,
  Delta=P beta, phi and Phi the standard normal density and
  distribution function. As real S tends to infinity put
  u=log_2 S, v=log_2(S/y), B=floor((log_2 u)/2). Uniformly
  in integers j>=1, positive odd n and for nonnegative
  integer L=o(sqrt(log u)), take W of integers 1<=s<=S
  first visiting y at t<=2j. Write k=J_(2j)(s), X=3^k n,
  X_b=T^(2j)(4^j 3^b n+s). Except for o(S) members of W,
  (T^B X_b,b+J_B(X_b))=(T^B X,J_B(X)) simultaneously for
  integers 0<=b<=L. Set m=2 rho j+(1/2-rho)u/gamma,
  sigma=beta sqrt(u)/(2 gamma^(3/2)), K=(2j-u)/theta.
  For 0<=a<P integral put D_a=R floor((2j-a)/P)
  +J_((2j-a) mod P)(y), F(z)=sum_(i in Z) G(Delta i+z),
  G=q*nu with q(z)=(ln 2)2^z 1_(z<=0) and nu the limiting
  law of -log_2(s 3^(J_t(s))/(2^t y)) among visitors
  through S without deadline. The count in W at (t mod P,k)
  =(a,k), divided by S, equals d_C beta 1_(k<=K)
  phi((k-m)/sigma) F(a-theta(k-D_a)-v)/sigma up to errors
  whose sum of absolute values over a and k in Z (a in
  [0,P)) tends to zero. For any invariant indicator f put
  g_k=f(3^k n) for k>=0 and zero otherwise. Uniformly for
  0<=b<=L and such f, S^(-1) sum_(s in W) f(4^j 3^b n+s)
  equals d_C sum_(k in Z,k<=K) phi((k-m)/sigma) g_k/sigma
  +o(1). Also #W/S=d_C Phi((K-m)/sigma)+o(1).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14158, L15067, L15456]
created: 2026-12-27T02:24:20Z
updated: 2026-12-27T02:24:20Z
---

# theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/_proof|_proof]]: Project the two first-visit clocks onto the final odd count.
Transfer agreement on fair bits to consecutive powers. Slow
variation of invariant labels permits averaging the phase.

[[theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/evidence/_index|evidence/]]: Compare first visits with the final count and test the phase
and cutoff identities on periodic words.

***

**At every exponent of four, only $o(S)$ offsets through $S$
both reach a fixed cycle site by the deadline and fail to
agree with $3^k n$, where $k$ is their odd count.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on the positive integers. Let
$J_t$ count odd departures before date $t$. Fix a positive
cycle $C$ of least period $P$ and odd count $R$, and a site
$y\in C$. Its basin has natural density $d_C>0$. Put
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 \rho=R/P,\quad \beta=1-\theta\rho>0,\quad \Delta=P\beta .
$$
Let $\varphi,\Phi$ denote the standard normal density and
distribution function. For real $S\to\infty$ set
$$
 u=\log_2 S,\quad v=\log_2(S/y),\quad
 B=\lfloor(\log_2 u)/2\rfloor .
$$
Take any nonnegative integers $L=o(\sqrt{\log u})$. All
errors below are uniform in the positive integer $j$ and the
positive odd integer $n$. Let $t=t(s)$ be the first visit
date to $y$, allowing date zero and setting $t=\infty$ for
a miss. Use
$$
 W=\{1\le s\le S:t(s)\le2j\},\quad k=J_{2j}(s),\quad
 X=3^k n,\quad X_b=T^{2j}(4^j3^b n+s)
$$
with $s,b$ integral.

**Meeting.** Except for $o(S)$ offsets in $W$,
$$
 (T^B X_b,b+J_B(X_b))=(T^B X,J_B(X))
             \quad\text{simultaneously for }0\le b\le L .      \tag{1}
$$
The common initial count $k$ is suppressed on both sides.

**Local counts.** Define
$$
 m=2\rho j+(1/2-\rho)u/\gamma,\quad
 \sigma=\frac{\beta\sqrt u}{2\gamma^{3/2}},\quad
 K=\frac{2j-u}{\theta},\quad
 w(k)=\frac1\sigma\varphi\left(\frac{k-m}{\sigma}\right).
$$
Among all visitors $s\le S$ without the deadline, let $\nu$
be the limiting probability law of
$-\log_2(s3^{J_t(s)}/(2^t y))$. Write
$$
 q(z)=(\ln2)2^z\mathbf1_{z\le0},\quad
 G(z)=\int q(z-b)\,d\nu(b),\quad
 F(z)=\sum_{i\in\mathbb Z}G(\Delta i+z).
$$
For integers $0\le a<P$ put
$$
 D_a=R\lfloor(2j-a)/P\rfloor+J_{(2j-a)\bmod P}(y).
$$
Use the least nonnegative remainder, even if $a>2j$.
For $k\in\mathbb Z$ write $p(a,k)$ for the number of $s\in W$
with $t\bmod P=a$ and $J_{2j}(s)=k$, divided by $S$. Then
$$
 \sum_{a=0}^{P-1}\sum_{k\in\mathbb Z}
 \left|p(a,k)-d_C\beta\,\mathbf1_{k\le K}w(k)
            F(a-\theta(k-D_a)-v)\right|\longrightarrow0 .     \tag{2}
$$

**Invariant labels.** Let $f$ be any indicator with
$f(Tx)=f(x)$. Set $g_k=f(3^k n)$ for $k\ge0$ and $g_k=0$
for $k<0$. Uniformly in $f$ and $0\le b\le L$,
$$
 \begin{aligned}
 \frac1S\sum_{s\in W} f(4^j3^b n+s)
     &=d_C\sum_{k\le K}w(k)g_k+o(1),\\
 \frac{\# W}{S}&=d_C\,\Phi\left(\frac{K-m}{\sigma}\right)+o(1).
 \end{aligned}                                                \tag{3}
$$

## What it says

The cutoff is independent of the cycle. Since
$K-m=(\beta/\theta)(2j-u/\gamma)$, so is its standardized
position. For the cycle through one take $y=1$. Then $m=j$,
$\sigma=\sqrt{u/(4\gamma)}$, and writing $k=j+h$ gives
$$
 \frac1S\sum_{s\in W} f(4^j3^b n+s)
 =d_C\sum_{h\le(2\gamma j-u)/\theta}
         \frac{\varphi(h/\sigma)}{\sigma}g_{j+h}+o(1).           \tag{4}
$$

## What it does not give

All errors use the full sample as denominator. They need
not be small relative to a rare early visit. For $j=1$,
$y=1$, $L=0$, and $S\ge4$ the visit set is $\{1,2,4\}$.
For large $S$ choose positive odd $n$ with
$3n\equiv-1\bmod 2^B$. At $s=1$, $X=3n$ has $B$ odd
departures and $X_0=3n+1$ has none through these $B$
steps, so (1) fails for at least a third of $W$.

The reference $X$ can differ between offsets. The phase in (2)
is removed in (3) using invariance. No unmodulated local approximation
for arbitrary tests of $k$ is asserted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/_index|L15662]]
samples the exponent and asks to meet one prescribed ray
site. Here $j$ is arbitrary, and (1) uses a separate site
per offset. The joint clock law in L15067 and the residue
estimates in
[[theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues/_index|L15068]]
and
[[theory/models_computation/tao_power_rate/L15070_resonance_in_the_arrival_profile/_index|L15070]]
concern arrival clocks. Here the final count includes the
cycle steps after arrival. The label average retains a cutoff
and loses a periodic factor.

**The search behind "new".** On 2026-12-27 the ledger,
relevant theory pages, research, library cards, and related
pending results were searched for fixed rays, $3^j n$,
$4^j n$, and clock laws. This is a comparison with the
indicated results. No outside literature search was made.

## Standing

Proved at tier 0. The statement and the use of slow variation
along powers come from a working argument on fixed rays.
The card's author (GPT-6) read that argument and derived
the proof below using first visits to $y$ and both clocks.
The input statements are used at tier 0 without deriving their
proofs. No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the visit density, the atomless correction law, and a
positive lower bound for all corrections at fixed $y$.
[[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]]
gives the joint approximation with summed absolute errors,
conditional on visiting the singleton.
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456 (1)]]
bounds the chance of failure to agree for a family on fair
low bits. Its first moment suffices.

## How to verify

In the [proof](_proof.md), check the sign of the phase
and the cutoff at $t=2j$. Check the normalization by $S$
before averaging over the $P$ phases. The
[[theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/evidence/_index|finite checks]]
compare the count transformation with actual first visits
and test the algebra away from the cycle of one.

## Roadmap

The local law, agreement estimate, and invariant averages
are proved. The discrepancies at fixed centers are treated in
[[theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/_index|L15851]].
