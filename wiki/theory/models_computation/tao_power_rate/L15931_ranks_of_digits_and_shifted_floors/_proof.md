---
name: theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/_proof
desc: |
  Divide an annihilating polynomial by the linear factor
  of the base. Recover vanishing moments from a product
  relation and separate them at a prime of the denominator.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/_index|L15931]].

## 1. A small kernel vector

Suppose (1) holds. Write a nonzero integer kernel vector
of height at most $B$ as the coefficients of $P$ of
degree below $K$. For the forward shift $E$ put
$S_i=P(E)g_{N+i}$ for $0\le i\le h$. The digit equations
give $qS_{i+1}=pS_i$, so $q^h$ divides $S_0$. But
$$
 |S_0|\le BY\sum_{j<K}\beta^j<q^h .
$$
Thus every $S_i$ vanishes. Substituting the remainders
at the last row gives
$$
 Y\beta^h |P(\beta)|<KB/q.
$$
The strict inequality uses the test through $N+h+K-1$.
If $P(\beta)\ne0$, its magnitude is at least $q^{1-K}$,
contrary to (1).

A nonzero constant cannot vanish at $\beta$. Otherwise
write $P=(qX-p)Q$ over the rationals. In fact $Q$ is
integral. If a prime divided the least positive denominator
$b$ clearing $Q$, reduce $bP=(qX-p)bQ$ at that prime.
The linear factor remains a nonzero polynomial, so every
coefficient of $bQ$ vanishes there, contradicting
minimality. No primitivity of $bQ$ is required.
At an index where $Q$ has a coefficient of largest
absolute value, comparison of coefficients gives
$$
 (p-q)\|Q\|_\infty\le\|P\|_\infty .
$$
Here the norms use coefficients. Now
$Q(E)d_{N+i}=S_i=0$ for $0\le i\le h$. This gives a
kernel vector of height at most $B$ at $h+1,K-1$.
Both inequalities in (1) persist and the last required
floor is unchanged. Descent proves the first assertion.

## 2. From height to rank

Suppose the rank is below $K$. Place a nonzero rational
kernel vector in $K+M$ coordinates at offsets $0$ through
$M$, filling with zeros. All $M+1$ vectors annihilate
$H(h-M,K+M)$ and are independent by their different last
nonzero indices. Thus a row basis has size at most $K-1$.
Apply these rows to the integer box $[0,B]^{K+M}$ for (2).
There are at most
$$
 (1+D(K+M)B)^{K-1}
 \le (D(K+M)(B+1))^{K-1}<(B+1)^{K+M}
$$
images, the strict inequality following from (2).
Subtract two distinct preimages. The difference violates
Section 1 with the dimensions in the second assertion.

To prove (3) assume $2s<n$, since otherwise it is immediate.
Set $h=n+s$, $K=n-s$ and put
$$
 M=\left\lceil\sqrt{nU/(1+\theta)}\right\rceil,\qquad
 A=2\sqrt{(1+\theta)nU},\qquad m_0=\log_q Y.
$$
Then $1\le M\le s$, $K+M\le n$ and
$$
 C=(1+\theta)M+\log_q B
 \le(1+\theta)M+\frac{K-1}{M+1}\log_q(D(K+M))
 < A+1+\theta .
$$
Since $0\le m_0-(1-\theta)n<1-\theta$, we have
$$
 \begin{aligned}
 h-\theta K-m_0
   &> A+3-(1-\theta)\ge C+\log_q(q/(p-q)),\\
 m_0+\theta h-K
   &\ge A+\log_q n>C+\log_q(K+M)-2 .
 \end{aligned}
$$
These imply (1) at $h-M,K+M$, bounding the geometric
sum by $\beta^{K+M}/(\beta-1)$. Hence the rectangle
has rank $n-s$. Deleting its bottom $s$ rows loses at
most $s$ in rank. The remaining columns belong to the
square, proving (3). A recurrence of order $j<n$ makes
all columns after the first $j$ linear combinations of
earlier columns. Larger orders already dominate the rank.

## 3. A relation among products

For (b), fix $u$ and list $A_u$ as $t_1<\cdots<t_m$.
We may assume $m>0$. Put $y_t=g_{N+t}+u$ and
$\delta_t=d_{N+t}-u(p-q)$. The floors are positive
for large $N$. Iterating $qy_{t+1}=py_t+\delta_t$ gives
$$
 \begin{aligned}
 Z_i&=p^{W-t_i}q^{t_i}y_{t_i}=B_0+a_i,\quad B_0=p^W y_0,\\
 a_i&=\sum_{0\le j<t_i}p^{W-1-j}q^j\delta_j.
 \end{aligned}
