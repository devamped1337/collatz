---
name: theory/g0_cycles/L15438_odd_cycle_visits_above_three/signed_sums
desc: |
  Construct a signed weight on the binary vector of nonzero
  differences. A fourth moment bounds the cost of discarding
  bad pairs before the positive part is taken. The resulting
  entropy bound allows a list of possible triples.
tags: []
sources: []
created: 2026-12-26T08:01:10Z
updated: 2026-12-26T08:01:10Z
---

# theory/g0_cycles/L15438_odd_cycle_visits_above_three/signed_sums

***

The [proof of L15438](_proof.md) uses (11) for several kinds
of excluded pairs. The word bound below does not require
any input about cycles. All logarithms are binary.

## A signed weight on subsets

Write $H_2(x)=-x\log x-(1-x)\log(1-x)$. Choose fixed
$$
 0<\tau<\rho\le1/2,\qquad
 \delta>\frac{2(\rho-\tau)(1-\rho-\tau)}
                    {1+2\sqrt{\tau(1-\tau)}},\qquad
 Z_0=H_2(\rho)-H_2(\tau).
$$
For large $n$ there are real weights $k(S)$ on subsets of
$\{1,\ldots,n\}$ with $k(\varnothing)=1$ and nonnegative Fourier
coefficients on the binary cube. They are nonnegative for
$|S|\le\delta n$, nonpositive above, and satisfy
$$
 \sum_S k(S)\ge 2^{nZ_0-o(n)},\qquad
 \sum_S k(S)_+\le 2^{nZ_0+o(n)} .                                \tag{9}
$$

Here is the construction. On the set $\Omega$ of all $h$-subsets,
$h=\lfloor\rho n\rfloor$, write $L=|\Omega|$. Let $V_i$ be the
span of the functions $\mathbf1_{B\subseteq x}$ with $|B|=i$.
These spaces are nested by summing over extensions. The functions
are independent for $0\le i\le h$. In a relation compare the
$h$-sets obtained by adding either of two distinguished elements
to the same $(h-1)$-set avoiding both. Induction with
$(n-2,h-1,i-1)$ makes coefficients of any two $i$-sets differing
by that exchange equal. Thus all coefficients agree and vanish.
The base $i=0$ is immediate.

Write $P_i$ for orthogonal projection onto $V_i\ominus V_{i-1}$,
$V_{-1}=0$, and $m_i=\binom ni-\binom n{i-1}$ for its rank.
Set $z=|x\cap y|$. The matrix with entries $\binom zi$ has
range in $V_i$. Applied to $\mathbf1_{B\subseteq y}$ for
$|B|=j\le i$, it gives
$$
 \sum_{r=0}^j\binom{n-i-j}{h-i-j+r}\binom{h-r}{i-r}
                        \binom{|x\cap B|}r .
$$
Indeed sum over $i$-sets $A$ inside $x$ and expand
$\binom{n-i-j+|A\cap B|}{n-h}$ by Vandermonde's identity. The
term $r=j$ gives the scalar modulo $V_{j-1}$. By symmetry this
is the scalar on the orthogonal difference, in particular
$\binom{n-2i}{h-i}$ for $j=i$. It follows inductively that
$p_i(z)=LP_i(x,y)/m_i$ is a polynomial of degree $i$ with
leading coefficient
$$
             l_i=\frac{L}{m_i\,i!\binom{n-2i}{h-i}} .
$$
Permutation invariance and trace give $p_i(h)=1$. The polynomials
$\phi_i=\sqrt{m_i}p_i$ are orthonormal for independent uniform
$x,y$ by the projection identities. Each defines a positive
semidefinite matrix on $\Omega$.

In this basis multiplication by $r=h-z$ is tridiagonal with
diagonal $a_i+c_i$ and adjacent entries $-\sqrt{a_i c_{i+1}}$,
where at interior indices
$$
 a_i=\frac{l_i}{l_{i+1}}
    =\frac{(h-i)(n-h-i)(n-i+1)}{(n-2i+1)(n-2i)},\qquad
 c_i=a_{i-1}m_{i-1}/m_i .
