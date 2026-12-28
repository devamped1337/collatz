---
name: theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/_proof
desc: |
  Normalize a short interval of ranks on one clock. Project
  the integer carry differences onto many subsets of pieces.
  Combine a bound on terminal multiplicity with conditional
  entropy estimates for letters of lengths one, two, five,
  and seven.
tags: []
sources: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/_proof

***

We prove the [table of L15529](_index.md). The argument uses
coprimality from L14542, separation from the proof of L13712,
and the difference bound of L15528. All maxima and minima
of a cycle below refer to odd sites.

## 1. A common clock for a short interval of ranks

Use binary logarithms and put
$$
 \theta=\log 3,\qquad t=\log_3 m,\qquad
 2^{e_i}x_{i+1}=3x_i+1,\quad x_0=m,\qquad
 E_r=\sum_{0\le i<r}e_i,\quad A=E_K,\quad\omega=A/K.
$$
Extend the sites periodically and $E_{r+K}=E_r+A$. This section
works for any fixed $4\le S_0<8$ with $\limsup X/m\le S_0$.

First $K=o(m)$. Distinct odd sites give $K=O(m)$, so $m\to\infty$.
Follow $\lfloor\log m\rfloor=l$ shortcut steps from each odd site.
All shortcut sites are in $[m,13m]$ eventually, including the even
ones between odd dates. Each step contributes $-1$ to the logarithm
of the site, with an additional $\theta+O(1/m)$ at each odd
departure. There are $l/\theta+O(1)$ odd departures. A fixed
parity word determines the start modulo $2^l$, since differences
between starts with that word are multiplied by an odd integer
divided by $2^l$. Each class thus contains $O(1)$ starts here.
The number of words is at most $2^{l H_2(1/\theta)+o(l)}$ by
the binomial bound, with binary entropy $H_2(1/\theta)<1$.
This proves the assertion.

Multiplying the cycle equations gives
$$
 0<\Delta=A-K\theta=\sum_{r=0}^{K-1}
 \log\left(1+\frac1{3x_r}\right)=O(K/m)=o(1).
$$
In particular $2^A>3^K$. The shortcut word has least period
$A$. A repeated shorter parity block would give a shorter
cycle, since its increasing affine map has no nontrivial
periodic orbit. Hence
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542(4)]]
gives $\gcd(A,K)=1$ with reduced denominator one and $X<8m$.

For each integer $j$ let $rA\equiv j\bmod K$. Put
$$
 H_j=2^{1+E_r-(rA-j)/K},\qquad Y_j=H_j x_r.
$$
The representative of $r$ is immaterial. Increasing $j$ by $K$
doubles both quantities, and
$$
 Y_{j+A}=3Y_j+H_j,\qquad
 \left|\log(Y_j/(2m))-j/K\right|\le\Delta .                   \tag{1}
$$
For the inequality use $0\le r<K$. The error is the first $r$
terms of the sum defining $\Delta$, less $r\Delta/K$.

Let $\lambda=\log(S_0/4)$. Fix small $\tau>0$ with
$\tau<1/10$, $\lambda+4\tau<1$, and put
$J_0=\lceil(\lambda+2\tau)K\rceil$. Choose any base rank $j_0$.
At date $i$ set
$$
 j_i=j_0+iA,\quad
 D_i^*=2^{\lfloor(j_i-J_0)/K\rfloor},\quad
 y_i=\{(j_i-J_0)/K\},\quad f_i=\lfloor y_i+\omega\rfloor .
$$
On all integer offsets $0\le b\le\tau K$ take labels
$Z_i(b)=Y_{j_i+b}/D_i^*$ and marks $M_i(b)=H_{j_i+b}/D_i^*$.
For large $K$ we have
$$
 \begin{aligned}
 y_i+\lambda+\tau
 &<\log(Z_i(b)/(2m))< y_i+\lambda+4\tau,\\
 Z_i(b)&=(2m\,2^{y_i+J_0/K})2^{b/K}+O(K).
 \end{aligned}                                                \tag{2}
$$
Both follow from (1). In particular $X/2<Z_i(b)<8m$, so the
power of two $M_i(b)$ belongs to $\{1,2,4\}$. The labels at
each date are integers with distinct odd parts. Mark four
requires $y_i\ge1-\lambda-4\tau$. We have
$$
 2^{f_i} Z_{i+1}=3Z_i+M_i,\qquad
 \left|\sum_{i=r}^{s-1}f_i-(s-r)\omega\right|<1.              \tag{3}
