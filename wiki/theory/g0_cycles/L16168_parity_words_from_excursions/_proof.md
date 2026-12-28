---
name: theory/g0_cycles/L16168_parity_words_from_excursions/_proof
desc: |
  Count distinct parity words on two disjoint arcs. Compare
  the missing Fourier phases with the words near the minimum
  by partitioning the dates of the lap.
tags: []
sources: []
created: 2026-12-27T10:44:07Z
updated: 2026-12-27T10:48:37Z
---

# theory/g0_cycles/L16168_parity_words_from_excursions/_proof

***

For [[theory/g0_cycles/L16168_parity_words_from_excursions/_index|L16168]]
consider a positive integer cycle other than $1,2$ of least shortcut
period $S$ and odd count $p$. Put
$\theta=\log_2 3$ and $c(x)=\log_2(1+1/(3x))$. Put $d=\gcd(p,S)$, $P=p/d$,
$U=S/d$, and let $m_0,m_1$ be the least and greatest odd sites. Start the
lap at $m_0$.

By [[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161]] we may
use the weaker floor $m_0\ge N_0=9\cdot 2^{15}$ and $0<\eta=S-p\theta<1$.
We use the notation and estimates of
[[theory/g0_cycles/L16167_radial_gap_polynomial/_proof|L16167]], in
particular (4), (13) and (14) there. The odd labels contribute
$\sum c(x_i)=\eta$ over one lap. Each site is a unit modulo three, since
an odd departure gives a unit and halving preserves it.

## 1. A partition by dates

Write $x_i$ for **all** shortcut sites in a periodic extension. Set
$$
 n_i=\lfloor\log_2(x_i/9)\rfloor,\qquad L_i=i+n_i,\qquad
 d_i=1_{x_i\ge12\cdot2^{n_i}} .
$$
An even step has $\Delta L_i=0$. On an odd step $\Delta L_i=1+d_i$, since
$(3x_i+1)/2\ge18\cdot2^{n_i}$ exactly when the integer input is at least
$12\cdot2^{n_i}$, and the image stays below $36\cdot2^{n_i}$. The
intervals $[L_i,L_{i+1})$ at odd departures thus partition the dates
modulo $S$, as $L_{i+S}=L_i+S$.

Put $Z=\sum_{\mathrm{odd}}1/x_i$, where odd always refers to the label,
and $r_{i,t}=x_i/x_{i+t}$. Telescoping reciprocal differences gives
$$
 \sum_{\mathrm{all}}1/x_i\le (4/3+1/N_0) Z .
$$
Indeed each even increment is $1/x_i$, and the odd decrease as a fraction
of $1/x_i$ is $1-2/(3+1/x_i)\le1/3+1/N_0$. The dates assigned to odd $i$
are $i+n_i$ and, if $d_i=1$, also $i+n_i+1$. Hence the sum of the
corresponding reciprocals is $(r_{i,n_i}+d_i r_{i,n_i+1})/x_i$. Apply the
partition to $1/x_i$, subtract twelve times the whole-lap sum from $45Z$,
and take positive parts. The result is
$$
 (2899/100) Z\le\sum_{\mathrm{odd}} F_i/x_i,\qquad
 F_i=[45-12(r_{i,n_i}+d_i r_{i,n_i+1})]_+.                   \tag{15}
$$
We used $45-12(4/3+1/N_0)>28.99$. This is a whole-lap inequality.

## 2. Packing both sides of an excursion

Let $K(t)$ and $K_1(t)$ count distinct length-$t$ parity words from all
dates and from odd labels, respectively. Two starting integers differing
by $2^j$ times an odd number have exactly their first $j$ parities in
common. Each matched step divides the difference by two and multiplies it
by an odd factor. Thus a length-$t$ word fixes one residue modulo $2^t$,
and every residue gives one word.

Let $t$ be an integer with $\log_2 m_0<t\le\log_2 m_1$. Start at the
minimum and take the arc up to the first site at least $2^t$. Let it have
$a$ odd and $b'$ even departures. The partition gives
$n_{\mathrm{end}}-n_{\mathrm{start}}=\sum_{\mathrm{odd}} d_i-b'$. Its
continuous version has a sharper coefficient. Indeed $i+\log_2(x_i/9)$
differs from $L_i$ by a fractional part, is constant on an even step and
increases by $\theta+c(x_i)$ on an odd step. Hence
$$
 t-\log_2 m_0\le(\theta-1)a-b'+\eta .
$$
All departures here are below $2^t$. Now take the last site at least $2^t$
before returning to the minimum. It steps down by halving, landing at or
above $2^{t-1}$. From there to the minimum all departures are below $2^t$.
There are at least $t-1-\log_2 m_0$ even departures on this last arc since
only they decrease the height, by one bit each. These are disjoint
portions of one simple lap. All the counted starting labels have different
length-$t$ parity words by the residue bijection. Thus
$$
 K_1(t)\ge \frac{t-\log_2 m_0-\eta}{\theta-1},\quad
 K(t)\ge \frac{t-\log_2 m_0-\eta}{\theta-1}+t-1-\log_2 m_0.           \tag{16}
