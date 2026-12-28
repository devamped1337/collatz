---
name: theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits
desc: |
  The sign of the odd excess in one first-visit window
  detects the total density of escaping components.
  Under prime estimates two specified binary classes
  give opposite limits. A ternary restriction needs a
  further comparison. Vanishing remains open.
tags: []
sources:
  - "Corvaja and Zannier (2005), rational Subspace Theorem on page 741"
id: L15856
statement: |
  Take positive T(2x)=x, T(2x+1)=3x+2, J_h counting odd
  departures before h, D_h=2J_h-h, log binary, g=1-(log 3)/2.
  Write e for the natural density of nonrepeating orbits,
  phi for the standard normal density and Psi(w) for the
  integral from 0 to 1 of phi(u-w)-phi(u+w). For positive
  integer s put H=s^2, v=floor(g H). Process x=1,...,H.
  Take y=T^t x at the first t<=H with D_t(x)=s, if any.
  Reject y if any smaller start visits y by H or its octave
  [2^b,2^(b+1)) already has b+1 selected sites. Form lists
  A and B separately, B also requiring distinct sites
  from x through t. For x<=2^(v+1) take the first visit
  to the list, including time zero. At y with date h and
  count j score sgn(D_h) if |D_h|<=s and
  2^v 3^j<=2^h y<2^(v+1) 3^j, zero otherwise or on a miss.
  For either list the sum with weight 1/x tends to
  ln(2) Psi(1) e. So does the prime sum with weight ln(p)/p
  assuming L15400 (1) at some fixed 0<=alpha<1.
  For B restrict to a unit a mod q=2^d 3^l with integers
  d>=1,l>=0, d+l<=Cs for any fixed C. Put z=D_d(a)/s
  using a positive representative. The sum with weight q/x
  is ln(2) Psi(1+z) e+o(1) uniformly. So is the prime sum
  with weight phi_Euler(q) ln(p)/p under the following
  premises. At l=0 assume the finite-place rational
  Subspace Theorem and L15402 (D). At l>0 assume the count
  and entrance comparison (3) below on each fixed octave.
  Separately at positive even N, 1<=y<=R=2^ceil(sqrt N),
  sum (-1)^x/x at T^N x=y, J_N=N/2. Use all visits if y>=3
  or first visits to any set in [1,R] containing y.
  Restricting to any class of odd modulus m<=2^(eta N)
  and multiplying by m costs O(N^-3) uniformly for some
  absolute eta>0, also for units with factor m/phi_Euler(m).
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13897, L14133, L14150, L14199, L15400, L15402]
created: 2026-12-27T02:27:52Z
updated: 2026-12-27T02:27:52Z
---

# theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/_proof|_proof]]: Sum the local first-visit law over one date for each
odd count. Prescribing the first bits translates the
window. The odd modulus disappears after a short delay.
A first entrance and the starting interval then suffice
for the two prime comparisons.

[[theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/evidence/_index|evidence/]]: Test the first-visit score by stopping and restarting
at a small site. Compare the exact affine step, scale
window, reciprocal weight, and two special prefixes.

***

**One signed sum over a finite list of first visits measures
the density of escape. Under two arithmetic inputs the test
on primes has opposite limits in two explicit binary classes.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Let
$J_h(x)$ count odd departures before date $h$ and put
$D_h(x)=2J_h(x)-h$. Include visits at date zero and use
$\operatorname{sgn}(0)=0$. Write $\log=\log_2$ and set
$$
 \theta=\log 3,\qquad \gamma=1-\theta/2,\qquad
 \phi(u)=e^{-u^2/2}/\sqrt{2\pi},\qquad
 \Psi(w)=\int_0^1\big(\phi(u-w)-\phi(u+w)\big)\,du.
$$
Let $e$ be the natural density of starts whose orbits
never repeat. These are exactly the orbits tending to infinity.

For positive integers $s\to\infty$ set $H=s^2$ and
$v=\lfloor\gamma H\rfloor$. Build two lists $A,B$ separately.
For each list process $x=1,\ldots,H$ in order. Take the site
$y=T^t x$ at the first $t\le H$ with $D_t(x)=s$, skipping
$x$ if none. Add $y$ if the following tests hold.

- No smaller positive start reaches $y$ by date $H$.
  Use all smaller starts, even those that added nothing.
- For the integer $b$ with $2^b\le y<2^{b+1}$ there are
  fewer than $b+1$ earlier selections in that interval.
- For $B$ also require $x,Tx,\ldots,T^t x$ pairwise distinct.

Given the list $L$, let $W_L(x)$ be zero on a miss.
At the first visit to $L$, with site $y$, date $h$, and
count $j=J_h(x)$, put
$$
 W_L(x)=\operatorname{sgn}(2j-h)
   [\,|2j-h|\le s,\quad 2^v3^j\le2^h y<2^{v+1}3^j\,].
$$
Only $h<(v+1+\theta s/2)/\gamma$ need be tested.

All sums below use positive starts through $2^{v+1}$ and
$p$ runs over primes. For $L=A,B$,
$$
 \sum_x\frac{W_L(x)}x\longrightarrow(\ln 2)\Psi(1)e,\qquad
 \sum_p\frac{\ln p}{p}W_L(p)\longrightarrow(\ln 2)\Psi(1)e.      \tag{1}
