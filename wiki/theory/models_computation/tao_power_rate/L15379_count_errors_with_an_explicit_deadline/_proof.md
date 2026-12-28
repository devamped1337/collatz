---
name: theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_proof
desc: |
  A single ternary digit controls the imbalance in the first
  step of a reverse count. Bound this digit by splitting a
  fair word at a variable cut. Sum the count over a strip
  and test the remaining steps on a progression of targets.
created: 2026-12-26T10:13:31Z
updated: 2026-12-26T10:13:31Z
---

# theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_proof

***

For [[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_index|L15379]]
we use only finite words, elementary probability and counting.
All logarithms are binary except $\ln$. We first bound the effect
of a residue modulo three on the pair consisting of the site and
the odd count for $T_1$. This controls how often the reverse count
can use the odd predecessor. The passage to general odd $q$ will
use exact word counts at a fixed site.

## 1. Words and offsets

Write $x_i=T_q^i x$, $e_i=x_i\bmod2$ and
$J_i=\sum_{h<i}e_h$. Put
$$
 \theta=\log 3,\quad W_i=i-\theta J_i,\quad
 R_i=2^{W_i},\quad D_i=W_i-i/256 .
$$
For a word of length $d$ with $K$ ones at positions
$0\le i_1<\cdots<i_K<d$ let
$$
 P=\sum_{a=1}^K2^{i_a}3^{K-a},\qquad U=2^{-d}P .
$$
Iterating the step rule and also dividing by $3^K$ gives
$$
 2^d x_d=3^K x+qP,\qquad
 R_d x_d=x+\frac q3\sum_{i<d} e_i R_i.                    \tag{1}
$$
Each $d$-bit word occurs on one residue modulo $2^d$. Indeed,
changing $x$ by $2^i$ leaves the first $i$ bits fixed and changes
$x_i$ by the odd number $3^{J_i}$. Lifting one bit at a time
proves the assertion. At fixed $K$, the residue of $P$ modulo
$2^d$ therefore determines the word, by (1) with $q=1$.

For any odd $q$ the word reaches a prescribed integer $y$ at date
$d$ from exactly one integer if
$$
                 2^d y\equiv qP\pmod{3^K},                   \tag{2}
$$
and from none otherwise. Under (2) the inverse in (1) is integral
and belongs to the unique binary class of the word. We allow all
integer starts, with no sign or first-visit restriction.

## 2. One ternary digit

Use independent fair bits in a word of length $d\ge1$. Write $[U]_h$
for the residue modulo $3^h$ and $u_h$ for its $h$-th trit, numbered
from one at the low end. Powers of two are inverted modulo $3^h$.
With $\omega=\exp(2\pi i/3)$ set
$$
 I(d,s)=\mathbb E\left|
    \mathbb E(\omega^{u_{K+s}}\mid K,[U]_{K+s-1})
                       \right|^2\qquad(s\ge1).
$$
We prove
$$
                  \sqrt{I(d,1)}\le2^{288}d^{-3}.              \tag{3}
$$

**An average over positions.** For a probability triple $p$ put
$Z(p)=|\sum_j p_j\omega^j|^2$. With entropy $H$ in bits,
$$
 Z(p)=\tfrac32\sum_j(p_j-1/3)^2\le3(\theta-H(p)).
$$
Indeed the second derivative of $x\ln x$ is at least one on
$(0,1]$. Expand about $1/3$ and use continuity at zero.
The total variation distance to the uniform triple is at most
$\sqrt{Z(p)}$ by Cauchy-Schwarz.

Put $\ell=\lceil d/\theta\rceil$. Given $K$ and $[U]_\ell$,
the integer $\lfloor P/3^\ell\rfloor$ completes the recovery of
$P$ and thus of the word. Its mean is at most $\mathbb E U=d/4$.
Indeed appending a fair bit $e$ replaces $U$ by
$(3^e U+e)/2$, increasing the mean by $1/4$. A nonnegative
integer variable of mean $a$ has entropy at most
$\log(\exp(1)(1+a))$. Compare with a geometric law of mean $a$
using nonnegativity of relative entropy from $\ln t\le t-1$ and
$a\ln(1+1/a)\le1$ when $a>0$. At zero the claim is immediate.

