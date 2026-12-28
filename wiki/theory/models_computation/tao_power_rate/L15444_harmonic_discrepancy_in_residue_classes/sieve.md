---
name: theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/sieve
desc: |
  Bound prime counts on short segments and the number of
  prime fractions in a short arc. Smoothing a uniform prime or
  a product of two factors gives a bounded second moment on the
  corresponding integer interval. Either factor may be prime.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/sieve

***

The [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_proof|harmonic tail in L15444]]
uses the first two sections. The last section controls the
sampling weights in the [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/products|product estimate]].
All prime bounds needed here follow from elementary counting.

## 1. Counts on an interval

Write $B(d)=d/\varphi(d)$ for $d\ge1$. For each fixed $k>0$,
$$
 \sum_{d\le x}B(d)^k\ll_k x,\qquad B(d)\ll\ln(2d).
$$
Expand $B(d)^k$ over squarefree divisors using
$(1-1/p)^{-k}-1=O_k(1/p)$. The mean is bounded by a product
of $1+O_k(1/p^2)$. Also $B(d)=\sum_{s\mid d}\mu^2(s)/\varphi(s)$
with $\mu$ the Möbius function, so the second bound follows by
partial summation of the first with $k=1$.

Let $\vartheta(x)=\sum_{p\le x}\ln p$ over primes.
The primes in $(n,2n]$ divide $\binom{2n}n$, which is between
$4^n/(2n+1)$ and $4^n$. Summing the upper bound on successive
halvings, allowing $O(\ln x)$ per rounding, gives
$\vartheta(x)\le2x\ln2+O(\ln^2(2x))$. The primes at most
$\sqrt{2n}$ contribute $O(\sqrt n\ln(2n))$ to the log of the
binomial coefficient, since each power contributes at most once
in the factorial formula. Larger primes occur at most once
and those in $(2n/3,n]$ do not occur. Subtracting
$\vartheta(2n/3)$ and the small-prime error from the lower
bound gives $\vartheta(2n)-\vartheta(n)\gg n$. Thus $[R,2R)$
contains $\asymp R/\ln R$ primes as $R\to\infty$.
Furthermore
$$
 \sum_{p\le x}\frac{\ln p}{p}=\ln x+O(1),\qquad
 \sum_{p\le x}\frac1p=\ln\ln x+O(1) \qquad(x\ge3).                \tag{1}
$$
Indeed in $\ln(\lfloor x\rfloor!)$ replacing the exponent
of each prime by $x/p$ costs in all
$O(\vartheta(x)+x\sum_{p}\ln p/(p(p-1)))=O(x)$.
Compare the factorial sum with the integral and apply
partial summation for the second estimate.

We use one upper bound sieve. Take squarefree $d$ prime to
an integer $K\ge1$. Suppose a finite list of integers has
$A u(d)+O(E d)$ elements divisible by $d$, for $d\le z^2$,
where $u$ is multiplicative and on the allowed primes one
of the following three rules is used throughout.
$$
 \begin{array}{c|ccc}
   u(p)&1/p&2/p&2/p-1/p^2\\
   m&1&2&2
 \end{array}
$$
For the middle rule require $2\mid K$. The number avoiding
all allowed primes through $z\ge2$ is at most
$$
       O\left(A B(K)^m/(\ln z)^m+E z^6\right).                 \tag{2}
$$
In sums below use only the indicated squarefree numbers.
Let $k(d)=\prod_{p\mid d}(1/u(p)-1)$,
$G=\sum_{d\le z}1/k(d)$ and choose coefficients by
$$
  \sum_{d\le z,\ s\mid d}\lambda_d u(d)
                  =\frac{\mu(s)}{G k(s)}\qquad(s\le z).
$$
Inversion gives $\lambda_1=1$ and
$|\lambda_d|\le1/u(d)\le d$. On every survivor the square
of the sum of $\lambda_d$ over divisors is one. Summing these
squares over the list gives $A/G+O(E z^6)$, by
$$
 u(\operatorname{lcm}(d,e))
   =u(d)u(e)\sum_{s\mid\gcd(d,e)}k(s).
$$
For fixed small $\epsilon>0$ expand the product of
$1+1/k(p)$ over $p\le z^\epsilon$, $p\nmid K$.
With these positive weights normalized, the expected log
of the product of selected primes is
$\sum u(p)\ln p\le 2\epsilon\ln z+O(1)$ by (1).
At least half the weight is on $d\le z$ for large $z$.
Each factor is at least $(1-1/p)^{-m}$, so the harmonic
series up to $z^\epsilon$ gives
$G\gg(\ln z)^m/B(K)^m$. This proves (2), with bounded $z$
absorbed by the constant.

