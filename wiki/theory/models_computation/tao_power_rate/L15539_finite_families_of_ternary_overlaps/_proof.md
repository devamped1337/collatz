---
name: theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_proof
desc: |
  A fractional moment controls the cost of retaining the
  integer part of a scaled numerator. Predict most of a prefix,
  average the residual translation over a valuation shell,
  and compare pairs in a converging sequence of affine maps.
tags: []
sources: []
created: 2026-12-26T11:46:42Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_proof

***

For [[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_index|L15539]].
We use only the independent gap law. Two finite measures
have a largest common submeasure, obtained by taking the
minimum of their two densities relative to their sum.
Applying the same invertible affine map to both leaves
its mass unchanged.

## 1. Recovering a word

For a finite word $v=(r_1,\ldots,r_n)$ put
$G_v=r_1+\cdots+r_n$ and $p_v=3^n4^{-G_v}$. Use
$$
 F_r(z)=(3z+1)2^{-r},\qquad
 F_v=F_{r_1}\circ\cdots\circ F_{r_n},\qquad
 F_v(z)=\frac{M_v+3^n z}{2^{G_v}},\qquad B_v=\frac{M_v}{3^n}.
$$
The empty word gives the identity. Given $V_n=v$, the value
of $Z$ is $F_v(Z')$ with $Z'$ made from the independent tail.
In particular $R_n=F_v(0)\bmod 3^n$ on this event.

Appending a gap $r$ gives $M_{vr}=2^r M_v+3^n$. Every
nonempty word has positive odd numerator. At length $n\ge2$
the last gap is $v_2(M_v-3^{n-1})$. Peel these gaps to
length one, then use the remaining duration for the first.
Thus $n,G_v,M_v$ determine the word. Given $R_n$ and $G_v$,
the integer part $\lfloor B_v\rfloor$ suffices in place of
$M_v$, since $M_v\equiv2^{G_v}R_n\bmod 3^n$.

Fix $0<s<1$. Since $\mathbb E2^{g_1}=3$, strict concavity
gives $\lambda=\mathbb E(2^{g_1}/3)^s<1$. The recursion
$B_{vr}=(2^r B_v+1)/3$ and subadditivity give
$$
 \mathbb E B_{V_n}^s\le \lambda\mathbb E B_{V_{n-1}}^s+3^{-s},
 \qquad \sup_n\mathbb E B_{V_n}^s<\infty.                 \tag{4}
$$
Consequently $C_n=\lfloor B_{V_n}\rfloor$ has bounded
entropy. Indeed comparison with masses proportional to
$(j+1)^{-2}$ for $j\ge0$ bounds it by a constant plus
$2\mathbb E\ln(1+C_n)$.

Given $R_n,C_n$, there is at most one word per duration.
Its conditional probability is proportional to $4^{-G_v}$.
The excess of the duration over the smallest possible one
has conditional mass at most $4^{-i}$ at $i\ge0$. Its mean
is bounded, hence so is its entropy by comparison with
the geometric masses $2^{-i-1}$. Both entropy comparisons
use $H(P)\le\sum_j P(j)\ln(1/Q(j))$ for positive probability
weights $Q$, by concavity of the logarithm. We have proved
$$
 H(V_n\mid R_n)\le H(C_n)+H(G_n\mid R_n,C_n)=O(1).
$$

Knowing $V_h$ for $0\le h<n$ allows inversion of $F_{V_h}$
on $R_n$, leaving exactly $n-h$ trits of the tail. That tail
is independent of $V_h$. Thus the chain rule gives
$$
 H(V_{n-L}\mid R_n)
 =\sum_{h=0}^{n-L-1} H(g_{h+1}\mid V_h,R_n)
 =\sum_{i=L+1}^n H(g_1\mid R_i),\qquad 0\le L<n.
$$
This proves (1). Write $\epsilon_L=\sum_{i>L}H(g_1\mid R_i)$,
which tends to zero.

A most probable prefix given the residue errs with
probability at most $\epsilon_L$. For any conditional law
with largest atom $p$ the error $1-p$ is at most $-\ln p$,
which is at most its entropy. Fixing a prefix length and
choosing depths with summable error shows that these
predictions are eventually correct almost surely along
that subsequence. Intersect over the countably many lengths.
There is therefore a measurable decoder recovering the full
gap sequence from $Z$ almost surely. In particular the
conditional laws $(F_v)_*\nu$ at any one length are mutually
singular for distinct $v$.

## 2. Mass at one address

Put $\alpha=3/4$ and let $\mathcal D$ consist of $F_v(-1)$
for all finite words, including the empty one. All are dyadic
rationals in $[-1,\infty)$ because $F_r(-1)=-2^{1-r}$ and
each $F_r$ is increasing on the reals.

For $z\in\mathbb Z_3$ and $n\ge1$,
$$
 \nu(z+3^n\mathbb Z_3)\le 2\alpha^n,\qquad
 \nu(z+3^n\mathbb Z_3)=o_z(\alpha^n)\quad(z\notin\mathcal D).
 \tag{5}
$$
Indeed for a word of excess $r=G_v-n$ and partial sums $G_i$,
$$
 1-(2/3)^n
 \le B_v=\frac13\sum_{i=1}^n 3^{i-n}2^{G_v-G_i}
 \le 2^r(1-(2/3)^n)<2^r .
 \tag{6}
$$
There are at most $2^r$ possible integer parts. At fixed
residue and excess these determine the words by Section 1.
Each costs $\alpha^n4^{-r}$, so the total with $r\ge R$
is at most $2^{1-R}\alpha^n$.

If words at $z$ had bounded excess along arbitrarily large
depths, each gap would be bounded. Taking a diagonal
subsequence gives an infinite list with the same bound on
total excess. It realizes $z$, since any fixed number of
initial gaps determines that many trits. The list eventually
has only ones, and the all-one tail has value $-1$ since
$F_1(-1)=-1$. This proves the second part of (5) by first
fixing $R$ and then letting it grow. Conversely, for a point
in $\mathcal D$, taking the defining prefix and then ones
bounds the normalized mass below by a positive constant.

We also use a small set carrying most of the law. Fix
$4/3<t<\log_2 3$. Let $E_j$ be the residues of words of
length $j$ with $G_v\le tj$. Their partial sums form a
subset of $\{1,\ldots,\lfloor tj\rfloor\}$, so
$$
 |E_j|\le 2^{tj},\qquad
 \Pr(R_j\notin E_j)\le \Pr(G_j>tj)\ll e^{-\gamma j}
 \tag{7}
$$
for some $\gamma>0$. Indeed $\mathbb E e^{\lambda g_1}$
is finite for $\lambda<\ln 4$, and the derivative of its
logarithm at zero is $4/3<t$. Use a small positive
$\lambda$ in the exponential moment bound.

## 3. Approaching the identity

It suffices to treat
$$
 \phi(z)=(1+3^N c)z+3^N d,\qquad
 c,d\in\mathbb Z_3,\qquad \max(|c|_3,|d|_3)=1
$$
uniformly as $N\to\infty$. Take the largest common
submeasure of $\nu$ and $\phi_*\nu$. Decode a point of it
and the inverse image of that point. This gives a measure
on pairs of sequences $V,W$ with total mass $M(\phi)$,
both marginals dominated by the product gap law, and
$Z_V=\phi(Z_W)$ almost everywhere.

Fix $L\ge1$ and take $N>L$. Both residues through $N$
trits agree. Apply the same prediction rule of Section 1
to both. Outside mass at most $2\epsilon_L$ the prefixes
of length $n=N-L$ are equal. On a shared prefix $v$ the
two tail marginals are each bounded by $p_v$ times the
product law. Their addresses are related by
$$
 F_v^{-1}\phi F_v(z)=(1+3^N c)z+\beta_v,\qquad
 \beta_v=3^L2^{G_v}(d+cF_v(0)).
$$
For $j<N$ this is translation by $\beta_v$ modulo $3^j$.
Write $m_j(\beta)$ for the sum of the minima of the class
masses of $Z$ and $Z+\beta$ modulo $3^j$. Projecting the
paired tails to these classes gives the upper bound
$$
 M(\phi)\le2\epsilon_L+\sum_{|v|=n}p_v m_j(\beta_v).
 \tag{8}
$$

Fix an integer $R\ge1$ and $j>L+R$. Take $n\ge j$. Under the
weights $p_v$ the event $d+cF_v(0)\equiv0\bmod 3^R$ costs
at most $2\alpha^R$ by (5) when $c$ is a unit. Otherwise
$d$ is a unit and the event is empty. Off it, condition on
the first $j$ gaps. This fixes $d+cF_v(0)$ modulo $3^j$
and its valuation $r<R$.

The remaining $n-j$ gaps are independent. Their sum modulo
$P=2\cdot3^{j-1}$ approaches the uniform law as $N$ grows.
Indeed every residue has positive one-gap probability, so
the law contains a uniform part of weight $\delta_j>0$.
Once sampled from that part the sum stays uniform, giving
error at most $(1-\delta_j)^{n-j}$ in variation. Two
generates the units modulo $3^j$. It has order two modulo
three and $v_3(4^{3^h}-1)=h+1$ by cubing successively.
Thus $\beta_v$ approaches the uniform law on the shell
of valuation $\ell=L+r$ modulo $3^j$, with the same error
bound for every initial word and every $c,d$ in this case.

For a translation chosen uniformly from this shell,
$$
 \mathbb E_\beta m_j(\beta)
 \le \Pr(R_j\notin E_j)+
 \frac{|E_j|}{2\cdot3^{j-\ell-1}}.
$$
Use the first law outside $E_j$ and the second inside it.
For any fixed starting residue at most $|E_j|$ translations
take it into $E_j$. By (7) this bound tends to zero for
fixed $L,R$ as $j$ grows, uniformly over $\ell<L+R$.
In (8) first let $N$ tend to infinity, then $j$. The
upper limit is at most $2\epsilon_L+2\alpha^R$. Letting
$L,R$ grow proves (2).

## 4. Compactness at a positive threshold

Suppose $M(\phi)\ge\epsilon>0$. If $k=v_3(b)>0$, the image
is carried by $a+3^k\mathbb Z_3$, which must meet $\mathbb Z_3$.
By (5), $\epsilon\le2\alpha^k$. For $k<0$ use
$M(\phi^{-1})=M(\phi)$. Thus $|k|$ is bounded. Intersection
of the supporting balls gives $|a|_3\le\max(1,|b|_3)$.
The parameters lie in a compact set away from zero slope.

If there were infinitely many such maps, take distinct ones
$\phi_i$ converging to an invertible affine map. By (2),
$M(\phi_i^{-1}\phi_j)$ tends uniformly to zero for distinct
$i,j$ far enough along the sequence. Write $f_i$ for the
density relative to $\nu$ of its common part with
$(\phi_i)_*\nu$. Then $0\le f_i\le1$ and $\int f_i\,d\nu\ge\epsilon$.
The measure $f_i f_j\,d\nu$ is below both image measures.
Its mass is at most $M(\phi_i^{-1}\phi_j)$. On any sufficiently
late block of $m$ indices Cauchy's inequality gives
$$
 m^2\epsilon^2\le\int\Big(\sum_i f_i\Big)^2d\nu
 \le m+m(m-1)\epsilon^2/2.
$$
This fails for arbitrarily large $m$, proving (3).
