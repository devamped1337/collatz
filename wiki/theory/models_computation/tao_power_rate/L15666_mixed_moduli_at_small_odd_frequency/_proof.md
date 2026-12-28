---
name: theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/_proof
desc: |
  Locate each removed start by the first odd step crossing
  the scaled cutoff. Compare legal gap totals with a geometric
  law, mix the final inverse block over exponent residues, and
  condition on half the gaps repeatedly for the wider range.
tags: []
sources: []
created: 2026-12-26T23:17:12Z
updated: 2026-12-26T23:17:12Z
---

# theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/_proof

***

We prove the estimates of
[[theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/_index|L15666]]
directly. The key distinction is between estimating the number
of inverse paths and finding proportions within those paths.
Only the second calculation has to survive repeated changes
of the remaining duration.

## 1. Which starts are removed

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers,
$J_N(x)=\sum_{i=0}^{N-1}(T^i x\bmod 2)$ and
$U(x)=(3x+2^{v_2(x)})/2$. Set
$$
 Y=\rho 2^b,\qquad 1\le\rho<2,\qquad
 n=m+b,\qquad p=m/n,\qquad X=(2/3)^m Y .
$$
Write $L_a$ for the number of $x\le X$ in class $a\bmod q$
with $U^m(x)>Y$, and $L$ for the sum over all classes.
All $x$ are positive. Since $(2/3)^i U^i(x)$ increases
strictly, every start with $U^m(x)\le Y$ belongs to the
original interval. The odd minus even count $\Phi_a$ of
such retained starts satisfies
$$
       \Phi_a=I_a+L_a-2L_a^{\rm odd},\qquad |I_a|\le1,         \tag{5}
$$
where $L_a^{\rm odd}$ counts odd removed starts and $I_a$
is the initial odd minus even count in the interval. The
class alternates in parity because $q$ is odd.

Consider the first crossing of $X$ by $(2/3)^i U^i(x)$.
With $j$ steps already taken write $U^j(x)=2^e u$ with
$u$ odd. Put $d=m-j$, $r=b+d-e$, $N=n-r=j+e$. Then a
crossing at the next step is equivalent to
$$
        u\le \rho 2^r/3^d < u+1/3 .                            \tag{6}
$$
Indeed the next step compares $U^j(x)+2^e/3$ with
$(3/2)^j X$. Equality on the right would retain the
start at this step. Necessarily $1\le d\le m$ and
$d\le r\le b+d$, since $r<d$ gives a quotient below one.

For this $e$ and odd $u$, the condition $U^j(x)=2^e u$
is equivalent to
$$
                         T^N x=u,\qquad J_N(x)=j.
$$
To see this, write $x=2^a v$ with $v$ odd. Each successive
odd departure from $v$ followed by the halvings up to the
next odd site takes some $g\ge1$ shortcuts. In $U$ it
adds $g-1$ to the carried exponent of two, because $U$
commutes with doubling. After $j$ such gaps the exponent is
$a+\sum(g-1)$, and the time at that odd site is $j$ plus
this exponent. The same reasoning works for $j=0$.

Write $C_{N,j}(u)$ for the number of starts in this last
display, and $C_{N,j}(u;a,q)$ for their number in the
prescribed class. Thus $L_a$ is the sum of
$C_{n-r,m-d}(u;a,q)$ over exactly the pairs meeting (6)
with $u=\lfloor\rho 2^r/3^d\rfloor$ odd. Every such start
was below or at the cutoff before crossing, and different
pairs count disjoint sets. For $j>0$ there is no contribution
unless $3\nmid u$, since an odd departure produces a
nonmultiple of three and subsequent halvings preserve that
property. We call an odd positive integer prime to three
a unit.

## 2. The two estimates needed for an inverse row

Fix any unit $u$. Work with $j\to\infty$, $N>j$,
$t=j/N$, $\ell=\ln(1/t)$. All bounds below are uniform
in $u$. We will use two ranges, with sufficiently large
absolute constants.
$$
 \begin{aligned}
 \ell&\ge C_1\sqrt{\ln(j+2)}                       &&\text{(narrow range)},\\
 \ell&\ge C_2\sqrt{\ln\ln(j+3)}                    &&\text{(wide range)}.
 \end{aligned}                                                \tag{7}