On an interval of $N$ consecutive integers, a linear form
of positive slope $d$ in a reduced class modulo $d$ takes
prime values exceeding $N^{1/12}$ at most
$O(N B(d)/\ln N)$ times for $N\ge2$. Take $z=N^{1/12}$,
$K=d$, $A=N$, $E=1$ with the first rule when $z$ is large.
For two linear forms of positive slopes $d,e$ and nonzero
determinant $b$ of the two coefficient rows, the count
with both prime values exceeding $N^{1/12}$ is
$$
                 \ll N B(2de|b|)^2/(\ln N)^2.                 \tag{3}
$$
Use the middle rule on their product, omitting the primes
of $2de|b|$. Each remaining prime excludes two distinct
residues. The counting error for a squarefree modulus is at
most the number of its excluded residue tuples, at most
the modulus. Both bounds allow enlarging the interval to $N$
consecutive integers.

One consequence will transfer averages from integers to
primes. For a uniform prime $p$ in $[R,2R)$ add an independent
uniform integer $u$ from $0$ through $H-1$, where
$H=\lceil(\ln R)^3\rceil$. Then
$$
              R\sum_n\Pr(p+u=n)^2\ll1 .                       \tag{4}
$$
Indeed the number of ordered prime pairs at difference zero
is $O(R/\ln R)$ and for $0<|b|<H$ it is
$O(R B(2|b|)^2/(\ln R)^2)$ by (3). Sum over differences
and use at most $H$ shift pairs per difference, the first
mean bound with $k=2$, and the prime count.

## 2. Fractions on an arc

For $4M\le Z\le M^{5/4}$ set $A=2M/Z$.
Every arc of length $1/Z$ on the unit circle contains at most
$$
                    O(A M\ln(2/A)/\ln M)                       \tag{5}
$$
fractions $h/q$ with $q$ prime in $[M,2M)$ and $1\le h<q$.

Lift the center $\alpha$ to the line and write
$\alpha=a/d+u$ with $(a,d)=1$, $1\le d\le\sqrt M$,
$|u|\le2/(d\sqrt M)$, by the pigeonhole principle applied
to multiples of $\alpha$. After allowing integer translates
of the arc the condition implies $|\alpha q-h|\le A$ with
$q\nmid h$. Each $q$ has at most one numerator on the arc.
Set $H_0=\min(M,A/|u|)$, using $M$ at zero. We have
$H_0/d\gg M^{1/4}$. The one-form estimate therefore bounds
prime counts in each reduced class modulo $d$ on any segment of
length $\le2H_0$ by $O(H_0/(\varphi(d)\ln M))$, since we may
use $N=\lceil 2H_0/d\rceil+2$ and all the primes exceed $N^{1/12}$.

If $dA\ge1/4$, split $[M,2M)$ into $O(M/H_0)$ segments of
length at most $H_0$. On each, $a q\bmod d$ is a unit
in a circular interval of length $O(dA)$, since $u q$
varies by at most $A$. For $d\le A^{-2}$ count $O(dA)$
choices and use $B(d)\ll\ln(2/A)$. For $d>A^{-2}$ count
$O(A\varphi(d)+\tau(d))=O(A\varphi(d))$ by divisor
inclusion and exclusion. Here $A>d^{-1/2}$ and the divisor
count $\tau(d)=O_\epsilon(d^\epsilon)$ for every $\epsilon>0$,
by bounding $l+1$ by $p^{\epsilon l}$ at large primes and
using a constant per remaining prime. Each choice specifies
one class of $q$. Multiplying the three bounds gives (5).

Otherwise $b=aq-dh$ is nonzero, since $h/q$ is reduced and
$q>d$. The bound $|b+duq|\le dA<1/4$ permits $O(dM|u|)$
nonzero integers $b$, none at $u=0$. Each fixes one class and
a segment of length at most $2H_0$ after intersection with
the octave. Apply the same prime count, using
$H_0|u|\le A$ and $B(d)\ll\ln(2/A)$. This proves (5).

## 3. Products on two large scales

