---
name: theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/_proof
desc: |
  Erase a small odd class by delaying a height test.
  Sieve the exact valuations on that class, using
  separate truncations on short ranges of primes.
  Average over larger moduli by spacing reduced fractions.
tags: []
sources: []
created: 2026-12-27T03:55:43Z
updated: 2026-12-27T03:55:43Z
---

# theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/_index|L15899]].
We first prove (1) with any prescribed saving exponent
$P>0$. For (2) use this result with $P=A+B+2$. The only
orbit comparison needed is the law of a delayed pair
in [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]].

## 1. One odd modulus, uniformly in the clock

For every fixed $H>0$ there is $\delta_0\in(0,1/4)$
such that for every odd $b\le X^{\delta_0}$ and
$a_0\bmod b$,
$$
 \left|\sum_{x\equiv a_0\bmod b}(F(x)-\mu)\right|
                  \ll_H \frac Xb V^{-H}.                       \tag{4}
$$
It suffices to use the test for one parity.
At $t=\lfloor(\log_2 X)/4\rfloor$ keep $(T^t x,J_t(x))$.
The height $2^t3^{-J_t(x)}T^t x$ starts at $x$ and
increases at each odd departure $w$ by a factor
$1+1/(3w)$. The first $m$ such factors give $Q_m(x)$
after multiplication by $x$, since $U(2^i w)=2^i T(w)$
for odd $w$. Thus the limit exists, possibly infinite.
When $J_t(x)\le m$ the pair determines
$$
      Q_m(x)=2^t3^{-J_t(x)}Q_{m-J_t(x)}(T^t x),
$$
with $\infty-J_t=\infty$.

If $J_t(x)>m$, then $0\le Q_m(x)-x\le2^t$, since an
odd step at date $i$ adds $2^i3^{-J_i(x)-1}$ to the
height. On this part alone replace $[Q_m(x)\le y]$ by
$[x\le y]$. The difference is supported on $y-2^t<x\le y$,
costing at most $1+2^t/b$ on the class and at most
$1+2^t$ before division by $b$ on the whole interval.

Write the selected parity as $x=2n$ or $2n-1$ for
positive $n$. The class of $x$ selects one class of
$n\bmod b$. Use the delayed pair comparison on this
parity through $X$ for the first part and through
$\min(X,y)$ for the second. On parameter intervals
of length $D\ge\sqrt X$ use saving $H$, step two, and
$t\ge(\log_2 D)/8$, taking $\delta_0$ small enough to
meet the bound on $2b$. The class size differs from
$D/b$ by at most one. Shorter intervals cost
$O(1+\sqrt X/b)$ by counting. This compares the sum of
$F$ on the class to $X\mu/b$ with the error in (4).
Rounding the size of the whole class finishes (4).

## 2. Reducing the valuation data

Take $\delta=\delta_0/4$ and choose $0<\eta<\delta_0/(4r)$.
On the progression write $x=a+dn$ with $n$ in an interval
of $X/d+O(1)$ consecutive integers. For a prime $p$ of
the vector put $v=v_p(d)$. If $v_p(a+h_i)<v$, the
valuation of $x+h_i$ is constant. Otherwise it equals
$$
        v+v_p(n-c_{i,p}),\qquad
 c_{i,p}=-\frac{(a+h_i)/p^v}{d/p^v}\in\mathbb Z_p .
$$
Thus the residue of the center at each precision is
defined by ordinary modular division by a unit. For
each $i$ multiply $p^{v_p(n-c_{i,p})}$ over its
nonconstant coordinates to form $u_i$. Allow an infinite
product value when one valuation is infinite.

We show that the proportion with some $u_i>X^\eta$ is
$O(V^{-P-2})$ for sufficiently small $c$. Such a product
has a divisor $l$ with $X^\eta<l\le z X^\eta$, by adding
one prime at a time. This also works with an infinite
exponent. Each divisor fixes one class of $n\bmod l$ for
that $i$, of proportion $O(1/l)$ since $dzX^\eta=o(X)$.
With $\tau=\ln\ln V/(2\ln z)$ the proportion is at most
$$
     O_r(1) X^{-\eta\tau}
          \prod_{3\le p\le z}(1-p^{-1+\tau})^{-1}.            \tag{5}
