---
name: theory/g2_divergence/L16170_excess_over_all_components/_proof
desc: |
  The positive edge differences of a sum over moving windows
  control the cost of every escaping component and nontrivial lap.
  An integer sieve gives explicit budgets. A centered walk estimate
  supplies the tail at the entropy exponent.
tags: []
sources: []
created: 2026-12-27T10:45:17Z
updated: 2026-12-27T10:45:17Z
---

# theory/g2_divergence/L16170_excess_over_all_components/_proof

***

For [[theory/g2_divergence/L16170_excess_over_all_components/_index|L16170]]
we bound the positive part of an edge difference. This counts shared futures
once. Appendix A gives the finite certificate, with the
[[theory/g2_divergence/L16170_excess_over_all_components/evidence/_index|finite checks]]
for its inequalities and counts.

Write $\lg=\log_2$, $\theta=\lg 3$, $\beta=\theta-1$. On positive integers the
shortcut $T$ halves evens and sends odd $x$ to $(3x+1)/2$. Write $x_t=T^t x$.
Every orbit either repeats and is eventually periodic, or visits each integer
at most once and tends to infinity. Call the second case escape. Futures which
meet, allowing different dates, form a component. This is an equivalence
relation by determinism. All members of a component have the same alternative.

Put $c(x)=\lg(1+1/(3x))$. For an escaping component $B$ put
$$
 H_s(B)=\sup_{x\in B}\sum_{t\ge0:\ x_t\ {\rm odd}} c(x_t)^s .
$$
Let $P$ be the odd sites on all primitive cycles other than the one through 1,
counted once. Then
$$
 \sum_B H_s(B)+\sum_{y\in P}c(y)^s < b_s,\qquad
 b_1=0.385966377024633,\quad b_{51/52}=0.995353122642496.       \tag{1}
$$
In (1) take $s=1$ or $s=51/52$. The first sum runs over all
escaping components. There is no restriction on
the first site in the supremum. In fact (7) below sums the positive parts
over all escaping units, including all merging branches, within these same
budgets. A unit here means prime to three. The finite version includes signed
endpoint terms for excursions. Appendix C gives a further positive-variation
bound at the binary entropy of $1/\theta$, between $0.94995552$ and
$0.94995553$, with a tail estimate at every height.

For comparison,
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
gives a smaller aggregate at $s=1$. Our estimates use a separate
potential for the local positive part and apply also to fractional powers.

## 1. Exact clocks and changes of weight

For $r\ge1$ integral put $K_r(t)=rt+\lfloor r\lg(x_t/9)\rfloor$. Let
$t_j$ be the successive odd departure dates, $y_j=x_{t_j}$, and
$\omega=r\theta$.

We use the exact shortcut rule on positive integers. For a proposed edge
$x\to z$ let $e$ be its input parity. Define
$$
 R(x,z)=\frac{2z}{3^e x+e},\qquad
 A(x,z)=\lg\max(R(x,z),R(x,z)^{-1}).
$$
This has a clock interpretation. Shift the floor in $K_1$ by adding
$v\in[0,1)$ to its argument. The mean of $\lfloor w+v\rfloor$ is $w$ by
splitting at $1-\{w\}$. The mean increment on this edge is $\lg(2z/x)$, so its
discrepancy from $e(\theta+c(x))$ is $\lg R$. Taking the absolute value **per
edge** prevents cancellation. On integers zero discrepancy everywhere
characterizes $T$. On an odd-to-odd edge with a declared gap $g$ and terminal
odd $y$, the corresponding ratio is $2^g y/(3x+1)$ if the intervening halvings
are exact. Integrality follows neither from the clock nor from the ratio
alone.

An even step leaves every $K_r$ unchanged. On odd $x$, $K_1$ advances by one
plus the indicator that
$$
 \{\lg(x/9)\}+\lg((3+1/x)/2)\ge1 .
$$
This holds even at 1 since the added logarithm is then 1. For
$n=\lfloor\lg(x/9)\rfloor\ge0$ the indicator is exactly $[x\ge12\cdot2^n]$, by
comparing $3x+1$ to $36\cdot2^n$. On odd $x$ the increment at resolution $r$
lies between $\lfloor r\theta\rfloor$ and $2r$. With $J_t$ odd departures
before $t$ and $C_t$ their sum of $c$, multiplication gives
$$
 \lg(x_t/x)=\theta J_t-t+C_t,\qquad
 K_r(t)=\lfloor r\lg(x/9)+r\theta J_t+r C_t\rfloor .           \tag{4}