$$
This argument uses odd extrema but counts the intervening even sites too.
It gives simultaneous bounds at every integer scale in the interval. The
upper bound on $\log_2 m_0$ in (13) is $O(\log_2 P)$. If
$$
 r< P/(4(1+2\lceil16\log_2 p\rceil)),
$$
then (14) gives $\log_2(m_1/m_0)\ge P^{1/2-o(1)}$. Thus eventually the
required interval contains $t=\lfloor P^\gamma\rfloor$ for every fixed
$0<\gamma<1/2$. Dividing (16) by $t$ gives
$$
 K_1(t)/t\ge 1/(\theta-1)-o(1),\qquad
 K(t)/t\ge \theta/(\theta-1)-o(1).
$$
These estimates hold for any sequence $\log_2 p\ll t$ with
$(\log_2 p)/t\to0$ and $t\le P^{1/2-\epsilon}$ for fixed $\epsilon>0$ when
the degree alternative fails. The exponent can be replaced by
$1-\sigma/2-\epsilon$ when $B_R\le P/2$ bounds $\log_2 g(R)$ and
$r\le P^{\sigma+o(1)}$ for fixed $0\le\sigma<2$, by (14). In particular if
the largest degree of a nonconstant irreducible factor is at most
$p^{o(1)}$, the bound $r\le4L^5\mu\,p^{o(1)}$ from (9) of L16167 gives
$r\le P^{o(1)}$ and the degree inequality above. The same conclusion holds
when $R$ is constant. We can then take any fixed $0<\gamma<1$.

The slopes also hold without any degree assumption if $\log_2 p=o(t)$ and
$t=o(p)$. In fact, when $t\le\log_2 m_1$, the bound
$\log_2 m_0=O(\log_2 P)$ puts $t$ above $\log_2 m_0$ eventually, so (16)
applies. When $t>\log_2 m_1$, all $p$ odd labels are distinct integers
below $2^t$. By the parity bijection $K_1(t)=p$ and $K(t)\ge p$. Since
$p/t$ tends to infinity in the stated regime, this covers the remaining
case. The hypotheses using the residual tell us specifically when the lap
must cross $2^t$.

## 3. Fourier phases near the minimum

At odd departure $j$ of date $A_j$ use $E_j=P A_j-Uj$ as in L16167.

For each occupied exponent $E$, its indices are $j=j_0+hP$ for one
$0\le j_0<P$, by reduction modulo $P$. Let $I_E\subset\{0,\ldots,d-1\}$ be
the set of such $h$. Let $\Lambda$ count the $d$-th roots $\zeta$ at which
at least one indicator sum $\sum_{h\in I_E}\zeta^h$ is nonzero. Set
$n_0=\lfloor\log_2(m_0/9)\rfloor$. Let $G(n)$ count distinct length-$n$
words on this lap starting at an odd site and satisfying
$$
 2^n<(45/12)(3+1/N_0)^j
$$
for their odd count $j$. We have
$$
 \boxed{\displaystyle d\le\Lambda |I_{\max E}|
 \le 38\Lambda\sum_{k\ge0}2^{-k}G(n_0+k).}               \tag{17}
$$
Indeed summing the squared absolute indicator sums over all $d$-th roots
gives $d|I_E|$ by the geometric series, and each term is at most
$|I_E|^2$, proving the first inequality. From the arc identity preceding
(14) in L16167, starting at the odd minimum and ending at any maximal $E$,
the log increase is at most $\eta<1$. Hence $|I_{\max E}|\le 2m_0 Z$. In
(15), $F_i>0$ implies $r_{i,n_i}<45/12$. With $j$ odd departures the
product of the step ratios gives $r_{i,n_i}\ge 2^{n_i}/(3+1/N_0)^j$, so
only words counted by $G(n_i)$ contribute. Each word specifies a single
residue modulo $2^n$. Among its nine lifts to $[9,18)2^n$ exactly six are
units modulo three. Since the sites are distinct and $F_i\le45$, we have
$$
 2m_0 Z\le \frac{2m_0\cdot45\cdot6}{(2899/100)\cdot9}
 \sum_{n\ge n_0}2^{-n}G(n).
$$
Use $m_0<18\cdot2^{n_0}$ to obtain (17).

As a concrete joint exclusion, take a family with $G(n)\le C_0(1+n)^b$ for
fixed $b,C_0>0$, $\Lambda\le p^{\delta+o(1)}$ for a fixed $0\le\delta<1$,
and all residual irreducible degrees $p^{o(1)}$ or smaller. Then (13) and
(17) imply $d\le p^{\delta+o(1)}$ by convergence of the geometrically
weighted polynomial sum. Thus $H\ge p^{1-\delta-o(1)}$. At
$t=\lfloor p^\gamma\rfloor$ for any fixed $0<\gamma<1-\delta$, a bound
$K(t)\le(\theta/(\theta-1)-\epsilon)t$ with fixed $\epsilon>0$ excludes
all sufficiently long such cycles by (16). No general small bound on $\Lambda$ or $G$ is presumed.
