---
name: theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold
desc: |
  Compare the joint state, first entrances, and local first visits
  in all odd classes below the square-root exponent. Above it,
  whole runs of classes have delayed orbits. The exponent of
  the exceptional modulus count is sharp.
tags: []
sources:
  - "Corvaja and Zannier (2005), finite-place rational Subspace Theorem, page 741"
id: L16103
statement: |
  For T(2x)=x,T(2x+1)=3x+2, J_H odd departures before H,
  Z_H=(T^H,J_H), theta=log 3 binary, gamma=1-theta/2,
  assume the finite-place rational Subspace Theorem and
  the joint low-frequency, pair, and strict row inputs
  in the proof. Fix C>1, 0<delta<1, S a finite prime set
  containing 2,3. Put P=2^n, n positive integral, lambda=delta/100.
  Write R(q) for the part outside S with multiplicity. For odd
  q<=P^C the following bounds hold if R(q)<=P^(1-delta)
  and also off a common exception set of size
  O((1+Q/P^(1-delta))P^(delta/4)) per octave [Q,2Q].
  Some c>0 gives uniform O(n^(-c)) total variation between
  a uniform integer on any interval of length q 2^(n+O(n^0.85))
  and its restriction to any class mod q, observing Z_D at
  any D>=(log q+(1-lambda/2)n)/gamma, or on positive samples
  the complete first entry record in [1,P^(lambda/4)].
  Under the R bound one may use D>=(log(qR(q))+eps n/2)/gamma
  and cutoff P^(1-eps)/R(q) for fixed 0<eps<delta.
  For positive y prime to 3 count visits at H with k odd steps,
  |H-2k|<=A sqrt H and N=H-theta k=log(qP)+O(n^0.85).
  For fixed y the first-visit count in each class equals the
  unrestricted count divided by q with relative error O_y(n^(-c)).
  At moving y, under the residual clock and modulus conditions
  of (3), the strict count with offset in I and a prescribed
  binary prefix satisfies the row formula (3) below, giving
  >>w 2^N/q/sqrt H at I=(0,w), 2^(-A0 sqrt H)<=w<=1/4
  with no prefix. In particular all odd q<=2^((1/2-eta)N)
  work for fixed 0<eta<1/2. Under central prefix and count
  hypotheses (4) the lower bound is >>w 2^N/(2^j q sqrt H).
  The corresponding time-window count is (5). At X=qP the
  first-visit cost at any finite date obeys (6) with no upper
  limit on time. For fixed A>0, B>2, 0<Delta<C-1 and
  P^(1+Delta)<=Q<=P^C, the number of odd q in [Q,2Q] with
  some class having at most half its expected first-visit count
  to one for some pair as above with |N-log(qP)|<=B is
  Q P^(-1+o(1)). For every 0<u<min(1,Delta) at least
  a constant times Q/P^(1+u) moduli have the delay and
  separation (7) below, including class zero and runs of
  consecutive residues. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13806, L13897, L14150]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/_proof|_proof]]: Exclude close integer approximations to sums of two slopes.
Average count tests by independent shifts and keep rare events
on a common covering set. A negative remainder delays the
exceptional progressions.

[[theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/evidence/_index|evidence/]]: Compare forward and inverse visits, check prefix lifts,
and follow the signed remainder in a delayed class.

***

**For first visits, every odd modulus works below the
square-root exponent. Above it many moduli delay almost
all trajectories in a class beyond the central dates.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on integers, counting odd
departures before $H$ by $J_H$, and put $Z_H=(T^H,J_H)$.
Use $\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$.
Assume the finite-place rational Subspace Theorem, the pair
and low-frequency estimates in Section 1 of the
[proof](_proof.md), and for the strict formula the row
estimates in Section 7.

Take fixed $C>1$, $0<\delta<1$, a **fixed finite** set
$S$ of primes containing two and three, positive integers
$n\to\infty$, $P=2^n$, and $\lambda=\delta/100$. Write
$R(q)$ for the factor of $q$ supported outside $S$ with
multiplicities. For odd $1\le q\le P^C$ the estimates
(1)–(3) and (6) hold if $R(q)\le P^{1-\delta}$.
They also hold outside a single exceptional set of odd
moduli depending only on $n,C,\delta,S$, with
$$
 O\left((1+Q/P^{1-\delta})P^{\delta/4}\right)
 \quad\text{members in each }[Q,2Q],\quad Q\ge1.