Thus the entropy chain rule gives
$$
 \ell\theta-H([U]_\ell\mid K)
 \le 2+\log(d+1)+\log(3(1+d/4)).
$$
Here $\ell\theta-d<2$ and $H(K)\le\log(d+1)$.
Summing the triple bound conditionally at the fixed positions
$1,\ldots,\ell$ yields
$$
 \sum_{h=1}^\ell
 \mathbb E|\mathbb E(\omega^{u_h}\mid K,[U]_{h-1})|^2
 \le32\sqrt d ,
$$
using $\log(d+1)\le2\sqrt d$ for $d\ge1$ by differentiation.
At $d=64v$ with $v$ a positive integer, $\ell\ge40v$ since
$3^5<2^8$. The event $K>36v$ has probability at most $1/v$
by variance $16v$. Otherwise all positions $K+1$ through
$K+2v+1$ lie in the sum. Keeping the conditioning on $K$,
$$
                \sum_{a=1}^{2v+1} I(64v,a)\le256\sqrt v+3.   \tag{4}
$$

**A variable cut.** Split a fair word into consecutive pieces,
with offsets $U_i$ in their own coordinates, counts $k_i$,
preceding counts $p_i$ and following lengths $l_i$. Equation (1)
gives
$$
              U=\sum_i3^{K-p_i-k_i}2^{-l_i}U_i .
$$
For the digit $K+1$, reveal the piece counts and each
$[U_i]_{p_i+k_i}$. This includes the original data $K,[U]_K$.
The words are conditionally independent since, for fixed counts,
the conditions are separate. The next trit of the sum is a
known translate of a sum of the next piece trits, with each
coefficient a unit modulo three. Thus the squared conditional
character factors into the piece statistics. Changing a sign
conjugates a character and preserves its modulus. Forgetting the
extra data only decreases the mean squared modulus by convexity.

For $66v\le d$ take lengths $v,j,64v,d-65v-j$ and average over
$0\le j\le v$. An empty piece has factor one. Bound the factors
of the second and fourth pieces by one. Given the first piece with count
$k$, the average probability of any second count $h$ is at most
$2/(v+1)$ since
$$
             \sum_{j\ge h}2^{-j}\binom jh=2
$$
by the binomial series. The mean third factor at these counts is
$I(64v,1+k+h)$. The first factor has mean $I(v,1)$, so (4) gives
$$
 \begin{aligned}
 I(d,1)&\le I(v,1)\frac{2}{v+1}
                         \sum_{a=1}^{2v+1}I(64v,a)\\
       &\le 2^{10}v^{-1/2} I(v,1).
 \end{aligned}
$$
For $d\ge2^{96}$ take $v=\lfloor d/66\rfloor$ and repeat for
twelve cuts. At cut $i$ the new length is at least $d/2^{8i}$
since each entering length is at least $256$. The product is at
most $2^{120+4(1+\cdots+12)}d^{-6}=2^{432}d^{-6}$. For smaller
$d$ use $I(d,1)\le1$. Both ranges give (3).

## 3. Removing a residue of the start

For now take $q=1$. Let $E$ be any event determined by
$(T_1^d x,J_d(x))$. On any interval $I$ of $L$ integers, for
any class $c\bmod3$ and $d\ge0$, we claim
$$
 \left|\sum_{x\in I\cap E}(3\mathbf1_{x\equiv c\bmod3}-1)\right|
 \le 2^{294}L(1+d)^{-3}+2^{d+1}.                             \tag{5}
$$
At $d=0$ use the trivial bound $2L$. For $d\ge1$ first sample
uniformly on $2^d$ integers beginning at $a$. The word is fair.
Predict $T_1^d x$ by the unique integer $y$ congruent to $U$
modulo $3^K$ in
$$
                  3^K 2^{-d}a+[0,3^K).
