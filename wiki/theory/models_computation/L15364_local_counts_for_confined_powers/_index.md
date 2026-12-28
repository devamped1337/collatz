---
name: theory/models_computation/L15364_local_counts_for_confined_powers
desc: |
  Strict Mahler lifts have the period density with small relative
  error on long odd-step progressions. For these and binary 9/8
  lifts, the largest count at any growing sublinear digit loss
  is within a subexponential factor in that loss of the mean.
  This allows individual infinite followers.
tags: []
sources: []
id: L15364
statement: |
  Take (p,q,s)=(3,2,-1) or (9,8,1). For N>=1 let A_N consist
  of binary words d_0,...,d_(N-1), unrestricted for q=8. For
  q=2 require y_i=(2/3)(d_i+y_(i+1))<1 for 0<=i<N, y_N=0.
  Keep integer M_0 admitting integer iterates
  q M_(i+1)=p M_i-s d_i for 0<=i<N for some word in A_N.
  Let B_N(I) count these in an H-term integer progression I
  of odd step. Let W=N exp(-100000 sqrt(ln N)). For some
  absolute c>0, as N tends to infinity, uniformly for
  q^N exp(-W)<=H<=q^N and all such I,
  B_N(I)=H |A_N| q^(-N) (1+O(exp(-c (ln N)^2))).
  For any integer n=n(N) tending to infinity with n=o(N)
  and H=q^(N-n), the maximum over translates for each fixed
  step is |A_N| q^(-n) exp(o(n)), uniformly in the odd step.
  Let mu_N be uniform on the kept residues modulo q^N divided
  by q^N. For real Z=Z(N) tending to infinity with Z=o(N),
  sum the absolute Fourier coefficients of mu_N over v+ut
  for 0<=t<=ceil(exp(4Z)), t integral, omitting one largest.
  The sum is <=exp(o(Z)), and for Z=W it is <=exp(-c (ln N)^2),
  uniformly over integral v and odd integral u.
  [map: strict 3/2 floor lifts and binary 9/8 lifts in M=(x+7)/2]
status: proved
tier: 0
depends_on:
  - L14334
  - L15362
created: 2026-12-26T09:44:08Z
updated: 2026-12-26T09:44:08Z
---

# theory/models_computation/L15364_local_counts_for_confined_powers

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15364_local_counts_for_confined_powers/_proof|_proof]]: Pair two returns at marked dates in the strict language.
Record the nonzero carries on strips and one intervening
gap. Count the records by subsets to control every sublinear
loss of digits. A determinant suffices for the subexponential bounds.

[[theory/models_computation/L15364_local_counts_for_confined_powers/activity|activity]]: Adapt the active interval lemma to ratio two thirds.
A relation of degree at most two at the real place leads
to a lower degree relation by divisibility at two.

[[theory/models_computation/L15364_local_counts_for_confined_powers/evidence/_index|evidence/]]: Test the renewal pairing by direct summation over first
returns. Check the logarithmic margins in the activity and
subset estimates. Build all centered carry blocks at two
small cutoffs in each of the two bases.

***

**For both word tests, the maximum count on odd-step
progressions of length $q^{N-n}$ is at most $\exp(o(n))$
times the mean as $n\to\infty$ with $n=o(N)$.**

## Statement

Use $(p,q,s)=(3,2,-1)$ or $(9,8,1)$. For $N\ge1$ let
$\mathcal A_N$ consist of words $d_0\ldots d_{N-1}$ on
$\{0,1\}$. At $q=8$ use all words. At $q=2$ retain just those
passing the strict backward test
$$
 y_N=0,\qquad y_i=\tfrac23(d_i+y_{i+1})<1
 \quad(0\le i<N).
$$
Keep $M_0\in\mathbb Z$ admitting integer iterates for some
$d\in\mathcal A_N$ under
$$
 q M_{i+1}=p M_i-s d_i\quad(0\le i<N).
$$
For $I$ an integer progression of $H$ terms with odd step
let $B_N(I)$ count the kept terms. The count includes zero
and negative starts when they qualify. Put
$$
 W=N\exp(-100000\sqrt{\ln N}).
$$
All bounds are uniform in the odd step, which may vary with
$N$, and $c>0$ is an absolute constant.

**(a) All translates.** As $N\to\infty$, uniformly over
$q^N e^{-W}\le H\le q^N$ and all such $I$,
$$
 B_N(I)=\frac{H|\mathcal A_N|}{q^N}
          \big(1+O(e^{-c(\ln N)^2})\big).
$$

**(b) Maximum over translates.** For integer $n=n(N)\to\infty$
with $n=o(N)$, and $H=q^{N-n}$, at each odd step,
$$
 \max_I B_N(I)=q^{-n}|\mathcal A_N|\exp(o(n)).
$$