$$
Thus on the odd clock the real lift advances by $\omega+rc(y_j)$. A gap
$g_j=t_{j+1}-t_j$ consumes $g_j$ shortcut steps regardless of the carry. There
are always further odd dates since indefinite halving of a positive integer is
impossible.

Here are two exact tilts used to interpret the bounds. A binary word of $n$
shortcut parities occurs on exactly one residue modulo $2^n$. For
representative $b$ its translate by $2^n u$ has image after $n$ steps shifted
by $3^{J_n}u$. Indeed the two lifts at the next bit have opposite image
parities because the slope is odd. Applying the next step proves the new slope
and the induction from length zero, allowing zero as input. Give the bits
independent success probability $3^a/(1+3^a)$ instead of $1/2$. The ratio of
the new probability of the **reversed** word to the fair probability of the
word is
$$
       \left(\frac{2^{1+a}}{1+3^a}\right)^n
       2^{a(\lg(x_n/x)-C_n)}.
$$
This ratio has fair mean one, also on the leaves of any complete finite prefix
tree when evaluated at leaf length. Indeed reversal does not change a product
weight, and child weights sum to the parent weight. The normalization factor
is essential. This is a law on words. It supplies no random inverse dynamics
for integer orbits.

There is a second exact reading. If $F$ sends an odd integer to the next odd,
a path from $y_0$ to $y_k$ has product
$$
 \prod_{j<k}3\,2^{-g_j}=(y_k/y_0)2^{-\sum_{j<k}c(y_j)}.
$$
Hence the product of the homogeneous slopes relative to the actual endpoint
ratio loses exactly the factor given by the accumulated correction. On an
escape (1) keeps this factor above $2^{-0.386}$ on **every** subpath. On a
repeated lap it tends to zero. The proofs below use the deterministic product
and the word tilt only where the residue count is justified.

## 2. Local differences and the initial credit

Use $M=9\cdot2^{30}$. Appendix A proves descent to 1 below $M$, so an escaping
path or a nontrivial lap stays above $M$ (also $T(M)<M$). The image of an odd
input is a unit and halving preserves units. Every cycle has an odd site and
consists entirely of units.

For $s=1,51/52$ let $a(x)=x^{-s}$ and $f(x)=(3\ln 2)^{-s}a(x)$. Then
$c(x)^s<f(x)$. Use
$$
 A_0=4760,\qquad (k,W_k)=(0,780),(8,108),(16,108),(24,132),(30,192).
$$
Put $\lambda_{1,k}=1$ and in this order take
$10^5\lambda_{51/52,k}=(103540,107553,107553,107138,106369)$.
Write $q_1=2999$, $q_{51/52}=2907$. For a high site set
$n(x)=\lfloor\lg(x/9)\rfloor$ and
$$
 P_s(x)=\frac1{q_s}\sum_k W_k\lambda_{s,k}
 \left(\frac{f(x)}{2^s-1}+\sum_{0\le t<n(x)-k} f(T^t x)\right).
$$
This function includes the weight at time zero twice for a nonempty window,
once with a separate coefficient. Define the signed quantity
$$
 V_s(x)={\bf1}_{x\ {\rm odd}} f(x)+P_s(x)-P_s(Tx).               \tag{5}
$$
Use (5) at sites with $x,Tx\ge M$. We will sum its positive part on the
smaller set $\mathcal U$ of units $x\ge M$ with $T^t x\ge M$ for
$0\le t\le n(x)+1$.

**Finite local budget.** In these definitions,
$$
                   \sum_{x\in\mathcal U}[V_s(x)]_+<b_s .        \tag{6}
$$
Here and below $[w]_+=\max(w,0)$. This finite-lookahead claim does not assume
escape or periodicity of any candidate.

