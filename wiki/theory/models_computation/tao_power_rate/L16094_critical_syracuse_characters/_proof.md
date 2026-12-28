---
name: theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/_proof
desc: |
  Pair swaps bound the transform by the number of carries.
  Reversing a path near a small residue exchanges two walks.
  Estimates from the two ends give a square in the recurrence
  for the expected carry weight.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/_proof

***

We prove the [critical estimates](_index.md). First work with
independent Bernoulli bits of bias $p$ in any fixed compact
subinterval of $(0,1)$. The successive waiting times for ones are
independent geometric gaps. Conditional on the $n$th one at $\ell$,
the composition is uniform. Write $P_p(\ell)$ for this event's
probability. Use $\|x\|$ for distance to the nearest integer and
$[u]_q$ for reduction into $-q/2\le [u]_q<q/2$.

## 1. A bound for any bias and frequency

Take any integer $h$ and $0\le N\le n/8$. Pair the $2N$ bits
immediately before bit $\ell$ from right to left. With their counts
$r_j$ in this order put, for $0\le j\le N$,
$$
 S_j=\sum_{i<j}r_i,\quad m_j=1+2j,\quad b_j=1+S_j,\quad
 Z_j=[h2^{m_j-\ell}]_{3^{b_j}},\qquad x_j=Z_j/3^{b_j}.
$$
Indices of counts start at zero. Define the incoming integer carries
$e_{j+1}$ and their number $B_N$ by
$$
 Z_{j+1}=4Z_j+3^{b_j}e_{j+1},\quad
 3^{r_j}x_{j+1}=4x_j+e_{j+1},\quad
 B_N=\#\{1\le j\le N:e_j\ne0\}.
$$
For either observation on the card we claim that some $0<\rho<1$
depending only on the compact interval satisfies
$$
 P_p(\ell)M(h,\ell)
 \ll n^{-1/2}\left(\mathbb E_p\rho^{B_N}\right)^{1/2}.             \tag{3}
$$
The expectation on the right uses **independent**
$\operatorname{Bin}(2,p)$ counts, without any constraint on their sum.

For the bit observation, each pair of count one has two independent
equiprobable choices, conditional on the prefix, the counts, and
$s_n=\ell$. The moving one has index $n-b_j$, so the change in
$hU/3^n$ modulo one is, up to sign,
$y_j=h2^{m_j-\ell}/3^{b_j+1}$, using modular inversion in the
numerator. It satisfies $4y_j=x_{j+1}\pmod1$. Set
$D_j=\|4x_j\|^2$ and $I_j=1_{\{r_j=1\}}$. On $I_j=1$,
$D_j\le9|x_{j+1}|^2\le144\|y_j\|^2$. Each such choice contributes
$|\cos(\pi y_j)|\le\exp(-c\|y_j\|^2)$ for some absolute $c>0$.
The choices affect separate summands, so the conditional modulus is
bounded by $\exp(-c_0\sum_{j<N}I_jD_j)$.

For the gap observation the independent choices are the splits of
the totals. A total three contributes the cosine for its two splits.
For $0\le j\le N-3$ let $k=\ell-m_j$ and $a\in\{0,1\}$ make
$n-b_j-a$ even. In the six fresh bits ending at $k$ test for
$1011$ ending at $k-a$, requiring also a one at $k$ if $a=1$.
Call success $J_j=1$. On a compatible string the one at $k-a$ has
index $n-b_j-a$, so the two gaps ending there form an observed pair.
The phase change is now
$$
 h2^{m_j+a+1-\ell}/3^{b_j+a+2}\pmod1.
$$
Multiplication by $2^{1-a}3^{a+2}$ gives $4x_j$ modulo one.
For $j$ in a single residue class modulo three, the tests are on
disjoint windows, so they charge distinct gap pairs. On every
compatible string the product of the conditional factors is bounded
by the product using just these successes. Taking the geometric mean
of the three bounds gives $\exp(-c_0\sum J_j D_j)$, decreasing
$c_0$ if needed. The tests need not be measurable from the gap
observation.

