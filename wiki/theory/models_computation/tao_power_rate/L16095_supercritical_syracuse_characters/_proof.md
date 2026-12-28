---
name: theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/_proof
desc: |
  Separate durations by comparing ordinary size and binary
  valuation. Reverse from a prescribed frequency to bound
  the tails, then identify the entire limiting sequence
  along any large coefficient.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/_proof

***

Use the [card's notation](_index.md). Put $\lambda=\log_2 3$,
$\eta=2p\lambda-2>0$, and $N=\lfloor n/8\rfloor$. All estimates
of order can be taken uniformly for $p$ in a fixed compact
subinterval of $(1/\lambda,1)$. Use $[x]_q$ for centered
residues and $v_q$ for the valuation when $q$ is prime.

## 1. A conflict between two durations

For each $\ell\ge n$ take independent $r_j\sim\operatorname{Bin}(2,p)$,
$0\le j<N$. Write
$$
 m_j=1+2j,\quad b_j=1+\sum_{i<j}r_i,\quad
 Z_j=[h2^{m_j-\ell}]_{3^{b_j}},\qquad x_j=Z_j/3^{b_j}.
$$
Use outgoing carries $e_j$ so that
$$
 Z_{j+1}=4Z_j+3^{b_j}e_j,\qquad 3^{r_j}x_{j+1}=4x_j+e_j.
$$
Call $j$ active if $e_j\ne0$, and put $B=\#\{0\le j<N:e_j\ne0\}$.
By the [bit pair estimate](../L16094_critical_syracuse_characters/_proof.md)
in Section 1, equation (3), for some $\rho<1$ with $\rho>0$,
$$
 \sqrt n\,|A_h(\ell)|\ll(\mathbb E\rho^B)^{1/2}.                   \tag{3}
$$
It holds even for $3\mid h$. Conditioning on the prefix and pair
counts can only increase the average modulus. Use primitive $h$
through Section 2, so $Z_0=\pm1$ and $3\nmid Z_j$.

Let $R$ be the least positive integer with
$$
 |b_j-2pj|\le R+2j^{2/3}\qquad (0\le j\le N).
$$
Then $\Pr(R\ge u)\ll\exp(-c u^{1/3})$. Indeed, failure for
$R=\lceil u\rceil-1$ requires some $j\gg u$ for large $u$.
The probability at each such date is $O(\exp(-cj^{1/3}))$
by binomial concentration.

Consider two durations $\ell<\ell'$ with difference $d$, and
any two count lists for the same $h$ with $R,R'\le\sqrt d$.
Set $\delta=1/100$ and $k=\lfloor(\ln d)^{1/3}\rfloor$.
There are constants $C_0,d_0$ such that for $d\ge d_0$ and
$C_0kd\le N$, at least one list has more than $k$ active dates in
$$
                       \delta d\le j<C_0kd .                       \tag{4}
$$

Indeed, otherwise there is a common inactive stretch from $i$
to $j$ (steps $i$ through $j-1$) in this range of length at
least $C_0d/5$ for large $d$, by removing at most $2k$ steps.
Throughout the range, including earlier dates, both lists have
$b_u=2pu+o(d^{3/4})$. Hence
$$
 |x_j|=4^{j-i}3^{b_i-b_j}|x_i|\le2^{-\eta(j-i)+o(d)}
$$
and likewise for the second list. Take $C_0$ so large that both
bounds are at most $2^{-3d}$. We have
$Z_j\equiv 2^d Z'_j\pmod{3^{\min(b_j,b'_j)}}$, so
$$
                              Z_j=2^d Z'_j                         \tag{5}
$$
by $|b_j-b'_j|=o(d)$.

For either list we now show
$$
 \left|\log_2|Z_j|+\frac{\eta}{2}v_2(Z_j)-(2+\eta)j\right|
                     \le10\delta d+o(d).                          \tag{6}
$$
Expand
$$
 Z_j=4^j Z_0+\sum_{t<j} e_t 4^{j-t-1}3^{b_t}.