$$
We prove
$$
 \frac{C_{N,j}(u)}{3^{-j}\binom Nj}
   =\begin{cases}
       3/2+o(1)&\text{in the narrow range},\\
       \exp(o(j))&\text{in the wide range}.
     \end{cases}                                             \tag{8}
$$
In **both** ranges, for $0<\epsilon<1$ and a sufficiently
small $c_\epsilon>0$, take
$$
 q=3^h q'\text{ odd},\qquad 3\nmid q',\qquad
 q\le t^{-1+\epsilon},\qquad
           \ln q'\le c_\epsilon\sqrt{\min(j,\ell)}.            \tag{9}
$$
Under the uniform distribution on the $C_{N,j}(u)$ starts,
for any fixed initial shortcut word $w$ of length $l$ with
$k$ odd letters we prove
$$
 \Pr(x\equiv a\bmod q,\ x\text{ begins with }w)
       =(1+o(1))\,q^{-1}t^k(1-t)^{l-k}.                       \tag{10}
$$
The word lists departure parities, including that of $x$.
We allow the empty word, so (10) includes the class count.

A reverse gap $g\ge1$ sends $y$ to $B_g y=(2^g y-1)/3$
when integral. Such an output is positive and odd. In
reverse order take $j$ gaps with total duration $v\le N$.
The first $j-1$ must keep the output a unit for the
next inversion. The last output may be a multiple of
three. Double the result $N-v$ times to obtain the start.
This is a bijection by reading the parity word backwards.
It includes repeated visits.

## 3. A uniform comparison on a short frequency interval

Consider functions on unit residues modulo $3^a$, $a\ge1$,
with their mean over the units. Regard such functions as
functions at higher precision by reduction. For $|z|<1$ put
$$
   P_z f(y)=3(1-z)\sum_{g\ge1:\ B_g y\ {\rm a\ unit}}
                               z^{g-1}f(B_g y).
$$
The output uses at most $a+1$ trits. For fixed $g$ and
each prescribed unit output modulo $3^a$ the corresponding
input is one unit class modulo $3^{a+1}$. This proves
preservation of the mean. For fixed $y$ the summands without
the geometric weights have period $P=2\cdot3^a$, in which
each unit output occurs once. Indeed $2$ has order
$2\cdot3^{b-1}$ modulo $3^b$ for $b\ge1$, by starting
with $4=1+3$ and cubing, which increases the valuation of
the difference from one by exactly one each time.

For $P|1-z|$ below a small absolute constant,
$$
 \|P_z f-\operatorname{mean}(f)\|_\infty
                   \ll P|1-z|\|f\|_\infty .                  \tag{11}
$$
Sum over periods and use $z^{g-1}=1+O(P|1-z|)$ for
$1\le g\le P$, together with
$(1-z^P)/(1-z)=P(1+O(P|1-z|))$.

Let $\lambda>0$ tend to zero, $\beta=e^{-\lambda}$,
$z=\beta e^{i\lambda\xi}$, $|\xi|\le A$, for arbitrary
fixed $A\ge1$. Write
$$
   R=\left\lfloor\frac{\ln(1/\lambda)}{3\ln3}\right\rfloor,
   \qquad \delta_\lambda=\exp(-c\ln^2(1/\lambda)).
$$
For small enough $\lambda$ depending on $A$, the factor
in (11) is at most $\sqrt\lambda$ through depth $R+2$.
The differences $P_z^i(P_z1-1)$ have mean zero and
use at most $i+2$ trits. Their norms are at most
$(\sqrt\lambda)^{i+1}$ for $0\le i\le R$, including
the first application of (11) to the constant function.
Consequently $P_z^R1=1+O(\sqrt\lambda)$ and
$\|P_z^{R+1}1-P_z^R1\|_\infty\le\delta_\lambda$ with an
absolute $c>0$ independent of $A$.

At $z=\beta$, positivity lets us compare $P_\beta^{R+1}1$
to $(1\pm2\delta_\lambda)P_\beta^R1$ and iterate. For all
integers $i\ge0$ this gives
$$
          |\ln((P_\beta^i1)(y))|\ll 1+i\delta_\lambda .       \tag{12}