To prove it let $B_k(x)$ be the inner window sum in $P_s$. Translating its
left end by one removes $f(x)$, and translating the right end adds the dates
of $[K_1(t)-k,K_1(t+1)-k)$ in absolute time along a trajectory. This last
interval is empty at even steps and contains one or two dates at odd steps.
The formula also holds for an empty initial window by subtraction of partial
sums. At even $x$ in the domain of (5), $n(x)\ge31$, so each initial window is
nonempty and $V_s=0$ because $f(Tx)=2^s f(x)$. At an odd step the coefficient
of $f(x)$ in $P_s(x)-P_s(Tx)$, before the right endpoint charges and for each
weight $W_k\lambda_{s,k}/q_s$, is at most
$$
 K_s^*=1+\frac{1-(2/(3+1/M))^s}{2^s-1}.
$$
Appendix A checks $q_s+K_s^*\sum_k W_k\lambda_{s,k}<A_0$ and
$\lambda_{s,k}\ge(A_0/W_k)^{1-s}$. If $v>0$ then
$W_k\lambda_{s,k}v^s\ge\min(A_0,W_kv)$ by splitting at $A_0/W_k$. Thus with
$d=[x\ge12\cdot2^n]$, $v_t=x/T^t x$,
$$
 [V_s(x)]_+\le\frac{f(x)}{q_s} E(x),\qquad
 E(x)=\left[A_0-\sum_k W_k(v_{n-k}+d v_{n+1-k})\right]_+ .
$$
One capped term already makes the right side zero if the cap is reached.
Appendix A bounds this sum of majorants, completing (6).

**Variation over all starts.** On escaping units define
$$
 U_s(x)=P_s(x)+\sum_{t\ge0:\ T^t x\ {\rm odd}} f(T^t x).
$$
We claim finiteness and
$$
 \sum_{x\ {\rm escaping\ unit}}[U_s(x)-U_s(Tx)]_+
       +\sum_{x\in P} f(x)<b_s .                               \tag{7}
$$

First $P_s(x)$ is uniformly bounded on the high domain. For $t<n$ one has
$T^t x\ge x/2^t\ge 9\cdot2^{n-t}$, so each window is bounded by a geometric
sum. On an escaping ray these windows tend to zero. For any fixed number of
final terms use the fact that all sufficiently late sites exceed any
prescribed height, and for the earlier terms use the uniform geometric tail.
Summing (5) through a finite prefix of an escaping unit ray now bounds its
accumulated $f$ by (6) plus the terminal potential. Taking the limit proves
convergence and $U_s(x)\to0$ along that ray. Differences in (7) equal (5). On
a lap the potentials cancel, so the sum of positive parts dominates the sum of
$f$ on odd sites. All these sites are disjoint from the escaping units. This
proves (7).

For instance the first sum in (7) integrates over $h>0$ the number of escaping
unit edges with $U_s(x)>h\ge U_s(Tx)$. Each edge contributes the length of its
interval of levels, first on finite subsets and then by increasing limits. For
a finite unit excursion with departure sites in $\mathcal U$, the exact signed
sum is the accumulated odd $f$ plus initial $P_s$ minus terminal $P_s$.
Consequently the same budget applies to positive parts of these segment totals
for any collection with nonnegative weights whose total usage of each
departure is at most one, counting repeated uses with multiplicity.
Replace each signed summand by its positive part before collecting by
site. This covers record climbs too, with
their actual endpoint terms. There is no estimate here summing infinitely many
copies of a common future.

To deduce (1) we must still pay for possible nonunits. Within each component
its total positive variation dominates $U_s(y)$ for any unit $y$ by
telescoping to infinity. An arbitrary start has at most one odd nonunit $z$,
after initial halvings. Its next odd $y$ is a unit and
$y/z\le(3+1/M)/2<1.501$. At $y$, on every step the ratio of successive $f$ is
at least $666/1000$. Also $1/(2^s-1)\ge1$, $\lambda_{s,k}\ge1$ and
$q_s\le2999$. Hence
$$
 \frac{P_s(y)}{f(y)}\ge
 \frac1{2999}\sum_k W_k\left(1+\sum_{i=0}^{29-k}(666/1000)^i\right)
 >\frac{4661}{2999}>1.501 .
$$
The sum for $k=30$ is empty. Thus $P_s(y)$ pays even for $f(z)$, since
$(y/z)^s<1.501$. Taking the supremum separately within each component and then
summing proves (1). This is why the sign and the size of the open boundary
matter.

