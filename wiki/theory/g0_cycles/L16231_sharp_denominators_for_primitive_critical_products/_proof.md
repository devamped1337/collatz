---
name: theory/g0_cycles/L16231_sharp_denominators_for_primitive_critical_products/_proof
desc: |
  Bound the loss at a block exchange, separate
  the shifted cuts, and compare the two gap spectra.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16231_sharp_denominators_for_primitive_critical_products/_proof

[[theory/g0_cycles/L16231_sharp_denominators_for_primitive_critical_products/_index|..]]

***

Write $G=\gcd(N,D)$, $Q=\log_2(|D|/G)$, and $L=\max(l_a,l_b)$.
Put $x=l_a\lambda-k_a$ and $y=l_b\lambda-k_b$. We use
$$
       |\lambda h-j|\gg |h|^{-4.12}\quad (h,j\in\mathbb Z,\ h\ne0).
$$
Indeed L15739 gives $|u\log_2 3-v|\gg u^{-4.09}$ for
positive integer $u$ and integer $v$. Take $h>0$ by
symmetry. Unless the left side is at least one, for
large $h$ take $u=j\asymp h$, $v=h$ and multiply by
$\lambda$. The finitely many small $h$ cause no problem
by irrationality.

For concatenation, splitting the numerator sum gives
$$
 (D,N)(cd)=3^{k_d}(D,N)(c)+2^{l_c}(D,N)(d).
$$
Moving the first bit $e$ to the end gives $2N'=3^eN+eD$
and preserves $G$ since $D$ is prime to six. A fixed
length, weight, and numerator identify the word by the
positions of the ones in increasing order, since the first
is the exponent of two dividing $N$ and its contribution
can be subtracted.

It suffices to consider $Q\le\sqrt{n/R}\,F(n)$. We first bound
the spacings between copies of the same block. Next we show
that a small denominator forces the sequence of gaps to have
few Fourier frequencies. The least period supplies the reverse
inequality.

## Spacings

For $\mu=4.12$, the logarithm estimate gives
$$
 |D(w)|=2^n|1-3^{k-n\lambda}|\gg 2^n n^{-\mu},
 \qquad k=|w|_1.
$$
Distinct rotations have distinct numerators by primitivity.
If two rotations agree in their first $r$ bits, their numerators agree modulo $2^r$
by concatenation. The absolute difference is therefore
at least $2^rG$.

We claim $L\ll Q+R+\ln n$. If the blocks are balanced,
an internal factor of a block differs in weight by at most
two from its length times the block slope. Indeed, compare
it with all cyclic factors of that length and average. For a
factor crossing the join, split the internal factor at the
same position and use balance on each piece. Every suffix of
a rotation therefore differs in weight from $\lambda$ times
its length by at most $R+4$, allowing two partial blocks.
Hence every rotated numerator is at most $n3^{R+4}2^n$.

A balanced word has at most $r+1$ factors of length $r$.
At most one factor of each length can have both right
extensions. Otherwise the longest common suffix $v$ of
two such factors would give both $0v0$ and $1v1$.
Thus the count increases by at most one per letter.
For $r=\lfloor(L-1)/2\rfloor$ a longest block has
$L-r+1>r+1$ positions for these factors. Compare two
equal ones to obtain $2^rG\le n3^{R+4}2^n$, as required.

Alternatively, cut at two copies of a longest block.
At a block boundary, the coefficient of a block $c$
in the concatenation formula is at most $3^R2^{n-l_c}$
per occurrence. Moving its ones to the end maximizes
$N(c)$, so
$$
 N(c)\le 2^{l_c-k_c}(3^{k_c}-2^{k_c})
 \le 2^{l_c+(1-\lambda)L}3^R.
$$
Indeed $k_c\le\lambda l_c+R$ and
$\lambda\log_2(3/2)=1-\lambda$. Using $r=L$ gives
$2^L G\le n3^{2R}2^{n+(1-\lambda)L}$, proving the claim.