Both bounds now depend only on the chosen terminal bits. Compatibility
also requires $n-b_N$ ones among $\ell-1-2N$ prefix bits, an event
of probability $O(n^{-1/2})$ independently of those bits by the
binomial mode bound, enlarging constants for small $n$. It remains
to average the exponential bound over independent terminal bits.

Write $K_j=I_j$ or $J_j$, taking $J_j=0$ at the at most two omitted
indices. Before exposing the fresh bits for a test, $D_j$ is known
and the conditional success probability is bounded below. Since
$0\le D_j\le1/4$, for some $c_1>0$,
$$
 \mathbb E_p\exp\left(\sum_{j<N}(c_1-2c_0 K_j)D_j\right)\ll1 .
$$
Indeed for a success probability at least $q>0$ each conditional
factor is at most $e^{c_1D_j}(1-q(1-e^{-2c_0D_j}))\le1$ for small
$c_1$. For gap tests apply this argument separately within each
residue class with the exponent tripled, then apply Hölder. Omitted
indices cost a constant.

By Bézout for $4$ and $3^{r_j}$,
$|x_{j+1}|^2\ll D_j+D_{j+1}$, since
$\|3^{r_j}x_{j+1}\|=\|4x_j\|$. A nonzero carry requires at least
one adjacent $|x|$ to be at least $1/13$. Thus
$\sum_{j<N}D_j\ge c_2 B_N-O(1)$, allowing for $x_0,D_N$.
Cauchy–Schwarz, splitting off the square root of the last
exponential moment, proves (3).

## 2. Two families at zero drift

Set $p=\alpha$ until Section 6. We allow two kinds of paths with
fixed parameters, using fresh independent counts as in (3).
In each row $x_j$ is $Z_j$ divided by its modulus.
$$
 \begin{array}{c|c|l}
 & Z_j & \text{parameter}\\ \hline
 \mathrm I &[A4^j]_{3^{b+S_j}}& b=1,2,\quad A\in\mathbb Z_3^\times\\
 \mathrm{II}&[A3^{S_j}]_{4^j}& A\in\mathbb Z_2,\quad v_2(A)\le1 .
 \end{array}
$$
Family I uses the preceding carry rule with $b_j=b+S_j$.
Family II starts at $Z_0=x_0=0$ and uses
$$
 Z_{j+1}=3^{r_j}Z_j+4^j e_{j+1},\qquad
 4x_{j+1}=3^{r_j}x_j+e_{j+1}.
$$
Call date $j\ge1$ active if $e_j\ne0$, always the case at
date one in II. The height $L_j=-\log_2|x_j|$ is defined except
at date zero in II and satisfies $1\le L_j\le 2\lambda(j+1)$.
On inactive steps it changes by $\lambda r_j-2$ in I and its
negative in II. These are centered, bounded increments of positive
variance.

For either walk from $d\ge0$, the probability of staying nonnegative
for $u$ steps is at most $C\min(1,(1+d)/\sqrt{1+u})$. Indeed stop
at the first negative value or step $u$. Bounded overshoot and
preservation of the mean bound the expected terminal height on
survival, with its indicator, by $d+C$. Survival and a total
increment at least $\sqrt u$ are increasing events in the independent
increments. Their intersection has probability at least the product
by successive conditioning and nonnegative covariance of increasing
functions of one variable. The second event has probability bounded
below for large $u$ by the central limit theorem. This proves the
bound. The maximum mass at one count sum after $u$ steps is
$O((1+u)^{-1/2})$ by the binomial formula.

Fix $0<\rho<1$, and define
$$
 F(N)=\sup_{\mathrm I,\mathrm{II}}\mathbb E_\alpha \rho^{B_N},
 \qquad
 V(N)=\max_{1\le s\le N}(s/N)^{1/4}F(s).
