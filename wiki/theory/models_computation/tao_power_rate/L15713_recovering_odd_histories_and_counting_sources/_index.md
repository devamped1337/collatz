---
name: theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources
desc: |
  Large inverse sums permit recovery of recent odd gaps
  at every eligible depth outside one set of dates.
  On distinct segments count nearby scaled sources with
  prescribed trits and locate pairs of opposite labels.
tags: []
sources:
  - "P. Dusart, Estimates of some functions over primes without R.H. (2010), Proposition 5.1."
id: L15713
statement: |
  Use binary logs, T(2x)=x, T(2x+1)=3x+2, odd return S.
  (a) Read positive gaps newest first. For a word of
  length k put H_i=sum_(l<=i) g_l, M_i=3^i/2^H_i,
  U_i=sum_(l<=i) M_l/3. Sum M_k over U_k=y mod 3^k
  to get R_k(y). Fix 0<alpha<=1, beta,gamma>0 with
  beta+gamma<alpha. On any y_j=S^j z for positive odd z,
  outside O((J+log z)R^(beta+gamma-alpha)log R) dates
  1<=j<=J for sufficiently large R, simultaneously at
  all R<=d<=j with R_floor(d/4)(y_j)>=2^(d^alpha/10),
  the true most recent ceil(r^beta) gaps have probability
  >1-r^(-gamma) under this law from d trits, r the largest
  power of two <=d. Average their marginal laws uniformly
  over r/2<=k<=r and 0<=t<floor(r^alpha/100), normalizing
  M_k/(2^t+U_k) over legal words separately for each k,t.
  (b,c) Take any N consecutive distinct positive S-sites.
  Outside o(N) targets v the following hold.
  (b) Assume sum_(p prime <=y) ln p < (1+1/36260)y for y>0.
  Fix odd z prime to three with T-visitor density d_z,
  0<epsilon<1. Put L=floor(log floor((log N)/6)).
  For positive y,k put j=floor(log y). Count pairs with
  2^ceil(sqrt L)<=j<2^L, 0<=v/4^k-y<1/j, k=a mod A,
  y=b mod 2M and T^t y=z for some 0<=t<=11j.
  Simultaneously for AM<=L^(1-epsilon), A,M
  positive integers and all residues with b odd, the count
  is (d_z+o(1))(ln 2)L/(4AM). Without the visit test
  replace d_z by one.
  (c) Assume ||n log 3||_(R/Z) >> n^(-a) for some a>=1.
  Fix 0<c<min(1/4,1/(a+1)), j=floor(c log N).
  Take integers d>=1,r>=0,L,B>0 depending only on N,
  with sqrt j=o(L),
  d+r+L=o(B), B=o(j). Set h=2d+L, H=2^B, P=2^d 3^r.
  Choose e=j or j+1 with floor(log v)-e-h even and put
  y=floor(v/2^(floor(log v)-e)). Fix a Boolean mark f,
  invariant under T off a finite set, of density p.
  If 0<p<1, in [2^h(y-H),2^h y) every class mod P has
  at least (1-o(1))H/3^r disjoint pairs x,x+P with different
  marks. The fraction of adjacent pairs changing mark in
  each class is O(sqrt((1+r+d)/B)). For 0<=p<=1 all but
  o(L) counts q in [d,d+L) admit labels with (p+o(1))L
  ones. For each labeled q, uniformly for every h-bit
  parity word of q ones and class mod 3^r, a fraction
  1-o(1) of the prescribed starts in the interval have
  the label and one common site and odd count depending
  only on q,v at date h+floor(e/2). With u=floor(log v),
  k=(u-e-h)/2 is positive and each start x in the
  interval has 0<log(v/x)-2k << 2^(B-j). [map: T and S]
status: proved
tier: 0
depends_on: [L13814, L14135, L14158, L15504]
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/_proof|_proof]]: Sum losses over dates, depths, and prices. Transfer two
counts from binary prefixes to distinct odd sites by
rational approximation to the rotation angle.

[[theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/evidence/_index|evidence/]]: Compare inverse marginals with exact continuation
weights. Check the correspondence between sources and
prefixes and the spacing of starts in each class.