$$
For $i<R$ use the short sum of differences. With
$w=(1-\beta)/(1-z)$, the majorant
$|w^sP_z^s f|\le P_\beta^s|f|$ holds pointwise for
nonnegative integral $s$. Thus when $K\delta_\lambda\le1$,
$$
      w^K P_z^K1=w^K+O(\sqrt\lambda\,|w|^K+K\delta_\lambda).
                                                                  \tag{13}
$$
In the telescoping sum the first $R$ differences cost
$O(\sqrt\lambda\,|w|^K)$. Apply (12) and the majorant
to each later difference, starting at the one of order
$R$, and use $|w|\le1$.

## 4. The leading constant for long gaps

Assume the narrow range of (7). Set $K=j-1$, $E=N-j$,
$\lambda=\ln(1+K/E)$, so $\lambda\sim t$ and
$\beta=e^{-\lambda}=E/(K+E)$.
Taking $C_1$ large gives $K\delta_\lambda\ll K^{-2}$.
Let $M_v$ count the first $K$ reverse gaps staying on
units with **excess** duration $\sum(g-1)=v$. Give the
point $s=\lambda(v-E)$ the mass
$$
       [3(1-\beta)]^K\beta^v M_v
$$
in a measure $\mu$. Define $\mu_0$ the same way without
the factor $3^K$ and with all positive gaps legal. At
frequency $\xi$ their Fourier sums, using $e^{i\xi s}$,
are the two main expressions $w^K P_z^K1$ and $w^K$
from (13), both times the same phase $e^{-i\lambda E\xi}$.

For every fixed $A$ we have $|w|\le\exp(-c_A\xi^2)$ on
$[-A,A]$ for small $\lambda$, by
$|1-z|^2=(1-\beta)^2+2\beta(1-\cos(\lambda\xi))$. Thus
on every such interval each transform has integral of
absolute value $O_A(K^{-1/2})$ and their difference has
integral of absolute value $o_A(K^{-1/2})$. In particular
each measure gives every unit interval mass $O(K^{-1/2})$.
Indeed translate the nonnegative function
$$
     H(s)=(\sin s/s)^2
              =\tfrac14\int_{-2}^2(2-|\xi|)e^{i\xi s}\,d\xi
$$
to its center, using $H(0)=1$ and a positive lower bound
on $[-1,1]$.

For $f(s)=(-s)_+e^s$ we obtain
$$
            \int f\,d\mu-\int f\,d\mu_0=o(K^{-1/2}).          \tag{14}
$$
First convolve $f$ with $A H(A s)/\int H$ at fixed $A$.
By the integral formula for $H$ the convolved test is an
integral of exponentials on $[-2A,2A]$ with bounded
coefficients, so the transform estimate applies. As $A$
increases, these tests converge uniformly on compact sets
to $f$ and are bounded by $C/(1+s^2)$ independently of
$A\ge1$. For large $|s|$ split the convolution according
as the displacement is at least $|s|/2$ or smaller, using
integrability of $f$ on the first part and its exponential
tail on the second. The unit interval bounds now remove
the convolution. Those bounds also give
$\int_{s\le0} e^s\,d\mu\ll K^{-1/2}$ and the same for
$\mu_0$.

At $v\le E$ the final inverse gap has one specified parity
and can be any such integer from $1$ to $E-v+1$. The
number is $(E-v)/2+O(1)$. With no restrictions the count
is $E-v+1$ and the total over all prefixes is $\binom Nj$,
by choosing the odd dates. Undoing the weights gives
$$
 \begin{aligned}
 \lambda[3(1-\beta)]^K\beta^E C_{N,j}(u)
       &=\tfrac12\int f\,d\mu+O(\lambda K^{-1/2}),\\
 \lambda(1-\beta)^K\beta^E\binom Nj
       &=\int f\,d\mu_0+O(\lambda K^{-1/2}).
 \end{aligned}
$$
The left side of the second line is asymptotic to
$(2\pi K)^{-1/2}$. Indeed $\binom Nj=(N/j)\binom{N-1}K$,
$1-\beta=K/(N-1)$, $\lambda N/j\to1$, and Stirling's
formula applies to the binomial mass at its mean.
Dividing and using (14) proves the first line of (8)
since $1/(2\cdot3^K)=(3/2)3^{-j}$.

