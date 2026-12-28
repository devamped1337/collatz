---
name: theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/_proof
desc: |
  The fractional bits supply an independent suffix. Match
  the signed prefix to positive odd grids with its initial
  delay retained. Expand the mean excess by translations of
  a gap sum, then apply the relative agreement estimate on
  the range of gaps it covers.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/_proof

***

For [[theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/_index|L15459]]
we use the positive grid estimates of L13786 and L13810
and the affine pair estimate of L14401. Only the assertion
on marks uses the Subspace Theorem, through L14401.
All binary logarithms below are written $\log_2$.

## 1. The complete period

Fix $k,s$ as on the card. For now take $j$ uniform on
$0,\ldots,q-1$ independently of $a$. Write
$$
 v=\left\lfloor 2^n(2^s j+a)/q\right\rfloor,\qquad
 W=-[2^n(2^s j+a)]_q/q,
$$
with the residue in $[0,q)$. Thus $W$ is uniform on
$\{-r/q:0\le r<q\}$ independently of $a$. Put
$j_0=J_n(W)$ and $Z=T^n W$. Two inputs congruent modulo
$2^n$ have the same $n$ parities. Subtracting their affine
formulas gives
$$
 T^n v=3^{j_0-k}2^s j+z',\qquad
 z'=Z+3^{j_0-k}a .