***

**At an endpoint with a large inverse sum, the recent
gaps are usually determined by the low trits along the
path.** Distinct segments also have many nearby scaled
starts with prescribed histories or labels.

## Statement

Use binary logs. On positive integers take $T(2x)=x$,
$T(2x+1)=3x+2$. On odd sites take $g(x)=v_2(3x+1)$
and $Sx=(3x+1)/2^{g(x)}$.

**(a) Actual history.** Read a word of positive gaps
newest first. Put
$$
 H_i=\sum_{l=1}^i g_l,\quad M_i=3^i2^{-H_i},\quad
 U_i=\tfrac13\sum_{l=1}^i M_l,\quad
 R_k(y)=\sum_{U_k\equiv y\bmod 3^k}M_k.
$$
The sum runs over all legal length-$k$ words, namely
those satisfying the indicated congruence.

Fix $0<\alpha\le1$ and $\beta,\gamma>0$ with
$\beta+\gamma<\alpha$. For any positive odd $z$ put
$y_j=S^j z$. For sufficiently large $R$ discard at most
$$
 O_{\alpha,\beta,\gamma}\big((J+\log z)
 R^{\beta+\gamma-\alpha}\log R\big)
$$
dates $1\le j\le J$. At each remaining date use **any**
integer $R\le d\le j$ with
$$
 R_{\lfloor d/4\rfloor}(y_j)\ge2^{d^\alpha/10}.
$$
Take $r$ the largest power of two at most $d$,
$m=\lceil r^\beta\rceil$, $B=\lfloor r^\alpha/100\rfloor$.
For each $r/2\le k\le r$ and $0\le t<B$ normalize the
weights $M_k/(2^t+U_k)$ over legal words at $y_j$ and
take the marginal on their first $m$ gaps. Average these
laws uniformly over the integer pairs $k,t$. The actual
recent word $(g(y_{j-1}),\ldots,g(y_{j-m}))$ has mass
greater than $1-r^{-\gamma}$. Thus the unique mode
recovers at least $(d/2)^\beta$ gaps from the low $d$
trits. Repetitions are allowed.

**(b) Sources at different heights.** For this and (c)
take $N$ consecutive **distinct** sites of one positive
odd orbit. The conclusions hold outside $o(N)$ targets
$v$ on the list as $N\to\infty$, uniformly in the orbit.

Assume $\sum_{p\le y,\ p\text{ prime}}\ln p<(1+1/36260)y$
for all $y>0$. Fix an odd positive $z$ prime to three,
let $d_z$ be the natural density of starts visiting $z$
under $T$, and fix $0<\epsilon<1$. Set
$L=\lfloor\log\lfloor(\log N)/6\rfloor\rfloor$.
Count pairs of positive integers $y,k$ subject to
$$
 \begin{gathered}
 j=\lfloor\log y\rfloor,\qquad
 2^{\lceil\sqrt L\rceil}\le j<2^L,\qquad
 0\le v/4^k-y<1/j,\\
 k\equiv a\bmod A,\qquad y\equiv b\bmod 2M,\qquad
 T^t y=z\text{ for some }0\le t\le11j.
 \end{gathered}
$$
The count is $(d_z+o(1))(\ln2)L/(4AM)$ simultaneously
for all positive integers $A,M$ with $AM\le L^{1-\epsilon}$
and all residues $a,b$ with $b$ odd. Omitting the visit
condition replaces $d_z$ by one.

**(c) Sources at one height.** Assume
$\|n\log 3\|_{\mathbb R/\mathbb Z}\gg n^{-a}$ for
integers $n\ge1$ and some $a\ge1$. Fix
$0<c<\min(1/4,1/(a+1))$. Thus the eventual bounds
$|\log 3-p/q|\ge q^{-3-\delta}$ for all integers $p$
and all sufficiently large $q$ for each $\delta>0$
suffice for every fixed $0<c<1/4$.

Set $j=\lfloor c\log N\rfloor$. Take integers $d\ge1$,
$r\ge0$, $L,B>0$ depending only on $N$, with
$$
 \sqrt j=o(L),\qquad d+r+L=o(B),\qquad B=o(j).