$$
The true site is $3^K2^{-d}x+U$, so the prediction works unless
$U/3^K>(5/6)^d$ or $x$ falls in the rightmost fraction $(5/6)^d$
of the sample interval. From the individual terms of $P$,
$$
 \mathbb E(U/3^K)=\tfrac16\sum_{i<d}2^{i-d}(2/3)^i
           =\tfrac12((2/3)^d-2^{-d}).
$$
Indeed an earlier letter contributes mean $2/3$ to $3^{-J_i}$
per position and $\mathbb E(e_i3^{-e_i})=1/6$. Thus the failure
probability is at most
$\tfrac12(4/5)^d+(5/6)^d+2^{-d}\le3(5/6)^d$.

The predicted input $(2^d y-P)/3^K$ is an integer. Given $K$
and $[U]_K$, its residue modulo three is a permutation of the
next trit and $y$ is fixed. Hence the predicted version of the
normalized sum in (5) is bounded in magnitude by
$3\sqrt{I(d,1)}$, using the triple bound and Cauchy-Schwarz.
On prediction failure the summand changes by at most three.
The normalized sum is therefore at most
$$
 3\cdot2^{288}d^{-3}+9(5/6)^d\le2^{294}(1+d)^{-3}
$$
in absolute value. Here and below we use the binomial series bound
$$
 (1+d)^k z^d\le k!(1-z)^{-k-1}\qquad(0<z<1,\ k\ge1).
$$
It follows by taking the term indexed by $d$ and using
$(1+d)^k\le k!\binom{d+k}k$. Split a general interval into
complete periods and one remainder, which costs at most $2^{d+1}$.
This proves (5).

## 4. A fair tail and the count at a record

Set $p=93/148$, $\lambda=93/55$ and $g=6/125$. The integer
comparisons
$$
 \begin{aligned}
 3^{256\cdot93}&<2^{255\cdot148},\\
 (93^{93}55^{55})^{125}\,2^{119\cdot148}&>148^{148\cdot125},\\
 64^{125}&<2^6\,63^{125}
 \end{aligned}
$$
give $p<(255/256)/\theta$,
$((1+\lambda)/2)\lambda^{-p}<2^{-g}$ and $2^{-g}<63/64$.
For $\ell$ independent fair letters, Markov's inequality applied
to $\lambda^{J_\ell}$ gives
$$
 \Pr(W_\ell\le\ell/256)\le\Pr(J_\ell\ge p\ell)
                                   \le2^{-g\ell}.              \tag{6}
$$
Similarly $\Pr(W_\ell\le1)\le\lambda\,2^{-g\ell}$ since
$(\ell-1)/\theta\ge p\ell-1$. After the first visit of the fair walk
$W$ to any unit interval, a return $\ell$ steps later requires
the new displacement to be at most one. Sum over the first visit
prefixes, each followed by fresh fair bits. The expected number
of visits to any unit interval is at most
$$
                  1+2\sum_{\ell\ge1}2^{-g\ell}<256.           \tag{7}
$$

For any odd $q$ call date $t$ a record if $D_t>D_i$ for every
$0\le i<t$, including date zero by convention. For fixed $t,j,y$ put
$$
 \begin{aligned}
 C_q(y,t,j)&=\{x\in\mathbb Z:T_q^t x=y,\ J_t(x)=j,
                                     \ t\text{ a record}\},\\
 w&=t-\theta j,\qquad R=2^w .
 \end{aligned}
$$
Take the set empty outside $0\le j\le t$. At a record
$R=R_t\ge2^{t/256}$ and $R_i/R<2^{-(t-i)/256}$ for $i<t$.
Consequently (1) gives
$$
 |y-x/R|\le\frac{Q}{3(2^{1/256}-1)}<512Q/3,                   \tag{8}
$$
where $Q=|q|$ and $513^{256}<2\cdot512^{256}$.

**Imbalance for $q=1$.** For each $c\bmod3$,
$$
 \frac1R\left|\sum_{x\in C_1(y,t,j)}
                 (3\mathbf1_{x\equiv c\bmod3}-1)\right|
                      \le 2^{340}(1+t)^{-3}.                 \tag{9}
$$
For a nonempty cell, (8) puts the starts among the integers
with $|y-x/R|\le2048$, at most $4097R$ integers since $R\ge1$.
This gives (9) directly for $t<1024$.