On a primitive lap of $p$ odd departures and $S$ shortcuts, (4) gives
$\eta=S-p\theta=\sum c(x)>0$. For nontrivial laps (1) implies
$S=\lceil p\theta\rceil$. Also $\eta^s\le\sum c(x)^s$ by dividing by the sum
and using $v^s\ge v$ on $[0,1]$. The joint budget retains the cycle
conclusions even with all the escape terms present.

## Appendix A. Integer certification of the local budget

The sieve and histogram bound a sum over all locally admissible units. They do
not require periodicity.

### A.1. Finite descent

Use strong induction below $M=9\cdot2^{30}$. The case 1 is known, even inputs
decrease, and the verifier follows every odd $3\le x<2^{16}$ until strictly
below itself with a guard of 1000 iterations after the first step.
For larger odd starts two
smaller-predecessor tests suffice to remove four classes modulo nine. If
$3\mid2x-1$, the odd $(2x-1)/3$ maps to $x$. If $9\mid8x-5$, the odd
$(8x-5)/9$ maps successively to $(4x-1)/3$, $2x$, $x$. The first image is odd
since $4x-1$ is odd. Both predecessors are positive and smaller. The remaining
classes are $0,1,3,6,7$.

Let $B_0=2^{16}$. For $1\le t\le36$ the program checks
$$
       3^j<2^t\quad\Longrightarrow\quad
       (3B_0+1)^j<2^t B_0^j,\qquad 0\le j\le t .
$$
If the start has not yet dropped, the odd multiplier is at most $(3+1/B_0)/2$,
so a prefix with $3^{J_t}<2^t$ ensures a drop through $t$. Equality is
impossible. For surviving prefixes the following indexing enumerates every
start still required.

Take $k=21,h=15,B=2^h,U=M/2^k=4608$. By the lifting argument of Section 1
generate triples $(a,b,v)=(3^{J_k},b,T^k b)$ for $0\le b<2^k$ by adjoining one
high bit at a time, retaining $3^{J_t}>2^t$ at every prefix. There are 46,611.
For $x=b+2^k u$, $0\le u<U$, translate
$$
 f_0=va^{-1}\bmod B,\quad y=(v-af_0)/B,\quad
 m=u+f_0,\quad l=b-2^k f_0 .
$$
The inverse exists since $a$ is odd. Then $x=l+2^k m$, $T^k x=By+am$. For
$am=Bq+z$ with $0\le z<B$ the suffix table stores $r=3^{J_h(z)}$, $s'=T^h z$
and the flag that $a3^{J_i(z)}>2^{k+i}$ for every $1\le i\le h$. Thus
$T^{36}x=s'+r(q+y)$.

For each $a$ tabulate flagged $0\le m<B+U$ in all buckets $l\bmod9$ permitting
$l+2^km$ in the remaining classes. Binary searches in the proper bucket select
precisely $f_0\le m<f_0+U$. This is a translation of the original $u$ interval
even when $l$ or $y$ is negative. Of 41,224,502 selected rows, 41,224,231 are
at least $B_0$. Each of the latter drops by time 36 or is iterated from that
image in exact 14-step blocks until a block endpoint is smaller than the
start. The block table uses the same lifting identity. Exhausting the
128-block guard would abort the run. No upper cutoff on intermediate heights
is imposed. This proves the induction.

### A.2. Arithmetic and the target sum

For natural logarithms the code uses
$$
 0<\ln\frac{1+z}{1-z}
   -2\sum_{j=1,3,\ldots,79}z^j/j
 \le \frac{2z^{81}}{81(1-z^2)},\qquad 0<z<1 ,
$$
by integrating the geometric expansion of $2/(1-z^2)$. At $z=1/3,1/2$ this
encloses $\ln2,\ln3$. In particular $0.693147<\ln2<1$. For $s=1$ use
$K_1^*<4/3+1/M$. For $s=51/52$ the power tests give $2^s>1.97351$ and
$(2/(3+1/M))^s>0.67188$, hence $K_s^*<1.3371$. Direct substitution gives the
two charge inequalities in Section 2, with $\lambda^{52}W_k\ge A_0$ in the
fractional case. The initial credit in Section 2 follows from a rational
geometric sum.

