---
name: theory/g0_cycles/L15377_local_marks_in_cycles/_proof
desc: |
  A nonzero partial sum either permits an early substitution at
  two or raises a prefix rank at three. Both give a fixed saving
  in the product of local absolute values. Apply one of three
  relation bounds, then count windows over the whole lap.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15377_local_marks_in_cycles/_proof

***

We prove [[theory/g0_cycles/L15377_local_marks_in_cycles/_index|L15377]].
Throughout, $\log$ is binary and $\ln$ is natural. Sections 1
and 2 give a common argument for the local estimate. Sections 3
and 4 finish it under the three alternative assumptions. Sections
5 and 6 apply it to cycles.

## 1. A short list of terms

Suppose (a) fails. Write $W=W_0$ and
$F(t)=\sum_{0\le i<t}f_i$. Multiply each recurrence by
$2^{F(i)}3^{-i-1}$ and sum. The transported label at time $t$ is
$$
 T(t)=2^{F(t)}3^{-t}W_t
     = W+\sum_{z_\nu\le t}\sigma_\nu u_\nu .
 \tag{1}
$$
Here we mark $i$ when $a_i\ne c_i$. Each mark gives two
terms of date $z_\nu=i+1$.
Their signs are $+1,-1$, and the terms are
$$
 u_\nu=Q2^{v_\nu}3^{-z_\nu},\qquad
 0\le v_\nu\le L+2z_\nu-1 .
$$
Indeed the two exponents are $F(i)+a_i$ and $F(i)+c_i$.
There are fewer than $k$ terms even when $k$ is odd. Keep
each occurrence, including repeated values. Put $T=T(2L)$.
We have
$$
 T(t)\ne0\quad(0\le t\le2L),\qquad
 v_2(T)\ge2L .
$$
All of $W,u_\nu,T$ are in $\mathbb Z[1/6]$. Their numerators
and denominators have magnitude at most $e^{10L}$.
For this, use $F(2L)\le4L$, $|W_i|\le2^L$,
$\log Q\le L/(64k)$, and denominator at most $3^{2L}$ in
the individual formulas. Thus their local log absolute values
at infinity, two, and three are bounded by $10L$ in magnitude.

Start with $W$ of date zero and every $u_\nu$ as the coordinates
of a vector $x$. The dimension is at most $k$. During the proof
we keep some of these coordinates, and represent every original
one as a rational row on the retained list. Use (1) for the
rows of $T(t)$, including $T$. When a nonzero rational relation
among retained coordinates is available, solve for a coordinate
of earliest date among those with nonzero coefficients. Break
ties by the original list order. Delete that coordinate and
substitute everywhere.

Three properties follow by induction. Each retained coordinate
still has its own coordinate row. Each original coordinate uses
only retained coordinates of its date or later. Each row takes
its original numerical value. In particular the row of $T(t)$
is nonzero at every cut, even if several of its terms cancel.

## 2. A saving at two or three

At a stage of dimension $r$ write $x$ for the retained vector.
At each place $v\in\mathcal S=\{\infty,2,3\}$ we will choose
an integer matrix $A_v$ of $r$ independent rows, with
$A_\infty=I$, such that
$$
 \mathcal P(x)=
 \prod_{v\in\mathcal S}\prod_{j=1}^r |(A_vx)_j|_v
 \le e^{-L/4}.
 \tag{2}
$$
Use $|v|_v=1/v$ at the primes. Start with coordinate rows at
all places. Change rows at just one prime and clear substituted
rows by a common positive integer denominator there. This
clearing can only decrease the product. All rows used take
nonzero values.

The three-place product for each $u_\nu$ is $Q$ since $Q$ is
prime to six. Their total contribution to $\ln\mathcal P$
before changes is at most $k\ln Q\le L/64$. For $W$ the product
is at most $2^L$.

**If $W$ remains**, replace its row at two by that of $T$.
The rational coefficient of $W$ is one since every $u_\nu$
has later date. The three factors for this row after replacement
contribute at most $2^L2^{-2L}$.

**If $W$ has gone and $T$ uses a coordinate dated $z<L/4$**,
replace that coordinate at two by $T$. The old binary valuation
was at most $L+2z-1<3L/2$. Thus the change saves at least
$(L/2)\ln 2$ in the logarithm. In both cases the nonzero
replacement coefficient proves independence.

