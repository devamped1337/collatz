---
name: theory/g0_cycles/L15951_counts_at_fixed_prime_support/_proof
desc: |
  Lift powers above the radical, detect a primitive
  frequency by differences in each prime coordinate,
  and sum the second moments by reduced denominator.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15951_counts_at_fixed_prime_support/_proof

***

Use the [[theory/g0_cycles/L15951_counts_at_fixed_prime_support/_index|notation of the statement]].
Write $H_d$ for the powers of two modulo $d$.

## 1. Lifts

For $p^k\Vert m$, any exponent giving one modulo $p^k$
is a multiple of $n_p$. If $v_p(u-1)=w\ge1$, binomial
expansion gives $v_p(u^p-1)=w+1$. Indeed the linear
term has valuation $w+1$, the intermediate terms at
least $2w+1$, and the final term $pw>w+1$ since $p$
is odd. Raising to a positive exponent prime to $p$
instead preserves $w$. Thus
$$
 n_{p^k}=n_p p^{\max(0,k-w_p)}.
$$
Take least common multiples. Growth at another prime
$q$ adds only powers of $q$ to its order, so
$v_p(n_m)=\max(b_p,k-w_p)$. Outside the support of
$m$ the valuations agree with those of $n_R$.
Hence $n_D=n_R$ and $n_m=h n_R$.

Reduction maps $H_m$ onto $H_D$, with $h$ preimages
of each value. These are all possible residue lifts.
Each orbit value corresponds to one exponent in a
complete period. In a solution modulo $D$ lift the
first $r-2$ powers independently. The last power has
coefficient one, and its required lift is unique.
This gives (1), including $r=2$.

## 2. The least period

Write $e_d(u)=\exp(2\pi i u/d)$ and
$A_d(a)=\sum_{x\in H_d}e_d(ax)$. At $d=D$ reduction
of $H_d$ modulo $R$ is injective. Take the product
of local functions on the Chinese remainder coordinates
$$
 f(x)=\prod_{p^e\Vert d}
 \left(\mathbf1_{x\equiv1\bmod p^e}
       -\mathbf1_{x\equiv1-p^{e-1}\bmod p^e}\right).
$$
On $H_d$ a nonzero value requires $x=1\bmod R$.
For $e=1$ the second choice is zero modulo $p$ and
impossible for a unit. For $e>1$ both choices give
one modulo $p$. Thus $\sum_{H_d} f=1$.
Each local factor has Fourier coefficient zero at
every frequency divisible by $p$, since the two
points then have the same phase. Products of the
remaining characters have order $d$ by coprimality.
Expanding $f$ proves $A_d(a)\ne0$ for some unit $a$.

In fact all unit frequencies work. Here are details
of the conjugacy argument. Factor $X^d-1$ into monic
irreducibles over the rationals. Their coefficients
are integral, since after clearing denominators and
removing contents the product is primitive by reduction
modulo each prime, hence equals $X^d-1$ up to sign.
If a primitive root $z$ and $z^q$ for a prime $q\nmid d$
lay in different factors $F,G$, then $F$ would divide
$G(X^q)$. Modulo $q$ the latter is $G(X)^q$. The two
monic factors would share a nonconstant factor there,
impossible since $X^d-1$ has no repeated roots modulo
$q$. Iteration over the prime factors of a unit
representative puts all primitive roots in one factor.
So the integer polynomial $\sum_{x\in H_d}X^x$ with
least nonnegative representatives vanishes on either
all or none of them.

For any modulus $d\mid m$, independence gives
$$
 \sum_{\rho\bmod d}V_\rho(r,d)e_d(a\rho)
 = e_d(a3^{r-1})\prod_{j=0}^{r-2}A_d(a3^j).          \tag{3}
$$
At $d=D$ this is nonzero for $a=1$, since three is
a unit. Translation by any period must fix this
coefficient, forcing that period to be divisible by
$D$. Now (1) proves (a).

## 3. Divisor moments