$$
The coefficient of $a$ is a unit at two. Thus conditional
on $W$ the low $s$ bits of $z'$ are uniform. The parity
word is uniform too. Flipping input bit $i$, numbered from
zero, flips parity $i$ and leaves all earlier ones fixed,
since each step divides the difference by two after
multiplying it by an odd number.
Consequently
$$
 J=J_{2k}(v)=J_n(W)+J_s(z'),\qquad
 J_s(z')\sim\operatorname{Bin}(s,1/2)
$$
with the suffix independent of $W$. Taking $a=0$ for the
prefix leaves the same law of $W$. Then $j'=[2^s j]_q$
is uniform and
$$
 \left\lfloor 2^n 2^s j/q\right\rfloor
      \equiv \left\lfloor 2^n j'/q\right\rfloor\pmod {2^n}.
$$
The prefix has the same count at either input, and the
suffix has mean $s/2$. This proves the formula for $D$.

## 2. The positive grid with time retained

Use the notation of
[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_proof|L13810, Sections 1–3]].
Let $Q_h V$ give mass $2V(y/3^h)/3^h$ at $y/3^h$ for odd
integers $y$, allowing either sign. Put
$G=\tfrac12{\bf1}_{(0,2]}$. From $Q_kG$ write $H_l,Z_l$
for the date and site of the odd input with $l$ earlier
odd departures. In particular $H_0=0$. Use the displayed
denominator $3^{k-l}$ through $l=k$, even on paths where
the fraction reduces early. At $l=k$ the site is a
positive odd integer.

For $h=k-l$ write $P_{l,h}$ for the law of $(H_l,Z_l)$.
Let $p_l$ be the law of the independent total $H_l^*$,
including $p_0$ at zero. Write $E_{i,h}(t,z)$ for the
signed mass at $z$ of $Q_h E_{i,t}$ in L13810. Equivalently
$E_{i,h}=P_{i+1,h}-p_1*P_{i,h}$ with convolution in time.
We use the telescope and both bounds (5) there. For every
fixed $A,b'\ge0$,
$$
 \begin{aligned}
 P_{l,h}&=p_l\otimes Q_hG+
              \sum_{i<l}p_{l-i-1}*E_{i,h},\\
 \sum_{t,z}(1+i+t)^{b'}|E_{i,h}(t,z)|
      &\ll_{A,b'} (1+i)^{-A},\\
 \sum_t(1+i+t)^{b'}\left|\sum_z E_{i,h}(t,z)\right|
      &\ll_{A,b'} (1+i+h)^{-A}.                              \tag{7}
 \end{aligned}
$$
Here and below first norm means the sum of absolute masses.
In particular $\sum_{t,z} E_{i,h}(t,z)=0$ for each $i,h$.

Summing the telescope with weights $1$ and $t-2k$ at
$l=k,h=0$ proves the two limits on the card, with first
norm errors $O_A(k^{-A})$ for every fixed $A$,
$$
 \nu=Q_0G+\sum_{i,t} E_{i,0}(t,\cdot),\qquad
 \eta=\sum_{i,t}(t-2(i+1)) E_{i,0}(t,\cdot).
                                                               \tag{8}
$$
Indeed $p_{k-i-1}$ has mean $2(k-i-1)$. Section 3 of
L13810 gives $\nu(z)\asymp z^{-2}$ on positive odd integers.
Also $\mathbb E[(H_k-2k)^2]=O(k)$. The independent total
has variance $2k$. For each error term use
$2(k-i-1)+(t-2(i+1))^2$ against the absolute masses in (7).

We need one further time estimate, uniform in $h$,
$$
 \left\|\sum_z P_{l,h}(\cdot,z)-p_l\right\|_1
        \ll_A(1+l)^{-1/2}(1+h)^{-A}.                           \tag{9}
$$
The mass $p_l(t)=2^{-t}\binom{t-1}{l-1}$ for $t\ge l\ge1$
is unimodal with peak $O(l^{-1/2})$ by Stirling's formula.
A unit shift therefore costs $O(l^{-1/2})$ in first norm.
In each term with $i<l/2$ replace
$p_{l-i-1}(\cdot-t)$ by $p_l$, using an independent total
of $i+1$ gaps in place of $t$. The cost for large $l$
is $O((1+i+t)/\sqrt l)$. The replacement sums to zero
against the signed site totals. Apply the last bound of
(7), increasing its power to sum over $i$ and to cover
$i\ge l/2$ with the trivial shift cost two. Bounded $l$
follows directly.

## 3. The initial even steps on the signed grid

Suppose $n>3k/2$. Write $l=\lfloor k/2\rfloor$.
Apart from mass $O(2^{-k/4}+3^{-k})$, $W$ has a first
odd site at some $0\le e\le k/4$. This counts multiples
of $2^{\lfloor k/4\rfloor+1}$ among the numerators,
including zero. At each such $e$ the unconditional mass
of the first odd site is $Q_k V_e$ with
$$
       V_e=\tfrac12{\bf1}_{(-2^{-e},0)},\qquad
       c_e=\int V_e=2^{-e-1}.
$$
We claim that the joint subprobability of duration from
there to return $l$ and site at that return differs from
$c_e P_{l,k-l}$ by $O_A(k^{-A})$ in first norm for every
fixed $A$, uniformly in $e$. Count only existing returns.

Here are the details extending the comparison of L13810
to signed inputs. At final denominator $3^h$ an odd
numerator $y$ and gap $g\ge1$ force preceding numerator
$2^g y-3^h$ at denominator $3^{h+1}$. This inversion is
exact for either sign. A path reaching zero has no later
odd return. For a real starting density $V$ use independent
gaps with maps $x\mapsto(3x+1)2^{-g}$. A gap including
its probability acts by $V(w)\mapsto V((2^g w-1)/3)/3$.
Thus for each total $t$ the required grid masses are
$Q_{k-l}$ applied to the corresponding real density after
$l$ gaps.

Compare $V_e$ and $c_eG$ first on the line. Their masses
agree and their supports and variations are bounded
uniformly. Smooth after $l$ common gaps with the uniform
law on $[0,2^{-l^{1/4}}]$. The first norm cost of translating
this law by $x$ is at most $2\min(1,2^{l^{1/4}}|x|)$.
The mean square root of one slope is
$\alpha=\sqrt3/(2^{3/2}-1)<1$. Coupling the inputs and
using the square root of the translation bound up to a
constant gives a total difference
$O(2^{l^{1/4}/2}\alpha^l)$, summed over all durations.
Both laws have uniformly bounded absolute half moments
by the same contraction and the bounded additive term.

To remove the smoothing retain $|t-2l|\le\epsilon l$
for a sufficiently small fixed $\epsilon>0$. The omitted
real mass is exponentially small by the exponential moment
of a gap. Write $F_{d,j}(\xi)$ for the Fourier transform
of the affine image of zero in $d$ fair bits restricted
to count $j$, including its probability. A bit $b$ acts
by $x\mapsto(3^b x+b)/2$. Each gap word of total $t$
has weight $2^{-t}$ and begins with a one whose contribution
is fixed at this count. For either starting density $V$
the transform at total $t$ therefore has modulus
$$
         \tfrac12 |\widehat V(3^l2^{-t}\xi)|
                              |F_{t-1,l-1}(\xi)|.
$$
Use the character $\exp(2\pi i\xi x)$. Below
$|\xi|=2^{l^{1/4}/2}$ the smoothing difference multiplier
$O(2^{-l^{1/4}}|\xi|)$ gives exponentially small squared
integral in $l^{1/4}$. Put $c=2-\log_2 3$. From there to
$R_*=2^{(c+2\epsilon)l}$ use
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, equation (4)]],
$$
 \int_R^{2R}\left(\sum_j|F_{d,j}(\xi)|\right)^2\,d\xi
 \ll_P(\log_2 R)^{-P}
 \quad\text{if }d\ge (1-\delta_P)2\log_2 R/c .
$$
Choose $P$ arbitrarily large, then $\epsilon$ small
enough that $d=t-1$ meets the condition up to $R_*$.
There are $O(l)$ dyadic intervals. Above $R_*$ bounded
variation gives $|\widehat V(3^l2^{-t}\xi)|
\ll 2^{-\epsilon l}R_*/|\xi|$. The squared integral of
$F_{t-1,l-1}$ over a period of length $2^{t-1}>R_*$
is at most one by fixed-count injectivity in L13786.
Use this on the first partial period and sum inverse
squares over the remaining periods. Negative frequencies
have the same estimates. Plancherel, summation over $t$,
and Cauchy–Schwarz on a polynomial interval give any
inverse power in first norm. Use the absolute half moments
outside it, choosing the degree before $P$.

On the retained totals the sum of variations of the
densities is $O(2^{(2+\epsilon)l}3^{-l})$, counting at
most $2^t$ words at each $t$ with density factor $3^{-l}$.
Multiplying by the mesh $2\cdot3^{-(k-l)}$ gives
exponentially small quadrature error, also for the absolute
difference. For the grid tails use the first
$j'=\lceil(2+\epsilon)l\rceil+2$ bits at the initial odd
site. Each word has mass $O(2^{-j'}+3^{-k})=O(2^{-j'})$
by counting a single residue. These bits detect early
and late returns, including missing ones in the late tail.
The binomial bound gives an exponentially small cost on
both grids. This proves the claim.

In particular, for tests of $(J_n(W),T^n W)$ bounded by
any fixed power of $k$, we can use the mixture of positive
grid observations at dates $N=n-e$ with weights $c_e$
for $e\le k/4$, at cost $O_A(k^{-A})$. Indeed
$(2+\epsilon)l+2<5k/4$ for large $k$ and small
$\epsilon$, so the matched date is early enough outside
the same tails. At that date both counts are $l$ and the
site determines the future. For a test of count alone
we may extend to all $e\ge0$ with date $(n-e)_+$, using
the exponential tail of the weights.

## 4. The lower half of the count law

For $n\le3k/2$ the low $n$ bits of $W$ have total variation
distance $O(2^n/3^k)$ from uniform by counting. This is
exponentially small, as is $p=\Pr(H_k^*<n)$ by a binomial
tail. In this range all the count estimates through
Section 5 follow directly, since counts are bounded by $2k$
and $R\le 2k$. So take $n>3k/2$.

Let $J_N^+$ denote the count at date $N$ from $Q_kG$.
Compare it with the count of $N$ bits starting with a
forced one when $N>0$, followed by independent fair bits.
For each $0\le l<k$ the probability of count at most $l$
is $\Pr(H_l\ge N)$ in the first law and
$\Pr(H_l^*\ge N)$ in the second. By (9) the sum of their
absolute differences over these $l$ is $O(k^{-1/2})$,
splitting at $k/2$ and using $h=k-l$. This bound is
independent of $N$. Mix at $N=(n-e)_+$ as in Section 3.
The comparison now gives exactly $n$ fair bits, since
$c_e$ is the probability of $e$ leading zeros before the
first one. We obtain
$$
 \sum_{l=0}^{k-1}
 \left|\Pr(J_n(W)\le l)-\Pr(Y_n\le l)\right|
       \ll k^{-1/2},\qquad Y_n\sim\operatorname{Bin}(n,1/2).
                                                               \tag{10}
$$
Appending a common independent binomial of length $s$
cannot increase this sum, since it shifts cutoffs only
downwards and both probabilities vanish below zero.
This proves the asserted lower-half bound. The formula
for $B$ follows by $|x-k|=x-k+2(k-x)_+$ and summing
the distribution functions. Here
$\mathbb E|Y_{2k}-k|=k\binom{2k}k4^{-k}$ by symmetry and
telescoping $(i-k)\binom{2k}i=k(\binom{2k-1}{i-1}
-\binom{2k-1}i)$ above $k$.

For the second moment, (10) compares the counts truncated
at $k$ against $(x-n/2)^2$ at cost $O(\sqrt k)$ by
summation by parts, since the successive differences are
$O(k)$. The fair truncated second moment about $n/2$ is
$O(k)$ since $n/2\le k$. The positive grid excess
$(J_N^+-k)_+$ is at most $(N-H_k)_+$, of second moment
$O(k)$ for $N\le2k$ by Section 2. Section 3 transfers
this estimate to the signed grid. Restoring the excess
and adding the independent suffix gives
$\mathbb E[(J-k)^2]=O(k)$.

## 5. The signed time correction

Equation (10) compares the truncated means at cost
$O(k^{-1/2})$. The fair excess above $k$ in $n$ bits
has mean $\mathbb E R/2$, by conditioning on the last
date of the first $k$ successes, with $H_k^*$ the number
of bits used through that success. On the positive grid
$H_k$ is instead the date of the next odd input. Its
excess at $N$ is exactly $J_{(N-H_k)_+}(Z_k)$. Put
$F_z(u)=J_{u_+}(z)$ on integer arguments. Thus
$$
 D=\sum_{e\ge0}c_e\,\mathbb E F_{Z_k}(n-e-H_k)
                -\tfrac12\mathbb E R+O(k^{-1/2}).              \tag{11}
$$
Write $\Delta F_z(u)=F_z(u)-F_z(u-1)$. This difference
is zero for $u\le0$ and is the odd bit at $T^{u-1}z$
for $u>0$. Put
$$
 A_z=\mathbb E F_z(n-H_k^*),\qquad
 b_z=\mathbb E\Delta F_z(n-H_k^*).
$$
In particular $0\le b_z\le p$. A unit shift in the
last expectation costs $O(k^{-1/2})$ by unimodality of
$p_k$. Hence
$$
 \mathbb E F_z(n-e-H_k^*)=A_z-e b_z+O(e^2/\sqrt k).
                                                               \tag{12}
$$

Insert (7) into (11). For $i<k/2$ let $S$ have law
$p_{k-i-1}$ and $V$ independently have law $p_{i+1}$.
For each $t,z$ we have
$$
 \begin{aligned}
 &\mathbb E\big(F_z(n-e-S-t)-F_z(n-e-S-V)\big)\\
 &\hspace{12mm}=(2(i+1)-t)b_z+
                 O\big((1+i+t+e)^2/\sqrt k\big).
 \end{aligned}                                                  \tag{13}
$$
Indeed condition on $V=v$. The difference sums $|v-t|$
signed unit differences. For each shift $r$ between
$e+t$ and $e+v$, compare
$\mathbb E\Delta F_z(n-S-r)$ with $b_z$ using a fresh
sum of $i+1$ gaps in place of $r$. The cost is
$O((r+2(i+1))/\sqrt k)$ by the first difference of the
law of $S$. Summing and using the second moment of $V$
proves (13), uniformly in $z,n$.

For $i\ge k/2$ both the expectations and the proposed
main terms contribute less than every inverse power after
summation, by (7) and the bounds $0\le F_z(u)\le2k$
for $u\le n$, $|b_z|\le1$. The same bounds allow
completion of the series (8). Thus (12) contributes
$\sum_z\nu(z)(A_z-e b_z)$, while (13) contributes
$-\sum_z\eta(z)b_z$. The error is $O((1+e)^2/\sqrt k)$
by (7). Summing in $e$ uses $\sum_e c_e e=1$ and
$\sum_e c_e e^2<\infty$. This gives the expansion for $D$
on the card. In particular $D=M+O(p+k^{-1/2})$.

## 6. Entry times with a moving cutoff

For $s\ge k$ one has $R=0$. For $s<k$ put
$u_r=\Pr(R=r)$ for $1\le r\le k-s$. Up to the last term
$$
 \frac{u_{r+1}}{u_r}
    =1-\frac{s+r-1}{2k-s-r-1}.
$$
Let $\rho=1+k/(\sqrt k+s)$. The bound
$$
 u_r\le u_1\exp\left(
    -\frac{(r-1)s+(r-1)(r-2)/2}{2k}\right)
$$
gives $p\ll\rho u_1$ and $\mathbb E R\ll\rho^2 u_1$,
using the quadratic term when $s\le\sqrt k$ and the
linear term otherwise. For large $\rho$ we have $s=o(k)$
as $\rho\to\infty$ and $\rho\le1+\sqrt k$. In particular
$1\le r\le\rho/8$ is in range there. In that interval
the fractions subtracted from one in the ratios are
at most $1/2$, with sum $O((sr+r^2)/k)=O(1)$. Hence
$u_r\gg u_1$. For bounded $\rho$ use $r=1$ alone.
Thus $p\asymp\rho u_1$, and a fixed positive fraction of
this mass has $R\gg\rho$. Together these bounds give
$$
      \mathbb E\min(R,t)\asymp p\min(\rho,t)
                   \qquad(1\le t\le\infty),                   \tag{14}
$$
also with both sides zero when $s\ge k$.

For a positive integer $z$ put $l=\min(j,\tau(z))$.
Through the first $l$ steps all odd inputs are at least
three, so $1\le T^l z\le z(10/3)^{J_l(z)}2^{-l}$.
After entry the parities alternate. Thus for $j>0$
$$
 \left(\frac1{\log_2(10/3)}-\frac12\right)l
     -\frac{\log_2 z}{\log_2(10/3)}-1
       \le \delta_j(z)\le l/2+1 .
$$
At $j=0$ there is no error. Apply this at $R$, using
(14), $\nu(z)\asymp z^{-2}$ on positive odd integers,
and the finite log moment of $\nu$. For the sum over
all starts use $\tau(2^a z)\le a+\tau(z)$ and
$\sum_{a\ge0}(1+a)4^{-a}<\infty$. The additive cost is
$O(p)$. Section 5 now proves the two-sided estimate on
the card.

Suppose $\sum_{z\ge1}\tau(z)/z^2<\infty$. For each
fixed $z$ the imbalance of the two parities of $R$ on
$R>0$ is $O(k^{-1/2})$ by unimodality and the peak bound
on $p_k$. The probability of $1\le R\le\tau(z)+1$ is
$O_z(k^{-1/2})$. Both estimates are uniform in $n$.
For later dates $\delta_R(z)$ alternates with mean
$\bar\delta(z)$ and $\Delta F_z(R)$ with mean $1/2$.
We obtain
$$
 \mathbb E\delta_R(z)=p\bar\delta(z)+o(1),\qquad
 b_z=p/2+o(1).
$$
The first comparison is dominated by $O(1+\tau(z))$
against $\nu$. The second is bounded against
$\nu+|\eta|$. Summing in the expansion proves the
finite-mean assertion. For an infinite weighted mean
and $s=0$, $p\to1/2$ by the central limit theorem and
$A(\rho)\to\infty$ by monotone convergence. Hence
$D\to+\infty$.

## 7. The affine intercept

Now write $x=q m+j$ and $y_s=4^k m+v$.
Since $v<4^k$,
$$
        T^{2k}y_s=3^J m+T^{2k}v.
$$
Order $x,T^{2k}y_s$ by increasing exponent $k,J$,
putting $x$ first at equality. This gives $u,3^d u+I$
with $d=|J-k|$ and integral $I$. Write $L_{d,I}$ for
the constant of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|L14401, Section 1]],
including $L_{0,0}=0$. That proof gives
$$
     0\le L_{d,I}-d\ll
           \sqrt{\ln(2+|I|/(1+3^d))}.
$$
We prove that the expectation of the right side on
the complete period is $O(1)$.

Let $A'=3^{J_s(z')}2^{-s}$ and let $U'$ be the image
of zero under the same $s$ branches as $z'$. Section 1
gives
$$
 \frac{|I|}{1+3^d}
  =\frac{|T^{2k}v-3^{J-k}j|}{1+3^{J-k}}
  \le 1+U'+A'\frac{|Z|}{1+3^{j_0-k}} .