$$
All exponents $c>0$ can be decreased. Bounds are uniform
in classes, shifts, and the indicated variable parameters
for fixed constants, including constants in range conditions.

**State and entrance.** Compare the uniform integer in
any interval of length $q2^{n+O(n^{0.85})}$ to the uniform
integer there in any prescribed class modulo $q$. At any
integer $D$ with $\gamma D\ge\log q+(1-\lambda/2)n$,
$$
 d_{\rm TV}(\mathcal L_{\rm class}(Z_D),\mathcal L(Z_D))
      \ll n^{-c}.                                             \tag{1}
$$
For positive samples this holds also for the first entry
into $[1,P^{\lambda/4}]$, including date, site, odd count,
the subsequent path, and a separate absence symbol. On
$(qP,2qP]$ the component law in each such class converges
in total variation to the natural component law. Two paths
belong to one component when they meet at possibly different
dates. Under the factor bound, for fixed $0<\epsilon<\delta$
one may use $\gamma D\ge\log(qR(q))+\epsilon n/2$ and
entry cutoff $P^{1-\epsilon}/R(q)$.

**First visits.** Henceforth starts and targets are positive
and $3\nmid y$. Write $F_{H,k}(y)$ for the set first visiting
$y$ at $H$ with $J_H=k$. Either clock may start at zero.
For fixed $y,A>0$, integer $H,k$ with $|2k-H|\le A\sqrt H$
and $N=H-\theta k=\log(qP)+O(n^{0.85})$,
$$
 \#\{x\in F_{H,k}(y):x\equiv a\bmod q\}
  =\frac{\# F_{H,k}(y)}q\left(1+O_y(n^{-c})\right).           \tag{2}
$$

**Strict visits.** At possibly varying $y$ a visit of
length $l$ is strict if $T^{l-b}x>2^{b/16}y$ for $1\le b\le l$.
Its offset is $U_l=y-3^{J_l}2^{-l}x$. For each count $h$
let $D_l^I(h;y)$ count strict visits with $J_l=h$, $U_l\in I$,
giving each start weight $3^h2^{-l}$. Put
$B_y(I)=\lim_{l\to\infty}\sum_h D_l^I(h;y)$,
$p_l(h)=2^{-l}\binom lh$ with zero extension.

In class $a\bmod 2^j q$, $0\le j\le H$, count strict visits at
time $H$ with $J_H=k$, $U_H\in I$ by $\mathcal N(I)$.
For a positive representative put $i=J_j(a)$,
$L=H-j$, $r=k-i$, $M=3^i q$, $V=L-\theta r$.
Suppose $M\le P^C$, $|2r-L|\le A\sqrt L$, and
$V=\log(MP)+O(n^{0.85})$. Take an interval $I$ with
either endpoint convention and width
$2^{-A_0\sqrt L}\le w\le A_0$, $A_0\ge1$ fixed. Set
$m=\lceil24(L^{1/4}+\max(0,\log(1/w)))\rceil$. Then
$$
 \frac{M}{2^V}\mathcal N(I)
  =\sum_{h=0}^m D_m^I(h;y)p_{L-m}(r-h)
    +O((B_y(I)+w)L^{-1/2-c}).                                \tag{3}
$$
For $I=(0,w)$, $w\le1/4$, the sum is comparable to
$B_y(I)/\sqrt L\gg w/\sqrt L$. If also
$\log(1/w)=o(\sqrt L)$ it is asymptotic to $B_y(I)p_L(r)$.

In particular take $N=H-\theta k$ and $K=N-\log(2^j q)$.
For fixed $A,A_0,\epsilon,\delta>0$, $0<\epsilon,\delta<1$,
as $H\to\infty$ we have the following implication.
$$
 \begin{gathered}
 |2k-H|,\ |2J_j(a)-j|\le A\sqrt H,\quad K\ge\epsilon N,\quad
 \log R(q)\le(1-\delta)K,\quad 2^{-A_0\sqrt H}\le w\le1/4,\\
 \Longrightarrow\quad \mathcal N((0,w))\gg w\,2^K/\sqrt H .                        \tag{4}
 \end{gathered}
$$
For $j=0$ all odd $q\le2^{(1/2-\eta)N}$ work in (2)
and (4) at any fixed $0<\eta<1/2$. For $X/y\to\infty$,
$W=\log(X/y)$, $0<\alpha<1$ and $u_1<u_2$ fixed, every
class of every odd $q\le(X/y)^{1/2-\eta}$ contains
$$
 \gg (X/y)/q\ \text{starts in }(\alpha X,X]
 \text{ visiting }y\text{ strictly at }
 u_1\sqrt W<H-W/\gamma<u_2\sqrt W .                           \tag{5}
$$

**Unrestricted dates.** For a uniform integer through $qP$
and its restriction to any one class modulo $q$, take fixed
$y$ and fixed coprime nonnegative integers $a_0,b_0$.
On a first visit at $(H,k)$ put $M_y=a_0(H-k)+b_0k$,
$D_y=x/(y2^{H-\theta k})$, using infinite cost on absence.
For every finite integer $m$ and every test $U$ on $[0,1]$
with supremum plus variation at most one,
$$
 \left|(\mathbb E_{\rm class}-\mathbb E)
      \mathbf1_{\{M_y=m\}} U(D_y)\right|\ll_y n^{-1/2-c},     \tag{6}
$$
with zero integrand on absence. The unweighted cost laws
are within $O_y(n^{-c})$ in total variation.

**Failure above the threshold.** Fix $0<\Delta<C-1$,
$A>0$, $B>2$, $P^{1+\Delta}\le Q\le P^C$. There are
$Q P^{-1+o(1)}$ odd $q\in[Q,2Q]$ with some class having
at most half the unrestricted count divided by $q$ in (2)
at $y=1$ and some pair with $|2k-H|\le A\sqrt H$,
$|N-\log(qP)|\le B$. For every fixed
$0<u<\min(1,\Delta)$, at least a constant times
$Q/P^{1+u}$ odd moduli there have the following properties
with some constants $d,\rho>0$. Put $t=\lfloor(1+u/2)n\rfloor$.
In each class
$$
 2^t v+w,\qquad 0\le v<\lfloor q/2^t\rfloor,\quad
 0\le w\le P^\gamma,\qquad v,w\text{ integers},
$$
all but $O(P^{1-\rho})$ starts in $(qP,2qP]$ have
$$
 T^i x\ge P^d\quad(0\le i\le\log(qP)/\gamma+dn).               \tag{7}
$$
At $p=\lfloor(\log(qP)-dn/4)/\gamma\rfloor$ the endpoint
laws there in the class and on the whole interval are at
total variation distance at least $1-O(P^{-\rho})$.
Each displayed class has vanishing relative share in (2)
at target one simultaneously for every such pair. The
exceptional starts may depend on the class. In particular
for every $1/2<\beta<1$ one can find a fixed $\eta'>0$
and $\gg P^{\eta'}$ such moduli with $q\le(qP)^\beta$.

## What it says

The comparison includes the case of arbitrarily many prime
factors outside a prescribed finite set. Its error for a rare
visit is measured on the scale of the visit count itself.
In (6) the date can be arbitrarily far from the central window.

## What it does not give

The exponent $1/2$ itself is left open as a universal bound.
The threshold constants are ineffective. The comparison of
component laws does not determine whether more than one
positive component exists.

## What was on file and what is new

The comparison covers the ledger and related progression,
clock, and first-site claims. L13794 and L14134 impose fixed
prime support for their large odd moduli. L15535 also requires
it for simultaneous visits. L15466 includes a sieve at small
moduli. L15803 separates first-site laws with a growing cutoff.
Here the exceptional count already concerns one fixed target
and central pairs, and the strict comparison permits a forced
prefix and small offsets. No outside priority is claimed.

## Standing

The statement and methods come from working notes on strict
visits and progressions. The card author (GPT-6) derived
the proof below, using two frequencies at a time, with one
argument for ordinary visits at all relevant dates. A separate
GPT-6 reader examined a preliminary supply and delay argument
independently of its writer and this card. That reading does
not cover the two-frequency proof. The following estimates
are used as inputs.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is used with fixed rational forms in Section 2 and in the
low-frequency input. Its statement on page 741 of Corvaja
and Zannier was checked for the library, which imports the
proof. The paper inputs are stated with their locations
in Sections 1 and 7.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
controls an initial residue in the unrestricted rows.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the sum of reciprocals before first arrival.
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
gives the natural component law.

## How to verify

In the [proof](_proof.md) check the coprime denominator
estimate, the two different shift sizes, the weighted union
over possible counts, and the sign preserved in (7).
The [finite checks](evidence/_index.md) test the binary
and ternary lifts and the delay identities.

## Roadmap

The exact boundary, and a classification of which individual
moduli have a loss above it, remain open.