$$

Here and below prime sums use odd primes. Partition
them into ranges $I_j=(z^{2^{-j-1}},z^{2^{-j}}]$,
$j\ge0$, omitting empty ranges. There are $O(\ln V)$
ranges for $0<c\le1$, each with $\sum_{p\in I_j}1/p\ll1$.
Indeed $\binom{2n}n\le4^n$ and divisibility by all primes
between $n$ and $2n$ give $O(n/\ln n)$ such primes.
Summing reciprocal bounds on dyadic intervals from
$w$ to $w^2$ gives the assertion for $w\ge2$. Smaller
endpoints here cost a constant. On $I_j$,
$p^\tau\le\exp(2^{-j}\ln\ln V/2)$. The sum of the
excesses of these bounds over one is $O(\sqrt{\ln V})$
by convexity. Higher powers in the logarithm of the
product in (5) sum to $O(1)$ since eventually $\tau<1/4$.
Thus that product is $V^{O(1)}$. The other factor is
$X^{-\eta\tau}=V^{-\eta/(2c)}$, proving the tail bound.

## 3. Exact residues and truncation

Among the remaining vectors the $u_i$ determine every
coordinate. Put $l=\operatorname{lcm}(u_1,\ldots,u_r)$,
so $l\le X^{r\eta}$. The specified divisibilities either
conflict or give one class $n=n_0+lw$. At a prime $p$,
each nonconstant coordinate with $v_p(u_i)<v_p(l)$
has its next digit fixed, so exactness there is automatic
or impossible. For each nonconstant coordinate at the
maximum, testing the next digit excludes one class of
$w\bmod p$ since $l/p^{v_p(l)}$ is a unit. This includes
the case $v_p(l)=0$. Thus at each $p$ one avoids a set
of at most $r$ residues. Count coincident residues just once.

Let $N_j$ count primes in $I_j$ where $w$ violates this
condition. For the least even $k\ge K\ln V/\ln\ln V$
with fixed $K>0$, put
$$
       P_j=\sum_{i=0}^k(-1)^i\binom{N_j}i .
$$
If $N_j>0$, the sum is $\binom{N_j-1}k$ by Pascal's
identity. Hence $P_j\ge[N_j=0]$ and the product error
satisfies
$$
 0\le\prod_j P_j-\prod_j[N_j=0]
             \le\sum_j\binom{N_j}k\prod_{i\ne j}P_i.           \tag{6}
$$
In each expansion a choice of primes of product $b$
contributes at most $r^{\omega(b)}$ classes modulo $dlb$
in $x$, where $\omega$ counts distinct primes. Indeed
each choice of forbidden residues fixes $w\bmod b$ by
the Chinese remainder theorem. This step does not require
$b$ to be coprime to $dl$. At most $k$ primes occur per
range, so
$$
      b\le z^{2k}=X^{2cK+o(1)},\qquad dlb\le X^{\delta_0}
$$
for small enough $c$.

For a single vector apply (4) to the expansion of
$\prod_j P_j$ against $F-\mu$. The absolute cost,
normalized by $d/X$, is at most
$$
       O_H(l^{-1} V^{-H})\prod_{3\le p\le z}(1+r/p)
                  \ll_H l^{-1} V^{-H+O_r(1)}.
$$
For the error use $|F-\mu|\le2$, (6), and ordinary
counts $O(X/(dlb))$ in each class. On the marked
range the reciprocal sum of the choices of $k$ primes,
with their multiplicities, is bounded by
$(r\sum_{p\in I_j}1/p)^k/k!$. Hence the normalized
error is at most
$$
       l^{-1} V^{O_r(1)} O(\ln V)\frac{(C r)^k}{k!}
                   =l^{-1} V^{-K+O_r(1)+o(1)}
