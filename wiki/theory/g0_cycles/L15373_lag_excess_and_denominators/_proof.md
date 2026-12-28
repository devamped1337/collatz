---
name: theory/g0_cycles/L15373_lag_excess_and_denominators/_proof
desc: |
  If both excess and denominator are small, the heights
  concentrate and the mean gap approaches log base two of three.
  Aligning translated windows then gives a polynomial value
  incompatible with the proposed bounds.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15373_lag_excess_and_denominators/_proof

***

We use the notation of
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_index|L15373]].
Write $\alpha=\log 3$ with binary $\log$. Use $\ln$ for the natural
logarithm, and $\{z\}=z-\lfloor z\rfloor$ for the fractional
part. Indices on a lap are cyclic, with $A_{i+p}=A_i+S$.

## 1. The signed lap and the count

Iteration for $p$ steps from $i$ gives
$2^S x_{i+p}=3^p x_i+N_i$. Since $d=2^S-3^p\ne0$, the unique
closing value is $N_i/d$. These values satisfy
$$
 2^{g_i}N_{i+1}=3N_i+d .
$$
Every prime $q$ of $d$ is prime to six. For each power of $q$
dividing $d$, divisibility of $N_i$ by that power is independent
of $i$. Hence $Q=|d|/\gcd(N_i,d)$ is common to the lap, with
$$
 Y=\sum_{q\mid d}
   \big(v_q(d)-\min(v_q(d),v_q(N_i))\big)\log q
$$
over primes. Only the valuations truncated at $v_q(d)$ enter.
Each $N_i$ is odd since only its first term is odd. Therefore
$$
 2^{g_i}X_{i+1}=3X_i+Q,\qquad g_i=v_2(3X_i+Q).
 \tag{1}
$$
The signed odd integers $X_i$ are distinct. A repetition forces
the same subsequent gaps, contradicting least period $p$.
All $X_i$ have sign $\sigma=\operatorname{sgn}(s-\alpha)$.

On a positive integer cycle take the least lap of odd returns.
The least gap period also closes the states, since the return
over that word is affine of positive slope
different from one and has the same fixed point as any positive
iterate. A one-site positive lap gives $(2^{g_0}-3)x_0=1$,
so it contains just $1$. Any other lap avoids $1$ and has
$2^S=\prod_i(3+1/x_i)$, giving $p<S<2p$. It has $Q=1$.
Least period matters. Repeating the negative integer lap with
gaps $1,2$ gives arbitrarily long lists of zero excess.

For a pair $i,j=i+\ell$ the sum of gaps is
$\ell s+h_j-h_i$. When $\ell s$ is nonintegral, exactly one
orientation contributes to the count if the sum is the floor
or ceiling of $\ell s$, equivalently $|h_j-h_i|<1$.
Otherwise both contribute. When $\ell s$ is integral, the
two orientations contribute zero for equal heights and two
for distinct heights. The fractional parts of the heights are
the grid of spacing $g/p$, each repeated $g$ times. There are
$p(p-g)/2$ unordered pairs of different fractional parts. Thus
$$
 D=\sum_{\substack{0\le i<j<p\\ |h_i-h_j|\ge1}}
   \big(1+\mathbf1_{h_i-h_j\in\mathbb Z}\big).
 \tag{2}
$$
For the balanced list the two possible sums at a lag are the
floor and ceiling of $\ell s$. Summing them over starting
positions gives $\ell S$, whence $J_\ell=r_\ell$.

Forward drops are less than one since $h_{i+1}-h_i=g_i-s$.
In particular $h<p$. When $h\ge8$, an extreme lies at least
$h/2$ from a median. From a high extreme take the next
$\lfloor h/4\rfloor$ dates, and from a low one the preceding
ones, using only the selected extreme and its dates. All are
at least two from the median on that side. Pairing them with
the opposite half gives
$$
 h\le8+8D/p .
 \tag{3}
$$
For $g=1$, the lag with $r_\ell=1$ moves down one grid step
in fractional part. Each change in integer part between adjacent
positions in linear grid order contributes to $J_\ell$. A descent
from the maximum to zero visits all levels $0,\ldots,h$, proving
$J_\ell\ge h$.

## 2. An elementary estimate at a ratio of powers

We need the degree to grow. Fix $C>0$. For all sufficiently
large integers $R$, let $m,a$ be integers satisfying
$$
 R^4\le m\le R^C,\qquad |a|\le R^C,\qquad
 u=3^m2^{-a},\qquad |\ln u|\le 1/R .
$$
If an integer polynomial $P\ne0$ has degree at most $R$ and
coefficients of modulus at most $R^4$, then
$$
 |P(u)|>\exp(-R^{65/4}).
 \tag{4}
$$

### A root and its conjugates

Suppose (4) fails for arbitrarily large $R$. A nonzero integer
constant cannot violate (4), so $\deg P\ge1$. The leading
coefficient has modulus at least one. Factoring with multiplicity
gives a root $\xi$ with $|\xi-u|\le\exp(-R^{61/4})$. With the
power series branch of the logarithm near one,
$$
 |\ln\xi|\le 2/R,\qquad
 |\ln\xi-m\ln3+a\ln2|\le3\exp(-R^{61/4}).
 \tag{5}
$$
Let $f$ be its primitive irreducible integer polynomial of degree
$d_0\le R$, positive leading coefficient $b$, and roots $\xi_j$.
We have
$$
 b\prod_j\max(1,|\xi_j|)\le Z,\qquad Z=(R+1)R^4.
 \tag{6}
$$
Indeed take a positive radius $r$ different from every root
modulus of $P$. Multiply $|P(r\omega)|$ over the $k$th roots
of unity $\omega$ and take a $k$th root. Each root $w$ of $P$
contributes $|r^k-w^k|^{1/k}\to\max(r,|w|)$. Each evaluation
is bounded by $\sum_i|P_i|r^i$. Let $r\to1$. The resulting
quantity on the left for $P$ is multiplicative and at least
one on nonzero integer polynomials. The primitive divisor $f$
divides $P$ over the integers by clearing denominators, since
products of primitive polynomials stay primitive by reduction
modulo each prime. This proves (6).

