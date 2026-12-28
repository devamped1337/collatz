---
name: theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/_proof
desc: |
  A decomposition by last downward departures gives a square
  integrable density. A first odd step forces an excess in the
  scaled weight and excludes a wrong residue. Reading nested
  classes gives the iterates and smaller weight vectors.
tags: []
sources: []
created: 2026-12-26T08:16:08Z
updated: 2026-12-26T08:16:08Z
---

# theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/_index|the rank and recovery laws]]. We use the
walk and visitor estimates of [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]], the modular formula
and deadline of [[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]] and, only for the replacement
count on escape, the elementary bound of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]].

## 1. The law at the lower boundary

On a walk of maximum $M$ with $Z<\infty$, the visits from
zero to $M$ and the subsequent descent through every lower
level give $Z\ge3\cdot2^M-1$. Thus $G(t)$ is finite at each
finite $t$, since every maximum has mass one by L15447.
The total mass over all maxima is infinite. On each fixed
prefix of length $n$ the suffix measure under $\mu$ is
$2^{-n}\mu$. Under a ceiling $K$ above the prefix maximum
the cylinder rule gives $2^{-n}\mu_{K-S_n}$, and we let $K$
increase. Splitting off the first bit gives
$$
 2G(t)=G(2t)+G((t-9)/2)
$$
because $V$ becomes $V'/2$ or $9+2V'$ on the two branches.
Here $G(t)=0$ at $t\le0$.

First work under the probability $\mu_0$. Its paths go to
$-\infty$. Split at the last downward departures from
$0,-1,\ldots$. Each block is an excursion staying at or
below its starting level and ending there, possibly empty,
followed by one downward step. A specified excursion of length
$l$ has probability $2^{-l-1}$ and these excursions are
independent. Indeed for any finite list the specified prefix
is followed by a suffix with relative maximum zero. Thus a
list of excursions followed by the required last departures
has mass $2^{-n}$, since $\mu_0$ has unit mass.

For one excursion measured from zero set
$A=\sum_{i=0}^l2^{S_i}$ and $R=(A-1)/(3/2)$. The empty
excursion has probability $1/2$. Otherwise a downward step,
a lower excursion, a return up, and a second excursion give
two independent copies by the length probabilities. Hence
$$
 R=\begin{cases}
 0&\text{with probability }1/2,\\
 1+R_1/2+R_2&\text{with probability }1/2 ,
 \end{cases}\qquad
 Y=(Z-2)/(3/2)=\sum_{j\ge0}2^{-j}R_j
$$
in law with independent copies in each formula. The first
moment is finite from the bound on $\int Z\,d\mu_0$.

For the characteristic functions $\phi$ and $\psi$ of $R$
and $Y$ in the convention $e(t)=e^{2\pi it}$,
$$
 \phi(t)=\frac1{2-e(t)\phi(t/2)},\qquad
 \psi(t)=\prod_{j\ge0}\phi(2^{-j}t).
$$
Thus $\phi$ lies in the disk of center $2/3$ and radius
$1/3$. If $\Re e(t)\le0$, the denominator is at least
$\sqrt{4+4/9}-1/3$ in modulus, giving
$|\phi(t)|\le r=3/(\sqrt{40}-1)<141/250$.

Read the bits of a positive integer $m$ from low to high
and append a zero above the top one. At the last position
$i$ of each run in the original bits, counting from zero,
$m/2^{i+2}$ has fractional part in $[1/4,3/4]$. Use the
bound $r$ there and
$|\phi(t)|\le1/(2-|\phi(t/2)|)$ backwards over this run.
The product of the factors at indices two above its bit
positions is bounded for a run of length $l$ by
$$
 b_l=\frac r{1+(l-1)(1-r)}
$$
by telescoping the iterates of $x\mapsto1/(2-x)$. The
other factors have modulus at most one. Integrating the
decreasing tail after the second term gives
$$
 \sum_{l\ge1} b_l^2\le r^2
 \left(1+\frac1{(2-r)^2}+\frac1{(1-r)(2-r)}\right)<1 .
$$
A list of run lengths specifies the integer by the top one.
Summing the geometric series over list lengths proves
$\sum_{m\in\mathbb Z}|\psi(m)|^2<\infty$. The fractional
part of $Y$ therefore has an $L^2$ density by Fourier
series. The contributions from each unit interval are
nonnegative measures dominated by the total, and their
squared density norms sum to at most the squared norm of
the total. This gives an $L^2$ density on the whole line.