**In the remaining case**, work at three. Let $R(t)$ be the
rank over $\mathbb Q$ of the rows for $W$ and all original
terms of date at most $t$. Let $N(t)$ count retained coordinates
of date at most $t$. We always have $R(t)\ge N(t)$. For
$0\le t<L/4$, the row
$$
 T(t)=T-\sum_{z_\nu>t}\sigma_\nu u_\nu
$$
uses only coordinates of date greater than $t$. This follows
from the case assumption on $T$ and the date condition on all
original terms. By (1) that row also belongs to the prefix span
and is nonzero. It is independent of the $N(t)$ earlier
coordinate rows. Thus $R(t)\ge N(t)+1$ at every such cut.

Scan the original rows $W,u_\nu$ in date order at three, keeping
each row that raises the rank. This gives a basis since all
retained coordinates occur. Exactly $R(t)$ chosen rows have
date at most $t$. The sum of dates on the retained coordinates
minus the sum on the chosen rows is
$$
 \sum_{t=0}^{2L-1}\big(R(t)-N(t)\big)\ge L/4 .
$$
Indeed a row dated $z$ is counted at $2L-z$ cuts on or after
its date. As $|u_\nu|_3=3^{z_\nu}$ and $|W|_3\le1$, replacing
the basis saves at least $(L/4)\ln3$ in the logarithm.

This proves (2) in all cases. Even after subtracting $L/64$
from the saving it is greater than $L/4$, using
$\ln2>2/3$ and $\ln3>13/12$. These follow by retaining one
and two terms respectively in
$\ln((1+t)/(1-t))=2\sum_{j\ge0}t^{2j+1}/(2j+1)$.

At dimension one, if the two finite rows have integer
multipliers bounded by $e^D$ in magnitude, the product is at
least $e^{-2D}$. The single coordinate is integral outside
$\mathcal S$, so its product over $\mathcal S$ is at least
one. Each nonzero multiplier costs at most $D$ in the
corresponding local logarithm. We will reach this contradiction
to (2) either with fixed multipliers along a sequence or with
$2D<L/4$.

## 3. Fixed dimension

For C, fix $k$. If the required threshold did not exist,
we would have examples violating (a) along a sequence with
$L\to\infty$. Pass to a subsequence fixing the length of the
list, its signs, and the choices of rows at each place. These
choices range over finite sets, since the initial rows are
coordinate rows or the signed sum for $T$. The dates and the
numerical values may still vary.

