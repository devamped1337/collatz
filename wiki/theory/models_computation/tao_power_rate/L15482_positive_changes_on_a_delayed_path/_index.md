---
name: theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path
desc: |
  If x misses one through n+u, the positive change in reciprocal
  mass at date n somewhere on its next u sites controls 1/x up
  to a rapidly decreasing error in u. Norms of the change have
  limits on classes of paths agreeing at the same date. There
  is no upper bound here forcing a miss to end.
tags: []
sources: []
id: L15482
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2. Let tau be
  first time at 1, including zero, infinity for a miss. Set
  mu_n(y)=sum_(T^n x=y) 1/x, D_n(y)=[y<=2^n](mu_n(y)-mu_(n-1)(y)),
  c=ln(4/3)/2, E(u)=exp(-lambda ln^2 u), with fixed
  0<lambda<1/(4 ln(2/(2-log_2 3))). For integers n>=u>=2 and
  any x with tau(x)>n+u,
  1/x << max_(0<=j<u) D_n(T^(n+j)x)_+ + E(u).
  In particular a least miss m forces the maximum to be >>1/m
  at every n>=u=ceil(exp(C sqrt(ln(2m)))) for large absolute C.
  Fix 0<sigma<=1/128. Heads v satisfy 2^(sigma j) T^j v>=v
  for all j>=0. Let Gamma_v(h) sum v/x for T^h x=v with
  T^i x>2^(sigma(h-i))v for 0<=i<h. Put Gamma_v(-1)=0,
  g_v(h)=Gamma_v(h)-Gamma_v(h-1), a_v=lim_h Gamma_v(h)/v.
  For h>=0 let [v,h] be the eventual equality class of the sequence
  (T^(n-h)v)_(n>=h). For classes xi missing one sum over heads
  and h>=0 to get a(xi)=sum_([v,0]=xi) a_v and
  nu(xi)=sum_([v,h]=xi) g_v(h)/v.
  For every 1<=q<=infinity the l^q norms of D_n on y>2 and
  of its positive part there tend to ||nu||_q and ||nu_+||_q
  respectively, both comparable to ||a||_q. Each component C
  under meetings at unequal or equal dates has sum of a_v
  over its heads equal to c times its natural density.
  Fix 0<p<1 with sum_heads v^(-p)<infinity. For N>=n>=u>=2 and
  M>=2 take Y={T^n w: w head prime to three, w<=M, tau(w)>n+u}.
  Some fixed lambda' between lambda and its upper endpoint
  and H>=1 work uniformly in N,n,u,M. With
  psi(j)=exp(-lambda' (ln^2(exp(1)+j/H)-1)),
  f(z)=max_(0<=j<u) psi(j)[z in T^j Y] and B_N the sum in
  increasing x of (2[T^N x odd]-1)/x, one has
  |B_N| << 1+n+u+N(M^(p-1)+E(u)+(sum_(z>2) f(z)D_n(z))_+).
  The last positive part can be replaced by the sum of the
  ceil(M^p) largest positive entries of D_n on y>2, padding
  with zeros. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13901, L15479]
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_proof|_proof]]: Weight future visits by a summable function that decays slowly
at first. Partial summation keeps nonunit contributions
nonnegative up to an absorbable error. A finite truncation
then tests one delayed path.

[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/evidence/_index|evidence/]]: Check the strict rows, the partial summation, and signed
tests on overlapping path segments using exact fractions.

***

**A delayed path forces a positive change in reciprocal
endpoint mass on a short segment of that same path.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Let $\tau(x)$ be the first date at one, including date zero,
with infinity on a miss. Put $t_+=\max(t,0)$ and
$$
 \begin{aligned}
 \mu_n(y)&=\sum_{T^n x=y}1/x,\qquad
 D_n(y)=[y\le2^n](\mu_n(y)-\mu_{n-1}(y)),\\
 c&=\tfrac12\ln(4/3),\qquad E(u)=\exp(-\lambda\ln^2 u),\\
 0&<\lambda<\lambda_*=\frac1{4\ln(2/(2-\log_2 3))}.
 \end{aligned}
$$
Use $n\ge0$ for $\mu_n$ and $n\ge1$ for $D_n$. For every
pair of integers $n\ge u\ge2$ and every $x$ with
$\tau(x)>n+u$,
$$
       \frac1x\ll_\lambda
       \max_{0\le j<u}\big(D_n(T^{n+j}x)\big)_+ +E(u).          \tag{A}
$$
In particular, if there is a least miss $m$, take
$\lambda=\lambda_*/2$ and
$u=\lceil\exp(C\sqrt{\ln(2m)})\rceil$ with sufficiently
large absolute $C$. The maximum is $\gg1/m$ at **every**
$n\ge u$. This holds whether $m$ escapes or reaches a cycle,
and includes $3\mid m$.

### Norms on classes of paths

Fix $0<\sigma\le1/128$. Write $\mathcal H$ for the heads, the
sites $v$ with $2^{\sigma j}T^j v\ge v$ for all $j\ge0$.
Let $\mathcal H^*$ consist of those prime to three. Put
$\Gamma_v(-1)=0$ and for $h\ge0$ write
$$
 \Gamma_v(h)=
 \sum_{\substack{T^h x=v\\ T^i x>2^{\sigma(h-i)}v,\ 0\le i<h}}
    \frac vx,\quad
 g_v(h)=\Gamma_v(h)-\Gamma_v(h-1),\quad
 a_v=\lim_{h\to\infty}\Gamma_v(h)/v .
