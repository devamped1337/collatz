---
name: theory/g0_cycles/L15485_all_period_odd_spread_above_three/finite_sums
desc: |
  An explicit version of the three-term bound for binary
  words with marked pairs. The signed test uses a fixed
  window of 128 layers once 13 million single bits remain.
tags: []
sources: []
created: 2026-12-26T08:22:32Z
updated: 2026-12-26T08:22:32Z
---

# theory/g0_cycles/L15485_all_period_odd_spread_above_three/finite_sums

***

The [cycle argument](_proof.md) needs an explicit finite bound
for signed sums of binary words. We use the
[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/signed_sums|slice matrices and the four-index entropy argument of L15438]].
Only the combinatorial identities enter. There is no assumption
on a rotation or on logarithmic forms here. All logarithms are
binary.

## The finite bound

Take $J$ indexed words of length $N$ with $d$ disjoint marked
pairs taking values $00,01,11$. Suppose sums of three words
over the integers determine the multiset of indices, even with
repetitions. Write $n=N-2d$ and assume $n\ge13\,000\,000$.
Use the exact parameters
$$
 \begin{gathered}
 \rho=0.166,\qquad\tau=0.018039,\qquad \delta=0.19078,\qquad
 \theta=\log3,\qquad e=3-\theta,\qquad \gamma=2e-\log(27/5),\\
 H_2(z)=-z\log z-(1-z)\log(1-z),\qquad Z_0=H_2(\rho)-H_2(\tau),\\
 Z=Z_0+(3/2-\theta)\delta,\quad F=eN-\gamma d-nZ,\quad
 G=eN-\gamma d+\theta\delta n/4 .
 \end{gathered}
$$
We will prove
$$
 \log J\le
 \max\{ F/2+\tfrac12\log(n+1)+18,\ G/3+6\}.                      \tag{1}
$$

## A fixed window on the slice

In the slice construction take $h=\lfloor\rho n\rfloor$,
$L=\binom nh$, $m_i=\binom ni-\binom n{i-1}$ and the orthonormal
polynomials $\phi_i(z)$ on the intersection size $z$ of two
$h$-sets. Write $r=h-z$. Recall $\phi_i(h)=\sqrt{m_i}$.
Use $128$ consecutive indices
$$
 i=\lfloor\tau n\rfloor-128+j,\qquad
 b_i=\sin(\pi j/129),\qquad 1\le j\le128,
$$
and take $b_i=0$ elsewhere. Put $P=\sum_i b_i\phi_i$.

Each coefficient of $(\delta n-2r)P$ in this basis is at least
$2^{-16}\delta n b_i$. Outside the window this follows from
the signs. Inside we use the tridiagonal matrix from L15438,
with diagonal $a_i+c_i$ and adjacent entries
$-\sqrt{a_i c_{i+1}}$ for multiplication by $r$. The formulas
are
$$
 a_i=\frac{(h-i)(n-h-i)(n-i+1)}{(n-2i+1)(n-2i)},\qquad
 c_i=a_{i-1}\frac{i(n-2i+3)}{(n-i+2)(n-2i+1)} .
$$
Put $D=1/(13\,000\,000)$, $x=\tau-130D$, $y=\tau+2D$.
For all indices needed, $x\le i/n\le y$ and
$\rho-D\le h/n\le\rho$. The following bounds follow by
substitution, using $1/n\le D$.
$$
 \begin{aligned}
 a_-&=\frac{(\rho-D-y)(1-\rho-y)(1-y)}{(1-2x+D)(1-2x)}
 \le a_i/n\le
 a_+=\frac{(\rho-x)(1-\rho+D-x)(1-x+D)}{(1-2y)^2},\\
 c_-&=\frac{a_-x}{1-x+2D}\le c_i/n\le
 c_+=\frac{a_+y}{1-y}\left(1+\frac{2D}{1-2y}\right).
 \end{aligned}
$$
Now
$$
 2(a_++c_+)-4\sqrt{a_-c_-}\cos(\pi/129)
                 <0.190767<(1-2^{-16})\delta .
$$
Use $b_{i-1}+b_{i+1}=2\cos(\pi/129)b_i$ to get the stated
coefficient bound, including both ends of the window.

Average the matrix
$(1-2r/(\delta n))P(z)^2/P(h)^2$ over translations as in
L15438. The resulting function $k(S)$ on subsets of the $n$
unpaired positions has nonnegative Fourier coefficients,
$k(\varnothing)=1$, and has the sign of $\delta n-|S|$ or
vanishes. Write
$$
                U=L\sum_i b_i^2/P(h)^2 .
$$
The coefficient bound gives $\sum k\ge2^{-16}U$ by orthogonality,
and dropping the linear factor on the positive part gives
$\sum k_+\le U$. We also have
$$
               U\ge \frac{2^{nZ_0-10}}{n+1}.                      \tag{2}
$$
Indeed $P(h)^2\le(\sum b_i^2)128\max_{b_i>0} m_i$ by
Cauchy–Schwarz and $m_i\le2^{nH_2(\tau)}$ on the window.
The binomial mass at $h$ for parameter $h/n$ is a mode,
so $L\ge2^{nH_2(h/n)}/(n+1)$. Since $H_2'<3$ between
$h/n$ and $\rho$, rounding costs at most three bits.

## Signed mass and entropy

For four independent uniform indices $x,y,z,w$ write
$D=x+y-z-w$ for the difference of their words. Use the
weight $\mathcal K(D)=2^{-|S|/2}k(S)$ when $D$ vanishes on
pairs and $|D_i|\le1$ elsewhere, where $S$ is the set of
nonzero coordinates. Otherwise give weight zero.
The fourth moment and averaging argument of L15438 gives
$$
 \begin{aligned}
 E=\mathbb E\mathcal K(D)
 &\ge (5/27)^d(3/8)^n\sum_S k(S)(2\sqrt2/3)^{|S|}\\
 &\ge 2^{-eN+\gamma d+(3/2-\theta)\delta n-16}U
 \ge \frac{2^{-F-26}}{n+1}.
 \end{aligned}                                                    \tag{3}
$$
The second inequality uses the sign rule and $2\sqrt2/3<1$,
and the last uses (2).

If $J\sqrt E<32$ this proves the first alternative in (1).
Otherwise discard the six events of equality of two indices
before taking positive parts. Each event has absolute signed
contribution at most $\sqrt E/J$ by the conditional fourth
moment bound of L15438. Any intersection of two or more of
these events costs at most $1/J^2$ since $|\mathcal K|\le1$.
Inclusion-exclusion therefore loses at most
$(6/32+57/32^2)E<E/2$. The remaining positive mass satisfies
$E_+\ge E/2$.

The minority-bit argument of L15438 gives
$$
 \begin{aligned}
 3\log J+\log E_+
 &\le \log\sum_S k(S)_+2^{(H_2(1/4)-1/2)|S|}+1\\
 &\le \log U+(3/2-3\theta/4)\delta n+1 .
 \end{aligned}
$$
Here the extra bit is the possible swap of the two positive
indices in $x+y-z$, since all four indices differ. The
second inequality uses $H_2(1/4)-1/2=3/2-3\theta/4>0$ and
the support of $k_+$. Substitute the middle lower bound
in (3). The terms $\log U$ cancel, giving
$3\log J\le G+18$. This proves (1).