For an integer polynomial $V$ of degree at most $v$ and sum
of absolute coefficients at most $E\ge1$, either $V(\xi)=0$ or
$$
 \ln |V(\xi)|\ge -R\ln E-v\ln Z .
 \tag{7}
$$
Indeed $b^{\deg V}\prod_j V(\xi_j)$ is then a nonzero integer.
Up to sign it is the determinant of $(A,B)\mapsto Af+BV$
on coefficient lists of lengths $\deg V,d_0$. In the target
use the multiples $z^k f$ for $0\le k<\deg V$ together with
the monomials of degree below $d_0$. The change of basis
contributes $b^{\deg V}$ in modulus. On remainders modulo $f$,
evaluation at its distinct roots diagonalizes multiplication by
$V$. The roots are distinct by irreducibility in characteristic
zero. Bound each other $|V(\xi_j)|$ by
$E\max(1,|\xi_j|)^v$ and apply (6).

### Many simultaneous zeros

Use local parameters
$$
 \begin{aligned}
 B&=\lceil R^{13/4}\rceil,& U&=RB,& V_0&=B^2U,\\
 N_0&=\lceil R^{17/16}\rceil,& T_0&=BN_0,& A&=BR^{35/32}.
 \end{aligned}
$$
For $0\le r,s'<B$, $0\le t<U$, write
$$
 e=r-at,\quad l=s'+mt,\quad
 \lambda=r\ln2+s'\ln3+t\ln\xi .