The exchange determinant $\Delta=N(ab)-N(ba)$ is nonzero.
Equal length, weight, and numerator recover identical words
by successively locating the first one by its power of two.
Commuting words have the same slope, as is seen by canceling
the shorter prefix and inducting. Also $\log_2|\Delta|=O(L)$.
Taking determinants in the concatenation formula shows that
both weight sums at every boundary are divisible by
$$
 G'=\frac G{\gcd(G,|\Delta|)}\ge 2^{n-U},\qquad
 U=C(Q+R+\ln n),
$$
where $C$ is a sufficiently large absolute constant.
For consecutive starts of $c$ at distance $d$, cut after
the first as before. Then
$G'2^{d-l_c}\le n3^R2^{n-l_c}$, so $d\le2U$.
This includes a single copy, with $d=n$. Since
$JK\le JK|l_a y-l_b x|\le nR$, we have
$$
 n/(2U)\le J,K\le2RU,\qquad
 U\ll\sqrt{n/R}\,F(n),\qquad R U^2/n\ll F(n)^2.
$$

## Signed sums

Relabel so $Jl_a\ge n/2$, and put $\rho=K/J$, so
$\rho l_b\le l_a$. Number the copies of $a$ from zero.
Let $C_i$ count the copies of $b$ before $a_i$, starting
at $a_0$, and extend by $C_{i+J}=C_i+K$. Write
$b_{i,t}=C_{i+t}-C_i$. At the cut before $a_i$ the sum
of the weights of the copies of $a$ is
$$
 A_i=\sum_{t=0}^{J-1}
       2^{tl_a+b_{i,t}l_b}3^{k-(t+1)k_a-b_{i,t}k_b}.
$$
Set
$$
 h=\lceil4U/l_a\rceil,\qquad m=80h,\qquad B=\lfloor h\rho/4\rfloor .
$$
Thus $m\ll UJ/n\ll F(n)^2$, $ml_a\ll U$, and $m<J$
eventually, since $U=o(n)$. The mean of $b_{i,t}$ over $i$ is $t\rho$.
At least half the cuts satisfy $b_{i,t}\le4t\rho$ at
both $t=h$ and $t=m$. Some interval of $m$ successive
cuts contains at least $m/2$ of these. Number from the
first such cut in that interval, so that $C_m\le4m\rho$.

Use variables $v_{ij}$ on the selected cuts in the
interval, $0\le j\le B$, setting other rows to zero.
Form the integer sum
$$
 Z=\sum_{i,j}v_{ij}2^{jl_b}3^{(B-j)k_b} A_i .
$$
Group terms by $(t,r)$ with $r=b_{i,t}+j$. Require the
sum of the coefficients in each group with $t<h$ to
vanish. These are at most
$h(B+1+4h\rho)\le17h(B+1)$ equations on at least
$40h(B+1)$ variables. Each sums at most $m$ variables,
one per cut. On inputs from $0$ to $m$ the number of
images per equation is at most $m^2+1$. Since there are more
than twice as many variables as equations and
$(m+1)^2>m^2+1$, two arrays have the same image. Their difference
gives a nonzero solution with $|v_{ij}|\le m$.

The first $h$ dates cancel, so $G'2^{hl_a}\mid Z$.
On the other hand
$$
 |Z|\le n^{O(1)}3^R2^{n+B l_b/\lambda}<G'2^{hl_a}.
$$
Indeed $B l_b\le hl_a/4$, $hl_a\ge4U$, and $C$ is
large. Thus $Z=0$.

We show that every group cancels separately. In group
$(t,r)$ the exponent of two is $E=tl_a+rl_b$ and that
of three is $k+Bk_b-k_a-W$, with $W=tk_a+rk_b$.
Suppose two groups have $|\Delta E|\le V=2+\lceil
2\log_2 m\rceil$. Order them by $t'\ge t$. When
$t'-t\ge m$, monotonicity of $C_i$ gives
$r'-r\ge-C_m-B$. Thus $(t'-t)l_a\le V+(C_m+B)l_b=O(U)$.
When $t'-t<m$ this follows from $ml_a\ll U$.
Consequently $|\Delta r|l_b\ll U$ in either case.