$$
Indeed the part from $a$ is $3^{J-k}a/2^s$, and
$J\ge j_0$. Under fair bits the slope and image of zero
have bounded half moments, by the one-step factor
$(1+\sqrt3)/(2\sqrt2)<1$ for the square root of the
slope and the bounded additive term. Splitting the log
of a product therefore leaves only
$$
        \mathbb E\sqrt{\ln\big(2+|Z|/(1+3^{j_0-k})\big)}.
                                                               \tag{15}
$$
For $n\le3k/2$ use $|W|\le1$ to bound $|Z|$ by the
slope plus the image of zero on the prefix. The log
test is $O(\sqrt k)$ on every such word, so the direct
comparison with fair bits suffices. For $n>3k/2$ the
test in (15) is again $O(\sqrt k)$ on either grid.
Use Section 3 and work from $Q_kG$ at $N=n-e$.

On $H_k\le N$ the normalized site is at most $Z_k+1$,
since $Tz+1\le3(z+1)$ at each later odd step and
$Tz+1\le z+1$ at each even step. The marginal of $Z_k$
is dominated by $C Q_0 f$, using $G\le C f$ and
stationarity under actual odd returns at successive
displayed denominators. Here $f$ is the density of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
Its quadratic tail bound suffices.

Otherwise let $H_l=N-u$ be the last odd date strictly
before $N$, so $0\le l<k$ and
$1\le u\le g(Z_l)$, where $g(z)=v_2(3z+1)$.
The site is $(3Z_l+1)2^{-u}$. We must bound
$$
 \sum_{l<k}\sum_{u\ge1}
      \int B_u(z)\,dP_{l,k-l}(N-u,z),\qquad
 B_u(z)={\bf1}_{g(z)\ge u}\big(1+\sqrt{\ln(2+z)}\big).