$$
Mark $\delta d$ and the active steps between $\delta d$ and
$j-1$. For a sufficiently large fixed $C$ choose a width
$d^{3/4}\le w\le d^{9/10}$ such that each gap between successive
marks is at most $w$ or exceeds $Ckw$. There are at most $k$ gaps
and $k+1$ disjoint test ranges $w<g\le Ckw$ fit because
$(Ck)^{k+1}=d^{o(1)}$. Join marks with gaps at most $w$. Each group
has span at most $kw$. Include the initial term and every term
before $\delta d$ in the first group.

The first sum is nonzero modulo three. Its valuation is at least
$2j-2\delta d-O(kw)$ by divisibility, and its absolute logarithm
$\log_2|\cdot|$ is at most $2j+\eta\delta d+O(kw)$ by summing
absolute values. Indeed $|e_t|\le7$ and $\log_2 j=o(w)$.
The valuation never exceeds the absolute logarithm. Thus if all
later sums vanish, (6) follows since $0<\eta<2$.

For any other nonzero group sum $V$ with first and last marks
$t,u$, factor out $4^{j-u-1}3^{b_t}$. The remaining integer has
magnitude between one and $2^{O(kw)}$ by bounded increments.
Consequently
$$
 \log_2|V|=2j+\eta t+O(kw),\qquad v_2(V)=2j-2t+O(kw).
$$
All constants here are independent of $C$. Thus the last nonzero
group, if later than the first, has strictly smallest valuation
and dominates the sum of the magnitudes of all earlier groups by
an exponential factor in $kw$, by taking $C$ large. The two
estimates for that group give (6), since the terms in $t$ cancel
and $kw=o(d)$. By (5) the two signed expressions in (6) differ
by $(1+\eta/2)d$, which is impossible. This proves (4).

## 2. Counting possible durations

For every fixed $s>0$ we claim
$$
 \sup_{n\ge1,\ 3\nmid h}
       \sum_{\ell\in\mathbb Z}(\sqrt n\,|A_h(\ell)|)^s<\infty .     \tag{7}
$$
Restrict first to $|\ell-n/p|\le n^{2/3}$. For all sufficiently
large $n$, every pairwise difference $d\ge d_0$ here has
$C_0kd\le N$. For integers $a\ge1,b\ge0$, choose one witness per
duration in this range admitting counts with $R\le a$ and $B\le b$.
The number of these durations is at most
$$
 C(1+a)^2 \exp\big(O((1+b)^{5/6}\ln^2(b+2))\big).                 \tag{8}
$$

To see this, for $D=2^i\ge\max(d_0,a^2)$ mark a witness at $i$
when it has at least $c(i+1)^{1/3}$ active steps in the range
$\delta D\le j<C'(i+1)^{1/3}D$. Only $0\le j<N$ are inspected.
For small $c$ and large $C'$, two witnesses whose durations
differ by $D\le d<2D$ cannot both be unmarked by (4).
No mark is possible above $i=C''(b+1)^3$, so differences are
smaller than the first scale above this bound and the lower cutoff.
For the relevant indices up to this bound each active date
belongs to only $O(\ln(b+2))$ ranges because the ratio of endpoints
is $O(b+1)$. Count the first $\lceil\sqrt{b+1}\rceil$ indices
freely. Each later mark costs $\gg(b+1)^{1/6}$ active dates,
counted with that overlap. Thus a witness has
$O((1+b)^{5/6}\ln(b+2))$ marks. Choosing these indices from
$O((1+b)^3)$ possibilities costs at most the exponential in (8).

Within a fixed set of marked indices descend one scale at a time.
At an unmarked scale any piece of diameter below $2D$ already
has diameter below $D$. At a marked scale split it into at most
two pieces of diameter below $D$. The resulting number of pieces
is absorbed by the same exponential, and the bottom scale costs
$O((1+a)^2)$ integers per piece. This includes the case of no
relevant scales. Increasing the constant covers bounded $n$.

