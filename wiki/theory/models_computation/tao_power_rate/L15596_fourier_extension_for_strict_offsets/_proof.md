---
name: theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/_proof
desc: |
  Test frequency differences against the strict rows.
  A matrix estimate over dyadic resonances gives a
  summable cost when passing to shorter rows.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/_index|statement]]
and binary logs. Use $\widehat\phi(t)=\int\phi(u)e(tu)\,du$
and the same sign for measures. Write $\theta=\log 3$, $\gamma=1-\theta/2$,
$\alpha_s=(1-s)/\theta>0.59$. Constants may depend on $s$
and the fixed exponents, uniformly in $z$. Write $P_m(q)$
for the fair binomial mass in $m$ trials, zero outside
$0\le q\le m$.

We prove a bound for squared exponential sums. The main
difficulty is a frequency difference near a rational
multiple of the reciprocal lattice spacing of one count.
At each such frequency we expose a short initial word.
The residual phase varies slowly enough to remove the
resulting odd congruence. The initial characters then give
an operator bound on the entire family of resonances.

## 1. Shortening a row at low frequencies

Let $D_l(h)$ be the measure at time $l$ in the definition
of $B_z$ restricted to count $h$. Each point has mass
$\lambda=3^h2^{-l}$ and lies on $z-\lambda\mathbb Z$.
Take absent rows to be zero. Put
$$
 E_l(h)=D_l(h)-\tfrac12 D_{l-1}(h)-\tfrac12 D_{l-1}(h-1)
$$
with $D_{-1}=0$. We give the interval argument of the
paper's `strict_bands_estimate` with parameters for
arbitrary fixed $s$.

Read back from $z$ for $b$ steps to site $x_b$ with $k_b$
odd departures along those steps. Then
$$
 \frac{3^{k_b}2^{-b}x_b}{z}
    =\prod_{\substack{1\le i\le b\\x_i\ {\rm odd}}}
                       (1+1/(3x_i))^{-1}.
$$
Before a failure of strictness this lies in
$[\exp(-M_s/z),1]$, so the offset lies in $[0,M_s]$
and $k_b<\alpha_s b$ for $b>0$. At the first failure the
new factor is at least $3/4$, hence
$k_b\ge\alpha_s b-O_s(1)$. In particular, for large $l$
and $h\le0.51l$, strict row membership is determined by
$(T^t x,J_t(x))$ whenever $0\le t\le l/100$. A failure
at $b>l-t$ after all shorter tests passed is impossible.

For $0<\tau<\min(s/16,1/100)$ and $H>0$, uniformly over
intervals $I$ of bounded width and $l\ge1$,
$$
 |E_l(h)(I)|\ll_{H,\tau}|I|l^{-H}+\lambda 2^{2\tau l}.
                                                               \tag{3}
$$
Only $0\le h\le\alpha_s l+1$ matter. First consider
$D_l(h)$ with the extra restriction $x=2\bmod3$ and
multiplier three. Its difference from the unrestricted
row obeys the right side of (3). Indeed, candidates with
$z-\lambda x\in I$ form a positive integer interval of
length $D\le1+|I|/\lambda$. Take $t=\lfloor\tau l\rfloor$.
If $D<2^{2t}$ use the trivial bound. Otherwise
$2t\le\log D\le l+O(1)$. Ignore the first $t$ forward
strictness tests, so the test is a function of the endpoint
and count at $t$. Apply L13897 (1) with step one, modulus
three and $c=\tau/3$. The error in the count is
$O(Dl^{-H}+1)$ including rounding.

For restoration, a first backward failure $b>l-t$ would
give at least $\alpha_s v-O_s(1)$ ones in the last
$v=b-(l-2t)>t$ positions of the first $2t$ forward bits,
by subtracting $k_{l-2t}$. Every complete block of $2^{2t}$
consecutive starts, also with step three, gives the fair
word law. Indeed changing the start by $2^j$ fixes its
first $j$ parities and flips the next one by the odd
slope numerator. Thus the discarded proportion on complete
blocks is exponentially small by a binomial tail summed over
$v$. A partial block costs $O(2^{2t})$ starts. Multiplication
by $\lambda$ proves the asserted difference estimate.

Now prepend one step to a shorter strict row, temporarily
ignoring the new test. An even predecessor contributes half
the old mass with unchanged offset. An odd predecessor
requires site $2\bmod3$, contributes $3/2$ times the old
mass and adds $\lambda/3$ to the offset. Apply the difference
estimate just proved at length $l-1$, then remove the
translation at cost $O(\lambda)$ by lattice spacing.
Restoring the new test costs at most the restoration error
above, this time with $b=l$. This proves (3).