$$
Uniformly in $h\ge1$, $Q_h f$ has exponential gap tail
by L13810, Section 2, and bounded log moments by L13786.
Consequently $\int B_u^2\,dQ_h f\ll e^{-cu}$ for some
$c>0$ by Cauchy–Schwarz. In (7) use
$Q_hG\le C Q_h f$ and
$|E_{i,h}(t,\cdot)|\le 2C Q_h f$, the latter by the
two positive laws defining $E_{i,h}$ and stationarity.
Cauchy–Schwarz and (7) give
$$
 \sum_z B_u(z)|E_{i,h}(t,z)|
          \ll_A e^{-cu/2}(1+i+t)^{-A}.
$$
At any fixed time $r$, $\sum_{j\ge0}p_j(r)\le1$ since
the independent gap totals increase strictly. Thus the
free coefficients at $N-u$ sum to at most one over $l$,
and those at $N-u-t$ do too for fixed $i,t,u$ and $l>i$.
The resulting bounds are summable for $A>2$. This proves
(15) is bounded uniformly, as required.

## 8. Passing to the integer interval

For fixed $a,j$ the test on the card becomes eventual
agreement of $u,3^d u+I$ in site and adjusted count.
Indeed $J_{t+2k}(y_s)=J+J_t(T^{2k}y_s)$, so after
ordering, the first count must equal the second plus $d$.
When $d=I=0$ agreement is immediate.