Put $\gamma_1=1,\gamma_{51/52}=1013419/10^6\ge2^{1/52}$. In octave
$9\cdot2^n\le x<18\cdot2^n$, $3\ln2\cdot x<2^{n+6}$. Thus
$$
 \frac{f(x)}{q_s}\le
 \frac{10^6\gamma_s^{n+6}}{2079441\,q_s x}.
$$
For $30\le n\le600$ we compute $D_n$ satisfying
$$
             \sum_{x\in\mathcal U\ {\rm odd\ in\ octave}\ n}
             E(x)/x\le\frac{D_n}{10^{10}2^n}.                  \tag{16}
$$
Write $L=40000000$. The power test $(1+1/(3M))^{601}<1+1/L$ gives
$$
 v_t\ge \frac{L2^t}{(L+1)3^{J_t}},\qquad
 v_t\le x/M,\qquad 0\le t\le n+1 ,
$$
using precisely the local floor in the definition of $\mathcal U$. Lower
rounding of any subtracted cost is safe.

### A.3. Prefix counts

Split the octave into $[b_d2^n,(b_d+u_d)2^n)$ for $(b_0,u_0)=(9,3)$,
$(b_1,u_1)=(12,6)$. Put $H=7$, $e=n-H$. For $n\le124$ take an upper height
parameter $B'=b_d+u_d i/8$. A prefix of length $t$ with $j$ odd steps is
eligible only if
$$
             9L2^t\le B'(L+1)3^j2^{n-30}.                      \tag{17}
$$
At each $0\le t\le e$ discard failures and add the following to its integer
cost,
$$
     \left\lfloor\frac{(W_{n-t}+d W_{n-t+1})L2^t}
                          {(L+1)3^j}\right\rfloor ,
$$
with unlisted $W$ zero. Start at $(j,\text{cost})=(0,0)$ of multiplicity one,
discard costs $\ge A_0$, and if $t<e$ branch to the next parity with initial
bit forced to one. Equal states are added. All charges with $k>0$ occur here
because their smallest shift is eight. Only the shift zero needs the suffix.

For $30\le n<39$ take $i=1,\ldots,8$ in order and difference the final
histograms from their predecessors, beginning at zero. Eligibility is nested
and the cost for any given word is unchanged. In the difference for $i$ the
starting height must be at least $(b_d+u_d(i-1)/8)2^n$ by the previous
exclusion or the base interval. Denote $i-1$ by $a$. For $39\le n\le124$ use
$i=8$ only, $a=0$. For $125\le n\le600$ ignore (17) and all prefix costs, use
$a=0$ and multiplicity $\binom{e-1}{j-1}$ at cost zero.

### A.4. Suffix and reciprocal weights

A prefix fixes one residue $z$ modulo $2^e$, $0\le z<2^e$. Set $m=2^{H+d}$.
All its possible labels in this interval are $b_d2^n+z+l2^e$, $0\le l<3m$. One
class $b$ of $l$ modulo three is excluded by the unit condition. Also
$8l\ge3ma$ is necessary because the lower cutoff is at a whole block boundary.
The $m$ residues $l\bmod m$ biject with suffixes of length $H+d$ by the odd
slope after the prefix. For fixed missing class $b$ and residue $0\le r<m$ use
the upper weight
$$
 P_b(r)=\sum_{\substack{l=r,r+m,r+2m\\ l\not\equiv b\bmod3,\ 8l\ge3ma}}
      \left\lceil\frac{10^{10}2^H}{b_d2^H+l}\right\rceil
$$
for the sum of $10^{10}2^n/x$. This drops $z$ from the denominator. Let $G(k)$
be the maximum over the three missing classes of the sum of the largest $k$
weights, with $G(0)=0$.

For $j'$ ones in the next $H$ bits, and extra bit $w$ if $d=1$ (otherwise
$w=0$), put
$$
 h'=3^{H-j'}(3^d+2d\,3^{1-w}),\qquad
 v'=\left\lfloor\frac{h'W_0 L2^n}{(L+1)3^{j+H+d}}\right\rfloor .