$$
For $C_0=1+(D+q(p-q))/(p-q)$ we have $|a_i|\le C_0 p^W$
by geometric summation. For $i<j$ the first summand in
$a_j-a_i$ has valuation $e t_i$ at $\ell$ and every later
one has larger valuation. Thus
$$
                  v_\ell(a_j-a_i)=e t_i.                       \tag{5}
$$

Adjoin to the rows in (4) the valuations of $Z_i$ at
the primes dividing $pq$, and a row of ones. Outside
$pq$ the valuations are already those of $Z_i$.
Only finitely many rows are nonzero. Every entry is at
most $C_1 N$ for large $N$ since $\ln Z_i=O(N)$.
If this augmented rank were at most $m/2$, apply a row
basis to $[0,N^2]^m\cap\mathbb Z^m$. There are at most
$$
 (1+C_1 m N^3)^{m/2} < (1+N^2)^m
$$
images for large $N$, since $m\le W=o(N)$. A collision
produces integers $c_i$, not all zero, with $|c_i|\le N^2$,
$\sum_i c_i=0$ and $\prod_i Z_i^{c_i}=1$ by unique
factorization.

## 4. From logarithms to exact moments

Write $S_k=\sum_i c_i a_i^k$, taking $S_0=\sum_i c_i$.
Since $y_0\sim\xi\beta^N$, for large $N$ we have
$C_0p^W/B_0<1/2$. Taking logs and cancelling the common
constant gives
$$
 0=\sum_i c_i\ln(1+a_i/B_0)
   =\sum_{k\ge1}\frac{(-1)^{k-1}S_k}{kB_0^k}.
$$
Suppose $S_0,\ldots,S_{k-1}$ vanish with $1\le k\le L$.
Multiply the tail after $k$ by $kB_0^k$ and sum the
geometric bound to get
$$
 |S_k|\le 2mN^2\frac{(C_0 p^W)^{k+1}}{B_0}
 \le 2mN^2 C_0^{L+1}\frac{p^{LW}}{y_0}=o(1).
$$
Indeed $p^{LW}\le\beta^{N/2}$ and $L=O(\sqrt{\ln N})$.
The estimate is uniform in $k$ and the finitely many
shifts. Integrality gives $S_k=0$ through $L$.

Let $i$ be the first index with $c_i\ne0$. Test the
moments with the polynomial
$$
 F(X)=\prod_{i<j\le\min(m,i+L)}(X-a_j).
$$
Then $\sum_j c_j F(a_j)=0$ and $F(a_i)\ne0$ by (5).
If at most $L$ indices follow $i$, this is impossible.
Otherwise for $j>i+L$ we have
$$
 v_\ell(F(a_j))-v_\ell(F(a_i))
   = e\sum_{r=1}^L(t_{i+r}-t_i)\ge eL(L+1)/2 .
$$
Since the terms at the roots vanish, the identity
$\sum_j c_j F(a_j)=0$ forces the same valuation excess
on $c_i F(a_i)$ over $F(a_i)$. Thus
$\ell^{eL(L+1)/2}$ divides $c_i$. This modulus exceeds
$N^2$, a contradiction. The augmented rank is therefore
at least $\lfloor m/2\rfloor+1$. Removing the added rows
gives (4).

## 5. Choosing the shift

As $u$ varies, $u(p-q)$ takes every residue modulo $\ell$.
Choose a least frequent residue. This retains at least
$(1-1/\ell)W$ positions. For $p=q+1$ the digits are
binary and two consecutive ones would give
$p x_i\ge1+q/p>p/q$, impossible. Thus the shift one
retains at least $\lfloor W/2\rfloor$ zeros.

For $m\gg W$, (4) gives $k\gg W$ distinct outside primes
in the product. Their product is at least $k!$, with
logarithm $\gg k\ln k$ by the last half of its factors.
Finally the product of primes through an integer $b$ is
at most $4^b$ by induction. For $b\le4$ check directly,
and larger even $b$ add no prime. For $b=2a+1$ the primes
above $a+1$ through $b$ divide $\binom{2a+1}{a}\le4^a$
by the two equal central terms. Use the induction bound
through $a+1$. Taking $b$ equal to the largest prime
factor proves the remaining assertion.
