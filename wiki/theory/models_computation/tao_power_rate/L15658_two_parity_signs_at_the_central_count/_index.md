---
name: theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count
desc: |
  Condition on exactly half odd departures. Weight each start
  by its reciprocal and both the initial and next parity signs.
  At square root scale one endpoint test measures all misses
  of one. An input window measures just escape. The limits
  are not shown to vanish.
tags: []
sources: []
id: L15658
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2. Let J_H(x)
  count odd departures before H. Write d_1 for the natural
  density reaching one, d_E for the density never repeating.
  Set theta=log_2 3, gamma=1-theta/2, c=gamma ln 2, B=2^(gamma H),
  eta=1-h_2(1/theta) for binary entropy h_2 in bits. For even
  H tending to infinity put L_H(x)=(-1)^(x+T^H x+1)/x when
  J_H(x)=H/2 and zero otherwise. Use x<=B 2^(v_H) with
  v_H/sqrt(H) tending to positive infinity, or omit this upper
  cutoff and sum in increasing x. For each lower test below,
  sqrt(H) times the sum of L_H(x) has limit sqrt(2/pi) c times
  the indicated density. For T^H x>=3 use 1-d_1. For T^H x>=Y_H
  with Y_H tending to infinity and Y_H^(1-eta)=o(sqrt(H)) use d_E.
  For x>=A_H B with A_H>0, A_H^(1-eta)=o(sqrt(H)) and
  max(0,log_2(1/A_H))=o(sqrt(H)) use d_E. The signed tail
  above the stated upper cutoff is o(H^(-1/2)) in each test.
  For H=2m, P=4^m take a uniform m-subset 0<=i_1<...<i_m<H.
  Put b=sum_(a=1..m) 2^(i_a)3^(m-a), u=(-3^(-m)b mod P)
  in 1,...,P-1, y=(3^m u+b)/P and W=(-1)^(u+y+1)P/u.
  The expectations of W times the respective test indicators
  with x=u and endpoint y tend to c times the same densities,
  with or without the additional upper cutoff. In particular
  the window sqrt(m)(4/3)^m<=u<=(4/3)^m 2^(v_H) gives c d_E.
  The first limiting density vanishes iff all starts reach one.
  The other two vanish iff none escapes.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13778, L13814, L14150]
created: 2026-12-26T23:15:19Z
updated: 2026-12-26T23:15:19Z
---

# theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/_proof|_proof]]: Take a signed binomial difference before a tilted minimum.
At small minima the next sign telescopes a normal density.
At large minima it alternates along a progression even
with both input cutoffs.

[[theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/evidence/_index|evidence/]]: Exact comparisons of balanced words, the cut before the
endpoint, and signed strict rows with and without a mark.
Consecutive members of the same progression have opposite
next signs.

***

**On one balanced row, two parity signs distinguish all starts
missing one from the starts with no repeated site.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Let $J_H(x)$ count odd sites at dates $0,\ldots,H-1$.
Write $d_1$ for the natural density reaching one and $d_E$
for the natural density never repeating a site. Set
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad c=\gamma\ln2,
 \quad B=2^{\gamma H},\quad \eta=1-h_2(1/\theta),
$$
where $h_2$ is binary entropy in bits. Take positive even
$H\to\infty$. For real $v_H$ with $v_H/\sqrt H\to+\infty$
put $U=B2^{v_H}$. One may also take $U=\infty$, summing
in order of increasing $x$. Put
$$
    L_H(x)=\frac{(-1)^{x+T^H x+1}}x [J_H(x)=H/2].
$$
Brackets denote indicators. For the tests below,
$$
          \sqrt H\sum_{x\le U} L_H(x)[\text{test}]
                     \ \longrightarrow\ \sqrt{2/\pi}\,c D .
$$

| Test | Conditions | $D$ |
| --- | --- | --- |
| $T^H x\ge3$ | None | $1-d_1$ |
| $T^H x\ge Y_H$ | $Y_H\to\infty$, $Y_H^{1-\eta}=o(\sqrt H)$ | $d_E$ |
| $x\ge A_H B$ | $A_H>0$, $A_H^{1-\eta}=o(\sqrt H)$, $\max(0,\log_2(1/A_H))=o(\sqrt H)$ | $d_E$ |