Let $M_d$ be the sum of $|A_d(a)|^2$ over units modulo
$d$, with $M_1=1$. Orthogonality gives $d n_d$ for
the sum over all frequencies, by counting equal pairs
in $H_d$. For $t\mid d$ the characters of order $t$
have indices $c=(d/t)a$ with $a$ a unit modulo $t$.
Then $e_d(cu)=e_t(au)$ and periodicity gives
$A_d(c)=(n_d/n_t)A_t(a)$. In particular at $d=35$,
$t=7$, $c=5$, division gives $a=1$. Direct reduction
of $c$ would replace the phases indexed by $1,2,4$
with those indexed by $5,3,6$. The sums differ by
Section 2's conjugacy argument, since their difference
polynomial has degree six and zero constant term and
cannot vanish at all six primitive seventh roots.

Partition the full moment by $t$ and invert to get
$$
 d/n_d=\sum_{t\mid d} M_t/n_t^2,\qquad
 M_d=n_d^2\sum_{t\mid d}\mu(d/t)t/n_t=n_d G_d .
$$
For $d\nmid D$ dividing $m$, every unit $a\bmod d$
gives $A_m((m/d)a)=0$. Indeed each complete fiber over
$H_D$ sums a geometric progression of length $h$ with
ratio $e_d(aD)\ne1$ and $h$th power one. Thus $M_d=0$.
Applying this with ambient modulus $d$ itself when
$D(d)<d$, and Section 2 when $D(d)=d$, proves the
positivity test.

Each unit orbit under doubling has length $n_d$,
and $A_d$ is constant along it. Hence
$|A_d(a)|^2\le M_d/n_d=G_d$ on units. Invert (3)
at modulus $m$. The zero frequency gives $n^{r-1}/m$.
For $c=(m/d)a$ with $d>1$, retain the phase
$e_m(c(3^{r-1}-\rho))$ until taking absolute values.
In the relative deviation the terms at $d$ contribute
in absolute sum at most
$$
 \frac{1}{n_d^{r-1}}\sum_{a\bmod d}^{*}
 \prod_{j=0}^{r-2}|A_d(a3^j)|
 \le\frac{1}{n_d^{r-1}}\sum_{a\bmod d}^{*}|A_d(a)|^{r-1}
 \le\frac{G_d^{(r-1)/2}}{n_d^{r-2}} .
$$
The star selects units. Hölder gives the first inequality
since powers of three permute these units. For $r=3$
use the second moment directly. For $r>3$ bound the
extra $r-3$ factors by $\sqrt{G_d}$ each. Summing
proves (2). Formula (1) and $n_m=h n_D$ give the
claimed invariance of the left side.

## 4. Equality and coverage

At $r=3$ the moment identity with $d=m$ gives the sum
$m/n-1$. The count is $|H_m\cap(u-3H_m)|$ for
$u=\rho-9$, between $\max(0,2n-m)$ and $n$. The
negative deviation from $n^2/m$ is at most
$\min(n^2,(m-n)^2)/m<n(m-n)/m$ since $m$ is odd
and $0<n<m$. Hence equality requires $u-3H_m=H_m$.
Conjugating doubling by the permutation $x\mapsto u-3x$
of $H_m$ gives $y\mapsto2y-u$. Therefore $H_m-u=H_m$
and $-3H_m=H_m$. Conversely $u=0$ works whenever
$-3\in H_m$.

A sum below one in (2) forces positivity. For a direct
threshold at modulus $D$, begin with $S_1=\{1\}$ and
iterate $S_{j+1}=3S_j+H_D$. This gives the represented
residues at $j+1$. The translates $3S_j+1$ and
$3S_j+2$ each have size $|S_j|$ and cannot coincide
unless $S_j$ is full, since one generates the additive
group. Thus $S_D$ is full and stays full. Apply (1)
and bound $D$ by $\prod_{p\mid R}p^{w_p+b_p}$.
The positivity indicator then has period one although
the count has least period $D>1$.

At $127$ the order is seven and $G_{127}=120>7^2$.
The sum exceeds one for every $r\ge3$. At $r=2$,
a represented residue gives relative deviation
$120/7>\sqrt{120}$, so (2) itself would fail.
The [[theory/g0_cycles/L15951_counts_at_fixed_prime_support/evidence/_index|finite checks]]
give coverage already at $r=5$ here. They compute the
examples at $55$ and $275$ by the same recursion,
adding multiplicities. At $25$ the sum for $r=4$ is
$1/16$ since $D=5$, $n_5=4$ and $G_5=1$. For the
boxed comparison simply tally
$27+9\cdot2^a+3\cdot2^b+2^c$ over $1\le a<b<c\le7$.
