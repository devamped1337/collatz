---
name: research/g0_cycles/odd_prime_support/six_sites
title: At least 22 primes on a nontrivial positive cycle
desc: |
  At least 22 distinct primes divide the odd sites of a nontrivial
  positive cycle. Pell indices force many occurrences of primes
  at least 29. Common divisors among six consecutive odd sites
  limit how often those primes can recur.
tags: []
sources: []
created: 2026-12-24T04:33:47Z
updated: 2026-12-24T04:33:47Z
---

# At least 22 primes on a nontrivial positive cycle

***

**At least 22 distinct primes divide the product of the odd sites
of any positive shortcut cycle other than $\{1,2\}$.**

Use $T(x)=x/2$ on even inputs and $T(x)=(3x+1)/2$ on odd inputs.
Write $y_0,\ldots,y_{K-1}$ for the odd sites in one least period
of such a cycle, in traversal order. With cyclic indices put
$$
  3y_i+1=2^{a_i}y_{i+1},\qquad a_i\ge1,\qquad E=\sum_i a_i .
$$
Thus $E$ is the shortcut period. We use
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_proof|L14485, The period and support]],
including its finite descent inputs, for
$$
 K\ge10781274,\qquad E/K<301994/190537<317/200.                 \tag{1}
$$

Suppose the odd sites use at most 21 primes. All are at least five
by oddness and the incoming equation. Enlarge their set if necessary
to a set $S$ of 21 primes at least five. Call a prime large if it is
at least 29. Let $b$ count the large primes of $S$ and $z=21-b$
the small ones. Write $\omega_L(x)$ for the number of distinct large
prime divisors of $x$, and put
$$
                        R=\sum_i\omega_L(y_i).
$$
We count occurrences of large primes first in adjacent products,
then in groups of six sites. Since adjacent sites are coprime,
$\sum_i\omega_L(y_i y_{i+1})=2R$.

## The lower bound from adjacent products

For each row $i$ write
$$
             3y_i(3y_i+1)=D v^2,\qquad D\text{ squarefree}.
$$
The exponent of three on the left is one. Thus
$D=3\cdot2^e\prod_{p\in J}p$ with $e\in\{0,1\}$ and $J\subseteq S$.
Each prime of $J$ divides $y_i y_{i+1}$.

Use the [[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_proof|Pell indices and first prime occurrences of L14036]].
For each fixed $D$, the rows have distinct positive indices $j$
coprime to six in a sequence
$\eta^j=X_j+Y_j\sqrt D$ with $\eta$ of norm one,
$X_j=6y_i+1$ and $Y_j=2v$. Here $\eta$ depends only on $D$. It is the least
norm-one unit above one in $\mathbb Z[\sqrt D]$ if that unit has
odd constant coefficient, and its square otherwise. For each
occurring $j>1$ we can choose
two distinct primes $p\ge5$ with $p\nmid D$ such that
$p\mid Y_j$ and $p\nmid Y_d$ for $0<d<j$. Since $Y_j=2v$,
both primes divide $y_i y_{i+1}$ and belong to $S$.
Their first occurrence at $j$ makes the chosen pairs disjoint
for this $D$.

By the [[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_proof|order calculation in L14485, Exactly twenty primes]],
each such $p$ satisfies $2j\mid p-1$ or $2j\mid p+1$.
Indeed $p\nmid 2D$, so the first index is the order of $\eta^2$
in a residue field containing $\sqrt D$. Frobenius fixes $\eta$
or inverts it. This gives $j\mid p-1$ or $j\mid p+1$, and $j$
is odd. Of the seven small primes from five through 23 only
$11,13,19,23$ pass this test for some $j>1$ coprime to six.
Mark $f=\max(0,z-4)$ small primes of $S$ that fail the test.
Allow every unmarked prime in the count below.

Fix a positive integer threshold $r$. For each row count the deficit
$\max(0,r-\omega_L(y_i y_{i+1}))$. Suppose $D$ contains $k$
large primes and omits $h$ of the $z-f$ unmarked small primes.
There are at most
$$
             2^{1+f}\binom bk\binom{z-f}h
$$
such radicands, allowing both choices for $e$ and all choices for
the marked primes. The disjoint pairs allow at most
$n=\lfloor(b-k+h)/2\rfloor$ indices above one for each $D$.

Set $t=r-k$. For $t\le0$ there is no deficit. Otherwise index one
contributes at most $t$. When $t=1$, a later index can contribute
only if both chosen primes are small. At most $\lfloor h/2\rfloor$
pairs do so, since $n\ge\lfloor h/2\rfloor$ and each such pair
uses two different small primes. When $t\ge2$, a pair with $u$ small primes supplies
$2-u$ additional large primes, leaving deficit at most $t-2+u$.
The sum of the $u$ is at most $\min(h,2n)$. Thus the total deficit
for this $D$ is at most
$$
 B(t,h,n)=
 \begin{cases}
  0 & t\le0,\\
  1+\lfloor h/2\rfloor & t=1,\\
  t+n(t-2)+\min(h,2n) & t\ge2.
 \end{cases}