$$
by Stirling's formula. All constants in the exponents
$O_r(1)$ can be taken independent of $H,K$ and the
small parameters. Finally, summing over the vectors
costs only
$$
 \sum_{\text{vectors}} l^{-1}
   \le\prod_{3\le p\le z}
       \left(1+\sum_{e\ge1}(1+e)^r p^{-e}\right)
   \le V^{O_r(1)} .
$$
For the last inequality the inner sum is $O_r(1/p)$.
Choose $H,K$ sufficiently large in terms of $P,r$,
then $\delta_0,\delta,\eta$ and finally $c$ small enough
for (5) and the modulus bound. This proves (1) with
saving $P$.

## 4. Choosing a class from the sifted set

Let $G=1_S(F-\mu)$ and $Z(\alpha)=\sum_{x\le X}G(x)e^{2\pi i x\alpha}$.
Finite Parseval grouped by reduced denominators gives
$$
 \begin{aligned}
 M_b&=\frac1b\sum_{a\bmod b}
           \left|\frac bX\sum_{x\equiv a\bmod b}G(x)\right|^2\\
    &=\frac1{X^2}\sum_{d\mid b}
         \sum_{\substack{0\le h<d\\(h,d)=1}}|Z(h/d)|^2 .
 \end{aligned}
$$
Each odd $d$ divides $b$ with probability $O(1/d)$ by
counting multiples, with zero probability for $d\ge2R$.
For $d\le X^\delta$ the sum over its reduced numerators
divided by $X^2$ is bounded by $M_d\ll V^{-2P}$ from
(1), since $S$ is a union of valuation vectors.

For $D<d\le2D$ the reduced fractions are separated on
the circle by at least $1/(4D^2)$. Integrate on disjoint
arcs of that length centered at the fractions. Each value
of $|Z|^2$ is bounded by its arc average plus the integral
of $2|ZZ'|$ there. By Parseval,
$\int_0^1|Z|^2\le4|S|$ and $\|Z'\|_2\le2\pi X\|Z\|_2$.
Thus the sum of the values is $O((D^2+X)|S|)$.
Weighting by the divisibility probabilities and summing
dyadic blocks from $X^\delta$ through $2R$ gives
$$
       \mathbb E_b M_b
          \ll V^{1-2P}+(X^{1-\delta}+R)|S|/X^2 .
$$

For given $b$, class $a$ has probability $|S_{b,a}|/|S|$.
This cancels the denominator of the empirical average,
and empty classes contribute zero. Its expected absolute
error therefore equals
$$
       \frac1{|S|}\sum_{a\bmod b}
                    \left|\sum_{x\equiv a\bmod b}G(x)\right|
          \le\frac X{|S|}\sqrt{M_b}.
$$
Average and use $|S|\ge X V^{-B}$ and $P=A+B+2$.
The term $\sqrt{X^{1-\delta}/|S|}$ is $O(V^{-A})$,
which proves (2).

Conditioning costs at most the reciprocal probability.
For $S=[1,X]$ and growing $R$, the probability of a
common prime is at most
$\sum_{3\le p<2R}(1/p+O(1/R))/p$, bounded away from
one by $\sum_{n\ge3}1/n^2<1$ and the vanishing error.
For bounded $R$ use the members congruent to one modulo
$b$. For the sift avoiding odd prime divisors through
$z$, each start has at most $V/\ln z$ possible common
prime divisors, each exceeding $z$. The failure probability
is $O(V/(z\ln z))$. To check the size of this sift, use
§3 with one forbidden residue zero at each prime and
$d=l=1$. For the truncated product the difference between
normalized counts and uniform independent residues is
at most $z^{2k}/X$, since every squarefree product
occurs at most once and rounding costs $1/X$. Both
truncation errors are $V^{-K+O(1)+o(1)}$ by (6), with
an absolute constant for one forbidden class. The
independent density $\prod_{3\le p\le z}(1-1/p)$ is
at least $V^{-O(1)}$ by the reciprocal bound of §2.
Taking $K$ large enough gives the stated size.