## 5. An odd modulus on the remaining gaps

Still assume the narrow range. First prove (10) for the
empty word. Choose a fixed
$0<\sigma<\min(1/4,\epsilon/(4\ln3))$. Put
$$
 L_0=\lfloor\sigma\min(j,\ell)\rfloor,\qquad
 M=3^{L_0}q,\qquad P=\operatorname{ord}_M(2),\qquad
 D_0=\lceil t^{-1+\epsilon/2}\rceil .
$$
Then $L_0\to\infty$, $P\le M\le t^{-1+3\epsilon/4}$
and $L_0^2P=o(D_0)$.

Fix the first $j-L_0$ inverse gaps, ending at a unit $y$
with duration $N-D$. In forward order the remaining $D$
steps must begin at $x$ and end at $y$. For the odd dates
$0\le s_1<\dots<s_{L_0}<D$, its input exists in the given
class precisely when
$$
        \sum_{i=1}^{L_0}3^{L_0-i}2^{s_i}
              \equiv 2^D y-3^{L_0}a\pmod M .                  \tag{15}
$$
Indeed the sum on the left is the offset in the affine
formula for $2^D y$. Reduction modulo $3$ first makes
the inverse at $s_{L_0}$ integral, after the final
halvings have been reversed. Subtract that term, divide
by three and repeat, removing powers of two as units
modulo three. This gives every inverse step as a positive
integer with the stipulated parity. The extra factor $q$
then enforces exactly $x\equiv a\bmod q$.

If $D\ge D_0$, prescribe any list of residues of all the
$s_i$ modulo $P$. Counting strictly increasing or weakly
increasing period indices bounds the number of realizations
below and above by
$$
   \binom{\lfloor D/P\rfloor}{L_0},
       \qquad \binom{\lceil D/P\rceil+L_0-1}{L_0}.
$$
Both equal $(1+o(1))P^{-L_0}\binom D{L_0}$ by the product
formula and $L_0^2P/D=o(1)$. This permits independent
uniform residues with **relative** error $o(1)$ even for
a rare event in the residue list.

### The character estimate

For independent uniform exponents modulo $P$, the probability
that the sum in (15) takes any prescribed value prime to
three modulo $M$ is
$$
                         (3/2+o(1))/M .                       \tag{16}
$$
In character inversion, after multiplying the probability
by $M$, the characters of order a power of three contribute
exactly $3/2$. Indeed the final summand is uniform on the
units modulo $3^{L_0+h}$, independently of the other
summands, all multiples of three.

For the other characters write the order as $3^b d$ with
$d\mid q'$, $d>1$. If $b\ge2+v_3(\operatorname{ord}_d(2))$,
the average in the last exponent vanishes. Shifting that
exponent by
$$
             H=\operatorname{lcm}(2\cdot3^{b-2},
                                      \operatorname{ord}_d(2))
$$
fixes its power of two modulo $d$ and $3^{b-1}$ and
cycles its three lifts modulo $3^b$. In fact
$v_3(2^H-1)=b-1$ by the order computation of Section 3.
Averaging over the three shifts $0,H,2H$ cancels the
character, whose restriction to this group of lifts is
nontrivial.

Otherwise $3^b\le3\operatorname{ord}_d(2)\le3d$. Summing
the character counts over these $b$ and $d$ gives at most
$O(\sum_{d\mid q'}d^2)=O((q')^2)$. For any one summand
of (15) the character value has the form
$Z_s=\exp(2\pi i k 2^s/D')$ with $(k,D')=1$ and
$d\le D'\le3d^2$, since multiplying by a power of three
can only remove factors of three. The average is over
whole periods. In every $2+\lceil\log_2 D'\rceil$
consecutive exponents one of the distances of $k2^s/D'$
to the nearest integer is at least $1/4$. Otherwise the
distance doubles at every step from at least $1/D'$,
which is impossible. Therefore
$$
     4(1-|\mathbb E Z_s|^2)
       \ge\mathbb E|Z_{s+1}-Z_s|^2
       =\mathbb E|Z_s-1|^2\gg1/\ln(2q').
$$
The first bound follows by subtracting the common mean,
and the equality uses $Z_{s+1}=Z_s^2$. Independence now
bounds the total remaining contribution by
$$
        O\left((q')^2\exp(-c L_0/\ln(2q'))\right)=o(1).
