---
name: theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/_proof
desc: |
  Keep several octal places of a derivative when exposing one
  binary choice. Combine interval counts from Fourier inversion
  with a separate count in each packet class.
tags: []
sources: []
created: 2026-12-26T05:27:19Z
updated: 2026-12-26T05:27:19Z
---

# theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/_proof

***

For [[theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/_index|L15357]]
use $e(v)=\exp(2\pi i v)$ and $c(v)=|\cos(\pi v)|$. Write
$[z]_q$ for a least residue. Denominators in modular formulas
are odd and are inverted modulo the indicated power of two.

## Two inputs for the same interval argument

We will use either bound
$$
 |F_n(t)|\le \frac75 \left(\frac{N}{\gcd(t,N)}\right)^{-\eta},
 \qquad t\ne0\bmod N,\qquad
 \eta\in\left\{\frac{100}{14893},\frac1{135}\right\}.
$$
The first is the [[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_proof|pairing proof of L15045]]
with its prefactor enlarged. We explain why the same weights work
with offsets. The second uses the delayed lifts below.

Write $9^{8^{h-1}}=1+8^h d_h$. Squaring gives
$v_2(9^a-1)=3+v_2(a)$ for nonzero integers $a$.
Hence 9 generates the residues 1 modulo 8. When two words
first differ at digit $i$, the difference of their numerators
has valuation $3i$, so the log difference has valuation
$3(i-1)$. Projection to $8^u$ in log space thus
forgets digits after $u$, with all fibers of equal size.
Cancel whole factors of 8 from $t,N$ until $8\nmid t$.
This preserves the normalized sum with the shorter length and
truncated offsets. Retain $t,n,N$ for these reduced parameters.
It suffices to bound by $(7/5)N^{-\eta}$ since the reduced $N$
dominates the conductor.

For $n\ge3$ take $h=\lfloor n/2\rfloor+1$, $K=n-h$, and
choose an integer $\alpha$ inverse to $d_h$ modulo $8^K$.
In particular $\alpha=5\bmod8$ by the binomial expansion,
as in L15045. Set
$$
 P_i=1+\sum_{j=1}^{n-1}o_j(8/9)^j
       +\sum_{1\le j<i}e_j(8/9)^j .
$$
The log increment from $P_h/9$ to the full word is
$\alpha\sum_{i=h}^{n-1} e_i 8^{i-1}9^{-i}/P_h\bmod N$.
In fact, raising $1+8^h d_h$ to the exponent
$\alpha\sum_{i=h}^{n-1}e_i8^{i-h}9^{-i}/P_h$ modulo $8^K$
produces the required ratio modulo $8^n$, since $2h\ge n$.
Factoring the high-bit sum and taking absolute values on low
prefixes gives
$$
 |F_n(t)|\le \mathbb E\prod_{j=1}^K c(x_j),\qquad
 x_j=\frac{[t\alpha9^{j-n}/P_h]_{8^j}}{8^j}.
$$
The mean is over independent fair prefix bits. The first point
is $[5t]_8/8$, so $t=4\bmod8$ gives zero. For $1\le i<K$,
$x_{i+1}$ depends only on bits through $i$. With bit $i$ zero it is
$(9x_i+D)/8\bmod1$ for some octal digit $D$ determined by
earlier choices and the offsets. Setting the bit to one adds
$a/8\bmod1$ with $a=[-5t]_8=[3t]_8$. Both choices are fair.
These are exactly the transitions bounded by the three weights
of L15045. For $n=2$ a flip changes the log by one modulo 8
also with offsets. This proves the first input in full.
One may skip to the interval count for this rate.

## A common lift for the two choices

For the second input write $\rho=8^{-2/135}$. Use the trivial
bound one if $n-1\le11$, since $8^{11}5^{135}<7^{135}$.
Otherwise $K\ge6$. For $a=4$ the first factor vanishes.
For $a=\pm2,\pm3\bmod8$ the mean of the two absolute cosines
at spacing $a/8$ is at most $\cos(\pi/8)<\rho$, by the
sum and difference formulas. Conditioning from the last
factor backwards gives at most $\rho^{K-1}$, enough since
$n-1\le2K+1$ and $8^{3/135}<7/5$. By conjugation it remains
to treat $a=1$.

For $2\le k\le5$ take
$$
 s_k=[-t\alpha9^{2-n}/P_k^2]_{8^k}.