## 5. Replacing the first sign

Fix the exponent in (4) for saving at least $A$ before
choosing $\sigma$. A word of $s$ departure parities
with $j$ ones determines one class modulo $2^s$. Indeed
on such a class
$$
                  T^s x=3^j2^{-s}x+c',\qquad 0\le c'\le3^s ,
$$
so the two lifts differ by $3^j$ at date $s$ and have
opposite next bits, proving the assertion by induction.
The image runs in a class modulo $3^j$ on an interval
of length $X'=3^j2^{-s}X$. For $m\ge s$ the test on
an image site $w$ is $f(2^s3^{-j}Q_{m-j}(w))$.
Replacing the ambient interval by $(0,X']$ at fixed
class costs $O((3^s+3^j)/X')$ in the conditional average.

For a threshold apply (4) at $\lfloor X'\rfloor$,
adding both parities and dividing by the actual class
size. For a general bounded test when $m\ge V$, use
L13897 (1) directly at step one and time
$\lfloor(\log_2 X')/4\rfloor\le m-j$. The delayed
pair determines the test there. These choices work
uniformly for sufficiently small fixed $\sigma$ since
$\ln X'=V+O(s)$, $j\le s$, and $3^s$ fits the allowed
power of $\lfloor X'\rfloor$ for both comparisons.
Thus the conditional mean equals the unrestricted mean
on $(0,X']$ up to $O(V^{-A})$, depending in its main
term only on $j$.

The original weights of the words differ from uniform
by $O(2^s/X)$ in sum norm. Among words of count $j$
the fraction starting odd is $j/s$. Their mean first
sign is therefore $(2j-s)/s$. This cancels the common
main term at each $j$ and proves (3).

## 6. The smaller error for the count

For $m\ge s$ set $F_s=L_s[Q_m\le y]$. We need (4) with
the large saving $H$ chosen in §3, for both $F_s$ and
$L_s^2$. Use §5 on each binary word, also fixing a
class modulo odd $b\le X^{\delta_1}$. The image step
is now $3^j b$. First take $\delta_1<\delta_0/4$,
then choose $\sigma$ sufficiently small that
$3^s X^{\delta_1}\le\lfloor X'\rfloor^{\delta_0}$
and $2^s X^{\delta_1}/X$ is exponentially small in $V$.
The same interval replacement costs
$O((3^s+3^j b)/X')$. Apply (4) for the threshold on
the image both with and without the additional class.
Each conditional mean differs from the same unrestricted
mean by $O_H(V^{-H})$. The weights of the binary words
differ from uniform in sum norm by $O(2^s b/X)$. As
$L_s$ is fixed on each word and bounded by one, this
gives (4) for $F_s$. For $L_s^2$ the weight estimate
alone suffices. Use $\delta_1$ as the initial modulus
exponent in §§2–3, choosing the final $\delta,\eta,c$
accordingly. This proves (1) with saving $P$ for both
tests.

The uniform word mean of $L_s^2$ is $1/s$ by the
binomial variance. Its full mean therefore equals
$1/s+O(2^s/X)$. Apply (1) with modulus one to get
$$
 \sum_{x\in S}L_s(x)^2\ll |S|/s+XV^{-P}\ll |S|/s
$$
by the choice of $P$. Also $|\mu|\ll1/\sqrt s$ for
$F_s$ by Cauchy–Schwarz on the full interval. Thus
$\sum_x |1_S(x)(F_s(x)-\mu)|^2\ll |S|/s$. In §4 the
large denominator bound now uses $|S|/s$ in place of
$|S|$ in both Parseval estimates. The small denominators
still use (1) with saving $P$. Taking the square root
and retaining the factor $X/|S|$ gives the stated
improvement in (2).