In the integer experiment the law of $j$ differs from
uniform by $O(q2^{-b})$ in total variation. Given $j,a$,
the variable $m$ is uniform on a consecutive interval
with endpoints $2^b/q,2^{b+1}/q$ up to bounded shifts.
The first site $u$ has stride $3^{\min(J,k)}$.
The offsets $j,T^{2k}v$ and $|I|$ are all $2^{O(k)}$,
using $Tz\le2z$ on nonnegative integers.
Thus up to endpoint cost $2^{-b+O(k)}$ we have one
ternary class in an interval $[2^w,2^{w+1})$, where
$w=b+(\min(J,k)-k)\log_2 3=b+O(k)$. All sites in the
initial $2k$ steps of $y_s$ are at least $2^{b-O(k)}$
for large $b$, since each step retains at least half
the site.

For $k=o(b)$ restrict first to $d\le\sqrt b$. Apply
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
on this interval. The proof there handles these intervals
directly. Equivalently subtract at the two endpoints,
whose log heights differ by one. The prescribed exponent
is at most $k=o(w)$, $\ln(2+|I|)=o(w)$, and
$d=O(\sqrt w)$. Concavity of the error function allows
$b$ in place of $w$ with relative error $o(1)$.
Consequently for each nonidentical pair the conditional
disagreement probability is
$$
       (1+o(1))\operatorname{erf}(L_{d,I}\sqrt{\gamma/b}).
                                                               \tag{16}