$$
Here $c>0$ is absolute and $c_\epsilon$ in (9) is taken
sufficiently small compared with $\sqrt{c\sigma}$. Indeed
$\ln^2(2q')\le2(\ln^2 2+c_\epsilon^2\min(j,\ell))$.
For $q'=1$ there are no remaining characters. This proves
(16).

### Short budgets and a fixed word

By (15)–(16) the ratio of the class count to the unrestricted
count at each prefix with $D\ge D_0$ is $(1+o(1))/q$.
One may use period $P$ for both counts, since it is also
a period modulo $3^{L_0}$. For $D<D_0$ the prefixes
inject into the starts counted by $C_{N,j-L_0}(u)$ by
using $2^D y$ at the start. Its valuation determines $D$
and the forward word determines all the gaps already fixed.
There are at most $D_0^{L_0}$ completions per prefix. Thus
even without imposing the class, these short budgets cost
at most
$$
 D_0^{L_0} C_{N,j-L_0}(u)
        \ll (6tD_0)^{L_0}C_{N,j}(u)=o(C_{N,j}(u)/q).
$$
Use the narrow estimate in (8) at both counts, available
since $j-L_0\ge3j/4$ and its frequency is smaller. In
the last step $tD_0=O(t^{\epsilon/2})$ and $L_0\to\infty$.
This gives (10) for the empty word.

For a fixed word of length $l$ with $k$ ones the forward
map on that word is $x\mapsto(3^k x+A_w)/2^l$, where
$A_w$ is the offset in (15) for its own list of odd dates.
Thus the new start at time $l$ must lie in the single class
$$
                    2^{-l}(3^k a+A_w)\bmod 3^k q .
$$
Conversely every positive member has a unique legal positive
inverse with this word, by the same reverse argument.
Apply the empty-word count to $N-l,j-k$ at this enlarged
modulus and divide by $C_{N,j}(u)$. The result is
$$
          (1+o(1))\frac{\binom{N-l}{j-k}}{q\binom Nj},
$$
which gives (10). The frequency changes by a factor
$1+o(1)$. Allow slack by increasing $C_1$ in (7), using
$\epsilon/2$ for the new modulus and decreasing $c_\epsilon$
in (9). Since $k,l$ are fixed, the power margin absorbs
$3^k$ for every such word with the same constants.

## 6. Conditioning on a prefix of inverse gaps

We next prove (8) and (10) in the wide range. For an
inverse list of $a$ gaps and total duration $v$ put weight
$(3s)^a(1-s)^{v-a}$. Let $M_a(s;y)$ be the total on
lists from a unit $y$ that stay on units throughout, or
allow the last inversion to reach a multiple of three.
The estimates below apply with either convention.
For $s\in[t/4,4t]$, with $\delta=\exp(-c_0\ell^2)$
for a sufficiently small absolute $c_0>0$, (12) gives
$$
              |\ln M_a(s;y)|\le C(1+a\delta).                 \tag{17}
$$
Indeed the unit total is $P_{1-s}^a1(y)$ with
$\lambda=-\ln(1-s)\asymp t$. Allowing a nonunit at
the end only increases the mass, and summing the last
gap freely costs at most three times the unit total
through $a-1$ gaps.

For $s\in[t/2,2t]$ and $0<\xi\le1/4$, the mass with
$|v-a/s|>\xi a/s$ is at most
$$
                 C\exp(Ca\delta-ca\xi^2).                    \tag{18}
$$
For the upper and lower tails take $s'=s/(1+\xi)$ and
$s'=s/(1-\xi)$ respectively. The log of the weight at
$s$ divided by the weight at $s'$ is affine in $v$ and
largest on the specified tail at its boundary $v=a/s'$.
There it equals
$$
 -\frac{a}{s'}\left(
     s'\ln\frac{s'}s+(1-s')\ln\frac{1-s'}{1-s}\right)
                   \le-ca\xi^2 .