For finite $U$ the signed sum with the same test on $x>U$
is $o(H^{-1/2})$.

**A finite formula.** For $H=2m$ let $P=4^m$ and choose
$0\le i_1<\cdots<i_m<H$ uniformly from the $m$-subsets.
Use the least nonnegative residue for $u$ in
$$
 \begin{aligned}
    b&=\sum_{a=1}^m2^{i_a}3^{m-a},&
    u&=(-3^{-m}b\bmod P),\\
    y&=(3^m u+b)/P,& W&=(-1)^{u+y+1}P/u.
 \end{aligned}
$$
Here $1\le u<P$. With $x=u$ and $T^H x=y$ the expectation
of $W$ times each test indicator tends to $cD$. One may
also impose $u\le U$. In particular
$$
 \mathbb E\left(W\left[\sqrt m(4/3)^m\le u\le
                            (4/3)^m2^{v_H}\right]\right)
                 \longrightarrow c d_E .
$$
The first $D$ vanishes exactly when every positive start
reaches one. The other two vanish exactly when there is
no escape.

## What it says

The first factor $(-1)^x$ is positive at an even start.
The second is positive at an odd site at date $H$, just
after the count ends. At this resolution removing sites
one and two retains every component missing one. Moving
the endpoint threshold to infinity removes the extra cycles.
A cutoff on the input alone does this too, even without a
bound on the number of cycles. Subtracting the last limit
from the first isolates entry into the extra cycles.

## What it does not give

The proof leaves these densities undetermined. The
localization is for the signed sum. It gives no corresponding
small bound for the sum of absolute values.

## What was on file and what is new

[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
uses the next parity near odd counts $H\log_3 2$ and $3H/5$.
[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_index|L14206]]
and [[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_index|L14363]]
use the last two departures inside the balanced count,
including a split at $(4/3)^m$ in L14363. The latter proof
also sums a Gaussian difference along a path.
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]]
uses the endpoint sign with no count restriction.

[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|L15526]]
uses the next parity on the balanced row with a moving lower
cutoff. With its notation, adding the initial sign to the
sum for $X<x\le2^H$ gives exactly
$$
             S(H-1,H/2,X/2)-S(H,H/2,X)
$$
by halving the even starts. In the common range of cutoffs
the error $o(1)$ there does not evaluate this difference
at scale $H^{-1/2}$. Here the initial sign yields a
difference of binomial masses and the next sign alternates
on the progressions that arise at large minima.

**The search behind "new".** On 2026-12-26 a targeted search
of the ledger, related theory and research pages, and library
cards used balanced row, next parity, initial parity, first
and last parity bits, signed balanced row, central count,
$J_H(x)=H/2$, $J_n(x)=n/2$, $J_{2N}-J_{2N-2}$, and
$(4/3)^N$. The comparison is with these results on file.
No outside literature search was made.

## Standing

Proved, tier 0. The working proof and this card have the
same author, Codex (GPT-6). The author derived the two
signed limits and localization, including the marked duration
comparison and its normalization. A separate Codex (GPT-6)
reader independent of the author read the working argument
and Sections 1–6 of the proof, including the cutoff errors
and progression cancellation. The cited digit, packing,
minimum, and occupation estimates are taken as inputs.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
supplies the digit recursion in Step 1 of its proof for
one extra trit.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
gives strict prefix packing and the split used for the
duration comparison in Sections 1–3 of its proof.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the law of the minimum at tilt $1/128$, its support,
and the densities of invariant sets.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds visits to a bounded interval and the reciprocal sum
on a path without repeats. Only its elementary estimates
are used. All four inputs are at tier 0.

## How to verify

In the [proof](_proof.md) check that the free gaps mix an
extra trit while retaining the exact duration. Check the
factor two from initial halvings in (7), the location of
the last allowed departure in (9), and the alternating
progression in Section 4. In (18) the difference of the
normal density uses the parity at the next site.
The [[theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/evidence/_index|finite checks]]
compare the cut, the marked convolution, and the residue
and sign formulas.

## Roadmap

The limit formulas are proved. To exclude escape by the
input test it suffices to show the finite expectation tends
to zero along a subsequence. The endpoint test at three
would also exclude any extra cycle.