$$
Indeed orthogonality gives tridiagonality. In the $p_i$ basis
the top coefficient is $-a_i$, symmetry gives the lower one,
and evaluation at $h$ gives the diagonal.

Use $m=\lfloor\sqrt n\rfloor$ consecutive indices
$i=\lfloor\tau n\rfloor+j$, $1\le j\le m$, and put
$b_i=\sin(\pi j/(m+1))$ there, zero elsewhere. Let
$B=\sum b_i\phi_i$. Every coefficient of $(\delta n-2r)B$ in
this basis is at least $\xi n b_i$ for a fixed $\xi>0$ and
large $n$. Outside the interval this follows from the signs.
Inside, uniformly,
$$
 a_i/n\to a=\frac{(\rho-\tau)(1-\rho-\tau)(1-\tau)}{(1-2\tau)^2},
 \qquad c_i/n\to c=a\tau/(1-\tau).
$$
Use $b_{i-1}+b_{i+1}=2\cos(\pi/(m+1))b_i$ and
$\delta>2(\sqrt a-\sqrt c)^2$. Since both neighboring weights
are nonnegative, the uniform coefficient errors cost $o(nb_i)$
also at the two ends.

Consequently
$$
       J(x,y)=(1-2r/(\delta n))\,B(z)^2/B(h)^2
$$
is positive semidefinite by the entrywise product theorem
(take tensor products of Gram vectors). Its mean over two
uniform points is at least
$(\xi/\delta)\sum b_i^2/B(h)^2$ by orthogonality. The mean of
its positive part is at most $\sum b_i^2/B(h)^2$. Since
$B(h)=\sum b_i\sqrt{m_i}$, the binomial coefficient estimates
give $\sum b_i^2/B(h)^2=2^{-nH_2(\tau)+o(n)}$.

Extend $J$ by zero off $\Omega\times\Omega$ and put
$$
 k(S)=L^{-1}\sum_{x\in\Omega}J(x,x\mathbin{\triangle}S).
$$
The Fourier coefficients are nonnegative by the quadratic form
of $J$ on each character. The diagonal gives $k(\varnothing)=1$.
In the slice, $2r=|S|$, giving the asserted signs. Multiplying
the mean bounds by $L=2^{nH_2(\rho)+o(n)}$ proves (9). In
particular, for $0<v<1<w$,
$$
 \sum_S k(S)v^{|S|}\ge2^{n(Z_0+\delta\log v)-o(n)},\qquad
 \sum_S k(S)_+ w^{|S|}\le2^{n(Z_0+\delta\log w)+o(n)} .           \tag{10}
$$
For the first inequality replacing the factor by $v^{\delta n}$
decreases every term, including the negative ones.

## Counting signed sums of three words

Consider $J$ indexed binary words of length $N$ with $d$ disjoint
marked pairs limited to $00,01,11$. Let $n=N-2d$ tend to infinity
proportionally to $N$. Put
$$
 \begin{aligned}
 \theta&=\log 3,\qquad e=3-\theta,\qquad
 \gamma=2e-\log(27/5),\\
 Z&=Z_0+(3/2-\theta)\delta,\qquad h=Z+\theta\delta/4,\\
 F_N&=eN-\gamma d-nZ,\qquad B_N=nh .
 \end{aligned}
$$
Use independent uniform indices $x,y,z,w$, denoting their words
by the same letters in sums. A symmetric bad-pair relation has
conditional probability at most $p_0$ for each fixed first
index and a uniform second. Suppose that among quadruples with
no bad pair, given $w$ and the full signed sum $x+y-z$ there
are at most $L_0$ choices for the other three indices.

Fix $0<v\le1$. If
$p_0\le2^{-v F_N/2-\epsilon N}$ for fixed $\epsilon>0$, then
$$
 3\log J\le v(F_N+B_N)+2(1-v)N+\log L_0+o(N).                    \tag{11}
$$
In particular, when every sum of three determines its multiset
of indices, including repetitions (the $B_3$ property),
$$
 \log J\le\max\{F_N/2,(F_N+B_N)/3\}+o(N).