$$
Only the second limit assumes the short-interval prime
estimate [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400 (1)]]
for some fixed $0\le\alpha<1$.

For fixed $C>0$ take integers $d\ge1$, $\ell\ge0$ with
$d+\ell\le Cs$. Let $a$ be a unit modulo $q=2^d3^\ell$.
Use any positive representative to put $z=D_d(a)/s$.
Write $\varphi$ for Euler's totient. Uniformly,
$$
 \begin{aligned}
  \sum_{x\equiv a\bmod q}\frac qx W_B(x)
       &=(\ln 2)\Psi(1+z)e+o(1),\\
  \sum_{p\equiv a\bmod q}\frac{\varphi(q)\ln p}{p}W_B(p)
       &=(\ln 2)\Psi(1+z)e+o(1).                              \tag{2}
 \end{aligned}
$$
The prime line for $\ell=0$ assumes the finite-place
rational Subspace Theorem and the dyadic Mangoldt estimate
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402 (D)]].

For $\ell>0$ the prime line instead assumes the following
two estimates for each fixed integer $r\ge0$ at $X=2^{v-r}$.
Let $P,I$ sample uniformly among primes and integers,
respectively, in $(X,2X]$ congruent to $a\bmod q$. Record
the label of the starting interval in $s$ equal parts of
$(X,2X]$ and the first entrance date, site, and count in
$[1,2^s]$, using a miss symbol. Write $Z$ for this record.
Assume uniformly in the classes and exponents above that
$$
 \#\{X<p\le2X:p\equiv a\bmod q\}\sim\frac X{\varphi(q)\ln X},
 \qquad
 \|\mathcal L_P(Z)-\mathcal L_I(Z)\|_{\rm TV}=o(1).             \tag{3}
$$

**Odd moduli at a single date.** Separately take even
$N\to\infty$ and $R=2^{\lceil\sqrt N\rceil}$. For
$1\le y\le R$ let $S(y)$ sum $(-1)^x/x$ on positive $x$
with $T^N x=y$ and $J_N(x)=N/2$. Take either all such
visits for $y\ge3$, or first visits to any prescribed
subset of $[1,R]$ containing $y$. There is an absolute
$\eta>0$ such that for odd $m\le 2^{\eta N}$, any class
$a\bmod m$, and the same visit rule,
$$
 m\sum_{x\equiv a\bmod m}^{\rm visits}\frac{(-1)^x}{x}
                  = S(y)+O(N^{-3})                             \tag{4}
$$
uniformly. For the union of unit classes use $m/\varphi(m)$
instead of $m$. No prime input enters (4).

## What it says

For $d=2s+2$, $\ell=0$, the classes $1$ and $-3^{-1}$
give $z=0$ and $z=-2$, respectively. Their limiting sums
in (2) are opposite. Both are nonzero exactly when some
orbit escapes, under the stated inputs for the prime sums.

In (4) every positive maximum changes by $O(N^{-3})$,
including after imposing a no-return condition on $y$.
On any list of at most $N$ targets each sequence norm
of the first-visit sums changes by $O(N^{-2})$. Thus
the comparison preserves their limits even after scaling
by $N$.

## What it does not give

The test leaves $e$ undetermined. A prime comparison on
the full interval need not hold inside a rare class. A
power of three in the slope of an observed row does not
supply (3) for the prime itself.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]]
controls two exact counts after centering at a first visitor.
[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_index|L15490 (5)]]
compares conditional prime records under a separate collection
of arithmetic hypotheses and applies them to visits to five.
Here a whole window has a bounded score, and the selected
targets give the precise change of the signed limit under
a prescribed binary prefix.

**The search behind "new".** On 2026-12-27 the ledger,
related theory, research pages, and companion claims were
searched for prime starts, moving targets, signed first
visits, odd classes, and octave sums. This is a comparison
within the corpus. No outside search was made.

## Standing

Proved at tier 0 with the stated prime hypotheses. The
statement and method come from working notes on moving
targets. The card author (GPT-6) derived the proof below,
using the least first visitor and the minimum through entry
for the uniform estimates. The underlying comparison theorems
were read as inputs. No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the component law and its exhaustion by tilted minima.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive density to each component.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds products on distinct segments by its elementary estimate.
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (2)–(3)]]
gives the joint first-visit law and the uniform minimum tail.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
removes the odd modulus. [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400 (2)]]
provides the prime transfer in (1).
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402 (1)]]
provides it in (2) at $\ell=0$. Only this last comparison
uses the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]],
in fixed dimensions at infinity, two, and three. The library
has checked its statement and imports its proof.

## How to verify

In the [proof](_proof.md) check the order of summation of
the local errors, the rejection of repeated paths, and the
sign of the prefix shift. The [[theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/evidence/_index|finite checks]]
test the window, continuation, and change of progression.

## Roadmap

Cancellation on one subsequence in (1) would exclude escape.
Neither that cancellation nor the mixed prime comparison
(3) is proved here.