Let $R\ge S$, $RS=X$, $S\ge X^\epsilon$ for fixed $\epsilon>0$.
Independently sample $r,s$ at scales $R,S$, each uniformly
among the integers or among the primes in its half-open octave.
For $0<\tau<\epsilon/10$ put $H=\lfloor X^\tau\rfloor$,
and take an independent uniform integer $0\le u<H$. We claim
$$
             X\sum_n\Pr(rs+u=n)^2\ll_{\epsilon,\tau}1.           \tag{6}
$$
Write $b_R=\ln R$ in the prime case and $1$ otherwise, and
similarly $b_S$. It suffices to count
$O_{\epsilon,\tau}(X H/(b_R b_S)^2)$ quadruples with
$|rs-r's'|<H$, since each quadruple permits at most $H$ shift
pairs. The zero difference costs $O(X\ln(2S))$ even without
primality. Indeed for $s=g v,s'=g w$ with $\gcd(v,w)=1$
we need $(r,r')$ proportional to $(w,v)$. For each $g$
there are $O((S/g)^2)$ choices of $v,w$ and $O(Rg/S)$
possible multiples. This cost is absorbed.

**When $R/S>H^{1/24}$.** At a fixed nonzero difference $t$,
write $s=g v,s'=g w$ as above. We have $g\mid t$. From
$vr-wr'=t/g$ the large factors are linear forms with slopes
$w,v$, on a segment contained in $N\asymp Rg/S$ consecutive
indices. The absolute determinant is $|t|/g$. Since
$\ln N\gg_\tau\ln X$ and $N\ll R$, (3) or plain counting
bounds the number by
$$
          \ll_\tau \frac{R g}{S b_R^2}\,B(2vw|t|)^2 .
$$
For integer small factors use $B(uv)\le B(u)B(v)$ and
the mean bound in §1 on $v,w$. Summing $1/g$ over divisors
of $|t|$ costs at most $B(|t|)$. For prime small factors
$g=1$ because $H<S$ and $g\mid t$, and $B(vw)$ is bounded.
Count $O((S/\ln S)^2)$ such pairs. The total in either case
is $O_\tau(X B(|t|)^3/(b_R b_S)^2)$. Sum over $t$.

**When $R/S\le H^{1/24}$.** Fix the large factors $r$ and $r'$.
Consider the lattice
$$
   \{(s/S,(rs-r's')/H):s,s'\in\mathbb Z\}
$$
in $[1,2]\times[-1,1]$, dropping the range constraint on $s'$.
Its determinant is $1/A$ where
$A=SH/r'\gg H^{23/24}$. Call the pair exceptional if some
nonzero vector has length below $H^{-2/3}$. Its first
coordinate cannot be zero since $r'>H$. Thus for some
$1\le v\le S H^{-2/3}$ and $|t|\le H^{1/3}$ we have
$r'\mid rv-t$. The latter integer is positive and $O(X)$.
The divisor bound gives at most $O(X^{1+o(1)} H^{-1/3})$
exceptional pairs. At any pair, nonzero differences must
be multiples of $g=\gcd(r,r')$, each with at most
$1+Sg/r'=O(g)$ choices of $s$. Thus there are $O(H)$ solutions
with nonzero difference. All exceptional pairs together
cost $O(X^{1+o(1)}H^{2/3})$, which suffices.

Otherwise a shortest vector has length
$H^{-2/3}\le\lambda\ll A^{-1/2}$, the upper bound by disjoint
disks of radius $\lambda/2$ modulo the lattice. It is primitive.
Complete it to a basis, subtracting a multiple of it to keep
the parallel component of the second vector within $\lambda/2$.
The perpendicular component is $1/(A\lambda)\ll H^{-7/24}$.
Thus a fundamental parallelogram has diameter $O(H^{-1/4})$.
Each pair of residues of $(s,s')$ modulo $d\le H^{1/8}$
specifies one translate of the lattice scaled by $d$. Its count is
$$
                 2A/d^2+O(A H^{-1/4}/d),
$$
by the area of the strip within $O(d H^{-1/4})$ of the boundary.
At $d=1$ this gives the bound $O(A)$ for integer small factors.
For prime small factors, sieve the values $s s'$. Divisibility
by a prime $p$ includes $2p-1$ pairs of residues, so the last
rule in (2) applies with main size $2A$, $K=1$ and
$E=O(A H^{-1/4})$, using at most $d^2$ pairs at modulus $d$.
Take $z=H^{1/48}$, so $z^2\le H^{1/8}$ and $z<S$.
This counts $O_\tau(A/(\ln S)^2)$ possible prime pairs
in the original range. Multiplying by $O((R/b_R)^2)$ and
using $A\ll SH/R$ proves (6).