$$
The bracket and its first derivative vanish at $s'=s$,
and its second derivative in $s'$ is $1/(s'(1-s'))$,
bounded below by a constant times $1/s$ on the intervening
segment. Sum at $s'$ using (17).

Let $W=(3t)^j(1-t)^{N-j}$. Every list counted by
$C_{N,j}(u)$ has weight at least $W$ at $s=t$. We have
$$
 \exp\big(-Cj(\sqrt\delta+j^{-1/4})\big)
         \le W C_{N,j}(u)\le \exp(C(1+j\delta)).              \tag{19}
$$
For the upper bound use (17). For the lower, take
$\Delta=A(\sqrt\delta+j^{-1/4})$ and $s=t(1+\Delta)$
with a sufficiently large absolute $A$. Eventually
$\Delta<1/4$. In (18) with $a=j$ and $\xi=\Delta/4$
the discarded mass is at most half the lower bound from
(17), by increasing $A$. The remaining durations lie in
$[(1-2\Delta)N,N]$. Throughout that interval the weight
is at most $W\exp(Cj\Delta)$, since $(s/t)^j\le e^{j\Delta}$
and the loss of at most $2\Delta N$ factors of $1-t$
costs $O(t\Delta N)$ in the logarithm. This proves (19).
Since $W3^{-j}\binom Nj\asymp j^{-1/2}$ by Stirling, it
also proves the second line of (8).

Under the uniform law on the $C_{N,j}(u)$ starts, let
$V$ be the duration of the first $a=\lfloor j/2\rfloor$
inverse gaps. Then
$$
 \Pr\left(\left|tV/a-1\right|>
            C_3(\delta^{1/4}+j^{-1/8})\right)
                         \le\exp(-c_3 j^{3/4}).               \tag{20}
$$
For bad prefixes at $s=t$ use (18), and for all their
possible continuations use the uniform upper bound (17).
Their ordinary count at duration at most $N$ is at most
this product divided by $W$. Dividing by the lower bound
for $C_{N,j}(u)$ from (19), the negative term in (18)
dominates $O(j\sqrt\delta+j^{3/4})$ in the exponent for
large enough $C_3$.

## 7. Repeated conditioning

Let $J_*=\lfloor\exp(\sigma_0\ell^2)\rfloor$ with small
absolute $\sigma_0>0$, held fixed throughout this argument.
If the current count exceeds $J_*$, reveal its first
$\lfloor j/2\rfloor$ inverse gaps as in (20). At the
first step this leaves a unit $y$, count $j'=j-a$,
duration $N'=N-V$ and the uniform law on $C_{N',j'}(y)$.
In fact **all** these continuations are allowed, including
a multiple of three at the final inversion. Repeat with
the new data until the remaining count is at most $J_*$.

As long as the current frequency is in $[t/2,2t]$, the
bound on the change of its logarithm on a good step with
current count $j_i$ is
$$
                  C\big(\exp(-c\ell^2)+j_i^{-1/8}\big).
$$
Indeed the relative error in $N'$ about $j'/t$ at the
first step is at most that in $V$ about $a/t$ since
$a\le j'$. On later steps use the current frequency in
this comparison. The total error along good steps is
$$
    O\big((1+\ln j)\exp(-c\ell^2)+J_*^{-1/8}\big)=o(1)
$$
by choosing $C_2$ large in (7). Hence the frequency stays
in the stipulated range on every good trajectory, and at
the final count it is $(1+o(1))t$. Summing (20) until the
first failure, over counts decreasing geometrically down
to $J_*$, gives failure probability
$O(\exp(-c J_*^{3/4}))=o(t^k/q)$ for every fixed $k$ and
every allowed $q$. If the original count is already at
most $J_*$ there is no failure event.

The final count tends to infinity and lies between
$\min(j,J_*/2)$ and $J_*$. For small enough $\sigma_0$
the narrow inequality of (7) holds at this count. Also
the minimum of the final count and the final logarithm
of reciprocal frequency is at least half $\min(j,\ell)$,
since $J_*/2\gg\ell$ for large $\ell$. As before use
$\epsilon/2$ and take $c_\epsilon$ sufficiently small to
apply the narrow case of (10). For any fixed word the
remaining forward duration exceeds its length, so this
tests the original start and its initial letters. Averaging
the good conditional estimates and charging the failure
probability proves the wide case of (10).

## 8. Summing the removals

Return to $j=m-d$, $N=n-r$, $e=N-j$ in Section 1.
Set $B=3^{-m}\binom nm$. We first take
$b/m\ge\exp(C\sqrt{\ln\ln(m+3)})$ and the class bounds
(9) with $m,p$ replacing $j,t$. In particular $p\to0$.
The lower bound needed uniformly in $\rho$ is
$$
                         L\ge p^3 B\exp(-o(m)).               \tag{21}
$$
There is a term in (6) with $u=1$ at one of three pairs.
$$
 \begin{array}{c|c|c}
 \rho & (d,r)& \rho 2^r/3^d\\ \hline
 [1,9/8)   &(3,5)&32\rho/27\\
 [9/8,3/2) &(2,3)&8\rho/9\\
 [3/2,2)   &(1,1)&2\rho/3
 \end{array}
$$
All three indicated quotients are in $[1,4/3)$ in their
ranges. The changed count and duration at this pair are
$m-O(1)$ and $n-O(1)$. Their binomial ratio to $\binom nm$
is asymptotic to $p^d(1-p)^{r-d}$ by the product formula.
Now use (8) in the wide range. In particular
$p^k L/q\to\infty$ for every fixed $k\ge0$, since
$\binom nm\ge(n/m)^m$.

We can discard the terms in either of the following sets,
even before imposing the class,
$$
                    e<n p^{\epsilon/4},\qquad d>m/2.          \tag{22}
$$
Indeed the unweighted number of words at a pair is at
most $\binom Nj$. Each set costs at most $m(n+1)$ times,
respectively,
$$
       \binom{m+\lceil n p^{\epsilon/4}\rceil}m,
       \qquad \binom n{\lfloor m/2\rfloor}.
$$
Relative to $\binom nm$ the two binomials are at most
$(3p^{\epsilon/4})^m$ and $(2p)^{\lceil m/2\rceil}$ for
large $m$, by taking products of successive factors.
Both costs are $o(p^k L/q)$ for every fixed $k$, even
with the factor $3^m$ and the error in (21) included.

On the remaining pairs $j\ge m/2$ and
$t=j/N\le p^{1-\epsilon/4}$. Hence the wide inequality
in (7) holds for large enough absolute $C$. The class
bounds (9) at $j,t$ hold with $\epsilon/2$ in place
of $\epsilon$, since
$(1-\epsilon/4)(1-\epsilon/2)>1-\epsilon$ and
$\min(j,\ln(1/t))\ge\frac12\min(m,\ln(1/p))$.
Decrease the original $c_\epsilon$ if needed. Apply (10)
with the empty word and with the one-letter odd word to
every nonzero term. This gives $L_a\sim L/q$ and
$L_a^{\rm odd}=o(L/q)$. Equation (5) proves (1).

## 9. The initial parity words among removals

We still work in the wider range. For a fixed word of
length $l$ and count $k$, (10) uses the individual
frequency $t=j/N$ of each inverse row. To replace it
by $p$ with relative error, we must also control the tails
with weight $(t/p)^k$.

When $\rho=1$ there is no crossing at $d=1$, since the
fractional part of $2^r/3$ is at least $1/3$. At $d=2$
the floor of $2^r/9$ must be odd, so the remainder must
be odd and less than three. Thus $2^r\equiv1\bmod9$,
or $6\mid r$, and the floor is a unit exactly when
$18\nmid r$ by the order modulo $27$. Among
$6\le r\le1/p$ this gives $\gg1/p$ pairs. For each,
$$
       \binom{n-r}{m-2}\gg p^2\binom nm .
$$
In fact $\binom{n-2}{m-2}/\binom nm\sim p^2$, and reducing
$n-2$ by at most $1/p$ further positions costs a product
of at most $1/p$ factors each at least $1-2p$ for large
$m$. By (8) we obtain the stronger dyadic lower bound
$$
                L\ge p B\exp(-o(m))\qquad(\rho=1).            \tag{23}
$$

On pairs left by (22) use (8) and the inequalities
$$
 \frac{t}{p}\le\frac nN,\qquad
 \frac{\binom N{m-d}}{\binom nm}
            \le (N/n)^{m-d}(2p)^d .
$$
For the latter, first decrease $m$ by $d$ at fixed $n$,
then decrease the upper index to $N$. Thus each row
count times $(t/p)^k$, divided by $B$, is at most
$$
             \exp(o(m))(6p)^d(N/n)^{m-d-k}.
$$
For any fixed $0<\eta<1/2$, the sum of the last power
over $1\le N\le(1-\eta)n$ is $O(p^{-1}\exp(-c_\eta m))$.
Use half of the exponent for the exponential saving and
bound the sum of the remaining powers by one plus their
integral on $[0,n]$, since $m-d-k\ge m/2-k$.

For $\rho=1$ compare with (23), summing $(6p)^d$ from
$d=2$. The contribution from $r\ge\eta n$ to the
weighted sum divided by $L$ is then
$O(\exp(-c_\eta m+o(m)))$. For arbitrary $\rho$ use
(21) and sum from $d=1$. The additional factor is at
most $O(p^{-3})$, harmless under $\ln(1/p)=o(m)$.
For $d\ge\eta m$ sum the powers of $N/n$ through $n$
without the exponential saving and use the geometric
tail in $d$. It also gives $o(L)$ in both cases.
These estimates apply to the unweighted count by taking
$k=0$.

On the other pairs $t/p=(1-d/m)/(1-r/n)=1+O(\eta)$.
Consequently the sum of (10) over the contributing rows
gives $(1+o(1))L p^k(1-p)^{l-k}/q$ starts in class $a$
with the prescribed word. Here first take the limit at
fixed $\eta$, then decrease $\eta$ to zero. The initially
discarded pairs cost $o(p^k L/q)$ directly by (22).
Dividing by $L_a$ proves the word law in (2).

In particular $L_a^{\rm odd}/L_a=p+o(p)$. Since $U$
commutes with doubling, the even removed starts in class
$a$ are exactly twice the removed starts at $b-1$ in
class $2^{-1}a$, with the same $\rho$. This proves the
first ratio in (2). Use (5) and $1=o(pL_a)$ for the
second ratio.

## 10. The formula at larger cutoffs

Now assume $b/m\ge\exp(C\sqrt{\ln(m+2)})$. On the
pairs left by (22) the narrow inequality in (7) holds
with sufficiently large absolute $C$, so each nonzero
unrestricted row is asymptotic to
$(3/2)3^{-j}\binom Nj$. This gives a lower bound
$\gg p^3 B$ for $L$ by the three choices in (21).
For $d\ge5$, the **unrestricted** cost of the remaining
pairs is at most a constant times
$$
 3^{-m}\sum_{d=5}^m3^d\sum_{r=d}^{b+d}\binom{n-r}{m-d}
     =3^{-m}\sum_{d=5}^m3^d\binom{n-d+1}{m-d+1}
     =O(p^4 B).
$$
The identity follows by summing Pascal's rule, and the
ratio of each final binomial to $\binom nm$ is at most
$p^{d-1}$. This error is $o(p^3 B/q)$ since $qp\le
p^\epsilon$. At $1\le d\le4$ we may restore the terms
with small $e$ in the stated formula by the same binomial
bound as in (22). Thus (8), (10) and (6) give (3) for
$L_a$, hence also for $\Phi_a$ by (1).

Finally, for $\rho=1$ the allowable $r$ at depth two
have density $1/9$ with bounded discrepancy, by the
congruences preceding (23). The monotone weights satisfy
$$
 \sum_{\substack{2\le r\le b+2\\6\mid r,\ 18\nmid r}}
           \binom{n-r}{m-2}
        =\tfrac19\binom{n-1}{m-1}
                    +O\left(\binom{n-2}{m-2}\right)
        =\big(\tfrac19+O(p)\big)p\binom nm .
$$
This is summation by parts followed by Pascal's rule.
Depth one contributes nothing and the same full sum
bound as above starting at depth three costs $O(p^2 B)$
before the class factor. This gives (4).
