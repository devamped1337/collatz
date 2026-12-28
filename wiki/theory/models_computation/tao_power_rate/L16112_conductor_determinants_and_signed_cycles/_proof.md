---
name: theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/_proof
desc: |
  Character orthogonality detects integer fixed points.
  Summing their logarithmic cycle errors controls the paired
  product. A nonreal pole on the first additional positive
  circle survives any cancellation with the trivial factor.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/_proof

***

For [[theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/_index|L16112]]
we use finite character sums and a bound from disjointness
of cycles. Keep all notation of the statement.

## 1. Traces and integer points

Set $f_b(x)=(3^b x+b)/2$ for $b=0,1$. Apply the letters of
$w$ in chronological order, obtaining
$$
 f_{w_{n-1}}\circ\cdots\circ f_{w_0}(x)=(3^k x+S)/2^n .
$$
Indeed appending $b$ replaces $S$ by $3^b S+b2^n$.
Writing $P_0=P$, $P_1=Q$, we have
$$
 P_{w_0}\cdots P_{w_{n-1}}d_r
     =\chi(Sr/2^n)d_{3^k r/2^n}.
$$
For this order of multiplication the appended operator acts
first, replacing $r$ by $3^b r/2$ and contributing the phase
$\chi(br/2)$. The index returns precisely for $e\mid D$.
Halving permutes the indices of order $e$, so the diagonal sum
then equals $c_e(S)$. Expanding the power proves the first
trace formula.

Subtracting $P^n$ removes just the word with $k=0$.
For $k>0$, $D$ is nonzero and prime to six. All divisors
of $|D|$ occur among our conductors. The character sum over
these orders runs once through the multiples of $1/|D|$,
hence equals $|D|$ if $D\mid S$ and zero otherwise.

The affine fixed point $S/D$ is integral precisely in the
first case. From an integral starting point a wrong branch
would give an odd numerator over two and each later step
would double the reduced denominator. Thus return to the
starting integer forces every branch to agree with parity.
Conversely each integer fixed by $T^n$ yields its own word.
The point zero corresponds to the deleted word. This proves (a).

## 2. The product near zero

Signs are preserved on the nonzero integers. If a cycle
has least period $\ell$ and odd count $k$, then $k>0$ and
$S>0$ in one period, so $s$ is the sign of $2^\ell-3^k$.
For $n=j\ell$ it contributes
$$
 s\ell\big(2^{j\ell}u^{jk}-(3u)^{jk}\big)
$$
to the global trace difference, and contributes nothing
for other $n$.

The logarithm with zero constant of each block quotient is
$\sum_{n\ge1} z^n\operatorname{tr}(L^n-P^n)/n$, by the
finite matrix determinant identity obtained by expanding
the logarithms of its eigenvalue factors. Through any fixed
degree only finitely many conductors contribute by §1.
Summing the last display with weight $z^{j\ell}/(j\ell)$
gives exactly the logarithm of the cycle factor in (b).
The formal identity follows, including integrality from the
cycle side since only finitely many cycles have bounded length.

Let $v=|u|$. For each word with $k>0$,
$\sum_{e\mid D}|c_e(S)|\le\sum_{e\mid D}\dim V_e=|D|$.
Thus the absolute sum of the trace terms before division by
$n$ is at most
$$
 |z|^n \sum_w v^k (2^n+3^k)
   =|z|^n\big((2+2v)^n+(1+3v)^n\big).
$$
This also bounds the sum for the two monomials of each
cycle taken separately, with the multiplicities above,
since their words are a subset. In the stated initial region
the bound is summable, and the block norms are at most $1+v$
for the orthonormal basis. Both logarithmic expansions are
therefore valid there. This region lies in $\mathcal D$ since
$v^h\le 1+v$.

## 3. Continuation from a bound on the sum of errors

For a cycle put $m=\min_{x\in C}|x|$. Multiplication of the
step ratios gives
$$
 \Lambda_C=\ell\ln2-k\ln3
 =\sum_{x\in C,\ x\ {\rm odd}}\ln(1+1/(3x)),\qquad
 |\Lambda_C|\le k/(2m).
$$
The negative terms satisfy the bound because
$-\ln(1-1/(3|x|))\le1/(3|x|-1)$.
Consequently $|h-k/\ell|\le1/(2m\ln3)$. Only finitely
many cycles can have slope outside any given neighborhood
of $h$ since different cycles have disjoint sites.
At period $\ell$ there are at most $2^\ell$ cycles by §1,
and each minimum $m$ occurs at most twice, once per sign.
In particular,
$$
 \sum_{C:\,|C|=\ell}|\Lambda_C|
 \le \ell\sum_{j=1}^{2^\ell}1/j\le\ell(1+\ell\ln 2).
 \tag{1}
$$

On each compact subset of $\mathcal D$, the two expressions
$2|z||u|^p$ and $|z|(3|u|)^p$ agree and are uniformly below
one at $p=h$. Continuity at all $p>0$, including $u=0$,
bounds both by some $\theta<1$ for $p$ near $h$.
Apart from finitely many cycles the monomials
$A=2^\ell u^k z^\ell$ and $B=3^k u^k z^\ell$
then have modulus at most $\theta^\ell$.
They have the same phase when nonzero, so
$$
 |A-B|=\max(|A|,|B|)(1-\exp(-|\Lambda_C|))
       \le \theta^\ell |\Lambda_C|.
$$
The series for the logarithm of their ratio of factors
has absolute sum bounded after pairing by
$$
 \sum_{j\ge1}|A^j-B^j|/j
 \le \frac{\theta^\ell |\Lambda_C|}{1-\theta^\ell}.
$$
By (1) the tail logarithms converge locally uniformly and
their exponential has no zeros. The finitely many remaining
rational factors on each compact neighborhood give the
claimed meromorphic continuation. These local definitions
agree since each is the same product, removing only a
finite number of terms from the convergent tail.

## 4. Divisor and the positive slice

On $A=1$ the domain test is $|u|^{h-k/\ell}<1$.
On $B=1$ it is $(3|u|)^{h-k/\ell}<1$. Positive cycles
have slope below $h$, negative ones above it. This proves
the surface table. Two coincident components would have
the same slope, by taking logarithms of the moduli on a
local branch in $u$. At that slope the two types would
require $2=3^{k/\ell}$ to coincide, which is impossible.
Among factors of one type, identical slopes have the
same sign. Multiplicities therefore add on a common
component.

For positive cycles, $2^\ell/3^k\le(4/3)^k$ by multiplication
of the odd corrections in §3. Hence $k/\ell\ge1/2$, with
equality only if every odd site is one. Its cycle is
$\{1,2\}$. If this is the only positive cycle, the product
on $|u|<1/3$ in $\mathcal D$ has only its stated factor
times a holomorphic unit. This gives the radius assertion
for every real $u$ in (d).

Suppose instead there is another positive cycle. A least
additional slope $p$ exists in $(1/2,h)$ since only finitely
many slopes occur below any fixed bound less than $h$.
Fix real $0<u<1/3$. A cycle of that slope and length
$\ell\ge3$ supplies candidate poles at each $\ell$-th
root of unity times $u^{-p}/2$, inside the critical circle.
Zeros there can only come from positive cycles, and their
radius $(3u)^{-p'}$ at slope $p'<h$ is strictly larger
than their own pole radius $u^{-p'}/2$. Thus to meet
the indicated circle they need $p'<p$. Only the trivial
cycle qualifies, and its zeros are real. A nonreal pole
survives, also after multiplication by $1-4uz^2$.
The Taylor series cannot have the specified radius at
any such $u$. This proves (d).