$$
The error is uniform by taking arbitrary sequences of
retained pairs. For a bounded real mark with finitely
many defects, the first $2k$ steps of $y_s$ avoid these
defects. Under the additional hypothesis of L14401 its
label conclusion gives the expected squared difference
as $2V+o(1)$ times the prediction in (16). The order of the rows does not affect
this test. Identical pairs contribute zero in both tests.

For fixed $k,s$ no cut is needed eventually. Taking
$b\to\infty$ proves $C_s=\mathbb E L_{d,I}$.
In the real experiment, on every complete unit interval
all jumps occur at multiples of $2^{-2k}$ from its start.
So $s=2k$ gives that experiment up to $O(2^{-b})$ from
the endpoints, exactly for integral $b$. At $s=2k$,
$J$ is exactly fair binomial and $D=0$. Section 7 and
the formula for $B$ give $C_s-C_R=D+O(1)$.

For growing $k$ the cost of the discarded part is
$O(k/b)$ both in probability and in the expectation of
$d/\sqrt b$ there by Section 4. On the retained part
replace $L_{d,I}$ by $d$ in (16) at mean cost
$O(b^{-1/2})$ by Section 7. Linearization costs
$O(\mathbb E d^2/b)=O(k/b)$ since the second derivative
is bounded. Also $\mathbb E d\asymp\sqrt k$ by the
second moment, the formula for $B$, Stirling's formula,
and $D\ge-O(1)$ from Section 6. Thus the uniform relative
errors in (16) cost $o(\sqrt{k/b})$ in the average.
The endpoint costs are smaller still. This proves
$$
 P_s=2\sqrt{\gamma/(\pi b)}\,\mathbb E d+o(\sqrt{k/b}),