At dimension $r\ge2$, multiply $x$ by $3^{2L}$ to get an
integer vector $x'$ of sup norm at most $e^{14L}$. The product
in (2) is unchanged since the scaling factors multiply to one
over $\mathcal S$. Hence
$$
 \mathcal P(x')\le e^{-L/4}\le\|x'\|_\infty^{-1/64}.
$$
Use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with the three fixed systems of independent forms and exponent
$1/64$. The integer vectors lie in finitely many proper rational
subspaces. On an infinite subsequence there is one fixed nonzero
rational relation on $x'$ and thus on $x$.

Now fix the coordinate deleted by that relation on a further
subsequence. The substitution coefficients are fixed. At the
next stage there are again only finitely many row choices,
even with arbitrary dates, and we may fix the denominator once
for those rows. Repeat until dimension one, where Section 2
gives a contradiction. This proves C without a quantitative
bound on the exceptional subspaces.

## 4. Growing dimension

For either A or W we keep a common positive denominator for
the representations of $W$, every $u_\nu$, and $T$. After
$j$ deletions, bound it and each integer numerator in magnitude
by $e^{D_j}$ where
$$
 D_j=2^{8k(j+1)}\le2^{16k^2}\qquad(0\le j<k).
$$
The initial coefficients are at most one in magnitude. At
each stage with $r\ge2$, it suffices to obtain a nonzero
integral relation $z\cdot x=0$ with
$$
 \ln\|z\|_\infty\le2^{4k}D_j .
 \tag{3}
$$
Indeed, solving for a coordinate with coefficient $z_b\ne0$
multiplies the denominator by $|z_b|$. Each new numerator is,
up to sign, the difference of two products of one old numerator
and one relation coefficient. Its log size when nonzero is at
most $\ln2+(1+2^{4k})D_j\le D_{j+1}$. Use the earliest date
rule of Section 1. Thus (3) at each stage reduces us to the
dimension-one contradiction. Indeed, both thresholds have
$\log L\ge 32k^2$ and
$\log(48k(D_j+\ln k))\le16k^2+\log(96k)<32k^2$.

**W.** All matrices of Section 2 are integral after clearing,
with entries of magnitude at most $e^{D_j}$. Their nonzero
outputs have local log absolute values bounded in magnitude
by $10L+D_j\le32L$. We have $D_j\ge k$ and
$$
 \log(L/D_j)\ge 2^{181}k^{12}\log k-16k^2
                 \ge 2^{180}k^{12}\log k .
$$
Together with (2), $x\in\mathbb Z[1/6]^r$ and $A_\infty=I$,
these are precisely the hypotheses for the
[[theory/g0_cycles/L15376_witt_relation_bound/_index|integer relation of L15376]]
under (V) and (E). Its conclusion is (3).

**A.** Apply the
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|provisional L13653]]
over $\mathbb Q$ with finite places two and three. The list
of forms consists of the rows in the three matrices, with
$R\le3r$ rows in total. Its height, using the affine height
of each row with an appended one, is at most $D_j$. Write
$h$ for the natural logarithm of the projective height of $x$
with no appended one. By the same denominator clearing as in
Section 3, $0\le h\le14L$. The product of the local sup norms
over $\mathcal S$ is at least $e^h$, since the omitted local
norms are at most one. Thus the normalized product satisfies
$$
 \Lambda=\frac{\mathcal P(x)}
               {\prod_{v\in\mathcal S}\|x\|_v^r}
 \le e^{-rh-L/4}\le e^{-(r+1/128)h}.
$$
The precision parameter in L13653 is $n=127$.

To check the lower threshold on $h$, evaluate the normalized
product on a primitive integer representative with sup norm
$e^h$. Its finite sup norms are one. Each row evaluates to a
nonzero integer of magnitude at most $k e^{D_j+h}$. At either
prime its absolute value there is at least $1/(k e^{D_j+h})$.
At infinity its normalized value is at least $e^{-h}$. Hence
$$
 3r(h+D_j+\ln k)\ge -\ln\Lambda\ge L/4,\qquad
 h\ge L/(16k).
$$
Here we used $D_j+\ln k<L/(48k)$.

For degree one and $n=127$ the threshold factor of L13653 is
$2^C$ with
$$
 C=(16(r+R+1))^{3r+70}\,2^7\,128^6\,9^7
 \le k^{80k}.
$$
The last factor uses $\lfloor\log(2\cdot128)\rfloor+1=9$.
Here $16(r+R+1)\le k^3$ and $2^7\,128^6\,9^7\le k^{19}$
for $k\ge16$. Also
$$
 \begin{aligned}
 \log\big(16k(1+D_j+\ln6)\big)
 &\le16k^2+\log(16k)+2\\
 &<k^{100k}-k^{80k}.
 \end{aligned}
$$
The field discriminant is one and the finite logarithmic
contribution is $\ln6$. Consequently
$2^C(1+D_j+\ln6)<L/(16k)\le h$, as required with strict
inequality. The height bound on the returned hyperplane gives
a primitive integral normal $z$ satisfying
$$
 \ln\|z\|_\infty\le4^r(r+1)^2(1+D_j)\le2^{4k}D_j .
$$
This proves (3) under A, and finishes (a).

## 5. From cyclic gaps to local labels

The lap has $A_{i+p}=A_i+S$. Starting at any site $i$ and
iterating the affine recurrence through one lap gives the
unique periodic solution
$$
 \begin{aligned}
 x_i&=N_i/d,\qquad d=2^S-3^p,\\
 N_i&=\sum_{j=0}^{p-1}3^{p-1-j}2^{A_{i+j}-A_i}.
 \end{aligned}
$$
Here $d\ne0$ is prime to six and $N_i$ is odd, since only its
first summand is odd. The identity
$2^{g_i}N_{i+1}=3N_i+d$ shows that $\gcd(N_i,d)$ is independent
of $i$. Write $x_i=X_i/Q$ in lowest terms with $Q>0$. The
$X_i$ are odd, $Q$ is prime to six, and
$$
 2^{g_i}X_{i+1}=3X_i+Q .
 \tag{4}