For $0<s\le2$ split the expectation in (3) by $R=a,B=b$, and
use subadditivity at exponent $s/2$. On summing over durations,
(8) is multiplied by at most $C_s\exp(-c_s a^{1/3}-c_s b)$,
summable over both variables. Outside the central range use
$|A_h(\ell)|\le P_p(\ell)=\Pr(s_n=\ell)$. Up to $\ell=C_p n$
the omitted masses are $O(\exp(-c n^{1/3}))$, and for larger
$\ell$ they are $O(\exp(-c\ell))$ by the binomial tail for the
number of ones by that date. This proves (7), with larger $s$
following by boundedness. In particular $M_2(n)\ll n^{-1/2}$.

## 3. A single duration and a nonzero character

Write $G_i$ for sums of the first $i$ gaps in **reverse** order,
$G_0=0$. On $s_n=\ell$, let
$$
 Y_n=\sum_{i=1}^n3^{-i}2^{G_{i-1}}.
$$
For $v=t/2^k$ with $0\le k\le\ell$ one has
$$
 e(2^\ell v U_n/3^n)=e\left(v\left(Y_n-(Y_n\bmod2^k)\right)\right).
                                                                    \tag{9}
$$
Indeed $3^nY_n=\sum_i3^{i-1}2^{\ell-s_i}$ is integral.
Subtracting $3^n(Y_n\bmod 2^k)$ makes the numerator divisible
by $2^k$ while preserving its residue modulo $3^n$.

Write $\sigma^2=(1-p)/p^2$, $c_p=1/(\sigma\sqrt{2\pi})$.
Stirling's formula applied to
$P_p(\ell)=\binom{\ell-1}{n-1}p^n(1-p)^{\ell-n}$ gives
$$
 \sqrt n\,P_p(\ell)\longrightarrow c_p e^{-z^2/(2\sigma^2)}
 \qquad\text{if }(\ell-n/p)/\sqrt n\to z.
$$
Indeed use $\binom{\ell-1}{n-1}=(n/\ell)\binom{\ell}{n}$ and
expand the binomial relative entropy at $n/\ell=p$. On
$|\ell-n/p|\le n^{2/3}$ this also gives the upper bound
$C\exp(-c(\ell-n/p)^2/n)$ for the scaled mass by strict convexity.
Conditioning on any such sequence with finite limiting $z$, fixed
numbers of initial and final gaps converge jointly to independent
geometric samples. Prescribing them changes the remaining duration
and number of gaps by fixed amounts, so the ratio of the remaining
and original masses tends to one for each prescription.

The two infinite series defining $F$ converge by the strong law
and $1/p<\lambda$ in the reals and by $s_i\ge i$ at two.
The residue in (9) uses at most the first $k$ reversed gaps.
For the real tail take $1/p<\lambda'<\lambda$. The unconditional
probability of $G_i>\lambda'i$ is $O(e^{-ci})$ by the geometric
exponential moment. At bounded standardized shifts the conditional
cost is at most a constant times this for $i\le n/2$, using the
remaining duration's maximum mass $O((n-i)^{-1/2})$ and the
denominator $\gg n^{-1/2}$. For larger $i$ it is at most
$O(\sqrt n e^{-ci})$. Thus the tails go to zero in probability
uniformly as the truncation grows. For fixed $v$ the character
in (9) can be approximated to arbitrary accuracy in conditional
first mean by a function of the final finitely many gaps, and its
conditional mean tends to $F(v)$.

For some $v=t/2^k$ with $3\nmid t$ one has $F(v)\ne0$. In fact
the common recursion $3Y=1+2^{g_1}Y'$ and its dyadic version
with an independent copy of the pair give
$$
                         F(3v)=\mathbb E_{g_1}F(2^{g_1}v).         \tag{10}
$$
The additive ones cancel modulo $2^k$. If all primitive values
vanished, induction on the valuation at three would give zero
at all nonzero dyadics. Fourier uniqueness would make
$Y-(Y_2\bmod2^k)$ uniform on the real circle of circumference
$2^k$ for every $k$. Taking floors, $\lfloor Y\rfloor-Y_2$
would be uniform at every dyadic modulus.