$$
It is 1 modulo 8. The residues are compatible since
$P_{k+1}=P_k\bmod 8^k$. Take the first $k$ with $s_k\ne1$,
or 5 if none, and write $s=s_k$. This choice uses only bits
strictly before $k$. Given such a prefix, all remaining bits
are still fair and independent. The possibilities are
$s=1+b8^{k-1}$ with $1\le b\le7$, and $k=5,s=1$.

For $k\le i\le K$ keep the extra places in
$$
 r_i=[t\alpha9^{i+1-n}/P_i]_{8^{i+k-1}},\qquad
 u_i=r_i/8^{i+k-1}.
$$
Any fixed choice of the integer lift of $\alpha$ above works.
For $k\le i<K$ the two updates modulo one are
$$
 x_{i+1}=8^{k-2}u_i+e_i/8,\qquad
 u_{i+1}=(9u_i+D_i)/8+e_i s/8^k .
$$
Indeed $P_h=P_{i+1}\bmod 8^{i+1}$, and
$$
 P_{i+1}^{-1}=P_i^{-1}-e_i(8/9)^i P_i^{-2}\pmod{8^{i+k}},
$$
since $2i\ge i+k$. In the current point the increment in
the numerator is $8^i e_i$ modulo $8^{i+1}$. For the next
point, lift $9r_i$ to $[t\alpha9^{i+2-n}/P_i]_{8^{i+k}}$
by adding $D_i8^{i+k-1}$ modulo $8^{i+k}$. The same octal
digit $D_i$ works for both branches, since $P_i$ omits bit $i$.
Inserting that bit then adds $e_i8^i s$ because
$P_i=P_k\bmod8^k$.

On nonnegative periodic functions use the operator
$$
 (TV)(u)=\max_{0\le D<8}\frac12
 \sum_{\epsilon=0}^1 c(8^{k-2}u+\epsilon/8)
 V((9u+D)/8+\epsilon s/8^k)
$$
with integer $D$. Bound the first $k$ factors by one.
Backward conditioning then bounds the remaining expectation
by $(T^{K-k}1)(u_k)$. The maximum accounts for any dependence
of the lift on the earlier prefix.

## Finite certificate

Take $M=8^{k+1}$ and $\ell=24$ for each $s=1+b8^{k-1}$
above. Take $M=2^{22}$ and $\ell=40$ for $k=5,s=1$.
Use half-open cells $[i/M,(i+1)/M)$ with cyclic indices.
All maxima of the two cosine weights are grid points since
$8^k$ divides $M$. Take $S=2^{30}$ and let $w_{i,\epsilon}$
be the larger of the upper bounds for $S$ times the weight
at the two endpoints of cell $i$.

Put $V_0(i)=S$ everywhere. For each digit $D$ and
$l\in\{0,1\}$ let $z=\lfloor9i/8\rfloor+DM/8+l$.
The zero-bit image has width $9/8$ in cell units and initial
fraction at most $7/8$. The two values of $z$ cover it, including
when the excluded right endpoint is a grid point. The other
branch shifts by exactly $sM/8^k$ cells. Iterate
$$
 V_{j+1}(i)=\left\lceil\frac1{2S}\max_{D,l}
 \left(w_{i,0}V_j(z)+w_{i,1}V_j(z+sM/8^k)\right)\right\rceil .
$$
As step functions these satisfy $TV_j\le V_{j+1}$.
The [[theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/evidence/_index|integer grid check]]
gives positive vectors in all 29 cases and verifies
$$
 a=\max_i\left\lceil S V_\ell(i)/V_{\ell-1}(i)\right\rceil,
 \qquad 64a^{135}<S^{135},
$$
$$
 (5\max_i V_j(i))^{135}8^{2(j+k)+1}<(7S)^{135}
 \qquad(0\le j\le\ell).
$$
The exact operator is monotone and positively homogeneous.
Thus $T^j1\le V_j/S$ through $\ell-1$ and
$T^j1\le\rho^{j-\ell+1}V_{\ell-1}/S$ thereafter.
Taking $j=K-k$ and using $n-1\le2K+1$ proves the second
input. Only the exact operator needs to be homogeneous.

## Counting an interval

Return to the original $n\ge16$ and use either input.
Set $\theta=(1/3-\eta)/(1-\eta)$. In an interval of $H$
consecutive exponents, $2\le H\le 2^{5n/4}$, take
$$
 u=\left\lceil\frac{\log_8 H}{1-\eta}\right\rceil,\qquad Q=8^u.