$$
and gives the same prediction times $2V$ for the mark
test. Taking $s=2k$ and then comparing to any $s$ proves
the asserted ratios.

## 9. The threshold

The independent gap sum has mean $2k$ and variance $2k$.
For $s/\sqrt k\to c<\infty$, the central limit theorem
and uniform integrability give
$\mathbb E R/\sqrt k\to\mathbb E(-c-\sqrt2 G_0)_+$
for a standard normal $G_0$. For $s/\sqrt k\to\infty$
the limit is zero, by the same second moment bound.
Since $|\delta_R(z)|\le R/2$, the latter case always
gives $D/\sqrt k\to0$. If every positive start reaches
one, then for each fixed $z$ the centered counts are
bounded in time. Domination by $\mathbb E R/(2\sqrt k)$
after normalization gives $M/\sqrt k\to0$ uniformly
in $s$.

If $m$ is the least miss it is odd by halving. Put
$\beta_m=1/\log_2(3+1/m)>1/2$. Every site of every
miss is at least $m$. Thus
$1\le T^j z\le z(3+1/m)^{J_j(z)}2^{-j}$ for such $z$.
This yields
$\delta_j(z)\ge(\beta_m-1/2)j-\beta_m\log_2 z$.
Sum over misses using the finite log moment. Visitors
contribute $o(\sqrt k)$ as above. Section 5 now gives
the claimed strict lower bound. At $c=0$ the normal
expectation is $1/\sqrt\pi$. Every sequence on which
$s/\sqrt k$ fails to tend to infinity has a subsequence
with finite limit, proving necessity in the presence
of a miss.