$$
Consequently $2R\ge rK-A$, where
$$
 A=2^{1+f}\sum_{k=0}^b\sum_{h=0}^{z-f}
   \binom bk\binom{z-f}h
   B\bigl(r-k,h,\lfloor(b-k+h)/2\rfloor\bigr).
$$

| $z$ | $b$ | $r$ | $A$ |
| --- | --- | --- | --- |
| 0 | 21 | 11 | 14860036 |
| 1 | 20 | 11 | 20258324 |
| 2 | 19 | 10 | 15122812 |
| 3 | 18 | 10 | 20868512 |
| 4 | 17 | 9 | 15460728 |
| 5 | 16 | 9 | 19983728 |
| 6 | 15 | 8 | 13552064 |
| 7 | 14 | 8 | 17741824 |

In each row $(3r-b-5)10781274>3A$. By (1) this gives
$$
                      6R/K-b\ge3r-b-3A/K>5.                  \tag{2}
$$

## Repeated primes in six sites

Relabel six consecutive odd sites $y_0,\ldots,y_5$ locally.
Put $d_i=\sum_{0\le l<i}a_l$ for $0\le i\le5$ and $s=d_4$.
A large prime dividing $m\ge1$ of the sites contributes $m-1$
repetitions. Let $U$ be the sum of these repetitions over the
large primes present. We show $U\le s-2$.

Adjacent sites are coprime. For each of the ten pairs
$0\le i<j\le5$ with $j-i\ge2$, $\gcd(y_i,y_j)$ divides
the positive correction
$$
 C_{ij}=2^{d_j-d_i}y_j-3^{j-i}y_i
       =\sum_{l=i}^{j-1}3^{j-1-l}2^{d_l-d_i}.
$$
Only $d_0,\ldots,d_4$ occur in the sum. A prime dividing $m$
sites divides at least $\binom m2$ corrections, so
$U\le\sum_{i,j}\omega_L(C_{ij})$ over these ten pairs.

For $4\le s\le38$, choose $d_1<d_2<d_3<d_4$ from
$\{1,\ldots,38\}$. These $\binom{38}4=73815$ choices cover all
positive gap quadruples in this range. For each correction remove
all powers of every prime below 128, counting once each prime
removed that is at least 29. If the remainder is $u$, add
$\lfloor\log_{128}u\rfloor$ to that count. This bounds
$\omega_L(C_{ij})$ since every remaining prime is at least 128.
The [[research/g0_cycles/odd_prime_support/evidence/_index|finite checks]]
give a sum of at most $s-2$ for every quadruple. They also check
the eight deficits and the product comparisons below.

## Larger gap sums

Suppose $s\ge39$. For $k=j-i-1$ we have
$d_{j-1}-d_l\ge j-1-l$. Hence
$$
 C_{ij}\le 2^{d_{j-1}-d_i}\sum_{a=0}^k(3/2)^a
          =2^{d_{j-1}-d_i}\frac{3^{k+1}-2^{k+1}}{2^k}.
$$
The four values $k=1,2,3,4$ occur $4,3,2,1$ times respectively.
In the sum of the exponents $d_{j-1}-d_i$ the four gaps have
coefficients $4,6,6,4$, since each exponent is the sum over a
nonempty interval of those gaps. Their weighted sum is at most
$6s-4$. The product $P$ of the ten corrections therefore satisfies
$$
 P\le 2^{6s-4}\frac{5^4\,19^3\,65^2\,211}{2^{20}}
   <2^{6s+18},
$$
using $5^4\,19^3\,65^2\,211<2^{42}$.

For a large prime $p$ present at $m$ sites, $p^{\binom m2}$
divides $P$. Assign its $m-1$ repetitions the factors
$p,p^2,\ldots,p^{m-1}$. These $U$ factors are distinct and
their product divides $P$. Among the powers $p^a$ for all primes $p\ge29$
and $a\ge1$, the 38 smallest are the primes from 29 through
$211<29^2$. Their product exceeds $2^{252}$, and every further
factor exceeds $2^6$. If $U\ge s-1\ge38$, it follows that
$$
                P>2^{252+6(s-1-38)}=2^{6s+18},
$$
a contradiction. This proves $U\le s-2$ in the remaining range.

## Sum over the cycle

At most $b$ distinct large primes occur in any six sites.
Each site occurs in six cyclic windows and each gap occurs
in four sums $s$. Adding the bounds $b+s-2$ gives
$$
             6R\le(b-2)K+4E,\qquad 6R/K-b\le4E/K-2<217/50<5
$$
by (1), contradicting (2). This excludes every support of
size at most 21. The argument gives no upper bound on the
number of primes in a cycle. The
[[research/g0_cycles/odd_prime_support/squarefree_parts|residue restriction]]
uses only primes present to odd exponent at some site.