Since $|y|\le R/K$, the logarithm bound gives
$l_b\gg(n/(RU))^{1/\mu}$. It follows that
$$
 |\lambda\Delta E-\Delta W|
 \le |x|\,|\Delta t|+|y|\,|\Delta r|
 \ll\frac{RU}{n}+\frac{RU^2}{nl_b}
 =o(V^{-\mu}).
$$
Indeed $RU/n\ll n^{-1/3}F(n)$ and $V=O(\ln\ln n)$.
By the logarithm estimate this forces
$\Delta E=0$, then $\Delta W=0$ by integrality.
The slopes differ, so the two groups coincide. If any
group survived, divide by the least surviving power
of two and reduce modulo $2^V$. Its coefficient has
magnitude at most $m^2<2^V$ and multiplies an odd number,
contradicting $Z=0$.

## Two Fourier supports

On $\mathbb Z/J\mathbb Z$ put $f_i=C_i-\rho i$. Let $s_a$ count the
frequencies at which at least one indicator of a level
set of $f$ has nonzero Fourier coefficient. Since all
groups vanish, with $v_i(z)=\sum_jv_{ij}z^j$ we have
$$
            \sum_{i<m}v_i(z)z^{-C_i}z^{C_{t+i}}=0
$$
as a Laurent polynomial for each $0\le t<J$, hence for
every $t$ by periodicity up to $z^K$. Write $z=u^J$.
In $u^{JC_t}=u^{Kt}u^{Jf_t}$ the periodic factor has
exactly $s_a$ frequencies, since distinct levels give
distinct powers of the indeterminate $u$. Fourier
inversion shows that for each such frequency $\xi$
written as a $J$th root of unity, $u^K\xi$ is a root of
$$
              \sum_{i<m} v_i(u^J)u^{-JC_i} X^i .
$$
The polynomial is nonzero, so $s_a<m$.

Define $s_b$ by interchanging the blocks. We claim
$s_a/J=s_b/K$. Draw the block list as a path of right
and up steps. Let $U_a,U_b$ sum $u^iv^j$ over the
starting vertices $(i,j)$ of the two types of steps.
Then
$$
 (u-1)U_a+(v-1)U_b=u^Jv^K-1 .