Otherwise take $d=\lfloor t/1024\rfloor$. In this containing
interval keep the endpoint and count requirements but require
$D_t>D_i$ only for $d\le i<t$. This event is determined by
the site and count at date $d$, so (5) applies. Each added
start has some $i<d$ with $D_i\ge D_t>D_{2d}$. On the segment
from $i$ to $2d$ the displacement is therefore at most
$(2d-i)/256$. On any full period of $2^{2d}$ starts this
happens for at most a fraction $d\,2^{-gd}$ by (6) and a union
bound. Count the incomplete period only once. Each added start
changes the sum by at most two. The left side of (9) is bounded by
$$
 4097\left(\frac{2^{294}}{(1+d)^3}+2d\,2^{-gd}\right)
       +\frac{2^{d+1}+2^{2d+1}}R .
$$
Now $R\ge2^{4d}$, so the last fraction is at most $4\cdot2^{-d}$.
Use $1+t\le1024(1+d)$ and the binomial series bound of Section 3
with $k=4$ and $3$. After multiplication by $(1+t)^3$ the bound
is at most
$$
 1024^3\big(4097(2^{294}+48\cdot64^5)+4\cdot6\cdot16\big)
 <2^{340}.
$$

**A common bound for all targets.** Write $L_y(t,j)=\#C_1(y,t,j)/R$.
On $0\le j\le t$ set
$$
 P_0(t,j)=2^{-t}\binom tj,\qquad
 E(t,j)=\begin{cases}
  1 & t=0,\\
  2^{340}t^{-3} & t\ge1.
 \end{cases}
$$
Extend both by zero elsewhere. For the convolution $U_0=E*P_0$
in both integer indices we claim
$$
 L_y(t,j)\le U_0(t,j),\qquad
 \sup_a\sum_{a\le t-\theta j<a+1}U_0(t,j)\le2^{352}.          \tag{10}
$$

Indeed at a positive record date $w>t/256$. Given this inequality,
removing the first step leaves exactly the record requirement
on the suffix, since only the comparison to date zero was removed.
Each suffix start $z$ admits the even predecessor $2z$. Its odd
predecessor $(2z-1)/3$ exists precisely for $z\equiv2\bmod3$.
The even part after division by $R$ is $L_y(t-1,j)/2$ because the
suffix scale is $R/2$. For an odd first step the suffix scale is
$3R/2$. The odd part is therefore $L_y(t-1,j-1)/2$ plus half
the signed imbalance in (9) at $(t-1,j-1)$ with $c=2$.
Empty parts contribute zero. Thus
$$
 L_y(t,j)\le\tfrac12(L_y(t-1,j)+L_y(t-1,j-1))+E(t,j).
$$
This holds also if $w\le t/256$ since then the cell is empty.
At date zero $L_y(0,0)=1$. Pascal's identity now proves the first
bound in (10). The total of $E$ is at most $1+4\cdot2^{340}$,
using $\sum_{t\ge1}t^{-2}\le2$. Each translate of $P_0$ has
sum at most $256$ in the indicated strip by (7). This proves (10).

## 5. A signed target and the last segment

For any odd integer $q$, let $d_j=\gcd(Q,3^j)$. At an integer
target $y$ one has the exact identity
$$
 \#C_q(y,t,j)=
 \sum_{\substack{0\le z<3^j\\qz\equiv y\bmod3^j}}\#C_1(z,t,j).
                                            \tag{11}
$$
To see it, fix a record word with $j$ ones. Its record condition
depends only on the word. It reaches the unique class
$z\equiv2^{-t}P\bmod3^j$ for $T_1$ and the class $qz$ for $T_q$,
with exactly one start per integer target in the indicated class
by (2). Thus the word contributes equally to the two sides.
This includes $j=0$. The sum is empty unless $d_j\mid y$, and
otherwise has $d_j$ terms. By (10) the cell size is at most
$d_j R U_0(t,j)$.