**(c) Frequency progressions.** Let $\mu_N$ be uniform on the
kept residues modulo $q^N$ divided by $q^N$ on the circle.
Write $\widehat\mu_N(f)=\int e^{2\pi i f x}\,d\mu_N(x)$.
For $Z=Z(N)\to\infty$, $Z=o(N)$, take $T=\lceil e^{4Z}\rceil$.
Uniformly for integers $v,u$ with $u$ odd, omitting a single
largest term,
$$
 \sum_{t=0}^T{}'|\widehat\mu_N(v+ut)|
 \le\begin{cases}
 e^{-c(\ln N)^2}& Z=W,\\
 \exp(o(Z))&\text{in general}.
 \end{cases}
$$

## What it says

For $q=2$ a positive $M_0$ counts once if it is the floor of
some real $\xi$ with $\{(3/2)^i\xi\}<1/2$ through date $N$.
For $q=8$ and positive odd $x=2M_0-7$, record parity before
each shortcut, halving an even site and sending an odd site to
$(3x+1)/2$. The first $N$ triples must each be $101$ or $110$
and the site after them must be odd. Here the main term in (a)
is $H/4^N$. An interval of $H$ consecutive $M_0$ corresponds
to $H$ consecutive odd inputs.

Part (a) allows more than $N^b$ missing digits for each fixed
$b<1$ eventually. Part (b) also works, for example, when
$n=\lfloor N/\ln N\rfloor$. For each odd step the exact mean
over translates is $H|\mathcal A_N|/q^N$.

## What it does not give

Part (b) supplies no comparable lower bound for the smallest
count. Neither estimate addresses a loss of a fixed positive
fraction of the digits, or forces any fixed positive source
to pass at all depths.

## What was on file and what is new

**Part (a) for $q=8$ is already
[[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_index|L14334 (2)]].**
Indeed $8S(M)=9M-(M\bmod8)$ for $S(M)=M+\lfloor M/8\rfloor$.
The allowed residues are exactly its $F_N$. The inverse of the
odd step modulo $8^N$ turns a progression into a circle interval
after scaling. Its frequency sum starts at one, which gives
(c) for $q=8$, $v=0$, $Z=W$.
[[theory/g2_divergence/L14056_short_intervals_for_binary_followers/_index|L14056 (1)]]
allows arbitrary frequency offsets at $q=8$ through
$\lfloor\exp(CN^b)\rfloor$ for fixed $0<b<1$, $C>0$,
using Evertse's theorem.

The strict $3/2$ language needs cancellation for dependent
digits and a new choice of polynomial degrees in the weighted
interval lemma. In both bases, counting the recorded positions
as subsets gives (b) throughout the sublinear range. Comparing
pairs of frequencies gives (c) even for an arbitrary starting
frequency. A separate determinant proof gives (b) and the
general subexponential bound in (c) at all odd steps
without the weighted interval lemma.
[[theory/models_computation/L15363_two_confined_power_counts/_index|L15363]]
gives upper bounds at shorter intervals with a fixed positive
fraction of the digits missing.

**The search behind "new".** On 2026-12-26 the comparison
covered the ledger, theory and research indexes, the frontier
page, and library cards for Mahler counts, strict words, $9/8$
words, and residues modulo $8^N$. The ledger comparison also
covered binary followers, short intervals, and L14334 and
L14056. No literature survey was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The supplied working
text on confined rational powers gives (b) for consecutive
integers and a relative estimate for intervals of length at
least $q^{N-\lceil N^{10^{-10}}\rceil}$. Its anonymous
reader report checks the renewal and determinant arguments.
The model and independence of that reader are unestablished.
A separate Astra reader reconstructed the interval estimates
and proposed a stronger uniform return probability and closer
spacing. The Astra card writer derived the renewal estimate,
the determinant proof, the degree-two adaptation, and the
subset estimate for progressions. Another Astra reader
derived the comparison between two frequencies for arbitrary
offsets, extended the determinant argument to odd steps, and
checked the change of base and subset estimate.
No independence of these readers from the writers is assumed.
No independent verification record or formal certification
is filed.

**Dependency roles.**
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|L15362(a,b)]]
supplies the finite coding, the strict return grammar, and the
bounds on strict word counts.
[[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_index|L14334]]
supplies its weighted interval lemma at $q=8$ for the stronger
bound in (c) at $Z=W$ and thus (a). At $q=2$ the proof here
derives that lemma with separate constants. Neither the terminal
collision bounds nor a Subspace Theorem estimate is needed.

## How to verify

Read the [[theory/models_computation/L15364_local_counts_for_confined_powers/_proof|renewal and Fourier proof]]
and its [[theory/models_computation/L15364_local_counts_for_confined_powers/activity|degree-two argument]].
Run the [[theory/models_computation/L15364_local_counts_for_confined_powers/evidence/_index|finite checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/L15364_local_counts_for_confined_powers/evidence/main.py
```

## Roadmap

Extending (a) to arbitrary sublinear digit losses would require
better control of the nonzero frequencies in this argument.
Even such a result would still allow individual infinite
followers in
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the binary exclusion problem L9960]].