$$
This bounds the cost from $W_0(v_n+d v_{n+1})$ below. Sort types by increasing
$h'$, with multiplicities $\binom H{j'}$. For ranks $k+1$ through $k'$ in a
type and prefix cost $v$, add
$$
        (G(k')-G(k))[A_0-v-v']_+
$$
times the prefix multiplicity to $D_n$, summing over both $d$ and all the
indicated differences. This upper bound needs no independence between weight
and suffix. Rewards are nonincreasing by rank. Express their weighted sum as
successive differences of rewards times cumulative weights with a final reward
zero. Each cumulative weight is bounded by $G$ even when the missing class
realizing the maximum changes. This proves (16).

For $n\le124$ the verifier implements cost histograms as digits of radix
$X=2^{178}$. Adding a cost shifts by whole digits, reduced modulo $X^{A_0}$.
For fixed $d$ there are at most $2^{n-H-1}$ prefixes, each with total suffix
weight checked below $2^{40}$. Since $A_0 2^{40}<2^{54}$, all intermediate
retained digits, final mass and retained first cost moment are below $X-1$.
Nested subtraction requires no borrows. From the final polynomial
$\sum_v a_v X^v$ reduced modulo $(X-1)^2$, division by $X-1$ gives quotient
$\sum v a_v$ and remainder $\sum a_v$ by binomial expansion. The desired sum
is $A_0$ times mass minus moment. Direct digit extraction checks this at
$n=30,39,124$. The later binomial rows require no packing.

### A.5. Remaining scales

For $n\ge601$ a positive $E$ requires $2^n/(3+1/M)^{J_n}\le v_n<A_0/W_0<9$.
Take $a=61/125$. The number of such words is bounded by
$$
 9^a 2^n\left(\frac{1+(3+1/M)^a}{2^{1+a}}\right)^n
$$
by summing $(9(3+1/M)^{J_n}/2^n)^a$ over all words. Here $9^a<3$,
$2^a>1.40249925$ and $(3+1/M)^a<1.70936644$ by integer powers. The
parenthesized factor is below $\rho=965907/10^6$. There are six unit
representatives per word in nine consecutive complete blocks of length $2^n$.
Thus the left side of (16) is below $2A_0\rho^n$.

In units of $10^{-15}$ round up separately each finite octave and once for the
remaining tail, using $R_s=\gamma_s\rho<1$,
$$
 \frac{10^{21}\gamma_s^{n+6}D_n}{2079441\,q_s\,10^{10}2^n},
 \qquad
 \frac{2A_0\,10^{21}\gamma_s^6R_s^{601}}
      {2079441\,q_s(1-R_s)}.
$$

| $s$ | 30 through 124 | 125 through 600 | Remaining tail | Total |
|---|---:|---:|---:|---:|
| $1$ | 371904474957408 | 14061862514897 | 39552328 | 385966377024633 |
| $51/52$ | 866400885245436 | 128737262768963 | 214974628097 | 995353122642496 |

The tail bound has uniform strict slack, for example from $9^a<3$. This gives
(6) strictly even on the infinite union.

The same logarithm bounds enclose $S/p$ on any nontrivial lap strictly between
$176251/111202$ and $125743/79335$, by (4) and
$\theta<S/p<(\ln3+1/(3M))/\ln2$. The bounding columns have determinant of
absolute value one. Inverting the matrix makes $(S,p)$ a positive integral
combination of them, proving $p\ge190537$ and $S\ge301994$. The additional
entropy test locates the minimum of $(1+3^a)/2^{1+a}$ over real $a$. Its log
derivative is $\ln(3)3^a/(1+3^a)-\ln2$, strictly increasing with zero at
$3^a=\kappa/(1-\kappa)$ for $\kappa=1/\theta$. Substitution gives $2^{h-1}$
with $h=-\kappa\lg\kappa-(1-\kappa)\lg(1-\kappa)$. The logarithm bounds above
yield $0.63092975<\kappa<0.63092976$ and $0.94995552<h<0.94995553$ since the
entropy derivative is $\lg((1-\kappa)/\kappa)<0$.

## Appendix C. Positive variation at the entropy exponent

Let $h$ now denote the entropy from Appendix A. For $h\le s\le1$, $Y\ge2$, put
$$
 g(x)=x^{-s}\min(1,(x/Y)^{1/4}),\qquad n(x)=\lfloor\lg x\rfloor .
$$
Use $a_j=g(T^j x)$, $B_l(x)=\sum_{0\le j<l} a_j$ (zero for $l\le0$). On
**every escaping site**, including nonunits, use
$$
 Q(x)=8a_0+\sum_{k\ge0}\frac{B_k(x)+B_{n(x)-k}(x)}{(1+k)^2},
 \qquad U(x)=Q(x)+\sum_{j\ge0:\ T^j x\ {\rm odd}}a_j .
$$
Then
$$
 \sum_{x\ {\rm escaping}} [U(x)-U(Tx)]_+
 +\sum_{x\in P}g(x)
 \ll \sum_{n\ge0}\frac{2^{(h-s)n}}{(1+n)^{3/2}}
                 \min(1,(2^{n+1}/Y)^{1/4}).                    \tag{18}
$$
The left side dominates the sum over escaping components of the supremum of
the odd $g$-sum from any start in each. For $Y=2^l$, $l\ge1$, the bound is
$O_s(2^{(h-s)l}l^{-3/2})$ when $s>h$ and $O(l^{-1/2})$ when $s=h$. Taking
$Y=2$ gives $\sum_B H_h(B)+\sum_{x\in P}c(x)^h<\infty$.

**Boundary and charge.** On an escaping trajectory
$B_k\le\sum_{i=1}^k i^{-2/3}\le3k^{1/3}$ by distinctness. Thus the
fixed-length part of $Q$ converges and vanishes along the ray by finite
truncation. The variable windows are uniformly bounded and vanish by the
geometric estimate in Section 2, using $x\ge2^n$ and $g(x)\le x^{-2/3}$. For
$x'\ge x$, $g(x')/g(x)$ lies between $(x'/x)^{-1}$ and $(x'/x)^{-2/3}$ by the
two decay exponents. At even $x$, $a_1/a_0\ge 2^{2/3}>3/2$. The difference
along an edge for $B_k$ is $a_0-a_k$ and for $B_{n-k}$ it is at most $a_0$.
Since $\sum_{k\ge0}(1+k)^{-2}\le2$ by integral comparison, $Q(x)-Q(Tx)\le0$ at
even $x$. At odd $x$, $n(Tx)\ge n(x)$. For $k\le n$ the variable difference is
at most $a_0-a_{n-k}$, even when $k=n$. Thus at odd sites the positive part of
$a_0+Q(x)-Q(Tx)$ is at most
$$
       E_x=\left[13a_0-\sum_{k=0}^n
                   \frac{a_k+a_{n-k}}{(1+k)^2}\right]_+ .