Fix $1\le m\le N$ and let $n=\lceil256\log N\rceil$. For now
suppose $m\ge Q/7$ and $m\ge A$, where $A=3^{v_3(Q)}$.
For each start use the first maximum of $D_i$ through $n$.
This is a record even when the maximum is attained more than
once. Suppose it occurs at $t$ with count $j$ and
$$
             w<h=\log(N/m),\qquad Z=N/R>m.
$$
Since $w\ge t/256$, the remaining time satisfies
$$
                      n-t\ge256\log Z.                         \tag{12}
$$
For the given interval of $N$ starts, the targets $y$ in (8)
lie in an interval of length at most $Z+1024Q/3$. Only multiples
of $d_j$ occur. The number of these candidates is at most
$$
             (Z+1024Q/3)/d_j+1\le4097 Z/d_j ,
$$
since $Q\le7m$ and $d_j\le A\le m$.

Put $\ell=\lfloor\log(Z/d_j)\rfloor$. It is nonnegative and
does not exceed $n-t$ by (12). From $y$ the next $\ell$ steps
must have $W_\ell\le\ell/256$, since $D_{t+\ell}\le D_t$.
Every $2^\ell$ consecutive multiples of $d_j$ give all parity
words of that length once, as $d_j$ is odd. Extend the candidate
progression by fewer than $2^\ell$ terms to make its length a
multiple of $2^\ell$. By (6) at most
$$
 (4097 Z/d_j+2^\ell)2^{-g\ell}
                    \le 2^{14}(Z/d_j)^{1-g}
$$
targets qualify, also for $\ell=0$. Multiply by the cell bound
from (11) and divide by $N$. For this $(t,j)$ the fraction of
starts is at most
$$
                  2^{14}(d_j/Z)^g U_0(t,j).
$$
This accounts for the spacing of the targets as well as the
number of possible predecessor classes.

In the strip $h-i-1\le w<h-i$ with $i\ge0$ integral one has
$Z>2^i m$. Sum by (10) to bound the whole exceptional fraction by
$$
        2^{14+352}(A/m)^g\sum_{i\ge0}2^{-gi}
                            < 2^{400}(A/m)^g .
$$
For $m<A$ this bound is trivial. For $m<Q/7$ the estimate with
$B=\max(A,Q/7)$ is trivial. Together with (8) this proves (a).

## 6. Positive floors

For $q\ge-1$ every positive integer maps to a positive integer.
When $F\ge N$ no steps are needed. For $1024Q/3\le F<N$ take
$m=F/2$ in (a) on $[1,N]$. Then $m\ge Q/7$ and
$$
                 |x|m/N+512Q/3\le F .
$$
Hence the fraction missing $[1,F]$ is at most $2^{401}(A/F)^g$.
For $1\le F<1024Q/3$ the version with $B$ follows from
$F/B<7\cdot1024/3<2^{12}$ and the trivial bound one.

For $0<\epsilon\le1$ partition $[1,N]$ into the integer portions
of $(Y/2,Y]$ with $Y=N2^{-i}\ge1$, $i=0,1,\ldots$. For $Y\ge2$
use the preceding bound through $\lfloor Y\rfloor$ at floor
$(Y/2)^\epsilon$. Its deadline is at most $n$. The number of
exceptions in the shell is at most
$$
                 2^{401+g\epsilon}B^g Y^{1-g\epsilon}.
$$
This also bounds the last shell with $Y<2$. The geometric sum
costs less than four since $1-g\epsilon>1/2$. This proves the
stated count $2^{404}B^g N^{1-g\epsilon}$.

Finally fix $F\ge1024Q/3$ and use the intervals
$[2^k,2^{k+1})$ with $2^k\ge F$. Apply (a) with $N=2^k$ and
$m=F/4$. Off a fraction at most $2^{400}(4A/F)^g$ the selected
site is at most $F$ by date $256k\le\lceil256\log x\rceil$.
Eventually $f(x)>F$. Up to any cutoff, completing the last
interval costs a factor at most two in the density bound.
The finitely many early starts have zero limiting density.
Letting $F$ tend to infinity gives the strict inequality on a
set of natural density one. Inserting $3x+q$ before each odd
step's halving retains every shortcut site within twice the
number of steps.