$$
Put $h=2d+L$, $H=2^B$, $D=3^r$, $P=2^d D$. For
$u=\lfloor\log v\rfloor$ choose $e\in\{j,j+1\}$ so
$k=(u-e-h)/2$ is integral. Write
$$
 y=\lfloor v/2^{u-e}\rfloor,\qquad I_v=[2^h(y-H),2^h y).
$$
Fix a Boolean mark $f$ invariant under $T$ off a finite
set, with natural mean $p$. Then $k>0$ and all but
$o(L)$ counts $q\in[d,d+L)$ can be labeled with
$(p+o(1))L$ ones and $(1-p+o(1))L$ zeros as follows.
For every word of $h$ shortcut parities with $q$ ones
and every trit class modulo $D$, a fraction $1-o(1)$
of the starts in $I_v$ with this prescription have
that label and a common site and odd count at time
$h+\lfloor e/2\rfloor$, depending only on $q,v$.
The errors are uniform over the prescriptions.

If $0<p<1$, each class modulo $P$ contains at least
$(1-o(1))H/D$ disjoint pairs $x,x+P$ in $I_v$ with
opposite marks. In each class at most a fraction
$O(\sqrt{(1+r+d)/B})$ of adjacent pairs change mark.
The two members have identical first $d$ parities
and low $r$ trits, and each satisfies
$0<\log(v/x)-2k\ll 2^{B-j}$.

## What it says

In (b) take $A=M=3^r$ within the stated range, $a=0$,
and $b$ the odd lift of $v\bmod 3^r$. Then
$y\equiv4^ky\equiv v\bmod 3^r$ since $4^{3^r}\equiv1$.
These distinct sources admit the target's legal inverse
words through depth $r$. In (c) the distance $P$ is
minimal for preserving the two prescriptions, by parity
coding and coprimality.

## What it does not give

Part (a) gives model probabilities. There is no lower
bound on the frequency of eligible dates and no relative
error bound among them. In (b) a visit via $z$ reaches
$v$ if $v$ lies forward of $z$. The conclusion by itself
does not place $v$ on that path. For a visit to one,
opposite labels in (c) already require a miss.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_index|L15471]]
bounds inverse counts via restricted prediction. Here
the model uses unbounded durations and the error is
summed over dates of an actual orbit. The source counts
use a separate property, the distribution of leading
digits of distinct sites. The prescriptions can be
selected after seeing the target.

## Standing

Proved at tier 0, recorded by Plasma AI. The arguments
come from *Recovering polynomially long histories on the
high trit columns*, *Counting incoming branches at almost
every target, with trits prescribed*, and *Opposite
visitor labels at the minimum spacing for a common
history*. Two GPT-6.3 Astra readers independent of the
writers and of the card author checked the high-column
argument, the source count, and the spacing argument at
their stated inputs. These were readings of working
texts. The card author derived the proof, including
the continuation bound, the two lengths of blocks in
(b), the uniform comparison over words in (c), and the
rational rotation estimate for both parts. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814, proof §1 and §4]]
gives the uniform strict mass for (a).
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
compares records after shifts and changes of count in
(b) and (c).
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the visitor density and negligible late fraction
in (b).
[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]]
gives the logarithm bound used in (b) under its prime
hypothesis from
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's Proposition 5.1]],
recorded as claims checked. No cycle exclusion is needed.
We use the leading-digit variance and the common-argument
comparison in `paper/parts/p02_two_starts/erased_digits.tex`,
`thm_arcsine_leading_digits` and `prop_two_marks_one_argument`.
Their direct proofs need no Subspace Theorem. These inputs
are used at their stated standing without rederiving their
full proofs.

## How to verify

Check the order of normalization and averaging in the
[[theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/_proof|proof]],
then the separation between projection and prescription.
The [[theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/evidence/_index|checks]]
use integer estimates and exact fractions.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/evidence/main.py
~~~

## Roadmap

To use (a) without the column threshold one still needs
control at the remaining dates. Neither a scaled source
nor a pair of labels determines the ultimate fate of
an arbitrary start.