$$
In particular $g_i=v_2(3X_i+Q)$. Equal $X_i$ at distinct
sites in the lap would force the following gaps to agree
forever, contrary to least period $p$.

Conversely every least lap of odd integer returns of period
$p>1$ fits these assumptions. A shorter period of its gaps
would give a shorter affine return whose positive slope differs
from one. Its fixed point and the fixed point of any of its
positive iterates coincide, contradicting minimality. The
sites avoid $1$ and $-1$, both fixed by odd return. Hence
$2<3+1/x_i<4$, and taking the product over the lap gives
$p<S<2p$. In particular this covers every nontrivial positive
integer cycle.

The definition of depth gives
$$
 f_i=\frac{S+r_{i+1}-r_i}{p},\qquad
 g_i=f_i+c_{i+1}-c_i .
$$
The $f_i$ are integers in $(0,3)$, hence one or two. The depth
can fall by at most one per step and attains zero. It therefore
visits every level through $H$, giving $H+1\le B$ in any of
the allowed orders. Put
$$
 F_i(n)=\sum_{j=0}^{n-1}f_{i+j}
       =ns+\frac{r_{i+n}-r_i}{p}.
$$

Fix a lag $0<\ell<p$. Write $\ell S=bp+h$, $0\le h<p$,
and define
$$
 a_i=c_{i+\ell}+\mathbf1_{\{r_i<h\}},\qquad
 W_i=2^{a_i}X_{i+\ell}-2^{c_i}X_i .
$$
Indeed $r_{i+\ell}=r_i-h+p\mathbf1_{\{r_i<h\}}$, so
$$
 A_{i+\ell}-A_i-b=a_i-c_i,\qquad
 a_{i+1}-a_i=g_{i+\ell}-f_i .
$$
The first identity identifies the marks and differencing it
gives the second. Distinct odd $X_i$ ensure that $W_i\ne0$.
Using (4) at the two sites yields
$$
 2^{f_i}W_{i+1}=3W_i+Q(2^{a_i}-2^{c_i}).
$$
Let $u=2^S3^{-p}$. Applying (1) over a lap, with $F_i$ in
place of $F$, gives
$$
 (u-1)W_i
 =Q\sum_{j=0}^{p-1}
   2^{F_i(j)}3^{-j-1}(2^{a_{i+j}}-2^{c_{i+j}}).
 \tag{5}
$$
Each multiplier $2^{F_i(j)}3^{-j-1}$ is at most
$2u^{j/p}\le2\max(1,u)$. The
[[theory/g1_tower/L328_rhin87_effective_measure/_index|irrationality measure of L328]]
at $S/p$ gives
$$
 \begin{aligned}
 v&=p\ln2\,|S/p-\log 3|>\frac1{720p^{133/10}},\\
 \frac{\max(1,u)}{|u-1|}
 &=\frac1{1-e^{-v}}\le1+\frac1v\le1440p^{14}.
 \end{aligned}
$$
Here $v=|\ln u|$. This uses $e^v\ge1+v$ for either sign of
$u-1$.
Since $0\le a_i,c_i\le H+1$, (5) gives
$$
 |W_i|\le Q\,2^H\,5760p^{15}\le 2^{H+32P+Y}.
 \tag{6}
$$
Now $H+32P+Y\le L$ supplies all the size conditions of (a)
for any window of $2L$ transitions, including the last label.
This proves the window claim of (b).

Write $t_\ell$ for the mark count per lap. It is positive
by (5), since $W_i\ne0$ and $u\ne1$. We identify a lag with
$t_\ell\le2B$.

* If $\gcd(S,p)=1$, choose $\ell$ with $h=1$. Each residue
  occurs once and the lag decreases it by one modulo $p$.
  At positive residues the marks are exactly the changes of
  depth in the sorted list. The unique zero residue occurs
  at a minimizing site, with depth zero. Its transition to
  residue $p-1$ is always marked because $a_i\ge1$ there.
  Thus $t_\ell=B$. The same count holds for the polynomial
  in the statement. Denote by $b_r$ the depth at residue $r$.
  For each $r>0$ the coefficient is $2^{b_{r-1}}-2^{b_r}$,
  and the constant is $2^{1+b_{p-1}}-1$.
