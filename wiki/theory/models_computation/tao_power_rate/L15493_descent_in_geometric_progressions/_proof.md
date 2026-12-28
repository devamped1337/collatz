---
name: theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/_proof
desc: |
  At each character conductor split the parity word in half.
  Bound the first block by survival from the starting height and
  the reversed second block by survival from its ending height.
  Average the character on a smoothed interval of exponents.
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/_proof

***

This proves [L15493(a)](_index.md) by elementary estimates.
[Local words](windows.md) proves (b) and (c) using the identities
in §1 and, for the two longer ranges, Korobov's Theorem 4.
Use the card's notation throughout.

## 1. Residues and words

For a word $U$ of $\ell$ parities with ones at
$0\le i_1<\cdots<i_j<\ell$ put
$$
 u(U)=\sum_{h'=1}^j 2^{i_{h'}}3^{-h'}.
$$
Iterating the affine branches on a start $x$ with this word gives
$$
 T^\ell x=3^j 2^{-\ell}(x+u(U)).
 \tag{1}
$$
In particular $x\equiv-u(U)\pmod{2^\ell}$, using odd denominators
by inversion. Every word corresponds to exactly one residue.
Indeed, fixing the first letter makes the first iterate an affine
function of the remaining quotient with odd slope, so induction
gives the bijection. Speak of the word of a residue using any
positive representative.

For the bases of the card $q^2-1$ has valuation three at two.
Repeated squaring gives
$$
 v_2(q^{2^j}-1)=j+2\qquad(j\ge1),
 \tag{2}
$$
since each further factor $q^{2^j}+1$ has valuation one. Raising
an odd integer to an odd power preserves the valuation of its
difference from one.
Modulo $2^s$ for $s\ge3$, the order of $q$ is $M_s=2^{s-2}$
and $-1$ lies outside its powers already modulo eight. Thus
every odd class has a unique form $\pm q^h$ with $0\le h<M_s$.

## 2. From no descent to words above a barrier

The positive starts $x_n<2^v t$ account for $O(1+v+\log(1+t))$ terms.
Indeed the difference between values with exponents $m$ apart
is at least $3^m-1$ regardless of $b$. On a remaining exponent
passing the test in (a), every $T^i x_n$ through date $t$ is
at least $t$. The excess of $\log(T^i x_n/x_n)$ over
$\theta J_i(x_n)-i$ is therefore at most
$$
 \sum_{\substack{0\le j<i\\T^j x_n\ \mathrm{odd}}}
 \log(1+1/(3T^j x_n))\le 1/(3\ln 2)<1 .
$$
Thus $J_i-pi\ge-p(v+1)$ through date $t$.

Let $W_t(d)$ be the words with $S_i=J_i-pi\ge-d$ through $t$,
where $d\ge1$. We will apply the bounds with $d=1+pv$.
Under independent Bernoulli $p$ bits, each word with $S_t=w$
has probability $2^{-ht}z^w$.

For the walk $X_i=S_i$ or $X_i=-S_i$, we have
$$
 \Pr(\min_{i\le m} X_i\ge-u)\ll(1+u)/\sqrt{1+m}\qquad(u\ge0).
 \tag{3}
$$
Indeed for $m\ge1$ stop at the first exit from $[-u,\sqrt m)$ or
at $m$, whichever comes first. With $\tau$ this time,
$\mathbb E X_\tau=0$ and
$\mathbb E X_\tau^2=p(1-p)\mathbb E\tau$. This follows by summing
increments and squared-position increments, since each step is
taken according to the previous bits alone. Now
$-u-1\le X_\tau\le\sqrt m+1$. The probability of upper exit is
at most $(u+1)/\sqrt m$ by the first moment. Taking expectations
in $(X_\tau+u+1)(\sqrt m+1-X_\tau)\ge0$ gives
$p(1-p)\mathbb E\tau\le(u+1)(\sqrt m+1)$, bounding the
probability of $\tau=m$ by the same order. This proves (3).

For an endpoint $w\ge-d$, the first $\lfloor t/3\rfloor$ steps
must stay above or at $-d$. The last $\lfloor t/3\rfloor$ steps,
read backwards as a fresh sum of their increments, must stay at
most $w+d$. Given these bits, the independent middle sum must hit
one point. Its largest atom is $O((1+t)^{-1/2})$, since for $m$
letters every atom is bounded by
$$
 \int_{-1/2}^{1/2}(1-4p(1-p)\sin^2(\pi x))^{m/2}\,dx
 \ll (1+m)^{-1/2}
$$
by Fourier inversion and $\sin(\pi |x|)\ge2|x|$. Applying (3)
twice and multiplying by $2^{ht}z^{-w}$ gives
$$
 |W_t(d)|\ll (1+d)z^d\,2^{ht}(1+t)^{-3/2}.
 \tag{4}
$$
Here the sum of $(1+w+d)z^{-(w+d)}$ over the possible $w$ is
bounded uniformly, as $z>1$ and the nonnegative $w+d$ are
spaced by one.

## 3. A character sum at the conductor

Write $e(x)=\exp(2\pi i x)$ and $w_t(x)$ for the length-$t$
parity word. Let $\chi$ be a multiplicative character of the odd
classes modulo $2^t$, extended by zero to even integers. Suppose
$2^s$ is the smallest modulus through which it factors and
$4\le s\le t$. Then
$$
 \left|\sum_{\substack{x\bmod 2^t\\w_t(x)\in W_t(d)}}
             \chi(x-b)\right|
 \ll \sqrt{(1+d)z^d}\,2^{t-s+as}(1+s)^{-1/2}.
 \tag{5}
$$

Only the first $s$ bits affect the character. For each admissible
prefix ending at $S_s=w$, the number of possible continuations
is at most $2^{t-s}$ and depends only on $w$. This permits us to
sum the characters before taking absolute values at fixed $w$.

Split $s=\ell+k$ with $\ell=\lceil s/2\rceil$. For the first
block $U$ with $j$ ones, (1) gives
$$
 x-b\equiv c_U+2^\ell 3^{-j}y\pmod{2^s},\qquad
 c_U=-u(U)-b,\qquad y=T^\ell x\bmod 2^k.
$$
Omit even $c_U$. Since $2\ell\ge s$, multiplication of
$1+2^\ell y$ corresponds to addition of $y$ modulo $2^k$.
The restriction of $\chi$ to this subgroup sends $1+2^\ell y$
to $e(my/2^k)$ with $m$ odd. Otherwise it kills $1+2^{s-1}$
and hence factors through $2^{s-1}$. Thus
$$
 \chi(x-b)=\chi(c_U)e(m 3^{-j}c_U^{-1}y/2^k),
$$
where the frequency in the last expression is read modulo $2^k$.
At fixed $j$ it has multiplicity at most $2^{\ell-k}$, since the
$c_U$ are distinct modulo $2^\ell$.

For given $w,j$ the number of ones in the second block is fixed.
Its admissible words are precisely those with this number of ones
whose reversed sums stay at most $w+d$. Their residues $y$ form a
common set for all surviving first blocks of weight $j$ and odd
$c_U$. Let $P_j,Q_j$ count these first and second blocks.
By Cauchy–Schwarz over the first blocks and orthogonality over
all frequencies modulo $2^k$, the character sum at $w,j$ is at
most
$$
 \sqrt{P_j\,2^{\ell-k}\,2^k Q_j}.
$$
Indeed the squared magnitudes of the Fourier sums on the common
set add up to $2^k Q_j$.

Write $p_j,q_j$ for the Bernoulli $p$ probabilities of the two
sets. Then $P_jQ_j=2^{hs}z^{-w}p_j q_j$. The first sets for
different $j$ are disjoint, as are the second sets, by their
different prescribed numbers of ones. Using (3) on both sides,
$$
 \sum_j\sqrt{p_jq_j}\le
 \sqrt{\sum_j p_j\sum_j q_j}
 \ll \sqrt{(1+d)(1+w+d)}\,(1+s)^{-1/2}.
$$
Since $2^{\ell/2+hs/2}\ll2^{as}$, summing over $w$ as in (4)
with the square root of the same summand, then accounting for
the possible continuations, proves (5).

## 4. Averaging on the exponent interval

Write $I=[B,B+N)$ on the integers. The nonnegative weight
$$
 V(n)=N^{-1}
 (\mathbf1_{[0,N)}*\mathbf1_{[0,2N)})(n-B+N-1)
$$
uses discrete convolution. It equals one throughout $I$ and
sums to $2N$. At a frequency $\alpha$, geometric summation gives
$$
 \left|\sum_n V(n)e(\alpha n)\right|
 \ll\min\{N,1/(N\|\alpha\|^2)\},
$$
with $\|\alpha\|$ the distance to the nearest integer. For
$\alpha=j/M$, $1\le j<M$, the sum of these bounds is $O(M)$.
The terms with distance $\le1/N$ cost $O(M)$. The others cost
$O((M^2/N)\sum_{j>M/N}j^{-2})=O(M)$.

Take $t\ge4$, since bounded $t$ gives bounded $N$. Expand the
function $\mathbf1_{W_t(d)}(w_t(u+b))$ on the odd classes $u$
modulo $2^t$ in multiplicative characters, with normalization
$2^{1-t}$. Evaluate at $u=rq^n$, using inverses for negative
$n$ occurring in the weight, and sum against $V(n)$.
For the characters factoring through eight, use (4) and the
total weight. For exact conductor $2^s$, $s\ge4$, the expansion
coefficient before normalization satisfies (5), also for the
conjugate character. There are two characters modulo $2^s$
for each value $\chi(q)=e(j/M_s)$ by (2) and the choice of sign
at $-1$. At exact conductor, $j=0$ is impossible since the image
of the powers modulo eight already distinguishes the two signs.
Thus each conductor costs at most the bound in (5) times
$O(2^{-t}M_s)$. Writing $C_t$ for the number of $n\in I$ with
$w_t(rq^n+b)\in W_t(d)$ on residues, this gives
$$
 C_t\ll N(1+d)z^d\,2^{-(1-h)t}(1+t)^{-3/2}
     +\sqrt{(1+d)z^d}\,2^{at}(1+t)^{-1/2}.
$$
The sum in $s$ is bounded by a constant times its last term
by geometric decay. Finally $1+t\asymp A$,
$2^{Dt}\asymp N/A$, and $z^{pv}=2^{v\log_3 z}$. With
$d=1+pv$ the bound in (a) follows, including the smaller starts
from §2.