In fact for some $b>0$ and all large $k$ there are sets $R_k$
of residues of relative size at most $e^{-bk}$ that carry at
least half the mass of $\lfloor Y\rfloor-Y_2$. The Bernoulli
bits of bias $p$ marking the renewal times $s_i<k$ determine
$Y_2\bmod2^k$. Since $p>1/2$, the bit strings of frequency
within a small fixed distance of $p$ have cardinality at most
$2^k e^{-2bk}$ by the binomial entropy bound for small enough
$b$, and probability tending to one. Restrict also the floor
of $Y$ to a fixed bounded range of probability above $3/4$.
Only boundedly many translates of the reflected residue set
are needed. This proves the concentration and contradiction.

Take $\ell=\ell_n$ nearest to $n/p$ in (9) with the nonzero
primitive value just found. Fourier inversion in the duration
bounds $|A_{2^\ell v}(\ell)|$ by $M_1(n)$. Hence
$M_1(n)\gg n^{-1/2}$, proving (a) since $M_1\le M_2$. The
tail bounds for the real series and the central Stirling estimate
are locally uniform. Finite truncations are continuous in $p$
by summable geometric tails. Thus each chosen nonzero value stays
bounded away from zero on a neighborhood and finitely many
neighborhoods cover any compact bias interval.

## 4. Moving the frequency away from the duration

We now use the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
For every fixed dimension $r\ge2$, fix $r$ independent rational
linear forms at each of $\infty,2,3$. For any fixed $\epsilon'>0$
the nonzero integer vectors for which the product of the $3r$ local
absolute values is at most the real maximum norm to the power
$-\epsilon'$ lie in finitely many proper rational subspaces.
Use $|q|_q=q^{-1}$ at a prime $q$.

Take $h=t2^m$ with $m\ge0$, $t$ any nonzero integer, and put
$d=m-\ell$, $D=|d|$. We claim that for some fixed $\epsilon>0$
and each $A>0$,
$$
 \sqrt n\,|A_h(\ell)|\ll_A D^{-A}
 \qquad (1\le D\le n^{3/4},\ \log_2(1+|t|)\le\epsilon D).          \tag{11}
$$
The same bound holds if $h$ is changed by a multiple of
$3^{1+2N}$, since this preserves the entire count experiment in
(3). Take $D$ large. In the first $\lceil CD\rceil$ steps of (3),
available for large $n$, require every interval of length
$u\ge D^{1/4}$ to satisfy
$$
 \sum (\lambda r_i-2)\ge\eta u/2 .
$$
Failure costs $O(D^2 e^{-cD^{1/4}})$ by concentration. Choose $C$
large enough and $\epsilon$ small enough in terms of the compact
bias range.

For $d>0$ the real value $a_j=t2^{d+m_j}/3^{b_j}$ reduces to
$x_j$ modulo one. Its magnitude starts above $1/2$ and ends below
$1/4$ by the interval bound. Let $L$ follow the last date above
$1/2$. There is no equality since the denominator is odd.
Then $L\asymp D$ by $b_j\le1+2j$ and
$$
 x_L=a_L,\qquad 2/9\le|x_L|<1/2,\qquad v_2(x_L)\ge2L .
$$
The lower bound uses the step ratio at least $4/9$.
For $d<0$ write $t=2^v t'$ with $t'$ odd. Take $L$ first with
$m_L\ge D-v$. Here $L\asymp D$ and
$$
 x_L=t'2^{m_L-D+v}/3^{b_L},\qquad
 |x_L|\le2^{-cD},\qquad v_2(x_L)\in\{0,1\}.
$$
Indeed the exponent is zero or one and the regular interval
starting at zero gives $\lambda b_L\ge(2+\eta/2)L$.