$$
The sum of $a_v$ over heads in each component $C$ under
meetings at possibly unequal dates is $c d_C$, where $d_C$
is the natural density of $C$.

For a positive start $v$ and an integer $h\ge0$, let $[v,h]$
denote the class of the sequence $T^{n-h}v$, $n\ge h$, under
eventual equality at equal $n$. On classes $\xi$ of misses put
$$
 a(\xi)=\sum_{\substack{w\in\mathcal H^*\\ [w,0]=\xi}}a_w,
 \qquad
 \nu(\xi)=\sum_{\substack{v\in\mathcal H,\ h\ge0\\ [v,h]=\xi}}
                  \frac{g_v(h)}v .
$$
With $D_n^*$ the restriction to $y>2$, for $1\le q\le\infty$,
$$
 \lim_n\|D_n^*\|_q=\|\nu\|_q\asymp\|a\|_q,\qquad
 \lim_n\|(D_n^*)_+\|_q=\|\nu_+\|_q\asymp\|a\|_q .             \tag{B}
$$
Use counting measure, with norm zero on the empty set.

### A finite test for harmonic parity

Take $0<p<1$ and a tilt satisfying
$\sum_{v\in\mathcal H}v^{-p}<\infty$. For instance, a
sufficiently small tilt works for each $p>H_2(1/\log_2 3)$
below one with $H_2$ the binary entropy in bits. Put
$$
 B_N=\sum_{x\ge1}\frac{2[T^N x\text{ odd}]-1}x
$$
in increasing order of $x$. There are fixed
$\lambda<\lambda'<\lambda_*$ and $H\ge1$ such that, with
$\psi(j)=\exp(-\lambda'(\ln^2(\exp(1)+j/H)-1))$, the following
holds. For integers $N\ge n\ge u\ge2$ and real $M\ge2$ set
$$
 \begin{aligned}
 Y&=\{T^n w:w\in\mathcal H^*,\ w\le M,\ \tau(w)>n+u\},\\
 f(z)&=\max_{0\le j<u}\psi(j)[z\in T^jY],\\
 \mathcal P(t)&=\sum_z f(z)\exp(2\pi izt),\qquad
 \mathcal F_n(t)=\sum_{y>2}D_n(y)\exp(2\pi iyt).
 \end{aligned}
$$
Then
$$
 |B_N|\ll 1+n+u+
 N\left(M^{p-1}+E(u)+
    \left(\int_0^1\mathcal F_n(t)\overline{\mathcal P(t)}\,dt\right)_+
   \right).                                                     \tag{C}
$$
The integral is the real number $\sum_{z>2} D_n(z)f(z)$.
The test $\mathcal P$ uses $O(uM^p)$ frequencies and has
coefficient sum $O(M^p)$. In (C) the positive part can be
replaced by $Q_n(\lceil M^p\rceil)$, where $Q_n(L)$ sums
the largest $L$ entries of $(D_n^*)_+$, padding with zeros.
Constants may depend on the fixed $\lambda,\sigma,p$.

## What it says

Although the reciprocal weights involve all preimages, (A)
only has to inspect sites on the delayed orbit. The signed
change can be negative at some of them. A positive combination
of its values supported on the segment suffices. For (B),
classes can distinguish two paths in a common component
that only meet at unequal dates. At $q=\infty$ it follows
that the positive maximum itself converges.

## What it does not give

No upper bound in (A) forces the maximum to vanish. The
comparison (C) needs a saving on its signed tests as $M,u$
increase. Neither the existence of a miss nor the value of
its basin density follows.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (C)]]
uses the power $1-p$ of the global positive maximum with
an additional delay of $129\log_2(2X)$ for starts through $X$.
Here (A) uses the first power on the path itself and removes
this additional delay. L14170 takes norms at odd returns.
Here (B) uses every shortcut date and includes the first norm
and the positive part.

**The search behind “new”.** A search on 2026-12-26 of the
ledger, theory, research, and library Markdown for L13901,
harmonic endpoints, signed harmonic and reciprocal masses,
$D_n(y)$, $D_n(T^j x)$, $J_n^{1-p}$, and positive maxima
found the comparisons above and no matching path bound.
There was no outside literature search.

## Standing

Proved, tier 0, recorded by Plasma AI. A working argument
by an Astra writer gave the signed comparison, a path
bound for the least miss, a shifted bound for other delayed
starts, the norm limits, and the parity test. A separate
Astra reader, distinct from the writer and card author,
checked the whole argument and supplied the removal of the
extra delay. The Astra card author read the argument in full
and derived (A)–(C), including that sharpening, from the
stated inputs at their recorded standing. No step rests on
an underived reading of the working text. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
supplies the signed sources and component totals in §1 of
the [proof](_proof.md). Its
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/signed_row|strict arrival estimates (1), (3)–(5), (7), and (12)]]
give the uniform tails, weights, choice of tilt, signed
expansion, and joint bound by head and delay in §§1–5.
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]]
supplies the summable correction for harmonic parity at the
output cutoff and its lower comparison with mean delay in §5.
The orbit and norm bounds use only L13901.

## How to verify

Check that the summable majorant in §2 of the proof is
independent of $H$, including for nonunit heads. For (A)
check the case $u<2d$ separately. In §4 retain a finite
list before claiming equality of sites within classes.
For (C) the parity error has to be summable in time.
Run the [finite checks](evidence/_index.md).

## Roadmap

The missing upper bound is $\liminf_n\|(D_n^*)_+\|_\infty=0$.
By (A) it would suffice to show small positive changes on
segments chosen separately for each candidate miss.