$$
Put $g=\gcd(J,K)$, $A=J/g$, $B'=K/g$, and choose integers
$p,q_0$ with $Ap+B'q_0=1$. For any $g$th root of unity
$\zeta$ substitute $u=\zeta^p t^{B'}$, $v=\zeta^{q_0}t^{-A}$.
The two sums vanish together as Laurent polynomials,
since $u^Jv^K=1$ and neither multiplier vanishes identically.
On the right steps the powers of $t$ distinguish exactly
the levels $B'i-AC_i$. Within a level, positions differ
by $(Ad,B'd)$, so their coefficients differ by a factor
$\zeta^d$. Thus the sum is nonzero precisely when a
level indicator has a nonzero Fourier sum at a $J$th
root $\xi$ with $\xi^A=\zeta$. All $A$ choices give the
same answer. On the up steps the roles reverse, giving
$B'$ choices over the same $\zeta$. This proves the claim.

## The least period

The sequence of levels has least period $J$ since a
shorter period would repeat its successive gaps and
therefore the binary word. The other sequence likewise
has least period $K$. Put $P=\min(J,K)$, and let $s$
be the corresponding support size. Thus
$$
                \frac sP=\frac{s_a}J\ll\frac Un .
$$
For the reverse bound we use the coloring argument
of rbajaj5.
For any coloring of least period $P$, the union of
the Fourier supports of its color indicators has size
$$
                    s\gg(\ln P)^3/(\ln\ln P)^2 .
$$
Indeed the supported character orders have least common
multiple $P$. Each order occurs with all its conjugates
since the indicators are rational. Put $X=\ln P$ and
let $r$ count the distinct prime factors of $P$. If
$r<X/(4\ln X)$, some exact prime power exceeds $X^4$,
and an order containing it contributes at least $X^4/2$
frequencies. Otherwise select the largest $\lceil r/2\rceil$
primes. Each satisfies $p-1\ge V_0=c r\ln r$ for an
absolute $c>0$ by the prime number theorem. An order
involving $j\ge2$ selected primes contributes at least
$V_0^j\ge jV_0^2/2$ frequencies. If such orders cover
$r/4$ selected primes we are done.

Otherwise at least $r/4$ selected primes never occur
in a supported order with another selected prime.
Separate their prime-power coordinates by the Chinese
remainder theorem, calling the other coordinates $y$.
For fixed $y$ the vector of color indicators is a
constant plus a sum of functions of individual separated
coordinates by Fourier inversion. At most one can vary.
Otherwise changing two gives four coordinate unit vectors
with $v_{00}+v_{11}=v_{10}+v_{01}$ and $v_{00}$ different
from both vectors on the right, which is impossible.

Let $\delta_p$ be the fraction of $y$ at which coordinate
$p$ varies. It is positive by the least period, and
$\sum_p\delta_p\le1$. Some indicator has a nonzero
partial Fourier coefficient at a nontrivial frequency
of this coordinate. As a function of $y$ it is supported
on at most a fraction $\delta_p$. By Cauchy–Schwarz
each squared Fourier coefficient is at most $\delta_p$
times its mean square, so Parseval requires at least
$1/\delta_p$ frequencies. Conjugation in the $p$
coordinate gives at least $p-1$ copies of each,
disjoint across the separated primes. Hence
$s\ge V_0\sum_p1/\delta_p\gg r^3\ln r$, as required.

Finally $n/(2U)\le P\le\sqrt{nR}$, so $\ln P\asymp\ln n$.
Combining the estimates gives $U\gg\sqrt{n/R}\,F(n)$.
Since $R+\ln n=o(\sqrt{n/R}\,F(n))$, the same bound
holds for $Q$.

## Why controlling the net error is insufficient

Take the blocks $0,1$. For a lower convergent $H/M$
to $\lambda$, start with a length-$M$ word of weight
$H$ containing $d$ disjoint copies of $01$, where $d$
is determined below. At each of these positions exchange
$01$ and $10$ on a different period $t_i$. That is, in
copy $j$ perform exchange $i$ exactly when $t_i\mid j$,
starting with copy zero. Let $P=\prod_{i=1}^d t_i$,
with the $t_i\ge2$ pairwise coprime. Use $P$ copies.

Take the largest $d$ for which twice the product of the
first $d-1$ odd primes is at most $M$. Use those primes
and the largest power of two that keeps $P\le M$.
Then $M/2<P\le M$, $d\ll\ln M/\ln\ln M$ by the factorial
bound on the product, and $\sum t_i\ll d^2\ln d$ by
maximality and the prime number theorem. Such a word
exists since $\min(H,M-H)\gg M$.

It is primitive after the exchanges. Any period dividing
$n=MP$ must be a multiple of $M$ by the coprimality of
$H,M$. Comparing its first copy with copy zero forces
the period in copies to be divisible by every $t_i$.
Each exchange changes the copy numerator by a fixed
amount independently of the others by concatenation.
Summing each resulting progression shows
$$
 q(w)\mid\prod_i(2^{Mt_i}-3^{Ht_i})
$$
since the original denominator $2^M-3^H$ divides
every factor. Equivalently, for $X=2^M,Y=3^H$ the
coefficient of the change on period $t$ after division
by $X^P-Y^P$ is $Y^{t-1}/(X^t-Y^t)$.
We have $0<n\lambda-PH<1$, but
$$
 Q\le M\sum_i t_i
 \ll\sqrt n\,(\ln n)^2/\ln\ln n=o(\sqrt n F(n)).
$$
Thus even at the critical weight the absolute errors
cannot in general be replaced by the net error.