$$
Indeed $D_{i+1}^*/D_i^*=2^{f_i}$, and $f_i\in\{1,2\}$ since
$\omega\to\theta$. At an offset the actual halving exponent is
$f_i+\log(M_{i+1}/M_i)\ge1$.

## 2. Which pieces determine the signed carries

For a word $w=(M_0,\ldots,M_{\ell-1})$ on any consecutive
piece, restarting subscripts there, put
$$
 C(w)=\sum_{i=0}^{\ell-1}3^{\ell-1-i}2^{\sum_{0\le j<i}f_j}M_i.      \tag{4}
$$
For an ordered pair of offsets the record on the piece is the
**integer** $C(w)-C(w')$. We use the following projection fact
for any family satisfying (3) with common $f_i\in\{1,2\}$,
$\omega\to\theta$, marks in $\{1,2,4\}$, and integer labels
$0<Z_i<8m$ distinct at each date.

Fix $\eta>0$. Take $(1+\eta)t\le n=O(t)$ dates split into
a fixed number of pieces with a guard interval between
adjacent pieces and at each end. Lengths of pieces and guards
are bounded below by fixed positive multiples of $t$. Fix
the marks on the guards throughout the family. The records
on any pieces of total length at least $(1+\eta)t$ determine
all the piece records for large $K$. The full record determines
the signed terminal difference $Z_n(b)-Z_n(c)$ exactly.

Indeed let $P_j$ be the sum of the last $j$ values of $f_i$,
$P_0=0$. Iteration of (3) gives
$$
 Z_n\equiv\sum_{j=1}^n3^{j-1}2^{-P_j}M_{n-j}\pmod{3^n}.
$$
In reverse order a piece $[s,e)$ contributes
$3^s2^{-P_e}C(w)$, with $w$ in chronological order. Thus
the full record fixes the terminal difference modulo $3^n$,
hence exactly since $3^n/m\to\infty$.

Now subtract two records agreeing on the selected pieces.
The omitted pieces in reverse order are $[s_i,e_i)$,
$1\le i\le d$. If $d=0$ we are done. Let $w_i$ be the
difference of records on piece $i$. Its coefficients at the
dates in (4) have magnitude at most six. By (3) and
$\omega\to\theta$ it satisfies
$|w_i|\le Y_i^*=3^{e_i-s_i+o(t)}$, with $Y_i^*\ge1$.
The signed combination of four terminal labels is bounded by
$32m$. Dividing the congruence by $3^n$ gives
$$
 \left\|\sum_{i=1}^d
 \frac{(2^{-P_{e_i}}\bmod 3^{n-s_i})w_i}{3^{n-s_i}}\right\|
 \le \frac{32m}{3^n},
$$
where the norm is distance to the nearest integer.

Apply [[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_proof|Lemma 2 of the proof of L13712]]
with scale $X_*=3^n$, inverse width $M_*=3^n/(100m)$,
and exponents $F_i=P_{e_i}$. Put $F_0=0$ and $s_{d+1}=n$.
For some fixed $c>0$ we have
$$
 \begin{aligned}
 3^n2^{F_d}&\le X_*^3,\qquad 32m/3^n\le2/M_*,\\
 \prod_i Y_i^*&\le3^{n-(1+\eta)t+o(t)}\le M_*X_*^{-c},\\
 Y_i^*&\le X_*^{-c}
        \min(3^{s_{i+1}-s_i},2^{F_i-F_{i-1}}).
 \end{aligned}                                                 \tag{5}
$$
The guard after a piece in reverse order supplies the first
local saving. The one before it supplies the second, since
the binary exponent over any interval of length $l$ is
$\theta l+o(t)$ by (3). Both end guards matter. The lemma
forces every $w_i=0$ using the rational Subspace Theorem in
fixed dimension $d+1$. Its threshold can be taken for all
the finitely many projections simultaneously.

In particular the words of marks are distinct. A zero
record forces equal terminal labels, hence equal offsets.
Given a record and the first offset, the second is unique.
No decoding of individual mark differences is needed here.

With $S_0=4$ one can also fix all marks where four is allowed.
Any two records then agree on a piece
only if their date by date mark differences agree there.
Indeed in their difference each coefficient in (4) has size
at most two, so reduction modulo three strips them in order
from the last date. In this case the signed differences of
labels at every earlier date follow by reversing (3).
Thus projection also preserves and reflects two-sum
equalities of the mark words, allowing repeated summands.
The frequency argument below shows that this additional
fixing costs $o(t)$ bits in successive limits.

## 3. Grouping the exceptional dates

Now $S_0\le4.74$. Put $p_K=\omega-1$, $z_K=2p_K-1$,
$p=\theta-1$, $z=2p-1$, and $a=1-p$.
Call $y_i\in[1-L,1)$ exceptional, where $L=\lambda+4\tau$.
For small enough fixed $\tau$ and large $K$,
$$
 0<L<2-3p_K<2z_K .
$$
There is room since $4\cdot2^{2-3p}=128/27>4.74$.
On each piece of length tending to infinity these phases
are uniformly distributed on the circle before restricting
to the exceptional interval. Indeed for each fixed nonzero
integer $r$, the mean of $\exp(2\pi\mathrm i r y_i)$ tends to zero
uniformly in the initial phase by summing a geometric series,
since $p_K\to p$ irrational. For interval counts sandwich the
indicator by continuous periodic functions with arbitrarily
small excess in their integrals. Convolving these with the
kernels $U^{-1}|\sum_{j=0}^{U-1}\exp(2\pi\mathrm i jx)|^2$ gives uniform
trigonometric approximations, since the kernels have integral
one and their mass outside any fixed neighborhood of zero
tends to zero. This also handles intervals with convergent
endpoints by squeezing between fixed intervals.

Two exceptional dates at distance at most four must have
distance two. In fact $\|j p_K\|>L$ for $j=1,3,4$ at large
$K$. In two steps the phase increases by $z_K$ modulo one.
There cannot be three consecutive exceptional visits two steps
apart, since $L<2z_K$ and $2z_K<1-L$. Thus exceptional dates
form chains of length one or two. The set of phases starting
a double chain has length $(L-z_K)_+$, since it is
$[1-L,1-z_K)$ when nonempty. The limiting frequencies per
date of double and single chains, taking $K\to\infty$ before
$\tau\downarrow0$, are respectively
$$
 d=(\lambda-z)_+,\qquad e=\lambda-2d .
$$

Group a chain from three dates before its first exceptional
date through one after its last. The next chain starts at
least five steps after the last date of this chain, so the
groups are disjoint. Their lists of $f_i$ are
$$
 (1,2,1,2,2),\qquad (1,2,1,2,1,2,2)
$$
for a single and a double chain respectively. To see this,
at the first exceptional phase $y$ the preceding phases in
chronological order are
$y+1-3p_K,y-z_K,y-p_K$. Since $y>3p_K-1$, comparison with
$1-p_K$ gives $1,2,1$. The exceptional date itself has type
two. Its successor $y+p_K-1$ has type one precisely if
$y<1-z_K$, precisely when the chain continues. At equality
the phase two dates later is zero. The last successor has
type two.

Each remaining date of type one is paired with its successor,
which has type two since $p_K>1/2$. No such pair crosses
another group, as every chain group begins with type one
and ends with type two. Leave remaining dates as singles.
For a letter of length $\ell$ formed this way allow marks
one and two, and additionally four at the fourth position
of a chain group and the sixth position of a double group.
Impose $2^{f_i}M_{i+1}\ge2M_i$ within the letter by (3).
Ignoring all further constraints only enlarges the alphabets.
Use $q$ for the resulting alphabet size and $f_q^*$ for the
limiting number of such letters per date in each piece.
The values are
$$
 \begin{array}{c|rrrr}
 \ell&1&2&5&7\\ \hline
 q&2&3&24&90\\
 f_q^*&z-e-d&a-2e-3d&e&d .
 \end{array}                                                    \tag{6}
$$
In fact there are $a$ dates of type one per date in the limit.
A single chain group uses two of them and a double uses
three. Each group also uses one unpaired date of type two.
This gives (6) since $z=1-2a$.

Write $n_{q,\rho}$ for the number of ordered letter pairs
with
$$
 C(w)-C(w')\equiv\rho\pmod{3^\ell}.
$$
In every alphabet $n_{q,0}=q$. Both the sizes and the counts
used below can be computed by starting at $C=0$, $B=1$ and
replacing $(C,B)$ by $(3C+BM_i,2^{f_i}B)$ for each allowed
mark. Enumerate the at most $2^5 3^2$ words per alphabet,
discard illegal transitions, then count residues on all
ordered pairs of the survivors. The
[program](evidence/_index.md) performs this enumeration.
In particular the zero residue means equality of letters.
Nonzero residues may conceal different integers. For example
five-date carries include $383,653,599$, and
$383-653\equiv599-383\bmod 243$.

## 4. Two entropy estimates

Use base-two entropy $H$. For one piece let $W$ be any random
sequence of ordered letter pairs, and $D$ its integer carry
difference. Fixed marks outside the letters agree in the two
words. For each letter $j$ let $q_j$ be its alphabet size
and $p_j$ its probability of disagreement. Set
$$
 (b_2,b_3,b_{24},b_{90})=(1.44,2,4.72,6.54).
$$
For $h\ge1$ and $k'\ge0$ we have
$$
 \begin{aligned}
 H(D)+hH(W\mid D)+k'\sum_j b_{q_j}p_j
 &\le\sum_j L_{q_j}(h,k'),\\
 L_q(h,k')&=\log\left(q^h+
       2^{k'b_q}\sum_{\rho\ne0} n_{q,\rho}^h\right).
 \end{aligned}                                                 \tag{7}
$$
Read pairs in reverse chronological order. Given $D$ and
the later pairs, subtract their contributions in (4), divide
out the corresponding power of three, and reduce modulo
$3^\ell$ for the current letter. The common power of two is
invertible, so the current residue $\rho$ is known. The first
two entropies on the left equal $H(W)+(h-1)H(W\mid D)$.
Expand both by the chain rule. In the second term keep only
the later pairs and the known residue as conditioning, valid
because $h-1\ge0$. Conditional on the later pairs the local
cost including the penalty is at most
$$
 H(\rho)+h\,\mathbb E\log n_{q,\rho}
       +k'b_q\Pr(\rho\ne0).
$$
Only represented residues occur. Maximizing over their law
gives $L_q$ by the bound $H(\mu)+\sum\mu_i\log w_i\le
\log\sum w_i$ for positive weights, from concavity of the
logarithm. This proves (7) without treating the residue as
the whole integer difference.

For any law $\mu$ on $q$ symbols we also need
$$
 H(\mu)\le\log q-b_q\left(\sum_i\mu_i^2-1/q\right).            \tag{8}
$$
At $q=2$ the natural-log divergence from uniform has second
derivative at least four in $\mu_1$, so it is at least
$2(\mu_1-1/2)^2=\sum\mu_i^2-1/2$, and $1.44\ln 2<1$.
For $q>2$ put $B=(q-1)\ln(q-1)/(q-2)\ge b_q\ln2$.
Minimize
$$
 \sum_i\mu_i\ln(q\mu_i)-B\left(\sum_i\mu_i^2-1/q\right).
$$
A minimum is interior by the derivative at zero. At stationarity
$\ln x-2Bx$ is constant across entries, so there are at most
two values. If there are two, the larger exceeds $1/(2B)$
and occurs only once, since opposite variations of two such
entries would have negative second variation. Write it as
$x$ and the others as $(1-x)/(q-1)$. On this line the
derivative is
$$
 \ln((q-1)x/(1-x))-2B(qx-1)/(q-1).
$$
Its three roots $1/q,1/2,1-1/q$ are all the roots, since
its own derivative has at most two zeros. Each root is simple
by the same count and Rolle's theorem. The minima are at
$1/q$ and $1-1/q$, both with value zero. This proves (8).

## 5. Simultaneous grouping of the projections

Suppose a subsequence has $\log_K m\to\beta\le\beta_0$.
Then $\beta\ge1$ by Section 1. Set
$$
 R=\lim(\log K)/t=\theta/\beta,\qquad R_0=\theta/\beta_0 .
$$
Take $2J$ pieces, each of length $\lceil(1+\eta)t/J\rceil$,
with fixed $J$ and $\eta>0$. Use $2J+1$ guards as in Section 2,
each of length $\lceil\epsilon t/(2J+1)\rceil$ for fixed
$\epsilon>0$. The total number of dates is $n$.
Starting with all offsets of Section 1, fix the marks on the
guards and on letters crossing piece boundaries, keeping a
largest class. This costs $O(\epsilon t+J)$ bits, since at most
seven dates per boundary meet a crossing letter. A letter
crossing the ends of the observed interval is treated the
same way. In the successive limits there are
$2^{Rt+o(t)}$ distinct words left, by Section 2. Each piece
contains $(f_q^*+o(1))t/J$ whole unfixed letters of type
$q$, where a letter is counted even if the remaining offsets
happen to agree on it.

Here and below take $K\to\infty$ first, then let
$\eta,\epsilon,\tau$ tend to zero. Equivalently use a diagonal
subsequence on which the conclusions at each fixed parameter
choice hold simultaneously, the errors from counts in
Sections 1 and 3 tend to zero, and $|\log\tau|=o(t)$.
The number of pieces stays fixed. In particular the projection
fact holds for every choice of $J$ pieces.

For every subset $B$ of the pieces, group words having the same
projection to $B$. At each word record the integer part $d_B$
of the logarithm of its group size. Retain a largest class with
the same list of these integers for **all** subsets. The list
has fixed length and each entry has $O(t)$ possibilities,
so the additional cost is $o(t)$ bits. The maximum surviving
fiber on $B$ has size at most $2^{d_B+1}$, and there are at
most $2^{Rt-d_B+o(t)}$ possible projections, by counting the
original fibers.

Take $U$ uniform on this class. Pass to a subsequence so that
all $d_B/t$ converge. The two size bounds give
$$
 r_B=\lim d_B/t=R-\lim H(U_B)/t\ge0 .
$$
For $|B|=vJ$ with $0\le v<1$, draw $V$ independently of $U$
conditional on $U_B$, from the same conditional law.
Thus $V_B=U_B$. Write $D$ for their vector of integer carry
differences and $D_i$ for its entry on piece $i$. By Section 2,
$U,D$ identify $V$, so
$$
 H(D)+H(U\mid D)=H(U,V)=2H(U)-H(U_B)=(R+r_B)t+o(t).          \tag{9}
$$

## 6. Averaging two separate projections

Since $D_B=0$, any $(1-v)J$ pieces outside $B$ determine $D$.
Average the entropy bound from these projections to obtain
$$
 H(D)\le\frac{1-v}{2-v}\sum_{i\notin B}H(D_i).
$$
Independently choose $uJ$ pieces outside $B$ with $uJ$ integral
and $0\le u\le1$. Given $D$, specify $U$ on these pieces,
then specify its position in that fiber. Writing
$r^*(u)=\max_{|A|=uJ}r_A$, averaging over the choices gives
$$
 H(U\mid D)\le
 \frac u{2-v}\sum_{i\notin B}H(U_i,V_i\mid D_i)
 +r^*(u)t+o(t).                                               \tag{10}
$$
Indeed we can specify both words on each chosen piece, dropping
conditioning except for the corresponding $D_i$. The two
projections may overlap.

For each fixed $B$ take a further subsequence to define
$$
 M_B=\lim\frac1{(2-v)t}\sum_{i\notin B}\sum_{j\text{ in }i}
 b_{q_j}\Pr(U,V\text{ disagree at letter }j).
$$
One subsequence works for all $B$. For $s\ge1-v$ and $k\ge0$
put
$$
 P(v,s,k)=(1-v)\sum_q f_q^*\,
 L_q\left(\frac{s}{1-v},\frac{k}{1-v}\right).
$$
Multiply (10) by $0\le\alpha\le1$ with $\alpha u\ge1-v$.
Add the bound for $H(D)$ and apply (7) on each outside piece
with $h=\alpha u/(1-v)$ and $k'=k/(1-v)$. There are
$(2-v)J$ such pieces. Thus
$$
 \limsup\frac{H(D)+\alpha H(U\mid D)}t+k M_B
 \le P(v,\alpha u,k)+\alpha r^*(u).                           \tag{11}
$$

Take $v=u=3/4$, $B$ maximizing $r_B$, $\alpha=1$, $k=0$,
and $J=200$. The two deficits in (9) and (11) cancel, giving
$$
 R\le R_b=P(3/4,3/4,0).
$$
The [finite checks](evidence/_index.md) give $R_b<\theta/2$
in every row and $R_b<R_0$ in the last two rows. This disposes
of those two rows without using the estimate for differences.

More generally the same cancellation gives $R\le P(u,u,0)$
for any rational $1/2\le u<1$ by taking a fixed $J$ clearing
its denominator. At $S_0=4$ only the two ordinary alphabets
contribute. Each has multiplicity one on each represented
nonzero residue. Thus with $h=u/(1-u)$,
$$
 \beta\ge
 \frac{(h+1)\theta}{a\log(3^h+6)+z\log(2^h+2)} .
$$
This holds for every finite limiting exponent by the same
argument, and for every real $h\ge1$ by continuity. At
$h=73/25$ the right side exceeds $2.38544$.

## 7. Use of the terminal difference

For each remaining row we may assume $R_0\le R\le R_b$,
so $2<\beta\le\beta_0<3$. If $r_B>0$, the probability that
$U=V$ is the number of projected words on $B$ divided by
the number of full words. Indeed each fiber of size $N$
contributes its probability times $1/N$. Thus this probability
tends to zero by Section 5. A nonzero record fixes a nonzero
terminal difference by Section 2. Apply
[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|L15528]]
to (2) at date $n$, with $\delta=3-\beta$. All offsets are
within $[0,K/10]$. Since $D=0$ contributes only $o(t)$
to the conditional entropy, the multiplicity bound gives
$$
 \limsup H(U\mid D)/t\le\Gamma(R)
  =R\max(\delta,1/2+\delta/4)
  =\max\left(3R-\theta,\frac{5R-\theta}{4}\right).
$$

Use the row's $u,\nu$ from the [table](_index.md).
Set $v=u$ and take $B$ maximizing $r_B$. If $r_B>0$,
apply (11) with $\alpha=1-\nu$, $k=0$ and use the terminal
bound on the remaining weight $\nu$ in (9). This gives
$$
 R-\nu\Gamma(R)+\nu r_B\le P(u,(1-\nu)u,0).
$$
The table satisfies $(1-\nu)u\ge1-u$ and
$$
 \min_{r\in\{R_0,R_b\}}(r-\nu\Gamma(r))
 > P(u,(1-\nu)u,0).                                         \tag{12}
$$
As $r-\nu\Gamma(r)$ is concave, we have a contradiction
throughout the interval. Thus $r_A=0$ for **every** set
$A$ of $uJ$ pieces.

## 8. Entropy added by a piece

Let $F_j$ be the average of $R-r_B$ over all $|B|=j$, and put
$$
 c=\sum_q f_q^*\log q,\qquad
 c'=\sum_q f_q^* b_q(1-1/q).
$$
We have $F_{uJ}=R$ and $F_j\le cj/J$. For
**$120\le j<uJ$** take $v=j/J$ and let $\overline M_j$
average $M_B$ at that size. Use (11) with $\alpha=1$ and
the row's positive $k$. Here $h=u/(1-v)\ge .775/.40>1$.
Averaging (9) and (11) gives
$$
 2R-F_j+k\overline M_j\le P(j/J,u,k).                          \tag{13}
$$

The increment $F_{j+1}-F_j$ is the limiting mean entropy of
a uniformly chosen outside piece given $U_B$, divided by $t$.
Indeed adding such a piece to a uniform $j$-set gives a
uniform $(j+1)$-set. Bound this entropy by the sum of the
conditional letter entropies. For each given $U_B$ let $\mu$
be the conditional law of one letter. Its mismatch probability
against the corresponding letter of $V$ is $1-\sum\mu_i^2$.
By (8) and the definition of $M_B$,
$$
 J(F_{j+1}-F_j)\le\min(c,c-c'+\overline M_j).
$$
This and (13) imply $F_j\le G_j$ by induction, using the
monotonicity in $G_j$ of the update
$$
 \begin{aligned}
 G_{120}&=.60c,\\
 G_{j+1}&=G_j+\frac1J\min\left(c,\,
 c-c'+\frac{P(j/J,u,k)-2R_0+G_j}{k}\right).
 \end{aligned}                                                \tag{14}
$$
The [finite checks](evidence/_index.md) evaluate (6), (7),
(12), and (14) with outward bounds. For each of the first
fifteen rows both the excess in (12) and $R_0-G_{uJ}$ exceed
$0.000168$. For the last two rows $R_0-R_b>0.000039$.
Hence $R=F_{uJ}\le G_{uJ}<R_0$ in the first fifteen rows,
also a contradiction. This excludes a subsequence tending
to the threshold itself and proves the strict lower limits.