## 10. The unscaled transition

Use $w$ from the last part of the statement. First suppose
$w\to\lambda\in\mathbb R$. Here $s\sim\sqrt{2k\ln k}$ and
$\rho\sim k/s$. In the notation of Section 6, set $N=n-2$
and note that $k-1=(N+s)/2$. Stirling's formula gives
$$
 \begin{aligned}
 u_1&=2^{-N-1}\binom{N}{(N+s)/2}
    \sim\frac1{2\sqrt{\pi k}}\exp(-s^2/(4k)),\\
 \rho^2 u_1&\longrightarrow e^{-\lambda/2}/(4\sqrt\pi).
 \end{aligned}
$$
Indeed the exponent about the central coefficient is
$-s^2/(2N)+O(s^4/N^3)$ by Taylor expansion of the entropy,
and $s^3/k^2=o(1)$ permits $2k$ in place of $N$ there.
Also $\exp(-s^2/(4k))\sim k^{-1/2}(\ln k)e^{-\lambda/2}$.

For $r\le C\rho$ at any fixed $C>0$, the ratio in
Section 6 is $1-(1+o(1))/(2\rho)$ uniformly, since
$\rho/s\to0$. Thus $u_r/u_1=\exp(-r/(2\rho))+o(1)$
on these intervals. The upper bound there gives
$u_r/u_1\ll\exp(-r/(4\rho))$ over the full range for
large $k$. The support reaches $(k-s)/\rho\to\infty$
in these units. The Riemann sums with weights $1$ and
$r/\rho$ give respectively
$$
 p\sim 2\rho u_1=o(1),\qquad
 \mathbb E R\sim 4\rho^2 u_1\longrightarrow
                     e^{-\lambda/2}/\sqrt\pi .
$$
The two constants are the integrals of $e^{-x/2}$ and
$x e^{-x/2}$ on the positive ray.

For each visitor $z$, $\mathbb E|\delta_R(z)|=O_z(p)$.
The bound $\mathbb E R/2=O(1)$ allows summation against
$\nu$. On misses use Section 9 for the lower bound,
charging the log term only when $R>0$, and use $R/2$
for the upper bound. The error in (4) is $o(1)$.
This proves the bounds with $K$, and gives $D\to0$
for visitors alone when all starts reach one. Subsequences
cover bounded $w$.

For each fixed $\lambda$ round
$\sqrt{2k(\ln k-2\ln\ln k+\lambda)}$ to an integer for
large $k$. This changes $w$ from $\lambda$ by $o(1)$.
At fixed $k$, $\mathbb E R$ decreases weakly with $s$.
Comparing to these rounded values and then sending
$\lambda$ to either end of the real line gives
$\mathbb E R\to0$ for $w\to+\infty$ and
$\mathbb E R\to\infty$ for $w\to-\infty$.
In the former case $p\le\mathbb E R$, so (4) gives
$D\to0$. In the latter case a miss gives a positive
multiple of $\mathbb E R$ in the lower bound by Section 9.
All other starts together can cost only $O(1)$ below
zero by the logarithmic bound in Section 6. Hence
$D\to+\infty$ in this case with a miss. Taking subsequences
in the extended real line proves both converses.