Its positivity set $E$ contains $m+E/2$ up to null sets
for every integer $m\ge0$, using $Y=R+Y'/2$ in law and
the excursion consisting of $m$ concatenated two-step
returns. Choose a bounded subset $E_0\subset E$ of positive
measure. For each $x>0$ the sets
$2^{-n}E_0+2^{1-n}\lfloor2^{n-1}x\rfloor$ lie in $E$ up
to null sets, within $O_{E_0}(2^{-n})$ of $x$, and have
measure $2^{-n}|E_0|$. No $x>0$ is a density point of the
complement. For $\mu$ restricted to maximum $j$, split at
the first visit to $j$. The remaining suffix has law $\mu_0$
relative to $j$. Thus the density of $Z$ there is a probability
mixture of translates of that of $2^j Z$ under $\mu_0$, with
norm at most $2^{-j/2}$ times the original norm. Sum over
$j$ and use the affine relation for $V$.

The Fourier estimate has the exact logarithmic threshold
$$
 \sum_{m\in\mathbb Z}(\log(2+|m|))^s|\psi(m)|^2<\infty
 \quad\Longleftrightarrow\quad s<1\qquad(s\ge0).
$$
For $0<s<1$ charge the power of the length to the individual
runs by subadditivity. Then $\sum l^s b_l^2<\infty$, and
the other runs give the convergent series with the number
of possible marked runs as a factor. Conversely $\psi(1)\ne0$
by nonvanishing of $\phi$ and summability of
$|1-\phi(2^{-j})|$ from the first moment. Also $\phi(1)\ne1$
as the four-step nested excursion has $R=3/2$. Iteration
at integer frequencies gives
$\psi(2^n)=\psi(1)/(1+n(1-\phi(1)))$, whose subseries
already diverges with the logarithmic weight at $s=1$.

The distribution equation gives $G(2t)=2G(t)$ on $0<t\le9$.
Thus $G(t)/t$ is a positive bounded periodic function of
$\log t$ on $0<t\le18$ by continuity and positivity. If it
were constant $c_0$, use
$G(x)=2G(x/2)-G((x-18)/4)$ successively on
$(18n,18(n+1))$. The slopes would equal $c_0 a_n$ with
$a_0=1$ and
$a_n=a_{\lfloor n/2\rfloor}-a_{\lfloor(n-1)/4\rfloor}/4$.
This gives $a_1=3/4$, $a_2=a_3=1/2$, $a_4=1/4$,
$a_8=1/16$, and $a_{16}=-1/16$, contradicting monotonicity.

## 2. The forced residue

For a visitor define $U_d=2+3P_H(d)-C_H(d)$ with $U_1=1$.
Set $U_d=\infty$ on a miss. Splitting off the first term
gives $U_d=4+U_{Td}/2$ at even sites and $U_d=1+2U_{Td}$
at odd sites above one. Induction to the hit gives
$U_d\ge8-7/d$, strengthened to $U_d\ge17-14/(Td)$ at
odd $d>1$. If $H(d)>k$, telescoping gives
$$
 U_d=A_k+C_k(U_{T^k d}-8),\qquad
 A_k=8+9\sum_{i<k,\ \xi_i=1} C_i .
$$
Indeed appending an even departure preserves $A_k$ and an
odd one adds $9C_k$. At the $(l+1)$st odd departure,
$C_i=2^{2l-i}\le2^l$. Thus if $j=J_k$,
$$
 A_k\le9\cdot2^j-1,\quad C_k=2^{2j-k}\le2^j .
$$

For $x_i=T^i d$ let $b_i=x_i-1$ and $a_i=1$ when $x_i$ is
odd, $b_i=3x_i$ and $a_i=4$ when even. By L14438, on a
visitor above one,
$$
 BW_q(d)=\min\left(\frac B d,
      C_H+\sum_{i<H}\frac{a_i C_i}{1+b_i/B}\right).
$$
Dropping the denominators gives $U_d$, since
$a_i C_i=5C_i-2C_{i+1}$. Misses are capped at $1/d$.

First take $0<t<18$. Any label in the test has
$BW_q(d)=O(2^j)=o(B/d)$, so it improves. Formula (9) in the proof of L14438 gives
$BW_q(d)\ge1+3P_H/2$ on improvement. Hence $P_H=O(2^j)$,
$U_d=O(2^j)$ and $C_i=O(2^j)$ through the hit. The
inequality $T^i d\le d C_i$ follows at each step, so
$\max b_i\ll X2^j$. Comparing positive terms in the exact
formula gives
$$
 0\le U_d-BW_q(d)\ll X4^j/B=o(C_k2^{-s}).
$$
The upper bound $BW_q(d)\le U_d$ holds on the entire
interval, whether or not improvement occurred. All sites
through $k+s+1$ tend uniformly to infinity by
$T^i d\ge d2^{-i}$.