$$
The supremum includes all fixed parameters of the two families.
The nonincreasing function $F$ tends to zero. From a bounded date
the height is bounded, so the waiting time for the next carry has
uniformly vanishing tail by survival. Starting at date one, induction
gives this tightness for the date of every fixed number of carries,
by first bounding the preceding date. Let that number tend to
infinity. Splitting at any fixed large $s$ also gives $V(N)\to0$.

For large real $H$ put $W=\lfloor H/1000\rfloor$. A target is an
active date $j$ with $L_j\ge H$. The key estimate, for each path
law individually, is
$$
 \sum_{j\ge1}\mathbb E_\alpha
       \left(\rho^{B_j}1_{\{j\text{ is a target}\}}\right)
       \ll_\rho V(W)^2 .                                           \tag{4}
$$

## 3. Candidate dates and reversed paths

A target requires $j>3W$ by the height bound. Use windows
$t+W\le j<t+2W$ with $t$ a positive multiple of $W$.
Fix the counts up to time $t$ (indices $i<t$). For targets on
any two continuations within this window, the dates differ by at
most $W$ and the count sums by at most $4W$.

In I a target has $0<|e_j|\le2$, so $v_2(Z_j)\le1$ by the
integer recurrence. For two candidates with $j'\ge j$,
$Z_{j'}\equiv4^{j'-j}Z_j$ modulo $3^{b+\min(S_j,S_{j'})}$.
This is equality because both numerators are at most $2^{-H}$
times their respective moduli in absolute value, and
$2W+4\lambda W<H-2$. The valuations force $j'=j$. Thus both
date and numerator are fixed, though $S_j$ may vary.

In II, $0<|e_j|<3^{r_{j-1}}$, since $4|x_j|\le4\cdot 2^{-H}$
and $|x_{j-1}|\le1/2$. Consequently
$v=v_3(Z_j)=v_3(e_j)<r_{j-1}$ and $v\in\{0,1\}$.
For candidates with $S_{j'}\ge S_j$, the congruence
$Z_{j'}\equiv3^{S_{j'}-S_j}Z_j$ modulo $4^{\min(j,j')}$
is equality by the same size bound. Thus $Q=S_j-v$ and
$3^{-v}Z_j$ are fixed. Only two count sums are possible and
$S_{j-1}<Q\le S_j$. The date can vary between continuations.

In either family, fix one candidate pair $(j,S_j)$ and its
determined numerator $Z=Z_j$. Write $d_u=S_j-S_{j-u}$ for
$1\le u\le W$. In I,
$$
 \begin{aligned}
 4^u Z_{j-u}&=Z+3^{b+S_{j-u}}a_u,\\
 x_{j-u}&=a_u/4^u+4^{-u}3^{d_u}x_j,\\
 a_u&\equiv -Z3^{-b-S_j}3^{d_u}\pmod{4^u}.
 \end{aligned}
$$
For $u\ge2$ the error is at most $2^{-H+2\lambda W}<4^{-u}$.
The dyadic term cannot be a half-integer, since $v_2(Z)\le1$.
It must therefore be centered. These terms are precisely family II
with fixed parameter $-Z3^{-b-S_j}$ and reversed counts. At $u=1$
a tie is possible.

In II the corresponding identities are
$$
 \begin{aligned}
 3^{d_u}Z_{j-u}&=Z+4^{j-u}a_u,\\
 x_{j-u}&=a_u/3^{d_u}+3^{-d_u}4^u x_j,\\
 a_u&\equiv-Z4^{u-j}\pmod{3^{d_u}} .
 \end{aligned}
$$
The error is at most $2^{-H+2W}<3^{-2W}/2$, smaller than the
distance to a half-integer for a fraction of denominator $3^{d_u}$.
Here $d_u\ge r_{j-1}>v$. Cancel $3^v$ to obtain family I starting
at $u=1$, with $b=r_{j-1}-v$ and parameter $-(Z/3^v)4^{1-j}$.

In both calculations the error follows the homogeneous reverse
recurrence, so where both successive terms agree with the prescribed
representatives the reverse carry is the negative of the forward one.
Hence on a target the discount $\rho^{B_j-B_{j-s}}$ for any last
$s\le W$ steps, $s\ge1$, is bounded above by $\rho^{-2}$ times
the discount for the fixed reciprocal path of length $s$ in I,
or length $s-1$ in II. For II first expose $r_{j-1}$ and set
the bound to zero if $r_{j-1}\le v$. For $s=1$ the empty path
costs one. Thus a majorant depending only on the terminal counts
has **unrestricted** mean $O_\rho(F(\max(1,s-1)))$ since
$F(1)\ge\rho$. No conditioning on their sum is needed.

## 4. Summing the candidates

Keep the prefix through $t$ fixed and set
$$
 M_{t,j}=\max_{t\le i\le j}|S_i-S_t-2\alpha(i-t)|.
$$
For any candidate $(j,s_*)$ and real $m\ge0$, the conditional
expectation of $\rho^{B_j-B_t}$ restricted to a target there with
$S_j=s_*$ and $M_{t,j}\ge m\sqrt W$ is
$$
 \ll_\rho W^{-1/2}\exp(-c m^2)V(W).                              \tag{5}
$$
For $m\le1$, use the reverse bound on the final $\lfloor W/4\rfloor$
steps. Given those steps, the remaining independent counts realize
the required sum with probability $O(W^{-1/2})$. Discard their
discount.

For $m>1$ divide the stretch of length $j-t$ into three initial
pieces of roughly a quarter each and a final quarter. Split the
last quarter by repeatedly taking the first half rounded down and
splitting the remainder until a singleton remains. Index all pieces
from $a=0$. Their lengths are comparable to $2^{-a}W$. If the
maximum is as large as required, some piece has absolute centered
partial sum at least $c'2^{-a/4}m\sqrt W$, taking $c'$ small by
geometric summation. For each piece this costs
$O(\exp(-c2^{a/2}m^2))$ by the bounded increment maximal bound.
Indeed a centered bounded step has exponential moment at parameter
$s$ at most $\exp(Cs^2)$ by convexity. Stop the corresponding
exponential supermartingale on crossing the threshold, optimize $s$,
and repeat for the other sign.

Reserve a different one of the first three pieces for the point
mass and the terminal portion after both for reversal. For a
deviation in one of the first three use the final quarter for
reversal. For a later deviation the remaining length is comparable
to $2^{-a}W$, unless it is the final singleton. The mean cost
of reversal is $O_\rho(2^{a/4}V(W))$, also bounding one at the
singleton by $V(W)\ge W^{-1/4}\rho$. All three bounds multiply
because the reverse majorant has fixed parameters and the point
mass is uniform given the other increments. Summing over $a$
proves (5).

Use the following nonnegative quantities, allowing $+\infty$,
computed at the start of the stretch.
$$
 q_t=
 \begin{cases}
 v_3(A4^t-Z_t)-b-S_t &\text{in I},\\
 v_2(A3^{S_t}-Z_t)-2t &\text{in II}.
 \end{cases}
$$
If $q_t>4W$, the candidate obtained by continuing without carries
retains the required congruences for the next $2W$ steps, since
the respective modulus exponents increase by at most $4W$.
A first carry in this stretch can only be caused by the candidate
leaving the centered interval. Thus a target requires
$M_{t,j}\ge(L_t-1)/\lambda$ in this case. In every case it requires
$M_{t,j}\ge |s_*-S_t-2\alpha(j-t)|$.

Apply (5) with the larger required threshold divided by $\sqrt W$.
Reserve half the Gaussian exponent for each test. The sum of the
second Gaussian factor over candidate pairs is $O(\sqrt W)$,
since either the date is fixed or there are at most two possible
sums. The conditional expected sum of target weights in the window
is therefore at most
$$
 C_\rho \rho^{B_t}V(W)
 \left(1_{\{q_t\le4W\}}+\exp(-cL_t^2/W)\right).                  \tag{6}
$$

To sum (6), first suppose $q_t\le4W$. With probability bounded
below a carry occurs in the next $CW$ steps. In I, the sum of those
counts exceeds $4W$ with such probability, and in II the binary
modulus grows deterministically. With no carry, the old congruence
would have to extend by that many digits, since the successive
multipliers are units for the relevant prime. Also, whenever
$L_t\le(m+1)\sqrt W$ for integer $m\ge0$, the probability of a
carry in $C(m+1)^2 W$ steps is bounded below. Otherwise the height
would follow the centered walk, which has a fixed positive chance
of dropping below one by the central limit theorem, taking $C$
large.

Thus each such prefix event weighted by $\rho^{B_t}$ has expectation
bounded by a constant times that with the additional restriction of
a carry within its horizon. Charge to the first active date $u>t$.
Each $u$ receives at most $O((m+1)^2)$ charges on this grid, using
$m=0$ for the congruence test. On every charge
$\rho^{B_t}=\rho^{B_u-1}$. The sum of $\rho^{B_u-1}$ over active
$u>W$ is bounded by $\rho^{B_W}/(1-\rho)$. Splitting the height
term into bands $m\sqrt W\le L_t<(m+1)\sqrt W$ costs the summable
weights $O((m+1)^2e^{-cm^2})$. Hence the total expectation in
(6) summed over windows is $O_\rho(V(W)F(W))$. This proves (4).

## 5. The power estimate

On paths with an active date in the last half of $N$ steps,
the discount is at most $\rho$ times that at $\lfloor N/2\rfloor$.
Otherwise sum over the last active date $i$ in the first half,
including zero for I if none occurred. Conditional through $i$,
the required inactive suffix has probability
$O(\min(1,(1+L_i)/\sqrt N))$ by survival. The height at zero in
I is bounded. The total discount summed over active dates is at
most $1/(1-\rho)$. Integrating the height tail with (4) now gives
for large $N$ and a fixed large $H_0$,
$$
 F(N)\le\rho F(\lfloor N/2\rfloor)+
 \frac{C_\rho}{\sqrt N}
 \left(1+\int_{H_0}^{\sqrt N}V(\lfloor H/1000\rfloor)^2\,dH\right).
$$

Choose $\epsilon>0$ small, then $N_0$ with $F(s)\le\epsilon$
for $s\ge N_0$. We prove $F(N)\le2\epsilon N^{-a}$ on this
range for some $0<a<1/8$. Under induction for $W<N$,
$$
 V(W)\le(N_0/W)^{1/4}+2\epsilon W^{-a}.
$$
Twice the sum of squares in the integral bounds the right side
of the recurrence by
$$
 2\epsilon\rho\,3^a N^{-a}
 +O_\rho\big((1+\sqrt{N_0})N^{-1/4}+\epsilon^2 N^{-a}\big)
$$
when $N\ge 3N_0$. The constants are uniform for $a\le1/8$.
Choose $\epsilon$ so the quadratic term costs at most
$\epsilon(1-\rho)N^{-a}/2$, then $N_1\ge3N_0$ so the other
error costs at most that for $N>N_1$. Finally take $a$ so small
that $2\rho\,3^a\le1+\rho$ and $N_1^a\le2$. The latter gives
the initial range through $N_1$, closing the induction.

## 6. Durations and completion

The completion step follows the method of
[rStation 54, §11, (64)–(67)](https://rstation.ai/problems/collatz/papers/54).
The argument is included here.

For $3\nmid h$, (3) at $p=\alpha$ uses family I with $b=1$.
Taking $N=\lfloor n/8\rfloor$ proves the maximum estimate in
(2) with a power saving. Sum over
$|\ell-\lambda n|\le\sqrt n\ln(2n)$, decreasing the saving to
absorb the logarithm. The remaining duration probability is
$O_A(n^{-A})$ for all $A$ by binomial concentration.

For (1) with $r=n$ take $D$ large and $p=n/\ell$, so
$1/2\le p\le3/4$. At $N=\lfloor D/8\rfloor$ the likelihood ratio
of the $2N$ bits at $p$ relative to $\alpha$ has second moment
$$
 \left(1+\frac{(p-\alpha)^2}{\alpha(1-\alpha)}\right)^{2N}=O(1).
$$
Indeed $D(p-\alpha)^2$ is bounded. Cauchy–Schwarz and
$\rho^{2B_N}\le\rho^{B_N}$ bound the expectation on the right
of (3) by $O(\sqrt{F(N)})$. Stirling's formula gives
$P_p(\ell)=\binom{\ell-1}{n-1}p^n(1-p)^{\ell-n}\gg n^{-1/2}$.
Divide (3) by this quantity. This proves the conditional bound,
hence the ordinary bound, after decreasing $c$. Bounded $D$ is
trivial.

At modulus $3^r$ only the first $r$ gaps matter. Given their
sum $\ell'$ these gaps are uniform. Under the conditioning on
$\ell$, the remaining sum has law dominated by a constant
depending on $\kappa$ times its unconditioned law at $p=n/\ell$.
Indeed the maximum mass of the first sum is $O(r^{-1/2})$ by the
binomial formula. Thus $\mathbb E|\ell'-r\ell/n|\ll_\kappa\sqrt n$
by the variance of the remaining sum. The previous bound at
$r,\ell'$ is
$$
 O_\kappa\left(n^{-c}+\left((1+|\ell'-\lambda r|)/n\right)^{2c}\right).
$$
Take $2c<1$ and use Jensen's inequality to get (1) for ternary
moduli.

Put $Q=3^n$, $M=2^a$, $X=U/Q$, and write $kQ/M=t+\beta$ with
$t$ integral and $|\beta|\le1/2$. For $|j|\le n$ the integer
$M(t+j)-kQ$ is nonzero by coprimality and has magnitude at most
$M(n+1)$. For large $n$ its ternary valuation is less than
$n-\kappa n$ for $\kappa=\sigma/(2\lambda)$, and equals that
of $t+j$. Thus the means of $e((t+j)X)$ are all $O_\sigma(R(D))$.
The same holds for $e(jX)$ at $0<|j|\le n$.

For large $D$ set $\delta=D^{-1/2}$ and $K=\lfloor D\rfloor$.
The periodic tent $2(1-\|x\|/(4\delta))_+$ majorizes the indicator
of $\|x\|\le2\delta$. By convolution of interval indicators its
Fourier coefficients are nonnegative with sum two, mean term
$8\delta$, and individual bounds $O(1/(\delta j^2))$ at $j\ne0$.
Hence $\Pr(\|X\|\le2\delta)\ll_\sigma R(D)+D^{-1/2}$.

Multiply $e(\beta x)$ on the unit interval by the piecewise linear
cutoff zero at distance at most $\delta$ from the ends and one at
distance at least $2\delta$. Its periodic extension has bounded
variation and Lipschitz constant $O(1/\delta)$. Convolution with
the Fejér kernel of order $K$ gives a polynomial with sum of
absolute coefficients $O(\ln(2K))$ by integration by parts.
The uniform error is $O(\ln(2K)/(\delta K))$, by integrating
$\|x\|\min(K,1/(K\|x\|^2))$ and using the Lipschitz bound.
Multiply by $e(tX)$ and use the preceding estimates, including
the probability of the cutoff region. This gives the bound on
$e(kU/M)$ in (1), decreasing $c$ once more.