$$
Thus $|\lambda|=O(B)$ and $|e|+|l|=R^{O_C(1)}$. We construct
integers $c_{rs't}$ of modulus at most $\exp A$, not all zero,
such that, with zeroth powers equal to one,
$$
 G_{ij}(z)=\sum_{r,s',t} c_{rs't} e^i l^j \exp(z\lambda)
$$
vanishes at the integers $0\le n<N_0$ for $i,j\ge0$,
$i+j<T_0$.

Choose trial entries from $0$ through $\lfloor\exp A\rfloor$.
For one equation the output is the value at $\xi$ of the
integer polynomial with terms
$c_{rs't} e^i l^j 2^{rn}3^{s'n}z^{tn}$. At $\xi_v$ the modulus
is bounded by
$$
 E_v=\exp(A+C'(T_0\ln R+BN_0+\ln V_0))
      \max(1,|\xi_v|)^{UN_0}
$$
with a sufficiently large constant $C'$ depending on $C$.
For two different outputs the product of distances at all
conjugates is at least $b^{-UN_0}$ by the determinant above.
Scale each coordinate by $1/E_v$ and divide each enclosing
square into cells of side at most
$$
 \frac{1}{4}\left(b^{UN_0}\prod_v E_v\right)^{-1/d_0}.
$$
Two tuples in the same product cell violate the distance bound
unless their outputs agree. By (6) the logarithm of the number
of cells needed is
$$
 O_C\big(R(A+T_0\ln R+BN_0+\ln V_0)+UN_0\ln R\big)
 =O_C(RA).
$$
For all the outputs together the natural logarithm of the
count is $O_C(N_0 T_0^2 RA)$, whereas for inputs it is at
least $V_0 A$.
Their ratio tends to zero because
$RN_0 T_0^2/V_0=N_0^3/B=O(R^{-1/16})$. Subtract two different
trials with matching outputs.

### Extending the zeros

For $0\le n\le2V_0$ and $i+j<T_0$, a nonzero value satisfies
$$
 -\ln |G_{ij}(n)|\ll_C
 R(A+T_0\ln R+Bn+\ln V_0)+Un\ln R
 \tag{8}
$$
by (7) applied to the polynomial of degree at most $Un$.

Starting with $N=N_0,T=T_0$, suppose the zeros hold below
$N$ for $i+j<T$. Until $N\ge V_0$ we double $N$ and subtract
$b_0=\lfloor T_0/(\ln R)^2\rfloor$ from $T$. There are only
$O(\ln R)$ doublings, so $T\ge T_0/2$ throughout.

Fix $F=G_{ij}$ with $i+j<T-b_0$. At an old node $0\le n<N$
and order $0\le k<b_0$, the derivative multiplies each summand
by $\lambda^k$. Using $(e\ln2+l\ln3)^k$ instead gives zero,
by the binomial theorem and the old zeros. The difference of
powers and (5) give
$$
 |F^{(k)}(n)|\le\exp(-R^{61/4}/2)
$$
for large $R$, since the error factor in (5) is multiplied by
at most the exponential of
$O_C(A+\ln V_0+T_0\ln R+BV_0+\ln U)=o(R^{61/4})$.

Set $W(z)=\prod_{n=0}^{N-1}(z-n)^{b_0}$ and $d'=Nb_0$.
Interpolate the derivatives up to order $b_0-1$ at all old
nodes by a polynomial $H$ of degree below $d'$. Explicitly, for
each $n$ take $W_n=W/(z-n)^{b_0}$ and add to $H$ the product
of $W_n$ with the Taylor polynomial of $F/W_n$ at $n$ through
degree $b_0-1$. This term has the right derivatives at $n$ and
vanishes to order $b_0$ at the other nodes. The Taylor
coefficients of $1/W_n$ in this range are bounded in modulus
by the corresponding coefficients of $(1-z)^{-d'}$, hence
by $2^{2d'}$, because the node spacings are at least one.
Thus for $N\le x<2N$,
$$
 |H(x)|\le\exp\big(-R^{61/4}/2+O(d'\ln(2N))\big).
$$
Subtract $(F(x)-H(x))W/W(x)$ from $F-H$. Apply Rolle's theorem
$d'$ times to the real and imaginary parts, using multiplicities
at the nodes and the additional zero at $x$. This gives
$$
 |F(x)-H(x)|\le
 \frac{2|W(x)|}{d'!}\sup_{0\le z\le2N}|F^{(d')}(z)|.
$$
Here $|W(x)|\le(2N)^{d'}$ and $d'!\ge(d'/\exp(1))^{d'}$.
The bound $|\lambda|\ll B$ makes the last error at most
$$
 \exp\big(O_C(A+\ln V_0+T_0\ln R+BN)\big)
 \left(\frac{C''B}{b_0}\right)^{d'}
$$
for a fixed $C''$.

Indeed $V_0T_0=O(R^{241/16})$, so
$d'\ln(2N)=o(R^{61/4})$. Uniformly for $N\ge N_0$,
$$
 R(A+T_0\ln R+BN+\ln V_0)+UN\ln R=o(Nb_0),
$$
using $RA/(N_0T_0)=O(R^{-1/32})$ and $R/N_0=O(R^{-1/16})$.
Since $B/b_0\to0$, the bounds give $|F(x)|\le\exp(-d')$.
At the new integer nodes this contradicts (8) unless $F(x)=0$.
This proves the induction.

Finally group the summands with the same
$\rho=2^r3^{s'}\xi^t$. For each $i+j<T_0/2$, the first $V_0$
values vanish. The Vandermonde matrix on the distinct $\rho$
has nonzero determinant, a product of pairwise differences.
Hence each group sum of $c_{rs't}e^i l^j$ is zero. There is at
most one triple per $t$ in a group by unique factorization.
The coordinates $l=s'+mt$ separate different $t$ since $m>B$.
Now use $i=0$ and $0\le j<U<T_0/2$. A second Vandermonde matrix
forces every coefficient to vanish. This contradiction proves (4).

## 3. Small excess forces a narrow range of heights and slopes

We prove (a) with a free constant to use in (b). Fix $K\ge1$
and put $\delta=K L^{-33/34}$. Suppose for unbounded $L$ that
$$
 \log M\le L\le\sqrt p,\qquad
 D\le p^2\delta^2,\qquad Y\le 2^{-12}/\delta .
 \tag{9}
$$

### Concentration and large numerators

Put $\Delta=g/p$. All heights are multiples of $\Delta$.
Order the heights with their multiplicities and remove
$\lfloor\delta p\rfloor$ from each end. The remaining span
is less than one, since otherwise the lowest and highest
$\lfloor\delta p\rfloor+1$ positions would give more than
$p^2\delta^2$ pairs in (2). Take $b$ half a grid step below
the remaining minimum. The interval $[b,b+1)$ misses at most
$3\delta p$ heights.

For $6\delta\le w\le1$ it follows that
$$
 \#\{i:h_i\notin[b-w,b+1+w]\}\le 4\delta^2p/w .
 \tag{10}
$$
For example, pair a height $b-r$, $r>w$, with those in
$[b,b+1)$ at least $b+1-r$. For $r<1$ the ideal grid inside
the unit interval supplies $g\lceil r/\Delta\rceil$ partners,
since $r/\Delta$ is a half-integer and equality of distance
one counts. For $r\ge1$ it supplies $p$. Each fractional part
has exactly $g$ dates, and at most $3\delta p$ dates in total
are missing. There are at least $pw/2$ partners even for
$\Delta>w$. The upper tail has the same estimate from the
lower end. Apply (2) on each side.

Set $n_0=\lfloor2^{-6}/\delta\rfloor$. At least $7p/8$ of
the dates satisfy
$$
 |X_i|\ge2^{n_0}.
 \tag{11}
$$
Indeed at most $3\delta p(n_0+1)$ starts leave $[b,b+1)$
during offsets $0,\ldots,n_0$. For the others, with
$v=h_i-b\in[0,1)$, the prefix sums are
$$
 A_{i+t}-A_i=ts+\{v-ts\}-v .
$$
As $v$ varies there are at most $n_0+1$ lists, cut at
$\{ts\}$ for $1\le t\le n_0$ with values taken on the right.
Each list fixes $X_i$ modulo $2^{n_0}$ by iterating (1), since
$3^{n_0}$ is odd and the final gap sum is at least $n_0$.
The numerators are distinct and all of one sign, so at most
one per list has modulus below $2^{n_0}$. Now $n_0=o(p)$
and $3\delta(n_0+1)+(n_0+1)/p<1/8$ eventually.

### Truncating the logarithm

Write $\beta=s-\alpha$, $U_i=2^{h_i}|x_i|$. Equation (1) gives
$$
 U_{i+1}=2^{-\beta}U_i+\sigma\,2^{h_i-s}.
$$
Let $H_+=\{i:h_i>b+2\}$ and $H_-=\{i:h_i<b-1\}$.
By (10) their total size is at most $4\delta^2p$.
Use $T=b+n_0/2$ and $F_i=\log\max(U_i,2^T)$. On at least
$3p/4$ dates both (11) and $b-1\le h_i\le b+2$ hold.
There $\log U_i\ge b-1+n_0-Y\ge T+1$ eventually.

Outside $H_+$ the difference between $F_{i+1}$ and
$\log\max(2^{-\beta}U_i,2^T)$ is $O(2^{-n_0/2})$, since
the truncated logarithm is Lipschitz with constant
$2^{-T}/\ln 2$. Relative to $F_i$ the latter value has
change of sign $-\sigma$ or zero. On the $3p/4$ selected
dates the change is exactly $-\beta$ since $|\beta|<1$.

For $i\in H_+$ the change before truncation is
$\kappa_i-\beta$ with
$\kappa_i=\log(1+\sigma/(3|x_i|))$. Truncation is increasing
and contracts absolute differences, so
$\sigma(F_{i+1}-F_i)\le|\kappa_i|$. For $\sigma=-1$,
$3\min_i|x_i|\ge 2\min_i|x_i|+1$ by (1) at a minimum.
Thus $|\kappa_i|\le\log(3/2)$. For $\sigma=1$ we have
$x_i\ge 2^{-g_{i-1}}$, hence $\kappa_i\le g_{i-1}$ as
$g_{i-1}\ge1$. The relevant sum is bounded by
$$
 \sum_{i\in H_+} g_{i-1}
 \le (s+4)|H_+|+|H_-|.
$$
To see this, split $H_+$ into maximal runs $[l,r]$ around
the circle. Each contributes $s(r-l+1)+h_r-h_{l-1}$.
The last height $h_r$ is at most $b+3$ by the drop limit.
The height $h_{l-1}$ is at least $b-1$ minus the length of
the run in $H_-$ immediately preceding $l$, using zero if
there is none. These preceding runs are disjoint.

Summing the signed differences around the circle now gives
$$
 \tfrac34 p|\beta|\ll p\,2^{-n_0/2}+|H_+|+|H_-|,
 \qquad |s-\alpha|\ll\delta^2 .
 \tag{12}
$$
In particular we require no separate estimate on the slope.

## 4. Many translated windows

Set
$$
 \begin{aligned}
 n&=\lceil4L\rceil,& \tau&=2^{14}L\delta^2,\\
 R&=\lceil2^{30}L^2\delta^2\rceil,&
 \eta&=2^{-16}/L,\qquad w_*=\tau+R\eta .
 \end{aligned}
$$
Eventually $6\delta\le\tau$, $w_*<1/4$ and
$R\asymp_K L^{1/17}$. Partition $[0,1)$ into
$\lceil1/\eta\rceil$ equal intervals. Two of the fractional
parts of $jR^4 s$ for $0\le j\le\lceil1/\eta\rceil$ lie in
the same interval. Subtract to get integers $m,a$ with
$$
 R^4\le m\le R^4\lceil1/\eta\rceil,\qquad
 \theta=ms-a,\qquad |\theta|\le\eta .
$$
This allows $\theta=0$. Eventually $m,|a|\le R^{25}$.
Since $Rm=O_K(L^{22/17})$, (12) gives
$$
 Rm|\beta|\ll_K L^{-11/17},\qquad
 |\ln(3^m2^{-a})|\le(\ln2)(\eta+m|\beta|)\le1/R .
 \tag{13}
$$

### Choosing a starting date

For an origin $i$ put $v_t=\{h_i-b-ts\}$. Call a column
$0\le t<n$ variable if $\min(v_t,1-v_t)\le w_*$.
For uniform $i$, each $v_t$ ranges over the grid shifted
by a half-step with equal multiplicities. The proportion in
the two boundary intervals is at most $4w_*$. If
$w_*<\Delta/2$ both are empty, and otherwise each has at most
$w_*/\Delta+1/2$ grid points. Thus the expected number of
variable columns is at most
$$
 4nw_*\le20L(\tau+R\eta)<R/512
$$
since $L\tau/R\le2^{-16}$.

Call row $0\le k<R$ good if all $n$ heights starting at
$i+km$ lie in $[b-\tau,b+1+\tau]$. By (10) the probability
that a given row fails is at most
$4n\delta^2/\tau\le20/2^{14}$. The chance of leaving
$[b-1,b+2]$ anywhere from $i$ through $i+Rm$ is at most
$4(Rm+1)\delta^2=o(1)$.

We may therefore choose $i$ satisfying (11), with the whole
segment in $[b-1,b+2]$, row zero good, column zero fixed,
at most $R/16$ variable columns, and at least $3R/4$ good rows.
Indeed, using the mean divided by the threshold for the two
counts, the failure proportions sum to at most
$$
 1/8+o(1)+20/2^{14}+4w_*+16/512+80/2^{14}<1 .
$$

### Exact cancellation of the additive terms

For each good row and $0\le t<n$, the phase implies
$$
 h_{i+km+t}=b+v_t-k\theta+z_{kt},\qquad
 z_{kt}\in\{-1,0,1\}.
$$
The range follows from goodness and $\tau+R\eta<1/4$.
In a fixed column $v_t-k\theta$ is strictly between $\tau$
and $1-\tau$, so $z_{kt}=0$. In particular $h_i=b+v_0$.
Reading off the gap sums gives
$$
 \begin{aligned}
 A_{i+km}-A_i&=ka,\\
 A_{i+km+t}-A_{i+km}&=B_t+z_{kt},\\
 B_t&=ts+v_t-v_0\in\mathbb Z .
 \end{aligned}
 \tag{14}
$$

Give each good row an initial entry one and an entry
$2^{1+z_{kt}}$ for each variable column. We can annihilate
all these columns simultaneously by integer row weights
$c_k$ of modulus at most $R^4$, not all zero. Indeed there
are at least $(R^4+1)^{3R/4}$ choices of nonnegative weights
up to $R^4$, and at most $(4R^5+1)^{1+R/16}$ output vectors.
The former exceeds the latter eventually. Subtract two choices
and set $c_k=0$ on bad rows. By (14) we now have
$$
 \sum_k c_k 2^{A_{i+km+t}-A_{i+km}}=0
 \quad(0\le t<n).
$$
For a variable column multiply by the common factor
$2^{B_t-1}$, and for a fixed one use $\sum c_k=0$.

Iterating (1) for $n$ steps from $j=i+km$ gives
$$
 2^{A_{j+n}-A_j}X_{j+n}
 =3^n X_j+Q\sum_{t=0}^{n-1}3^{n-1-t}2^{A_{j+t}-A_j}.
$$
After weighting and summing, all terms multiplying $Q$
cancel. Every left side is divisible by $2^n$, so
$2^n\mid\sum c_k X_{i+km}$. The modulus of this sum is
at most $R^5 2^L<2^n$, whence
$$
 \sum_k c_k X_{i+km}=0 .
 \tag{15}
$$

Between any two dates $j\le j+t$ in the chosen segment,
the multiplier is
$$
 3^t 2^{A_j-A_{j+t}}=2^{-t\beta+h_j-h_{j+t}}\le16
$$
by (13) and the height range. In (1) each added term thus
contributes at most $16Q$ to any later numerator in the
segment. With $u=3^m2^{-a}$, equation (14) yields
$$
 |X_{i+km}-u^k X_i|\le16RmQ
$$
for the good rows. For the nonzero polynomial
$P(z)=\sum_{k=0}^{R-1}c_k z^k$, (11) and (15) imply
$$
 \log|P(u)|\le \log(16R^6m)+Y-n_0
 \le -(2^{-6}-2^{-12})/\delta+O_K(\log L).
$$
Here $P(u)\ne0$ by (4) with $C=25$. But
$R^{65/4}=O_K(L^{65/68})=o(1/\delta)$, contradicting (4).
This excludes (9) for each fixed $K$. Taking $K=1$ proves (a).

## 5. From numerators to periods

For any fixed $\epsilon>0$, uniformly over $p<S<2p$,
$$
 \log\frac{\max(2^S,3^p)}{|2^S-3^p|}=o(p^\epsilon).
$$
Indeed take $R=\lceil p^\gamma\rceil$ with
$0<\gamma<\min(1/4,4\epsilon/65)$ and $u=3^p2^{-S}$.
If $|\ln u|>1/R$, the ratio is at most $1+R$ since
$1/(1-\exp(-x))\le 1+1/x$ for $x>0$. Otherwise apply (4)
with $m=p$, $a=S$, $C>2/\gamma$, $P(z)=z-1$, noting that
the ratio is $\max(1,u)/|1-u|$.

As $A_{i+j}-A_i\le sj+h+1$, each summand of $N_i$ is bounded
by $2^{h+1}\max(2^S,3^p)$. The additional $\log p$ from
summing can be absorbed, so
$$
 \log M\le h+Y+o(p^\epsilon).
 \tag{16}
$$
For $Q=1$ and $h+p^\epsilon\le\sqrt p/4$, take
$L=2(h+p^\epsilon)$ in (a) to get the asserted bound.

Now suppose $D\le Bp^{67/50}$ for fixed $B>0$. By (3),
$h\le8+8Bp^{17/50}$. Fix a sufficiently large $C_B$ and put
$L=C_B p^{17/50}$. Then fix $K\ge1$ with
$K^2>B C_B^{33/17}$. If $Y\le2^{-12} L^{33/34}/K$ then
(16) with $\epsilon=1/4$ gives $\log M\le L\le\sqrt p$
eventually. Moreover
$$
 D\le B p^{67/50}<p^2 K^2 L^{-33/17}.
$$
This is (9), excluded for large $p$. We obtain
$Y\gg_B p^{33/100}$, which for $Q=1$ excludes every fixed
$B$ in turn. This proves (b).

## 6. Losses from the reduced denominator

For a lag $\ell$ first multiply the difference in (c) by
$2^{b_\ell}$. By (1) the result is an integer plus
$(3^\ell-2^{b_\ell})X_i/Q$. As $X_i$ is prime to $Q$ and
$Q$ is odd, the odd part of the denominator is
$$
 Q_\ell=Q/G_\ell,\qquad G_\ell=\gcd(Q,2^{b_\ell}-3^\ell).
 \tag{17}
$$
Include $\ell=0$ with $G_0=Q$. For $0\le j<\ell<p$ the two
congruences and invertibility of six give
$$
 \gcd(G_\ell,G_j)\mid 2^{b_\ell-b_j}-3^{\ell-j}.
 \tag{18}
$$
For $t=\ell-j$, the exponent $b_\ell-b_j$ is either the floor
or the ceiling of $ts$. Thus the right side is nonzero of
modulus below $2^{2t}$. Also $G_\ell\mid 2^{r_\ell}-1$ by
raising the congruence in (17) to power $p$ and using
$2^S\equiv3^p\bmod Q$. For distinct phases the log of the
common divisor is at most $|r_\ell-r_j|$. Coincident phases
give no such estimate.

### The mean loss

Assign weight $\log q$ to each pair $(q,e)$ for primes $q$
and $1\le e\le v_q(Q)$. The total weight is $Y$. The pairs
selected by $q^e\mid G_\ell$ have weight $\log G_\ell$.
For each pair selected at a positive lag, let $t$ be the
least positive distance between two of its selected lags,
including zero. The number of positive selections is at most
$(p-1)/t$. Put $w_t$ equal to the total weight for this $t$.

Every power assigned to $t$ divides
$$
 (2^{\lfloor ts\rfloor}-3^t)(2^{\lceil ts\rceil}-3^t)
$$
by (18). For any prime, the number of its exponents assigned
here is at most its valuation in this product. Therefore
$w_t\le4t$, and $\sum_t w_t\le Y$. Put
$a_t=w_t/(4t)$ and $A=\sum_t a_t$. Since $0\le a_t\le1$,
$$
 \begin{aligned}
 A^2&=\sum_t a_t\left(a_t+2\sum_{j<t}a_j\right)\\
    &\le\sum_t (2t-1)a_t\le Y/2-A .
 \end{aligned}
$$
The mean loss is at most $\sum_t w_t/t=4A$, at most
$2(\sqrt{1+2Y}-1)$, including $Y=0$.

### Large losses in a short interval

Suppose $Y>0$. Select $r$ lags with $\log G_\ell\ge uY$
in an interval of length $u^2Y/4$, or one lag per distinct
phase in such a phase interval. Their pairwise overlap weights
are the log common divisors, at most $u^2Y/2$. On the weighted
set of pairs, multiply each selection indicator by a constant
in $[0,1]$ to make its integral $uY$. By Cauchy-Schwarz the
squared norm of their sum is at least $r^2u^2Y$, whereas
the diagonal and mixed terms bound it above by
$$
 r uY+r(r-1)u^2Y/2 .
$$
Hence $r\le2/u$. Since $Y\le\log|d|<2p$, we can cover the
lags by $O(p/(u^2Y))$ such intervals. This proves (c).
Under the small excess hypothesis of (b), for fixed $u>0$
the exceptional count is $O_{B,u}(p^{67/100})$. The ratio
of mean loss to $Y$ is $O_B(p^{-33/200})$.

## 7. The sum of squares for coprime totals

Let $g=1$. The points $p h_i$ have distinct residues modulo
$p$. For $j=r_\ell>0$, a difference $p h_i-p h_{i+\ell}=j$
means precisely that the intervening sum is $b_\ell$. The
residue of a difference determines its lag. Thus
$R_j=p-J_\ell$. Put
$$
 a_j=p-j-R_j,\qquad K=\sum_{j=1}^{p-1}(p-j)a_j .
$$
Individual $a_j$ can be negative. In increasing order write
$E=\{u_1,\ldots,u_p\}$. Comparing pairs with those of an
interval of $p$ consecutive integers, first by count and then
by weight $(p-j)_+$ at distance $j$, gives
$$
 \begin{aligned}
 D&=\sum_{j=1}^{p-1}a_j=\#\{i<j:u_j-u_i\ge p\},\\
 K&=\sum_{i<j}\min\{u_j-u_i-(j-i),\,p-(j-i)\}.
 \end{aligned}
$$

Let $e$ be the least number of points outside such an interval.
If $e=0$ then $D=B_*=0$. Otherwise set $k=\lceil e/2\rceil$.
The span $u_{p+1-k}-u_k$ is at least $p$, since omitting
$2k-2$ points omits fewer than $e$. Hence $D\ge k^2$, and the
span contains at least $2k-1$ missing integers. At least $k$
are on the same side of $u_{\lceil p/2\rceil}$. If on the
left, pair the first $k$ points with ranks from $\lceil p/2\rceil$
to $\lfloor3p/4\rfloor$. If on the right, pair the last $k$
points with ranks from $\lceil p/4\rceil$ to $\lceil p/2\rceil$.
In either case the selected holes lie between each pair,
and its rank difference is at most $3p/4$. There are at least
$kp/8$ pairs for large $p$, each contributing at least
$\min(k,p/4)\ge k/2$. In particular
$$
 K\ge pe^2/64 .
 \tag{19}
$$

### When few points are outside

By translation take an optimal interval to be
$I=\{0,\ldots,p-1\}$. Write $f=\mathbf1_E-\mathbf1_I$.
Expanding the shifted product and using $\sum_x f(x)=0$ gives
$$
 \begin{aligned}
 a_j={}&-\sum_x f(x)
   (\mathbf1_I(x+j)+\mathbf1_I(x-j)-1)\\
 &-\sum_x f(x)f(x+j).
 \end{aligned}
$$
The second line has sum of absolute values at most $4e^2$.
Each term indexed by $x$ in the first line has weighted sum
with weights $p-j$ at least $p/8$ times its absolute sum.
Indeed a hole at distance $d'$ from the nearer endpoint
contributes ones on the first $d'$ indices, negative ones
on the last $d'$, and zeros elsewhere. Its weighted sum is
$d'(p-1-d')$. A point outside contributes an initial string
of ones followed by zeros. Thus (19) yields
$$
 \sum_j|a_j|\le8K/p+36e^2\le2312K/p .
$$
At each distance, removing the $e$ holes destroys at most
$2e$ pairs and inserting the $e$ outside points adds at most
$2e$ pairs. Hence $|a_j|\le2e$. If $e\le p/5000$ we get
$$
 B_*=2K-\sum_j a_j^2\ge K\ge pD/2312 .
$$

### When many points are outside

Order the counts $R_j$ decreasingly as $b'_j$. For any set
of $j$ positive differences the point of rank $r$ starts
at most $\min(j,p-r)$ pairs. Summing over $r$ gives
$$
 S_j'=\sum_{i=1}^j(p-i-b'_i)\ge0 .
$$
These sums end at $D$ and rise by at most $p$ per step.
Thus $S_{p-1-i}'\ge(D-ip)_+$ for $0\le i<p-1$ and
$\sum_j S_j'\ge D^2/(2p)$ by the area of the triangle.
The weights $p-j+b'_j$ decrease by at least one and end at
one or more. Summation by parts with these weights gives
$B_*\ge\sum_j S_j'$. Now $e>p/5000$ implies
$D\ge e^2/4\gg p^2$, completing the bound $B_*\gg pD$.
Thus $B_*\le Bp^{117/50}$ implies $D\ll_B p^{67/50}$, so
(b) gives $Y\gg_B p^{33/100}$.

## 8. A family of rational laps

For a large prime $p$ take $S=\lceil p\alpha\rceil$, $u=S-p$,
and let $v_i$ be the representative of $-iS\bmod p$ in
$[0,p)$. The numbers
$$
 f_i=\frac{S+v_{i+1}-v_i}{p}=1+\mathbf1_{v_i<u}
$$
are positive integer gaps with sum $S$. We modify them by
integer depths $c_i$. Set $c_0=0$, $c_1=m_0=\lfloor p^{17/50}\rfloor$.
After time one take $c_{i+1}=\max(0,c_i+1-f_i)$ until the
first zero. This excursion uses at most $2m_0+2$ dates, since
in $j$ consecutive steps $\sum(f_i-1)>ju/p-1$ and $u/p>1/2$.
Set the remaining depths to zero.

Put $k=\lfloor p^{67/100}\rfloor$. In the even residues from
$2$ to $4k$ exclude the excursion and its immediate neighbors
in **residue order**. At least $2k-3(2m_0+2)\ge3k/2$ choices
remain. Select any $k$ of them, set the corresponding depths
to one, and use gaps
$$
 g_i=f_i+c_{i+1}-c_i .
$$
The excursion preserves positivity by construction. At every
new lift $v_i\le4k<u$, hence $f_i=2$ covers the additional
unit at departure. Raising an arrival only increases its
incoming gap. These gaps sum to $S$, with least period $p$
by coprimality. Their heights are $c_i+v_i/p$ since the
minimum is zero at residue zero. In particular $h=m_0$.
The based gaps recover every depth. For $N\ge 3k/2$ available
residues the number of choices is
$\binom Nk\ge(N/k)^k\ge(3/2)^k$, and a rotation class has at
most $p$ based gap lists.

Pairs involving the excursion cost $O(pm_0)$ in (2). Among
the remaining pairs, a lifted residue $v$ can contribute
only with an unlifted point of residue at most $v\le4k$.
This costs $O(k^2)$. Conversely (3) gives $D\gg pm_0$.
Both $pm_0$ and $k^2$ have order $p^{67/50}$. For the lag
with $r_\ell=1$, each isolated lift contributes both adjacent
changes in residue order. There are at most $2(k+2m_0+2)$
changes and at most one more mark from wrapping at zero.
Thus $J_\ell\asymp k$.

The family also gives a comparison with a condition on the
number of distinct factors. Encode the gaps by the cyclic
binary word of length $S$ with ones at $A_0,\ldots,A_{p-1}$.
Cyclic binary rotations correspond to rotations of the gaps,
since any rotation starting with a one starts at some $A_i$.
Take $t=\lfloor p^{1/3}\rfloor$. If there are fewer than
$k/(4t)$ distinct length-$t$ factors, list them in sorted
order, record their count, then record the indices of the
$\lfloor S/t\rfloor$ consecutive disjoint blocks and the
remaining bits. The list costs at most $k/4$ bits. All other
fields together cost $O(p^{2/3}\log p)=o(k)$ bits, since a
factor index takes $O(\log p)$ bits. This encodes a based
word and hence its class. At most $2^{k/4+o(k)}$ classes
have so few factors, a vanishing proportion of the family.
For the rest, the number of factors divided by $t$ is at
least $k/(4t^2)\gg p^{1/300}$. This proves the first construction in (d).

In this family the initial excursion gives a stronger
denominator estimate by repetition alone. Let $a$ count
the steps from $c_1=m_0$ to the first return to zero.
Telescoping the base gaps gives $a=m_0p/u+O(1)$. All
$a$ gaps are one. In particular $X_1$ and $X_2$ are
distinct integers of the same sign that agree modulo
$2^{a-1}$. Indeed the common $a-1$ gaps give
$2^{a-1}(X_a-X_{a+1})=3^{a-1}(X_1-X_2)$, and equality
of the two sites would contradict least period $p$.
So $\log M\ge a-1$. By (16) at $\epsilon=1/4$,
$Y\ge (1/(\alpha-1)-1+o(1))m_0$. The next construction
removes this source of long repeats.

## 9. Small excess without long repeats

For infinitely many primes $p$ there are at least $(3/2)^k/p$
rotation classes satisfying the estimates of (d) for $D$, $h$,
and $J_\ell$ at the inverse lag, with three further properties.
Use the same $S,k,t$ as in (d).

- All gaps belong to $\{1,2,3\}$.
- All $S$ cyclic binary factors of length $t$ are distinct.
- For every $0<j<p$ and integer $b$, at least $p^{2/3}$
  starts $i\bmod p$ have $A_{i+j}-A_i\ne b$.

Part (b) gives $Y\gg p^{33/100}$ on these positive rational
laps. We compare this with three earlier tests below.

### Choosing the totals

Take coprime $a,q$ with $q\to\infty$ and
$|\alpha-a/q|<1/q^2$. Indeed among the first $N+1$ fractional
parts of multiples of $\alpha$, two lie in one of $N$ equal
intervals. Subtraction gives $|b\alpha-a'|<1/N$ with
$1\le b\le N$. Reduce $a'/b$ to $a/q$. The error is less
than $1/(bN)\le1/q^2$. The denominators are
unbounded since $\alpha$ is irrational.

Put $n=(16q)^3$ and $M_0=\lceil4n\log n\rceil$. We may take
a prime $n<p\le M_0$ for every large $q$. Otherwise all primes
in $\binom{M_0}{\lfloor M_0/2\rfloor}$ are at most $n$.
Each prime power contributes at most one to the valuation
at its prime by subtracting the factorial floors. Thus the
factor from each prime is at most $M_0$. This would give
$2^{M_0}/(M_0+1)\le M_0^n$, impossible for large $n$.

Use $S=\lceil p\alpha\rceil$, $u=S-p$ and the residues and
base gaps of Section 8,
$$
 v_i=(-iS\bmod p)\in[0,p),\qquad f_i=1+\mathbf1_{v_i<u}.
$$
Write $m_0=\lfloor p^{17/50}\rfloor$, $k=\lfloor p^{67/100}\rfloor$
and $t=\lfloor p^{1/3}\rfloor$. We have $16q\le t$, $q=o(m_0)$
and
$$
 \frac{qk}{p}\gg\frac{p^{1/300}}{(\log p)^{1/3}} .
$$

### The gap choices

Put $L=4m_0$. Set $c_0=c_p=0$ and make three choices.

1. For $0\le i<L$ increase the depth from $c_i$ to $c_{i+1}$
   by one at exactly $m_0$ steps, keeping it constant otherwise.
2. For $L\le i<2L$ decrease it by one at exactly $m_0$
   steps with $f_i=2$, keeping it constant otherwise.
   There are $Lu/p+O(1)$ eligible steps by telescoping the
   base gaps. Thus $c_L=m_0$ and $c_{2L}=0$.
3. For $2L<i<p$ put $c_i=1$ at exactly $k$ positions with
   $v_i$ even in $[2,4k]$, and zero elsewhere in this part.
   At least $2k-2L-1$ positions are eligible.

Then $g_i=f_i+c_{i+1}-c_i$ lies in $\{1,2,3\}$, since
$4k<u$ eventually. The sum is $S$ and the least period is $p$
by coprimality. The heights are $c_i+v_i/p$, giving $h=m_0$.
Pairs involving the first $2L+1$ dates cost $O(pL)$ in (2).
Of the remaining pairs only a lifted residue and a smaller
unlifted one can contribute, at cost $O(k^2)$ in total.
Together with (3) this gives $D\asymp p^{67/50}$.
In residue order the $k$ even lifts alone give $2k$ adjacent
changes of integer part. Modifying the first $2L+1$ dates
affects at most $2(2L+1)$ such comparisons, so
$J_\ell=2k+O(L)$ when $r_\ell=1$.

### Avoiding equal gap factors

We show that a fraction $1-o(1)$ of the choices have distinct
cyclic gap factors of length $4q$. First use independent bits
at every eligible position of each part, with success
probability equal to the prescribed count divided by the
number eligible in that part. These probabilities stay away
from zero and one. Before conditioning, use the following
local formulas. Add the bit to $f_i$ in the first part and
subtract it in the second part, taking zero at ineligible
steps. In the last part use $f_i+c_{i+1}-c_i$ with the
chosen bits as depths, keeping $c_{2L}=c_p=0$.
Conditional on the three counts, these formulas give the
uniform choices above. Each prescribed count is a mode of
its binomial distribution by the ratio of consecutive masses.
Hence conditioning multiplies any probability by at most
$(p+1)^3$.

Every cyclic interval of $4q$ steps contains $2q$ consecutive
steps in one part since each part is longer than $4q$.
In either of the first two parts these $2q$ steps have
$\gg q$ eligible positions by the base gap sum. In the last
part we claim there are $\gg qk/p$ eligible positions.

Indeed let $w_i\in[0,p)$ represent $2^{-1}v_i\bmod p$.
The desired residues correspond to $w_i/p\in[1/p,2k/p]$.
Modulo one these phases advance by $-S/(2p)$ for even $S$
and by $(1-S/p)/2$ for odd $S$. Replace $S/p$ by $a/q$
in this step, keeping the initial phase. During $2q$ steps
the circular error is at most
$q(1/p+1/q^2)<2/q$. The new step has denominator $q$ or
$2q$ in lowest terms. Thus the new phases contain an entire
translated grid of that order. At least $2qk/p-O(1)$ grid
points lie inside $[1/p,2k/p]$ more than $2/q$ from both
ends. At most one date is the fixed endpoint $2L$.
This proves the claim.

Fix distinct cyclic starts and compare the two lists of
$4q$ gaps. Each eligible position $i$ just counted gives
one equality involving its own bit with nonzero coefficient.
For the last part this coefficient in the difference is
$-1$, or $-2$ if the second gap is the preceding one.
In the first two parts the bit occurs only at its own gap.
Each equality involves at most four bits and each bit occurs
in at most four equalities. Greedily keep equations with
disjoint bits. Each choice removes at most sixteen equations
including itself, leaving $\gg qk/p$ choices even when the
lists overlap. Before conditioning, each retained
equality has probability at most $1-c$ with absolute $c>0$,
by fixing all but its own bit. They are independent. The
probability of any match after conditioning is therefore
at most
$$
 p^2(p+1)^3\exp(-c' qk/p)=o(1)
$$
for some absolute $c'>0$.

The based gaps recover all choices from $c_0=0$. The last
part alone has at least $(7/4)^k$ choices eventually by the
binomial bound of Section 8. Dividing by at most $p$ based
lists per class proves the stated count after discarding
the matches. Since gaps are at most three, a length-$t$
binary block contains at least $\lfloor t/3\rfloor\ge4q+1$
ones. Equal blocks at distinct starts would give equal
lists of $4q$ successive gaps at distinct odd dates.
Also a $j$-gap sum constant on $4q+1$ consecutive starts
would give $4q$ equalities $g_{i+j}=g_i$ by subtraction.
Thus every $4q+1$ consecutive starts contain a disagreement
with any prescribed sum, giving at least
$p/(4q+1)\ge p^{2/3}$ disagreements by counting windows cyclically.

### Comparison with the earlier estimates

We compare only the indicated bounds and hypotheses.

For the [[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|repeat estimate in L13575(1)]],
both forward and backward binary matches at distinct positions
have length less than $t$. Thus its combined length is at
most $(1+\alpha)t$. Its height $H$ is at least $x_0$.
The term $j=L$ in $N_0$ gives
$$
 x_0\ge \frac{3^{p-1-L}2^{sL+m_0}}{2^S-3^p}
 >2^{m_0}/3
$$
since $0<2^S-3^p<3^p$. Hence $2^{\ell_{\mathrm{sep}}}/H<1$
eventually.

For odd dates $i,i+j$ with $0<j<p$, the cumulative sums after
$r$ gaps agree exactly when
$A_{i+r+j}-A_{i+r}=A_{i+j}-A_i$. The case $r=0$ agrees.
Thus there are at least $p^{2/3}$ disagreements with
$1\le r<p$, outside the logarithmic hypothesis of
[[theory/g2_divergence/L14421_height_rises_and_gap_disagreements/_index|L14421(3)]].

For [[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|the two lower bounds in L15013]],
use any origin $a_0$ and lag $0<j<p$. Write
$$
 d_i=A_{a_0+i}-A_{a_0}-\lfloor is\rfloor+C
$$
with $C$ chosen so that $\min d_i=0$. Then
$|d_i-h_{a_0+i}|<1$, since we are adding $\{is\}$ to the
heights and subtracting the minimum of the resulting list.
That minimum is in $[0,1)$ by considering a date of height zero.
Thus $R=\max d_i\ge m_0$. The leading term $p\alpha/J_j$
of the log bound in (ii) is at most $(4q+1)\alpha=o(m_0)$,
so the right side is negative.

For (i), set $\chi_i=\mathbf1_{\{is\}<\{js\}}$ and use any
power of two $c$ making all
$$
 B_i=c(2^{d_i}-2^{d_{i-j}-\chi_i})
$$
integral. A common shift of the $d_i$ merely rescales $c$.
The preceding $j$ gaps sum to $b_j+\chi_i+d_i-d_{i-j}$.
Consequently every $4q+1$ consecutive dates contain a
nonzero $B_i$. Every distance $G$ between consecutive marks
is at most $4q+1$, even with additional marks.

Take $4q+1$ consecutive dates $a_0+i$ in the last part.
Their heights are below two, hence $d_i\le2$. The binary
valuation of a nonzero difference of powers of two equals
the smaller exponent, so integrality forces $c\ge1/4$.
Now choose $i$ maximizing $h_{a_0+i}$. The preceding
$j$-gap sum minus $b_j$ equals
$$
 \{js\}+h_{a_0+i}-h_{a_0+i-j}>0
$$
by coprimality. Hence $B_i\ge c2^{d_i-1}\ge2^{m_0-3}$ and
$W\ge B_i$. Thus even the
intermark lower bound in (i) satisfies
$$
 \frac{3^G |2^S-3^p|}{2W\max(2^S,3^p)}
 \le \frac{3^{4q+1}}{2W}<1
$$
eventually, uniformly in the lag, origin, scale, and marks.

For comparison with
[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_index|the residue test of L15356]],
there is an exact identity for every lag of any lap with
$\gcd(p,S)=1$. Put $F=\sum_{i=0}^{p-1}z^{p h_i}$ in
$\mathbb Z[z]/(z^p-2)$. For $0<j<p$, the representative
of $(z^{r_j}-1)F$ of degree below $p$ has exactly $J_j$
nonzero coefficients. Indeed, $w_i=p h_i\bmod p$ runs
once over the residues, and
$$
 p h_{i+j}+r_j=p h_i+p(A_{i+j}-A_i-b_j).
$$
The coefficient of the difference at $w_i$ is therefore
$$
 2^{\lfloor h_i\rfloor+A_{i+j}-A_i-b_j}
     -2^{\lfloor h_i\rfloor}.
$$
It vanishes precisely for $A_{i+j}-A_i=b_j$. At the
inverse lag $r_\ell=1$ the support in the second
construction has size $J_\ell\asymp k$, outside the
bounded support hypothesis.