$$
Indeed use $v=1$ and equality as the bad relation, so $p_0=1/J$.
In $x+y+z'=x'+y'+z$ with $z$ distinct from $x,y$, the multiset
condition forces $z'=z$ and leaves just the swap of $x,y$.
If $\log J$ exceeds $F_N/2$ by a fixed fraction of $N$, (11)
therefore gives the second bound.

To prove (11), first take $v=1$. Form $D=x+y-z-w$. Require
zero on every marked pair and $|D_i|\le1$ on the single bits.
Use weight zero otherwise, and on allowed tuples put
$$
 S=\{i\text{ single}:|D_i|=1\},\qquad
 \mathcal K(D)=2^{-|S|/2}k(S).
$$
This signed weight is a characteristic function on the possible
$D$. Use independent uniform circle angles on marked bits. On the
single bits choose joint signs with distribution given by the
Fourier coefficients of $k$, nonnegative with sum one. Their
product on any subset $S$ has expectation $k(S)$. Given the signs,
choose independent angles uniformly from $\{\pi/4,-\pi/4\}$ for a
positive sign and $\{3\pi/4,-3\pi/4\}$ for a negative one.
The first frequency averages to the sign divided by $\sqrt2$
and the second to zero.

Thus $E=\mathbb E\mathcal K(D)$ is an integral of the fourth
absolute power of the Fourier transform of the word law. It is
convex in that law and invariant under independent flips of the
single bits and permutations of the three symbols of each pair.
Indeed the sum of two paired symbols determines their unordered
pair, so the zero test is preserved. Averaging these symmetries
gives the uniform product law. A uniform pair passes with
probability $15/81$, and a single bit has probabilities $3/8$
and $1/2$ for $D_i=0$ and $|D_i|=1$. Thus (10) gives
$$
 E\ge(5/27)^d(3/8)^n\sum_S k(S)(2\sqrt2/3)^{|S|}
      \ge 2^{-F_N-o(N)} .                                        \tag{12}
$$
With any two indices fixed, the absolute value of the signed
expectation over the other two is at most $\sqrt E$, by taking
absolute values inside the Fourier integral and applying
Cauchy–Schwarz.

Discard the six bad-pair events before taking positive parts.
Each has absolute signed contribution at most $p_0\sqrt E$.
Intersections of any two distinct events have probability
at most $p_0^2$, conditioning on the shared index when there
is one. Since $|\mathcal K|\le1$, inclusion-exclusion bounds
the total discarded signed contribution by $o(E)$. The
remaining positive mass $E_+$ is at least $(1-o(1))E$.

Normalize this positive mass to a probability law. Its entropy
in bits is $4\log J+\log E_+-\mathbb E_+\log\mathcal K$.
Conditional on $S$, at each $i\in S$ exactly one of the four
bits differs from the other three. Each location has probability
$1/4$ by symmetry under exchanging the two sides and swapping
within each side. These symmetries preserve all the exclusions
and the weight. Given $w_i$ the flag that $z$ is the minority
determines $D_i$, equal to $2w_i-1$ on the flag and $1-2w_i$
otherwise. Conditioning further on $w$ can only reduce the
flag entropy on average. The cost of specifying $w$ is at most
$\log J$ bits. Once $D$ is known the cost of the remaining
choice is at most $\log L_0$. Thus
$$
 \begin{aligned}
 3\log J+\log E_+
 &\le \mathcal H_+(S)+(H_2(1/4)-1/2)\mathbb E_+|S|
                +\mathbb E_+\log k(S)+\log L_0\\
 &\le \log\sum_S k(S)_+2^{(H_2(1/4)-1/2)|S|}+\log L_0\\
 &\le B_N+\log L_0+o(N).
 \end{aligned}
$$
The middle step is nonnegativity of relative entropy against
the normalized displayed weights. The last uses (10) with
$\log w=3/2-3\theta/4>0$. This proves (11) for $v=1$.

For general fixed $v$ use the construction on $\lfloor vd\rfloor$
pairs and $\lfloor vn\rfloor$ single bits, ignoring the rest in
the weight. This replaces $F_N,B_N$ by $vF_N+O(1),vB_N+O(1)$.
Each untested bit of $x+y-z$ has at most four values. Its cost
is at most two bits, giving (11).