Summing (3) over $h$ on the support interval gives errors
summable with any polynomial weight, since
$\lambda\le 3\cdot2^{-sl}$. The same holds uniformly
on subintervals. Thus $\sum_h D_l(h)$ has uniformly bounded
mass and converges on intervals. The limit is atomless
and defines $B_z$. Indeed the limiting distribution
function is uniformly approximated by the row sums, and
the mass in width $w$ at length $l$ is at most
$(l+1)(w+2^{-sl})$. First take $l$ large, then $w$ small.
If $3\mid z$ only the all-even history occurs. Otherwise
positivity follows by inclusion from the paper's
`strict_bands_measure` at $s=1/16$.

Fix $0<\beta<\gamma$ and $0<\epsilon<.001$ with
$\theta\epsilon<(\gamma-\beta)/10$. Retain the counts
$|h-l/2|\le\epsilon l$ and denote the sum of their measures by $D_l^*$.
The discarded mass is $O_H(l^{-H})$ for every $H$.
In fact $D_l=\sum_{i=0}^l P_{l-i}*E_i$ in the count
variable. On the full support use absolute values of
the **interval masses** of $E_i$. For $i\le\epsilon l$
the binomial shift requires a deviation at least
$\epsilon l/2$ and the remaining errors have arbitrary
power tails by (3).

