---
name: theory/g2_divergence/L16229_cost_moments_on_first_change_faces
desc: |
  Zero-cost tests on binary words from centered moments
  and the number of forbidden dates. Exact second and
  fourth moments through 18 bits. The first unread digit
  has a large Fourier coefficient at 24 bits.
tags: []
sources: []
id: L16229
statement: |
  For f(x)=x+floor(x/8), let E(n) be the least x>=2
  with n iterated residues mod 8 in {0,1}. Mark each
  nonconstant binary k-word by its unique start below 8^k.
  Sum C=d(d-1) over the next T=n-k digits d, counting H
  forbidden dates. On a first-change face of N>=2 words
  with positive mean mu, a zero costs at least
  mu^(2p)(1+(N-1)^(1-2p)) in the sum of centered powers
  of degree 2p. At n=2^(k-1) every face passes the
  second-moment test for k=11,...,18. Every face passes
  the fourth-moment test at (k,n)=(16,256),(17,512),
  (18,512). Also sum P(H)^2<P(0)^2 over nonconstant
  words implies E(n)>=8^k, where P is the sum through
  degree p of the coefficients of (1+3z)^(T-H)(1-z)^H.
  For independent uniform octal digits, P/P(0)
  minimizes the mean square among polynomials in H of
  degree at most p with value one at zero, 1<=p<=T.
  [map: binary followers of 9/8]
status: proved
tier: 0
depends_on: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16229_cost_moments_on_first_change_faces

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16229_cost_moments_on_first_change_faces/_proof|_proof]]: Moment inequalities, the additive selection rule, and
an exact example at the first unread digit.

[[theory/g2_divergence/L16229_cost_moments_on_first_change_faces/evidence/_index|evidence/]]: Exact moments on every first-change face for 11 through
18 free or prescribed bits, and a two-list count at 24.

***

**Moments can certify that no marked word survives.**
The fourth moment works at some lengths for which the
second moment fails by a factor greater than seventy.

## Statement

Write $f(x)=x+\lfloor x/8\rfloor$, $d_i=f^i(x)\bmod8$.
A digit is legal if it is zero or one. Let $E(n)$ be
the least $x\ge2$ whose first $n$ digits are legal.
Mark each binary word of length $k\ge2$ by the unique
start in $[0,8^k)$ with those digits. The constant words
mark 0 and 1. The rest are mixed. On a first-change
face the initial run and the bit after it are fixed,
so the prefix is $0^j1$ or $1^j0$, $1\le j<k$.
For $n=k+T$, continue to read **after** the first exit.
Put
$$
 C=\sum_{i=k}^{n-1} d_i(d_i-1),\qquad
 H=\#\{k\le i<n:d_i\ge2\}.
$$
Either quantity is zero exactly for a survivor. Thus
positivity on all mixed words means $E(n)\ge8^k$.

**One face.** Take a list of $N\ge2$ nonnegative costs
of mean $\mu>0$. For each positive integer $p$ set
$$
 R_p=\frac{\sum |C-\mu|^{2p}}
              {\mu^{2p}(1+(N-1)^{1-2p})}.
$$
If $R_p<1$ the list has no zero. This is sharp given
the mean and this one centered moment for arbitrary real
nonnegative lists. For a singleton check its entry. A
zero mean fails. In particular
$R_1=(N-1)\operatorname{Var}(C)/\mu^2$.

For $11\le k\le18$ every face passes with $p=1$ at
$n=2^{k-1}$. At $k=17,18$ the largest ratios occur on
the face beginning $10$, respectively
$$
 \frac{1889294381753059393}{3528971198648028225},
 \quad
 \frac{1943397992470688984385}{3614628107273961499969}.
$$
At $k=17$ the maxima at $n=32768,36044,39321$ are
$1.06501314,0.97486499,0.89217383$ to eight decimals.
The following entries are maxima rounded to six decimals.
$$
 \begin{array}{cc|rr}
 k&n&R_1&R_2\\ \hline
 16&256&72.921575&0.969921\\
 17&512&71.441181&0.467491\\
 18&512&142.407900&0.927639
 \end{array}
$$

**The whole set.** For $1\le p\le T$ put
$$
 P(h)=\sum_{j=0}^p[z^j]\left(1+3z\right)^{T-h}(1-z)^h,\qquad
 K=P(0)=\sum_{j=0}^p3^j\binom Tj .
$$
The single inequality
$$
                   \sum_{\rm mixed}P(H)^2<K^2                 \tag{1}
$$
implies $E(n)\ge8^k$. It uses correlations on at most
$2p$ dates. In the comparison model of independent
uniform octal digits, $P/K$ minimizes the mean square
among polynomials of degree at most $p$ taking value
one at zero. The minimum is $1/K$.

**If the tests persist.** Success on all mixed words for
unbounded $k$ at any finite horizons implies $E(n)\to\infty$.
If $n=O(2^{k/p})$ works for every large $k$ and a fixed
$p$, then $E(n)\gg n^{3p}$ at all large lengths. At
$T=k$, $p=\lfloor k/3\rfloor$, even an upper estimate
$(2^k-2)K\exp(o(k))$ on the left of (1) would give
$E(2k)\ge8^k$. We have no such estimate.

## What was on file and what is new

The [[research/kills_and_linear_floor/open_leads|face test]]
uses the variance and the absolute sum of the Walsh
coefficients. In [issue 63](https://github.com/plasma-ai/collatz/issues/63)
r0c0y identifies the sharp second-moment interpretation,
reports the variance tests through 18 bits and a fourth
moment at $(16,256)$, flags a 24-bit bias, and proposes
an additive Fourier approach. For the additive product
compare [[theory/g2_divergence/L14056_short_intervals_for_binary_followers/_proof|L14056]].
The [[theory/g2_divergence/L16229_cost_moments_on_first_change_faces/_proof|proof]]
derives the sharp moment condition, (1), and the exact
selection of Fourier frequencies. It also computes the
first unread digit at $k=24$ and explains the symmetry
of its large first harmonic. The expansion uses additive
characters of residues. The characters of
[[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_index|L15045]]
are applied to logarithms.

## What it does not give

The digit model predicts a variance ratio tending to
$15/28$ on the largest faces at $n=2^{k-1}$. We do not
know this limit for the map. Positive costs in this
problem concern just the two blocks $101,110$ with odd
endpoints. The results give no exclusion of all divergent
orbits.

## Standing

Proved, tier 0. The tests and the finite calculations
are independent of any distributional hypothesis. An
independent mathematical reader (GPT-6) checked the
formulas, recomputed the histogram, and checked the
moments against the enumerated costs, with a separate
calculation on selected orbits.

## How to verify

See the [[theory/g2_divergence/L16229_cost_moments_on_first_change_faces/evidence/_index|integer computation]]
for the table, the first unread digit, and small examples.

## Roadmap

For $p=1$ the proof gives the precise signed pair sum
needed in (1). Bounds that retain only the absolute
values of the individual Fourier terms lose the location
of the two fixed starts.