* If $g=\gcd(S,p)>1$, choose $\ell=p/g$. This has $h=0$.
  The indices of each fixed residue are a single congruence
  class modulo $p/g$. The lag cycles them in time order.
  With $m$ linear changes inside one such group, closing it
  gives at most $2m$ changes, since for $m=0$ it adds none.
  Sum over groups to obtain $t_\ell\le2B$.

Any stretch of $z$ consecutive unmarked transitions starting
at $i$ has $2^{F_i(z)}W_{i+z}=3^zW_i$, hence $2^z\mid W_i$.
By (6), $z\le H+32P+Y$. Counting one mark and its following
unmarked stretch at a time yields
$$
 p\le t_\ell(H+32P+Y+1)\le2B(B+32P+Y+1).
$$
This proves (b). For $Q=1$ we have $P\le2+\log p\le4\sqrt p$
(the last inequality follows by differentiation). If $B<\sqrt p$
then $B+32P+1\le130\sqrt p$, giving $B\ge\sqrt p/260$.
For larger $B$ this lower bound is immediate.

## 6. Counting windows and choosing the scale

For (c) suppose $B\le\sqrt{pk}/16$ and $Y\le p/(4096B)$.
Choose
$$
 L=\left\lfloor\frac{pk}{32B}\right\rfloor
 \ge\frac{pk}{64B}\ge\frac{\sqrt{pk}}4 .
$$
The quantity being rounded is at least two. The assumed
threshold thus holds for $L$. We have $kY\le L/64$,
$H\le B\le L/4$, and $32P\le\sqrt p/2\le L/2$. These imply
$H+32P+Y\le L$. Use (b) at the lag with $t_\ell\le2B$.
Over the $p$ starting dates, each marked residue class of
dates occurs $2L$ times in the windows, even for $2L>p$.
Consequently
$$
 pk/2\le2Lt_\ell\le4LB\le pk/8,
$$
a contradiction.

For (d), set $Q=1$. Under C the hypotheses of (c) hold for
each fixed $k$ once $p$ is sufficiently large. Thus
$B/\sqrt p>\sqrt k/16$ eventually for each such $k$.

For both explicit choices below, $P\ge2^{256}$ implies
$32P\le\sqrt p/2$ since $p>2^{P-2}$. Also for $k\ge16$,
$$
 \log(\sqrt{pk}/4)\ge (P-2)/2 .
$$

**Under A**, put $U=\log P$. If $U\ge2^{32}$ take
$$
 G=\frac{U}{256\log U},\qquad k=\lfloor G\rfloor .
$$
Then $G\ge16$, $k\ge G/2$, and
$100k\log k\le100U/256\le U-2$. Thus
$k^{100k}\le P/4\le(P-2)/2$. By (c),
$$
 B>\frac{\sqrt p}{16}\sqrt{\frac{U}{512\log U}} .
$$
For $4\le P$ and $U<2^{32}$ we have
$\sqrt{U/\log U}\le 2^{16}$. For $P=3$ this factor is at
most two since $3/2<\log 3<2$ and $\log(3/2)>1/2$.
In both ranges $B\ge\sqrt p/260$ suffices for the prefactor
$2^{-80}$. At $P=2$ the denominator $\log\log P$ is zero.

**Under W**, for $P\ge2^{256}$ take
$$
 G=2^{-16}(P/\log P)^{1/12},\qquad k=\lfloor G\rfloor .
$$
Here $G>16$ by substitution at the cutoff and monotonicity,
so $k\ge16$ and $k\ge G/2$. We have
$$
 2^{181}k^{12}\log k\le 2^{-11}P\le(P-2)/2.
$$
Part (c) gives
$$
 B>\frac{\sqrt p}{16}\sqrt{G/2}
 \ge 2^{-20}\sqrt p\,(P/\log P)^{1/24}.
$$
For $2\le P<2^{256}$ the last power of $P/\log P$ is less
than $2^{11}$, and $2^{11-20}<1/260$. The bound
$B\ge\sqrt p/260$ from Section 5 again suffices. This proves (d).