$$
On a cycle truncate the series in $Q$ at a common index at least the maximum
$n$ on that lap. All these inequalities still hold and no divergent series is
subtracted. Once $\sum E_x$ over all odd integers is bounded, telescoping
finite escaping prefixes proves convergence in $U$, then (18) by disjointness
and $U\to0$ along each ray.

**Walk restriction.** Write $W_t=\theta J_t-t$, $m_t=\min(t,n-t)$. For
$t\le n$ the multiplicative correction is below 2 by $T^j x\ge x/2^j$, since
the logarithm of the multiplicative correction in base $e$ is at most
$(2^n-1)/(3x)<1/3$. If $E_x>0$, then $a_t/a_0<13(1+m_t)^2$. When $T^t x\le x$
the ratio is at least $(x/T^t x)^{1/2}$. Consequently
$2^{-W_t}\le2\max(1,x/T^t x)\le338(1+m_t)^4$, so
$$
                  W_t\ge-9-4\lg(1+m_t).                        \tag{19}
$$
Give the parity bits independent probability $\kappa=1/\theta$ of one. The
walk has mean-zero increments of absolute value at most one with variance
$\theta-1>1/2$. For it or its negative $V$, and $b\ge0,m\ge1$, we need
$$
 \Pr(V_i\ge-b-4\lg(1+i)\ \text{for }1\le i\le m)
                      \ll (b+1)m^{-1/2}.                       \tag{20}
$$