If the first odd departure from $T^k d$ is at date $l<s$,
then $U_{T^k d}-8\ge(9-o(1))2^{-l}$, contradicting the
test since $t<18$. Thus $2^s\mid T^k d$, exactly the
congruence on $(d-a)/2^k$ by the affine displacement
formula. On this smaller class put $z=T^{k+s}d$.
Then $U_d=A_k+C_k2^{-s}(U_z-8)$. The condition $U_z-8<t$
suffices and $U_z-8<t+o(1)$ is necessary.

The $z$ occupy one class modulo $3^j$ in
$(2^{w_*-1},2^{w_*}]$ up to $O(1)$ endpoint changes by
the same affine formula. For the stated $\eta$ we have
$w_*\ge v/4-(k+s)\ge15v/64$ and $w_*\le v+\theta k$.
Thus $w_*\asymp v$ and $j\le\epsilon(w_*-1)$ for large $q$.
A fixed ceiling covers both tests since $U_z\ge2^{M(z)}$
for $M(z)=\max_{0\le i\le H(z)}D_i(z)$ on visitors by
its positive sum. Apply the upper occupation
law at both endpoints. The limit for $U_z-8$ is that of
$3Z-6=V$ on the walk, since the terminal term vanishes.
The boundary is null by the density proof. Subtraction gives
the stated count, since $2^{w_*}/3^j=X/2^{k+s}$.

At $t=18$ with $s\ge1$ the count is exactly the one for
$t'=9$, $s'=s-1$. The height becomes $w_*+1$ and the same
equivalent follows by $2G(9)=G(18)$. For $s=0$ the argument
uses no forced step and applies directly at $18$ as well.

The forced residue can fail at that endpoint. Take odd
$h\to\infty$, $d=(2^{h+1}-1)/3$,
$X=d$, $B=2^{3h}$, $k=0$, $s=1$. These parameters satisfy
the growth conditions. The odd $d$ has $Td=2^h$ and
$BW_q(d)\le U_d=17-14/2^h<17=A_0+18/2$, violating the
forced evenness.

## 3. Reading iterates from the order

Use $t=1$. Since $G(1)>0$ and $w_*\asymp v$, the count
exceeds $\lfloor X/(2^{k+s}v)\rfloor$
for all large moduli. Therefore that many first ranks in
the class sorted by increasing weight satisfy the same
residue, regardless of ties. Take $K\to\infty$,
$3K\le\eta v$, $X=B/2^{4K}$, and $s=2K$ for all
$0\le k\le K$. Here $X2^{k+s}/B\le2^{-K}$ and $X\ge B^{1/4}$.
For any $1\le a\le2^K$ select any one such label $d_k$
from its class at each precision. With $t_k=(d_k-a)/2^k$,
$$
 \xi_k=t_k\bmod2,\qquad
 T^k a=(-3^{\sum_{i<k}\xi_i} t_k)\bmod 2^{2K}.
$$
Indeed the least nonnegative remainder is the exact value
since $T^k a\le(3/2)^K(2^K+1)-1<2^{2K}$ for large $K$.

Keep a common tie order and use the same number
$\lfloor X/(2^{3K}v)\rfloor$ of initial ranks at each
precision. If $\xi_k=0$ all the chosen labels remain in
the child of $a$, hence are still first. If $\xi_k=1$ they
all leave it. There are exactly $J_K(a)$ replacements.
This is $K/2+O_a(1)$ for a visitor, at least
$K/\log(3+1/m)$ at the least miss, and at least
$K/\theta-O_a(1)$ on escape. Indeed
$2^K T^K a/a=\prod_{i<K,\,\xi_i=1}(3+1/T^i a)$.
At the least miss all sites are at least $m$. On escape
L14150 and dyadic summation bound the sum of their reciprocals,
so the product is $O(3^{J_K})$.

For every odd $r\ge81$ with $r+1\le2^{K/5}$, improvement
at $2\le d\le r$ requires $H(d)<\log d+4\log(r+1)\le K$
by L14438. If the readout shows no hit, use the cap.
Otherwise use the exact formula with clipping. The entry
at one equals $1/(r+1)$. This determines all those vectors
including their maximizers and ties. Taking
$K=\lfloor\eta v/3\rfloor$ reaches a positive power of $q$.

For $N$ large with $3N\le K$, $1\le a\le2^{N/10}$, and
$1\le p\le N/2$, agreement of parities at $i,i+p$ for
$N\le i<2N$ is equivalent to $T^{N+p}a=T^N a$.
Agreement forces divisibility of the difference by $2^N$
while its magnitude is at most
$2(a+1)(3/2)^{3N/2}=o(2^N)$ since
$1/10+(3/2)(\theta-1)<1$. Equality gives agreement in the
other direction.