For $l'\asymp l$, $l'<l$ and $|\delta|\le2^{\beta l'}$,
$$
 \int e(\delta u)\,d(D_l^*-D_{l'}^*)(u)=O_H(l^{-H}).           \tag{4}
$$
Telescope the full sums at steps $l'<i\le l$. The
noncentral $E_i$ have small total variation here by
positivity and the discarded mass estimate for $D_i$
and $D_{i-1}$ with half the tolerance. In the central
counts freeze the exponential in cells of width
$2^{-\beta' i}$ where $\beta<\beta'<\gamma-\theta\epsilon$.
The freezing error is exponentially small by bounded mass.
Choose $\tau$ with $\beta'+2\tau<\gamma-\theta\epsilon$.
Sum (3) over cells and counts with exponent $H+4$,
then over $i$, and trim the endpoints.

## 2. The possible large characters

We derive the binary case of §§3 and 4 of the working note
*Additive characters of a start and the information retained
by its orbit*, with the refinement to arbitrary powers in
*Linear Fourier decay on inverse fibers*. For
$0<\zeta<.01$, $H>0$ there is $r_0\in(0,1/4)$ as follows.
Set $c_0=\gamma/4$, $n=\lfloor l/100\rfloor$. Let $I$ be
an interval of $D$ consecutive positive starts with
$.19l\le\log D\le.23l$. For any complex $F$ with
$|F|\le1$ and real $\xi$,
$$
 \left|\frac1D\sum_{x\in I}e(\xi x)F(T^n x,J_n(x))\right|
 \ll l^{-H}
$$
unless, for integers $a,d',R$,
$$
 |\xi-a/2^{d'}|\le2^{-c_0R},\qquad
 0\le d'\le\zeta R,\qquad r_0l\le R\le l .                      \tag{5}
$$

For a fair word $w$ of length $t$ in inverse order put
$$
 A_w=3^{\sum w_i},\qquad
 B_w=\sum_{i=1}^t w_i2^{t-i}3^{\sum_{j<i}w_j}.
$$
The trajectory has $2^t y=A_w x+B_w$. For fixed $w$
the admissible $y$ with integral $x$ lie in one class
modulo $A_w$. Integrality suffices for the word since
$x$ then lies in its unique class modulo $2^t$ by forward
parity coding.

First take $t=n$. At fixed $A_w=A$ replace the output
interval by the common interval obtained by omitting $B_w$.
Each word costs $O(1+3^n/2^n)$ endpoints since
$0\le B_w\le3^n$ by the geometric sum. Extend tests by
zero as necessary. This is negligible even summed over
$2^n$ words and divided by $D$. Remove the common unit
phase $e(\xi 2^n y/A)$ by absolute values at each $y$.
Each class has $D/2^n+O(1)$ representatives in the common
interval. Up to exponentially small error we are bounded by
$$
 \sum_A\sum_{z'\bmod A}
 \left|\mathbb E_w [A_w=A][B_w\equiv z'\bmod A]e(-\xi B_w/A)\right|.
$$
Split at $\nu=\lfloor.9n\rfloor$ as $w_1w_2$, with
$A=A_1A_2$, $B_w=2^{n-\nu}B_1+A_1B_2$. Discard
$A>2^\nu$ or $B_1>n^C2^\nu$ at cost $O(l^{-H})$. The
first event has an exponential tail. For the second, except
on probability $O(l^{-H})$, each prefix of length
$i\ge C'\log n$ has product at most $2^{(1-\gamma/2)i}$
by the binomial tail. Sum the terms of $B_1/2^\nu$,
bounding earlier ones trivially and increasing $C$.

Group by $A_1,A_2$. Cauchy and finite Parseval bound each
group by the square root of
$$
 \sum_{r\bmod A}
 \left|\mathbb E_{w_1}[A_{w_1}=A_1][B_1\le n^C2^\nu]
          e((r-\xi)2^{n-\nu}B_1/A)\right|^2
 \left|\mathbb E_{w_2}[A_{w_2}=A_2]e((r-\xi)B_2/A_2)\right|^2 .
$$
The first squares alone sum to $O(n^C)$ since at fixed
$A_1$ the $B_1$ are distinct modulo $2^\nu$ by parity
coding. Each class modulo $A$ receives mass at most
$2^{-\nu}(1+n^C2^\nu/A)$, and multiplication by
$2^{n-\nu}$ permutes these classes. There are $O(n^2)$
groups. Thus it suffices outside (5) to prove for every
fixed $H'>0$, $t=n-\nu$, any integer $r$ and possible
product $a_0$,
$$
       |\mathbb E_w[A_w=a_0]e((r-\xi)B_w/a_0)|\ll l^{-H'} .      \tag{6}
$$
Here $r_0$ can decrease with $H'$.

**Pair swaps.** At pair $i=0,\ldots,m-1$ with
$m=\lfloor t/2\rfloor$ let $P_i'$ be the product of
the first $2i$ letters' multipliers. Set
$$
 u_i=(r-\xi)P_i'2^{t-2i-2}/a_0,\quad
 q_i=\operatorname{nint}(u_i),\quad b_i=u_i-q_i,\quad
 p_i=P_{i+1}'/P_i' .
$$
Break ties consistently. For consecutive indices
$4b_{i+1}=p_i b_i+z_i$ with $z_i=p_i q_i-4q_{i+1}$
a bounded integer. Call $i$ bad if $|b_i|>1/32$.
Two consecutive good indices force $z_i=0$.
Interchanging 01 and 10 changes the phase argument by
$\pm u_i$ since the two contributions to $B_w$ are in
ratio one to two. All pair products and bad indices stay fixed.
Hiding all mixed orders gives a factor at most
$\cos(\pi/32)$ at each bad mixed pair. If $W$ counts
bad indices, (6)'s left side is bounded by
$$
 \Pr(A_w=a_0,\ W<K\log l)+O(l^{-H'})
$$
for large fixed $K$. Indeed badness is known before the
pair and mixing has probability $1/2$. The product of
these cosine bounds divided by
$((1+\cos(\pi/32))/2)^W$ has expectation one.

**Long exact divisions.** Put $v(i)=\max\{v:4^v\mid q_i\}$,
infinite at zero. A run of good indices from $i$ has length
at most $1+v(i)$ since $p_i$ is odd. At a stopping index
$i$ given the preceding pairs, suppose
$\sqrt l\le v=v(i)<\infty$, $I_0=i+v$,
$I_0+m_0\le m-1$, $m_0=\lceil C_0\log l\rceil$.
Conditionally on that past the probability of fewer than
$c_1\log l$ bad indices on $[I_0,I_0+m_0]$ is
$O(l^{-1/8})$ for $C_0$ large and $c_1$ small.

Indeed outside probability $O(\exp(-c v))$,
$P_{I_0}'/P_i'\le4^v2^{-\gamma v}$ by the negative
mean log drift relative to four, so
$q_{I_0}=(q_i/4^v)P_{I_0}'/P_i'$ by rounding. Reveal
the $m_0$ pairs starting at $I_0$. Few bad indices give
at most $2c_1\log l$ nonzero $z_j$ on these steps, hence
at most $l^{1/10}$ correction strings by the binomial bound
with a bounded alphabet. Each fixes $q_{I_0}\bmod4^{m_0}$
by the recurrence. In the $v$ preceding pairs from $i$
hide 00 against 11. Except on an exponential tail there
are at least $v/4$ independent fair choices. The number
of 11 among them has maximum mass $O(v^{-1/2})$, and each
correction string allows at most one such number if the
rounding equality holds. Indeed $v_2(q_i/4^v)\le1$ and
$v_2(9^k-1)=3+v_2(k)$ for $k\ge1$, by repeated squaring
after the odd power. Thus $9$ has order exceeding $l$
modulo $2^{2m_0-1}$. This proves the conditional bound
by union, without conditioning on rounding or $A_w$.

Skip bad indices singly and good runs starting with
$v(i)<\sqrt l$ through their next bad index or the end.
At any other good index run the preceding trial, resuming
after $I_0+m_0$, or stop for an incomplete trial if it
would overrun (including $v(i)=\infty$). On $W<K\log l$
the skips cost $O_K(\sqrt l\log l)$ indices. If there
are at least $J_0$ complete trials, at least half the
first $J_0$ must have few bad indices as above for
$J_0>2K/c_1$. Taking $J_0$ still larger, successive
conditioning and a union over subsets cost $O(l^{-H'})$.
The length of each trial is known at its start.

With fewer completed trials, include the possible unfinished
one. Put $R=\min(v(i),m-1-i)$, $s'=m-1-i-R$ at each
trial. For any sufficiently small fixed $\eta>0$ at least
one has $R\ge r_0 l$ and $s'\le\eta R$ for small enough
$r_0>0$. Otherwise each trial with $R\ge r_0 l$ leaves
at least the fraction $\eta/(1+\eta)$ of the distance
remaining at its start, less $m_0+1$. The smaller trials
cost at most $(J_0+1)(r_0 l+m_0+1)$ altogether. With the
skips this cannot exhaust $m\asymp l$ if $r_0$ is small.

Outside exponentially small probability every interval
of $R\ge r_0 l$ pairs has product at most $4^R2^{-\gamma R}$.
Since $4^R\mid q_i$, the distance of $u_{i+R}$ to the
nearest integer is at most $2^{-\gamma R}/2$. On
$A_w=a_0$ multiply by the integer $a_0/P_{i+R}'$,
at most $3^{d'+2}$ for $d'=t-2(i+R)-2\in\{2s',2s'+1\}$.
The result is $(r-\xi)2^{d'}$. Choosing $\eta$ sufficiently
small in terms of $\zeta,\gamma$ gives (5). This proves
(6) outside (5), and the required alternative.

## 3. The squared norm and the scales

Let $b=p/(p-1)$, and let $N_l$ be the supremum of
$$
 \int|P(u)|^2\,dD_l^*(u),\qquad
 P(u)=\sum_\nu a_\nu e(\nu u),\qquad \|\mathbf a\|_b\le1,        \tag{7}
$$
over $z$ and finite real spectra of spacing at least one
in an interval of length $2^{\beta l}$. We specify
$\beta,\epsilon$ shortly.

First (7) is $O((1+l)\|\mathbf a\|_2^2)$. Modulate to
start frequencies at zero. On the common support interval
enlarged by one, integrals of $|P|^2,|P'|^2$ against
Lebesgue measure are respectively
$O(\|\mathbf a\|_2^2), O(2^{2\beta l}\|\mathbf a\|_2^2)$.
Majorize by a smooth compact bump and sum its rapidly
decaying transform at frequency differences by spacing.
At each count use disjoint intervals of length $\lambda/2$
about the points. The squared value at each point is at
most twice its mean square on the interval plus twice
the length times the integral of $|P'|^2$ there, by
Cauchy. Multiply by $\lambda$, use
$\lambda 2^{\beta l}\le1$ and sum over counts.

Thus at length $l$ retain only the largest $\lfloor l^B\rfloor$
coefficients with $B(1/b-1/2)>6$. The omitted second norm
is $O(l^{-B(1/b-1/2)})$ by decreasing rearrangement, so
Cauchy costs $O(l^{-4})$ in (7). Keep the full definition
of $N_i$ for every $i<l$.

Fix $J>10B+100$. Let $\delta_0\in(0,1)$ be the exponent
in L13897 (1) for power $J+20$ and $c=1/300$. Take
$0<\omega<\delta_0 c_0/10^5$ and $0<\zeta<\omega/10$.
Choose $r_0$ in §2 for this $\zeta$ and $H=J+20$.
Now choose $\beta,\epsilon$ as in §1 and $0<\rho<1/10$
with
$$
 \gamma-\beta<c_0r_0/100,\qquad
 \gamma-\beta(1-2\rho)+\theta\epsilon<c_0r_0/10.
$$
Take scales $S=2^i r_0 l$ for integers $i\ge0$ up to
$S\le l$. For a retained $h$ set
$$
 m=\lfloor\omega S\rfloor,\quad d=\lceil2\zeta S\rceil,\quad
 W=2^{\gamma l-c_0S/2},\quad
 \Delta=(2^d\lambda)^{-1},\quad T_0=2^{\beta(1-\rho)l}.
$$
For all large $l$, $1\le d\le m/2$ and
$$
 W\le2^{\beta(l-m)},\quad W\ll2^{\beta(1-2\rho)l},\quad
 W\ll\Delta,\quad \lambda W\le2^{-c_0S/3},\quad
 2^{\beta l}\ll2^d\Delta.                                      \tag{8}
$$
The comparisons have exponential slack, by
$|\log\lambda+\gamma l|\le\theta\epsilon l$ and the
choices above.

Take a smooth cutoff $0\le\chi\le1$ supported on $[-2,2]$,
one on $[-1,1]$. Write
$$
 K_{h,S}(v)=\sum_{a\in\mathbb Z}\chi((v-a\Delta)/W),\qquad
 L_{h,S}(v)=\prod_{S'<S}(1-K_{h,S'}(v)).
$$
At most one summand is active per scale. The earlier
product and its derivatives of orders $j=1,2$, scaled by
$W^j$, have Fourier series of bounded absolute sum. Indeed
for each earlier factor the periodization has coefficients
$(W'/\Delta')\widehat\chi(-kW'/\Delta')$ with the plus
transform convention. Use rapid decay, $W\le W'$ and the
bounded number of scales.

## 4. The formula at frequency differences

Define
$$
 \begin{aligned}
 c_q(a)&=2^{-m}\sum_{x\bmod 2^m}[J_m(x)=q]e(ax/2^d),\\
 M_{h,S,q}(v,u)&=L_{h,S}(v)\sum_{a\ne0}
       c_q(-a)e(a\Delta(z-u))\chi((v-a\Delta)/W)
 \end{aligned}
$$
where $x$ uses positive representatives and $a$ ranges
over the nonzero integers. For each retained $h$ and
$2^{\beta(1-2\rho)l}\le|\delta|\le2^{\beta l}$,
$$
 \int e(\delta u)\,dD_l(h)(u)
 =\sum_S\sum_{q=0}^m\int e(\delta u)M_{h,S,q}(\delta,u)
                  \,dD_{l-m}(h-q)(u)+O(l^{-J}).                \tag{9}
$$
Here $m,d$ depend on $S$. Split unity as $\sum_S L_{h,S}K_{h,S}$
plus the product of all $1-K_{h,S}$, evaluated at $\delta$.
The zero center is inactive. For the last product apply §2
with $\xi=-\lambda\delta$ to positive $x$ for which
$0\le z-\lambda x\le M_s$. The log length is
$\gamma l+O(\theta\epsilon l+1)$, since $\min(z,M_s)$
is bounded above and below. By §1 the required test depends
only on the state and count at $n$. In (5) take
$S\le R\le2S$, so $d'\le d$ and some integer $a$ gives
$|\delta-a\Delta|\le2^{\gamma l+\theta\epsilon l-c_0 S}<W$.
This kills the last product. Without (5) the sum already
has the required saving, since the interval length times
$\lambda$ is bounded.

Fix an active $a$ at $S$. For $u=z-\lambda x$, extract
$e(a\Delta u)=e(a\Delta z)e(-ax/2^d)$, leaving a phase
of frequency $\delta-a\Delta$ of size at most $2W$.
Fix $x\bmod2^m$ with $J_m(x)=q$. Then
$$
 y=T^m x=3^q2^{-m}x+V,\quad 0\le V\le(3/2)^m,\qquad
 u=z-\lambda'y+\lambda' V,\quad
 \lambda'=3^{h-q}2^{-(l-m)}\le2^m\lambda.
$$
As $x$ varies in its class, $y$ varies in one class
modulo $3^q$. Membership is exactly membership of $y$
in that class and the shorter strict row of count $h-q$.
Indeed $y\ge z\exp(-M_s)/\lambda'>V$ on that row for
large $l$, giving a positive lift. No omitted test can
fail by §1 since $m<l/100$. Evaluate the shorter row
on its own support, without imposing the former candidate
interval again.

On the interval of positive $y$ with $0\le z-\lambda'y\le M_s$,
freeze the residual exponential on consecutive blocks
of length $D=\lfloor2^{c_0S/10}\rfloor$, discarding the
shift $\lambda' V$. This costs exponentially little as
$$
 W\lambda'(D+(3/2)^m)
       \le 2^{-c_0S/3+m}(D+(3/2)^m).
$$
Indeed after multiplying the class sum by $3^q$, the
total candidate weight in units $\lambda'$ is
$O(1+3^q\lambda')$, by spacing. Apply L13897 (1) to
each full block with step one and time
$\lfloor c_0 S/1000\rfloor$. This exceeds $(\log D)/300$
and is below $(l-m)/100$. Since $h-q\le.51(l-m)$ the
shorter test is known by then, and $3^q\le D^{\delta_0}$.
The class sum times $3^q$ differs from the full sum
by $O(D l^{-J-20}+3^q)$ per block before weighting.
The lengths times $\lambda'$ sum to $O(1)$ and $3^q/D$
is exponentially small. Any partial block costs
$O(\lambda'(D+3^q))$. Unfreeze with the same variation
bound. Since $\lambda=2^{-m}3^q\lambda'$, these estimates
are averaged over the initial classes with multiplier
$2^{-m}$. Collecting their characters gives $c_q(-a)$.
Restoring the exponential at $u'=z-\lambda' y$ gives
$e(\delta u')e(a\Delta(z-u'))$, proving (9).

## 5. A matrix on the frequency intervals

Fix $h,S,q,u$. Group frequencies in $[iW,(i+1)W)$.
On indices meeting the original frequency interval take
the matrix
$$
 \mathcal M_{ij}(x)=M_{h,S,q}(W(i-j+x),u),\qquad |x|\le2 .
$$
For it and its first two derivatives in $x$ we have
$$
 \|\mathcal M\|_{\ell^1\to\ell^\infty}\ll m^{-1},\qquad
 \|\mathcal M\|_{\ell^2\to\ell^2}\ll m^{-1/2}.                 \tag{10}
$$
For the first bound, (8) implies that any active center
has $0<|a|<2^{d-2}$. If $a/2^d$ has primitive denominator
$2^k$, switching parity $k$ after $k-1$ specified bits
reverses the sign of the character, while the remaining
bits are fair. Here the character depends only on the first
$k$ bits, since those bits specify the start modulo $2^k$. Hence
$$
 |c_q(a)|\le\tfrac12\sup_j|P_{m-k}(j)-P_{m-k}(j-1)|\ll m^{-1}.
$$
For the last estimate integrate
$2|\sin(\pi t)||\cos(\pi t)|^{m-k}$ over a period,
using $m-k\ge m/2$. The scaled cutoff derivatives are
bounded as well.

For the second bound, each mode of the earlier product
acts by unitary diagonal factors and a scalar of modulus
one apart from its coefficient. Use the absolute sums
from §3, including derivatives. Temporarily add the zero
center to the remaining matrix. Its own operator norm is
$O(m^{-1/2})$ since $c_q(0)=P_m(q)$ and there are boundedly
many entries per row and column. Insert a smooth compact
factor $\psi(a/2^d)$ equal to one for $|a|\le2^{d-2}$.
The matrix before subtracting zero is now a restriction
of integer convolution with kernel
$$
 K(n)=\sum_{a\in\mathbb Z} c_q(-a)\psi(a/2^d)e(a\Delta(z-u))
                   \phi(n+x-a\Delta/W),
$$
where $\phi$ is $\chi$ or one of its first two derivatives.
For any real $\tau$,
$$
 \left|\sum_a c_q(-a)\psi(a/2^d)e(a\tau)\right|\ll m^{-1/2}.
                                                               \tag{11}
$$
In fact
$c_q(-a)=2^{-d}\sum_{r\bmod2^d}P_{m-d}(q-J_d(r))e(-ar/2^d)$.
The masses are $O(m^{-1/2})$. The inner sum with $\psi$
after substitution is bounded by
$O(2^d(1+2^d\operatorname{dist}(\tau-r/2^d,\mathbb Z))^{-2})$
by smooth summation. Summing over $r$ gives (11).

Apply Poisson summation to $\sum_n K(n)e(tn)$. Each
integer $k$ gives a phase independent of $a$, times
$\widehat\phi(t-k)$ and the sum in (11) at
$\tau=\Delta(z-u)+(t-k)\Delta/W$. The transforms have
uniformly summable absolute values. Plancherel for
integer convolution proves (10).

Multiply $\mathcal M(x)$ by a smooth function supported
in $(-2,2)$ equal to one on $[-1,1]$. Its period-four
Fourier coefficients $\mathcal M_n$ satisfy
$$
 \|\mathcal M_n\|_{\ell^b\to\ell^p}
       \ll(1+|n|)^{-2}m^{-1+1/p} .                              \tag{12}
$$
Indeed integrate twice by parts in (10) for $n\ne0$ and
interpolate the two operator bounds with parameter $2/p$.
Explicitly, in the bilinear pairing take two unit $\ell^b$
vectors. Replace each nonzero entry $a$ by
$(a/|a|)|a|^{b(1-z'/2)}$ in $0\le\Re z'\le1$. The two
boundary lines give unit first and second norms respectively.
After division by the geometric interpolation of the bounds,
the pairing has modulus at most one by the maximum principle
on the strip. One may first multiply by $\exp(\varepsilon(z'^2-1))$
and take increasing rectangles, then send $\varepsilon$ to
zero. At $z'=2/p$ both vectors are unchanged.

The same estimate up to a constant holds on duplicating
each index at most twice, by summation and copying.
It also survives setting entries within prescribed diagonal
blocks to zero. The block diagonal part is an average of
conjugations by independent signs on the blocks.

## 6. Summing the frequency differences

Partition the frequency line into intervals $D$ of length
$T_0$ with common shift. First consider the cross terms
$|P|^2-\sum_D|P_D|^2$, where $P_D$ retains only frequencies
in $D$. Apply the main terms of (9) to every cross pair.
We account for errors and close pairs below.

At each scale refine this partition by the intervals of
length $W$. Each such interval meets at most two $D$.
Use (12) on the resulting parts $R$ indexed by $i$
with a possible duplicate. Zero entries within each $D$.
If $\nu\in R$ has index $i$, the fractional difference
in the matrix factors via
$x=(\nu/W-i)-(\nu'/W-i')$. Put
$$
 P_{R,n}(u)=\sum_{\nu\in R}a_\nu e(n(\nu/W-i)/4)e(\nu u).
$$
For fixed $h,q$ the cross contribution inside the integral
is thus bounded by
$$
 C m^{-1+1/p}\sum_n(1+|n|)^{-2}
              \left(\sum_R|P_{R,n}(u)|^b\right)^{2/b},          \tag{13}
$$
by duality between $\ell^b$ and $\ell^p$. This bound is
independent of $h,q$.

Before using (13), restrict to $|q-m/2|\le\sqrt m\log m$
and central shorter counts $j=h-q$. The omissions cost
$O(l^{-4})$ even after summing over the polynomial number
of pairs. Indeed $|M_{h,S,q}|\le P_m(q)$ by disjointness,
$\sum_h D_{l-m}(h-q)$ has bounded mass for each $q$,
and both tails save every power. For each remaining $q$
extend the bound in (13) to all central $j$ by positivity.
Minkowski in $L^{2/b}$ gives
$$
 \begin{aligned}
 \int\left(\sum_R|P_{R,n}|^b\right)^{2/b}dD_{l-m}^*
 &\le \left(\sum_R
      \left(\int|P_{R,n}|^2\,dD_{l-m}^*\right)^{b/2}\right)^{2/b}\\
 &\le N_{l-m}\left(\sum_R\|\mathbf a_R\|_b^b\right)^{2/b}
 \le N_{l-m}.
 \end{aligned}
$$
The spectra fit by (8). Summation over $n$ and $q$ now
costs $O(m^{-1/2+1/p}\log m)N_{l-m}$ at this scale.

Average the partition shift uniformly in $[0,T_0]$.
Pairs closer than $2^{\beta(1-2\rho)l}$ are separated
with probability at most $2^{-\beta\rho l}$. For each such
pair both sides of (9) summed over retained $h$, omitting
the error, are bounded absolutely by constants using the
same $P_m(q)$ bound. Thus applying (9) outside its range
costs exponentially little in expectation. On the other
cross pairs the errors sum to $O(l^{-4})$.

For the within-part sum take $l'=\lceil(1-\rho)l\rceil$.
Use (4) pairwise and
$\sum_D\|\mathbf a_D\|_b^2\le\|\mathbf a\|_b^2$.
This gives at most $N_{l'}+O(l^{-4})$ for every shift.
Restoring the omitted coefficients yields for fixed
$0<c<1/2-1/p$
$$
 N_l\le N_{l'}+O(l^{-c})(1+\max_{i<l}N_i).
$$
On $L<l\le\lfloor(1+\rho/2)L\rfloor$ one has $l'\le L$
for large $L$. Taking the maximum on this block and
absorbing the error, the running maximum plus one grows
by a factor at most $(1-C L^{-c})^{-1}$. Their product
over successive such blocks is finite.

## 7. Weights and the endpoint

Pass to the weak limit in (7) with any fixed polynomial.
Every finite separated spectrum eventually fits. Duality
on finite sets and exhaustion give the spaced estimate
for $a=1$. Integrating its $p$-th power on the translates
$\mathbb Z+v$, $0\le v<1$, gives the integral estimate.

To take the supremum in (1), normalize $\|g\|_2=1$.
Bisect the interval recursively into equal masses for
the atomless probability $|g|^2dB_z$. Every initial segment
is, up to null mass, a union of at most one piece per
level, including the whole interval at level zero.
The residual integral after level $j$ is uniformly
$O(2^{-j/2})$ by Cauchy. At level $j$ the maximum of the
$2^j$ absolute transforms restricted to single pieces
has either $p$-norm $O(2^{j/p-j/2})$ by summing their
$p$-th powers. Sum over levels, then use partial summation
to dominate each multiplier by the maximum initial-segment
transform times $\|a\|_\infty+\operatorname{Var}(a)$.
Step approximation suffices since $g\,dB_z$ has no atoms.
The supremum is measurable as a supremum of continuous
functions.

For $3\nmid z$, every strict arrival is a first visit.
Thus $u\mapsto1-u/z$ carries the support of $B_z$ into
the null closure of all marks in L14158. A nonzero such
measure cannot have a square-integrable transform, by
Plancherel and uniqueness. This proves the endpoint claim.

## 8. Linear projections

For strict factors and fixed first-visit targets we give
the density argument, including the cost of summing cuts.
Use `first_visit_series` of the paper at $s=1/16$.
Each $\mu_y$ is a positive sum over $z\in L_y$ of
$$
 \tau_z=(u\mapsto D_z^{(y)}(1-u/z))_*
      \left(\frac{dB_{z,1/16}(u)}{\kappa(z-u)}\right),\quad
 D_z^{(y)}=\frac{z3^{J_t(z)}}{2^t y},\quad
 t=t_y(z),\quad \kappa=\tfrac12\ln(4/3).
$$
Here $L_y$ consists of the cuts at the first minimum
of $2^{i/16}T^i x$ through the visit, stopping the
minimization at the last nonperiodic site for a periodic
target and starts outside its cycle. The cycle itself
has zero limiting mass. By `first_visit_minima`, for
fixed $y$,
$\#(L_y\cap[1,R])\ll_y R^{1-\eta}$ with
$\eta=1-H_2(15/(16\theta))>0$ and $H_2$ binary entropy.
Also $D_z^{(y)}$ is bounded below by a positive constant
by `first_arrivals_uniform_size`, and $z-u\gg z$ by §1.
Thus the cut has mass $O(1/z)$ and by (1), for $p>2$,
$$
       \|\widehat\tau_z\|_p\ll_p z^{-1+1/p}.
$$
Indeed the weight costs $O(1/z)$ in second norm and the
frequency change costs $O(z^{1/p})$.

Choose one cut for each first-visit factor. Write $\tau_i$
for these measures and any strict factors, putting $Z_i=z$
for a cut and $Z_i=1$ for a strict factor. Assume deletion
preserves rank. For each column $a_i$ of $A$ let $c_i$
be its inclusion probability in a uniformly chosen basis
of columns. Then $c_i<1$, with $c_i=0$ just for zero
columns. The squared modulus of the transform of the
projected product at $\xi$ is, apart from squared masses
of zero columns, the geometric mean over bases $B$ of
$$
          \prod_{i\in B}|\widehat\tau_i(a_i\cdot\xi)|^{2/c_i}.
$$
Apply Hölder across bases and change variables in each
basis. Every exponent $2/c_i$ used is strictly above two.
Plancherel gives an $L^2$ density of norm
$O_A(\prod_i Z_i^{-1+c_i/2})$, also allowing dependence on
$s$. Its first norm is $O(\prod_i Z_i^{-1})$. This proves
the strict product assertion. In general interpolate the
two norms to $L^{1/(1-d)}$ with $0<d\le1/2$ and
$d\max_i c_i<\eta$. The resulting cost
$O_{A,s,d}(\prod_i Z_i^{-1+dc_i})$ sums by the fixed-target
count on dyadic intervals. Hence $A_*\sigma$ is absolutely
continuous with the claimed integrability. Absolute
continuity passes to $A_*\nu$.

If deleting column $i$ lowers rank, some linear functional
on the range recovers input $i$. Its law is supported
on a null set by §7 or L14158. The preimage of that set
is Lebesgue null by a linear change of variables. This
proves (2). For the differences, the columns are the
standard basis and the negative of its sum, so every
deletion works.