First stop at time $m$, at a strict lower crossing of $-b$, or at an upper hit
of $\sqrt m$, whichever comes first. For this bounded time $T_*$ the stopped
sum has mean zero and second moment $(\theta-1)\mathbb E T_*$. Expand the
increments times indicators of reaching their steps. Each indicator depends
only on earlier bits, so cross terms vanish and the diagonal terms give the
formula. For $b\le\sqrt m$ the two parts of the stopped value have equal
expectation at most $b+1$, with maxima at most $\sqrt m+1$. Thus
$\mathbb E T_*\ll\sqrt m(b+1)$. Survival implies an upper hit or $T_*=m$, of
respective probabilities at most $(b+1)/\sqrt m$ and $\mathbb E T_*/m$. This
proves the constant-boundary estimate, trivially also for larger $b$.

Now stop with the logarithmic lower boundary in (20). Reaching date $2^l$ for
$l\ge1$ requires survival through $2^l-1$ above $-b-4l$. By the constant case
its probability is $O((b+1+l)2^{-l/2})$. Summing over $l$ gives
$\mathbb E\lg(1+T_*)\ll b+1$. Thus the expected negative part is still
$O(b+1)$ by overshoot at most one. Its maximum is $O(\sqrt m)$ when
$b\le\sqrt m$, since $\ln(1+m)\le\sqrt m$ by integrating
$1/(1+t)\le1/(2\sqrt t)$. The same second moment and upper hit argument proves
(20).

The maximum point mass of a sum of $m$ tilted bits is $O(m^{-1/2})$. Generate
each bit as a fair bit with probability $p_0=2(1-\kappa)$ and otherwise a
forced one. For $2j$ fair bits the central mass
$\prod_{i=1}^j(1-1/(2i))\le(j+1)^{-1/2}$ by logarithms and integral
comparison, and an extra bit cannot increase the maximum. Given $F$ fair bits
use $\sqrt{2/(F+1)}$, then Cauchy-Schwarz and
$\mathbb E[1/(F+1)]\le1/((m+1)p_0)$ obtained by integrating $(1-p_0+p_0t)^m$
from zero to one.

For $n\ge3$ take $m=\lfloor n/3\rfloor$. Bin $W_n$ in $[-9+l,-8+l)$ for
$l\ge0$. Condition (19) forces (20) on the first $m$ steps with $b=9$, and on
the last $m$ read backwards with reversed sign, $W_{n-i}-W_n$, with $b=l+1$.
Indeed $W_n<-8+l$ and $W_{n-i}\ge-9-4\lg(1+i)$ on the last block. These
necessary events use disjoint sets of bits. Given these pieces, the middle sum
must place the endpoint in a unit interval, costing $O(n^{-1/2})$ because its
spacing is $\theta>1$. The combined probability is $O((l+2)n^{-3/2})$. For
$\tau=\log_3(\kappa/(1-\kappa))>0$, a word has probability $2^{-hn+\tau W_n}$
by multiplication. Dividing by the minimum in each bin and summing
$(l+2)2^{-\tau l}$ shows that (19) allows $O(2^{hn}(1+n)^{-3/2})$ words,
enlarging the constant for small $n$. Each occurs once on $[2^n,2^{n+1})$. Use
$E_x\le13g(x)$ to obtain (18). Above $l$ in the dyadic bound sum by geometric
decay or integral comparison. Below $l$ use backward geometric decay with
exponent $1/4-(s-h)>0$, splitting at $l/2$ to retain the polynomial factor
near $l$.

At $s=1$ this bounds the number of odd visits in $[Y,2Y)$ on disjoint escaping
rays together with the nontrivial laps by $O(Y^h/(\lg Y)^{3/2})$. Sum octaves
below $Y$ by the same geometric split. Group even visits with their next odd
sites by assigning $2^k y$ to its next odd site $y$, summing the bounds at
$Y/2^k$ for $k\le(\lg Y)/2$ and using the weaker $O((Y/2^k)^h)$ for larger
$k$. Writing $H_t=\max_{0\le j\le t}T^j x$ gives
$t+1\ll H_t^h/(\lg H_t)^{3/2}$ on escape, giving
$H_t\gg (t+1)^{1/h}(\lg(t+2))^{3/(2h)}$. Here distinctness gives $H_t\ge t+1$.