$$
Then $H\le Q\le N$ and $Q<8H^{1/(1-\eta)}$.
The interval projects injectively modulo $Q$. Projected legal
exponents lie in the unpruned chart $L_{u+1}$ with $2^u$
elements. Fourier inversion on that group bounds their count by
$$
 Q^{1/3}\left(\frac H Q+
 \frac75 Q^{-\eta}\frac{1+\ln Q}{1-2^{\eta-1}}\right).
$$
Indeed the normalized interval coefficient at centered nonzero
$t$ has absolute value at most $1/(2|t|)$ by the geometric sum.
The terms of valuation $j$ cost at most $2^{-j}(1+\ln Q)$
for both signs before multiplication by the conductor factor
$2^{j\eta}$. The zero mode gives the first term.
As $\ln Q\le 11n/10$, $8^{1/3-\eta}\le2$, and
$(7/5)2/(1-2^{\eta-1})<6$, this is at most $12nH^\theta$.
For larger $H\le N$ use $u=\lceil\log_8 H\rceil$ to get
at most $2H^{1/3}$ by projection alone. Translating the interval
by a fixed marked logarithm and pruning the legal set preserve
these upper bounds.

## Counting within one class

Take a shell $H\le |d|<2H$, $H\ge J$, with integer $H$.
For one target and one class modulo $J=2^p$, look at each
sign separately. Put $r=\lceil\log_8(H/J)\rceil$.
The quotients along the progression are distinct modulo $8^r$
because the interval is half-open of length $H\le J8^r$.
Bits below $p$ of the chart are fixed. In $[p,p+3r)$ there are
just $r$ multiples of three. By the first-difference valuation
these are the only possible new branching positions. If the
range exceeds the available bits, stop at $\log_2 N$.
Thus at most $2^r\le 2(H/J)^{1/3}$ terms occur per sign
and target, even when $p$ is not a multiple of three.

Let $m_c$ count shell pairs in class $c$ and $B_*=|B|$.
Then $\max_c m_c\le4 B_* (H/J)^{1/3}$.
For $H\le2^{5n/4}$ the interval bound gives
$\sum_c m_c\le24n B_* H^\theta$. Otherwise it gives
$\sum_c m_c\le4 B_* H^{1/3}$. Intersecting the intervals
with $[-N/2,N/2)$ only decreases these counts.
Since $|D_R(d)|\le J/(2H)$ by the geometric sum, the squared
norm of the shell is at most
$$
 (J/(2H))^2\,\max_c m_c\,\sum_c m_c .
$$
Hence its norm is bounded by
$\sqrt{24n}B_* J^{5/6}H^{(\theta-5/3)/2}$ in the first range
and $2B_* J^{5/6}H^{-2/3}$ in the second.

## Summing the omitted shells

Start at $H=\lceil2^{31n/25}\rceil$ and double $H$ through
$N/2$. The first range uses the interval length $H$, even
if the shell extends past $2^{5n/4}$. With
$J=2^{n-3-\lfloor n/200\rfloor}\le2^{199n/200}$, put
$$
 \delta=(5/3-\theta)31/25-199/120.
$$

| $\eta$ | $\theta$ | $\delta$ |
|---|---|---|
| $100/14893$ | $14593/44379$ | $5221/8875800$ |
| $1/135$ | $22/67$ | $47/40200$ |

The second range gives exponent $199/120-(4/3)(5/4)=-1/120$
for the square. In either range the geometric ratio for the norm
is at most $2^{-2/3}<2/3$. By the triangle inequality,
$$
 \|Z^{\rm far}\|_2\le
 B_*\left(15\sqrt n\,2^{-\delta n/2}+6\,2^{-n/240}\right).
$$
This controls the vector of omitted terms. Shells in the same
class need not be orthogonal.

Here $B_*=2^{\lfloor\sqrt n\rfloor-2}-1$ by counting residues
1 modulo 8 in the signed interval and deleting 1. At $n=3000000$
with $\eta=1/135$, we have $\delta n/2>1753$, $\sqrt n<1733$,
and $15\sqrt n<2^{15}$. At $n=12000000$ with $\eta=100/14893$
the corresponding bounds are $>3529$, $<3465$, and $<2^{16}$.
Replacing $B_*$ by $2^{\sqrt n-2}$ gives less than $1/128$ from
each term at the indicated length. These majorants decrease from
there, since $1/(2\sqrt n)+1/(2n\ln 2)<\delta/2$ and
$1/(2\sqrt n)<1/240$ in the respective ranges. This proves the
two sufficient lengths.