Reverse from $L$, writing $z_i=x_{L-i}$, $r'_i=r_{L-1-i}$,
$c_i=-e_{L-1-i}$, and $u_i=\sum_{j<i}r'_j$.
Then $4z_{i+1}=3^{r'_i}z_i+c_i$. We show that the number of
nonzero $c_i$ exceeds any fixed multiple of $\ln D$ eventually.

Fix a power of two $k$. For dyadic $D^{2/3}\le H\le D^{4/5}$
choose fixed small dyadic $\delta>0$ with
$4\lambda\delta<\eta/4$, and a power of two $C_1$ with
$1/C_1<\delta$. Split $\delta H\le i<H$ into cells of length
$H/(C_1 k)$, integral for large $D$. Suppose fewer than $k$
cells contain nonzero carries. Retain those cells and the initial
interval $0\le i<\delta H$, joining touching intervals. The
result has at most $k$ intervals of total length at most
$2\delta H$, with all lengths and intervening gaps at least
$H/(C_1k)$. For each interval $a\le i<b$ form the integer
$$
 \begin{aligned}
 V_{a,b}
  &=\sum_{a\le i<b} c_i4^i3^{u_H-u_{i+1}}\\
  &=4^a3^{u_H-u_b}(4^{b-a}z_b-3^{u_b-u_a}z_a).
 \end{aligned}                                                     \tag{12}
$$
The parenthesis is an integer by telescoping and has magnitude
strictly below $3^{u_b-u_a}$ by the interval bound. Discard zero
coordinates. The first coordinate is nonzero. For $d>0$ its second
term in parentheses dominates by $|z_0|\ge2/9$ and the drift.
For $d<0$ its two terms have different binary valuations since
$z_b$ has odd denominator and $v_2(z_0)<2$. The sum
$S=4^H z_H-3^{u_H}z_0$ is nonzero for the same reasons.

For each remaining coordinate,
$$
 |V|_2\le4^{-a},\qquad |V|_3\le3^{u_b-u_H},\qquad
 |V|\le4^a3^{u_H-u_a}\le3^{u_H}.
$$
The last inequality uses drift up to each positive $a$.
Use coordinate forms except for one replacement by the sum of
all coordinates. For $d>0$ replace the first form at two.
The integer $S$ is divisible by $4^H$ since $v_2(z_0)\ge2L$.
The product of all form values is bounded by
$$
                    4^{-H}\prod_{a,b}3^{u_b-u_a}.
$$
For $d<0$ replace the first form at infinity. Since
$|z_0|\le2^{-cD}$ and $H\le D^{4/5}$ we have $|S|\le4^H$,
giving the product bound
$$
                    4^H3^{-u_H}\prod_{a,b}3^{u_b-u_a}.
$$
Both are at most $2^{-c'H}$ for some $c'>0$ by drift and
$\sum (u_b-u_a)\le4\delta H$. The real maximum norm is at
most $3^{2H}$. Dimension one is impossible by the product
formula for an integer. In each dimension from two through $k$
the forms are fixed and independent at each place, so the stated
theorem gives finitely many proper rational subspaces, with
$\epsilon'$ chosen independently of $H$.

Yet for every nonzero coordinate,
$$
                  u_H-u_b\le v_3(V_{a,b})<u_H-u_a .
$$
The valuation gaps thus tend uniformly to infinity by drift in
the separating intervals. In any fixed nontrivial rational linear
relation among the coordinates, the smallest valuation of its
nonzero terms would be unique for large $H$. This excludes every
one of the finitely many subspaces. Therefore at least $k$ cells
contain nonzero carries. Use disjoint ranges at a fixed dyadic
ratio greater than $1/\delta$ to get at least $c_\delta k\ln D$
nonzero carries for all sufficiently large $D$. Only now let $k$
grow. Equation (3), including the cost of the excluded count
lists, proves (11).

## 5. Nonvanishing without a twist

For each fixed nonzero integer $t$ and integer $j$, Section 3 gives
$$
 \sqrt n\,A_{t2^{\ell_n}}(\ell_n-j)\longrightarrow c_p F(t2^j).
$$
Passing to the limit in (11) at each fixed pair gives, uniformly
for $\log_2(1+|t|)\le\epsilon |j|$,
$$
                   |F(t2^j)|\ll_A(1+|j|)^{-A}.                    \tag{13}
$$
Thus $f_v$ is summable at every nonzero dyadic $v$. Also for
fixed $t$ we can sum the convergence over $j$, since (11)
dominates for $|j|\le n^{3/4}$ except a bounded range, and the
remaining duration mass is exponentially small in $\sqrt n$.
The scaled untwisted mean tends to
$c_p S(t)$ where $S(t)=\sum_j F(t2^j)$. We have $S(2t)=S(t)$
by reindexing and $S(3t)=S(t)$ by (10), since the absolute sum
is unchanged by every shift.

Suppose all primitive $S(t)$ vanish, hence all $S(t)$ for nonzero
integers. Take the sets $R_M$ in Section 3. On the real circle of
circumference $2^M$ choose a nonnegative trigonometric polynomial
$$
 Q_M(x)=\sum_{|t|<2^M} a_t e(tx/2^M)
$$
at least one on each interval $r\le x\le r+1$ with $r\in R_M$
and $|a_t|\le a_0\ll e^{-bM}$. Indeed sum the Fejér kernels of
order $2^M$ in the unit circle coordinate, translated to
$(r+1/2)/2^M$, each times $\pi^2/(4\cdot2^M)$. The sine formula
gives the lower bound within half a cell. Positivity bounds
the absolute coefficients by the mean.

Let $q_j=\sum_t a_t F(t2^{j-M})$. This is the mean of $Q_M$ at
$2^j(Y-(Y_2\bmod 2^{\max(M-j,0)}))$, so $q_j\ge0$ and
$q_0\ge1/2$. By absolute summability and the assumed vanishing,
$\sum_{j\in\mathbb Z}(q_j-a_0)=0$. The sum over
$|j|\le e^{bM/2}$ is at least $1/2-O(e^{-bM/2})$. On the
complement (13) applies with $j-M$ for all $0<|t|<2^M$ when
$M$ is large. The absolute tail is
$O_A(2^{M+1} e^{-(A-1)bM/2})=o(1)$ on choosing $A$ large.
This contradiction shows that some primitive $S(t)\ne0$.
It proves $M_0(n)\gg n^{-1/2}$. As in Section 3 the convergence
at each fixed $t$ and continuity in $p$ are locally uniform,
using the uniform tails (11) and (13). A finite cover gives
the local uniformity of the lower bound.

## 6. All large profiles

Fix $p$. Along any sequence $n\to\infty$ and primitive $h=h_n$
with $\sqrt n P_2(A_h)$ bounded away from zero, (7) with $s=1/2$
gives some $\ell=\ell(n)$ with $\sqrt n|A_h(\ell)|$ also bounded
away from zero. Indeed the sum at exponent one is at most the
square root of the maximum times the sum at exponent one half.
The mass bounds of Sections 2 and 3 allow a subsequence on which
$(\ell-n/p)/\sqrt n\to z$ finite.

By (3) and the uniform tail of $R$ there is a count list with
both $R$ and $B$ bounded independently of $n$. Otherwise one
could make $\mathbb E\rho^B$ arbitrarily small. Take a diagonal
subsequence on which $Z_0$ and each finite initial segment of
the counts and carries stabilize. The limiting $b_j$ tend to
infinity, and only finitely many limiting carries are nonzero.
For every $j\le N$ the recurrence gives
$$
 h2^{-\ell}\equiv Z_0/2+
       \sum_{i<j}2^{-m_i-2}3^{b_i} e_i\pmod{3^{b_j}}.
$$
Thus $h2^{-\ell}$ tends in $\mathbb Z_3$ to a fixed dyadic
rational $v$ of valuation zero at three.

Put $q=\min(n,v_3(h2^{-\ell}-v))$ with $v_3(0)=\infty$.
Then $q\to\infty$. We claim $r=n-q$ is bounded. Otherwise
pass to a subsequence with $r\to\infty$ and write
$$
                h\equiv 2^\ell v+3^q a\pmod{3^n}                  \tag{14}
$$
with primitive $a$, since $2^\ell v$ is integral for large $n$.
On $s_n=\ell$ the first frequency gives (9). The second contributes
$e(aU_r/3^r)$ using only the first $r$ gaps. Approximate (9) in
conditional first mean to error $\epsilon$ by a unit phase of the
last $k$ gaps as in Section 3, with $k$ fixed. This costs $O(\epsilon)$
in the scaled coefficient. The intervening $q-k$ gaps have maximum
duration mass $O((q-k)^{-1/2})$. Given the last gaps, sum over
the durations of the first $r$, bounding their absolute sum by
$O(r^{-1/2})$ from (7). Independence before imposing the duration
therefore bounds the scaled main term by
$$
                    O\left(\sqrt{\frac{n}{(q-k)r}}\right)=o(1).
$$
This contradicts the chosen coefficient for small $\epsilon$.

We may now use (14) with $r$ fixed and $a$ fixed modulo $3^r$,
taking $a=0$ if $r=0$. Put $m_r(a)=\mathbb E e(aU_r/3^r)$ for
$r>0$, $m_0(0)=1$. We have convergence in $\ell^1(\mathbb Z)$,
$$
 \left(\sqrt n\,A_h(\ell-j)\right)_{j\in\mathbb Z}
       \longrightarrow c_p e^{-z^2/(2\sigma^2)} m_r(a) f_v.       \tag{15}
$$
In fact this holds for any (14) with these fixed parameters and
standardized duration limit. At each fixed $j$ the phase (9)
uses $v2^j$ on the event $s_n=\ell-j$. The initial $r$ gaps and
any fixed terminal segment become independent by the mass ratio
in Section 3. Taking the tail limit gives the asserted coefficient.
For summability write $v=t2^{-k}$ with fixed $k\ge0$. Apply (11)
at shift $j-k$ since the correction in (14) is divisible by
$3^{1+2N}$ for large $n$. Bounded shifts use the maximum mass
bound. Outside $|j-k|\le n^{3/4}$ the duration tail again costs
$o(1)$ after scaling. This proves (15).

## 7. Attainment and finiteness

Each $P_i$ is continuous in the first norm and unchanged under
translation, index reversal, and complex conjugation. Taking
$h=t2^{\ell_n}$ gives (15) with $v=t$, $r=0$, $z=0$. This proves
the lower limit in (1) with a supremum. That supremum is finite
by (7) and positive by Section 5. Conversely take maximizing
frequencies along any subsequence realizing the upper limit.
The first norm dominates the other tests, so (15) applies after
extraction. The limit is at most $c_p P_i(f_v)$, and $P_i(f_v)$
is unchanged by sign and powers of two in $v$. Removing both gives
a positive odd integer prime to three. This proves (1) and attainment.
For $r>0$ one has $|m_r(a)|<1$ since the first gap gives two
different residues modulo three with positive probability and
the character is primitive. Hence every extraction from an
asymptotically maximizing sequence must have $r=0$, $z=0$, and
maximizing odd part.

If there were distinct positive odd maximizers $t_k$ for all $k$,
take increasing $n_k$ so large that $h=t_k2^{\ell_{n_k}}$ achieves
ratio at least $1-1/k$ and $\log_2 t_k\le\sqrt{n_k}$.
Extracting as above gives
$t_k2^{\ell_{n_k}}\equiv v2^\ell\pmod{3^{n_k}}$ with fixed $v$
and $\ell-\ell_{n_k}=o(\sqrt{n_k})$. Cancel $2^{\ell_{n_k}}$
and clear dyadic denominators. The integers have magnitudes
$2^{O(\sqrt{n_k})}$, so the congruence is equality. This fixes the
odd part, a contradiction.

Finally on every subsequence of an asymptotically maximizing sequence
we have extracted a further one of the form (2). If the minimum of
$|m_n-n/p|/\sqrt n$ over the representations there, infinite if
absent, failed to tend to zero, a subsequence bounded away from zero
would contradict this extraction. Conversely for any sequence in
(2), fix the sign and odd part on a further subsequence of any
subsequence by finiteness. Equation (15) with $\ell=m_n$ proves
the required ratio limit there and hence on the full sequence.
