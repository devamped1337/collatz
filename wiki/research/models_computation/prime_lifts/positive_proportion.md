---
name: research/models_computation/prime_lifts/positive_proportion
desc: |
  Select well-separated odd counts on a least miss.
  Count a prime at one successful height and control
  repetitions. Keep the visitor offsets through finite nesting.
tags: []
sources: []
created: 2026-12-26T08:33:27Z
updated: 2026-12-26T08:33:27Z
---

# research/models_computation/prime_lifts/positive_proportion

***

This is the argument for
[[research/models_computation/prime_lifts/_index|Report 1 on prime lifts]], using (D) and
the finite-place rational Subspace Theorem. Take
$X=2^B$ and $X<n\le2X$. Use the notation of the report and
write
$$
             d=d(P(v)),\qquad d_1=d(P(1)),\qquad \tau=d d_1.
$$
By [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]],
$d\gg1/m$, $d_1\gg1$. The two sets are disjoint.
All constants here may depend on the fixed parameters
of the prime input. The thresholds for $B$ may depend on
$m$ and the fixed depth $r$.

## 1. Selecting the heights

The exact identity for integers $t\ge0$ and $a\ge0$ is
$$
          T^t(2^t n+a)=3^{J_t(a)}n+T^t a .                      \tag{1}
$$
For $a=0$ set $T0=0$. It follows by induction since the
first $t$ parity bits agree. The first $t+1$ sites are
at least $n$ and hence exceed the fixed visit targets.
For $a<2^t$ the intercept satisfies
$0\le T^t a<2\cdot3^{J_t(a)}$ by (1) and the word formula
$T^t a=3^{J_t(a)}2^{-t}a+U_t$ with
$0\le U_t\le (3^{J_t(a)}-1)/2$, obtained by dropping
divisions in the offset recurrence.

Every site on $m$ is at least $m$. Also $m\ge 7$ by direct
iteration through six. The product of the step ratios gives
$$
             1\le T^k m/m\le2^{-k}(3+1/m)^{J_k(m)},
                     \qquad J_k(m)>0.60k\quad(k>0).
$$
Indeed $(3+1/7)^3<2^5$.

Fix $\kappa=10^{-6}$ and $K=\lfloor\kappa B\rfloor$.
For the last height take every third integer
$0.53K\le j\le0.57K$. Use the first date reaching count
$j$ on $m$, rounded up to an even integer $k_j$. These
dates are distinct, in $[\kappa B/2,\kappa B]$ for large
$B$, and
$$
       j\le J_{k_j}(m)\le j+1,\qquad k_{j'}-k_j\ge j'-j-1
                              \quad(j'>j).
$$
The upper endpoint follows since the count already exceeds
$0.57K$ at $K-2$.

For nesting write $n_0=n$, $N_0=b_0=0$. Before the final
choice take even heights at levels $1\le i<r$ with
$$
 K R^{i-r}\le k_i\le 2K R^{i-r},\qquad
 N_i=N_{i-1}+k_i,\qquad b_i=2^{k_i}b_{i-1}+m,\qquad
 n_i=2^{N_i}n+b_i .
$$
Here $R$ is a sufficiently large fixed constant chosen for
$m,r$. Write $N=N_{r-1}\le2K/(R-1)$. Each tested offset
on a parent is $2^{t}n+a'$ with $t=N_{i-1}+k_i$ and
$a'=2^{k_i}b_{i-1}+a$ for $1\le a\le m+1$. Likewise
use $k_j$ for the final alternatives. Every $a'<2^t$
for large $B$, since $b_{i-1}/2^{N_{i-1}}$ is a fixed
finite sum of $m2^{-N_h}$, $1\le h<i$.

## 2. Keeping all offsets

For $a\ne m$ among the original offsets and all large even
$k$ write $J_k(a)=k/2+d_a$, $T^k a=c_a\in\{1,2\}$ with
fixed $d_a,c_a$. Set $d_*=\min_a d_a$. After $k$ steps
these visitor rows on a parent $n_{i-1}$ are
$$
     3^{d_a-d_*}w+c_a,\qquad w=3^{k/2+d_*}n_{i-1}.
$$
Use $a=1$ as the test for these rows. Under either ordinary
integers or any of the weights in the
[[research/models_computation/prime_lifts/sparse_words|word estimate]], at the first level
all these rows agree after another $h=\lfloor(\log_2 B)/2\rfloor$
steps except with probability $o_m(1)$. Indeed compare to
a row attaining $d_*$ by
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
on the low $h$ bits, since the slope in $n$ is odd.

At later levels $n_{i-1}\equiv m\bmod2^h$ for all $n$.
As $k$ runs over the even integers in each interval of
length proportional to $B$, the residues of
$3^{k/2+d_*}m$ have bounded density relative to uniform
residues modulo $2^h$. Indeed $m$ is odd and the order
of three is $2^{h-2}$ for $h\ge3$, by repeated squaring
from $3^2=1+8$. The interval contains many full periods.
The failure of agreement in site and adjusted count depends
only on these residues by (1). L14135 thus excludes only
$o_m(B)$ even choices, for fixed $r,R$. Choose good
intermediate heights and remove the bad final alternatives
if $r>1$. This gives agreement for **every** quotient at
each later level. The comparison occurs before any possible
visit to the targets. The final list still has length
$L\asymp K$ with absolute bounds.

Write $E$ for $n\in P(v)$ and success at the chosen earlier
levels. For $r=1$ one may also omit $n\in P(v)$, making
$E$ certain. Set $\sigma=d\tau^{r-1}$, or one in this
last case. Write $A_j$ for success at final choice $k_j$.
For a level with previous length $N'$ the exponent in
(1) for offset $m$ lies in
$[J_k(m),J_k(m)+N']$, and for offset one in
$[k/2,k/2+N']$. This follows by first copying $k$ steps
and counting at most $N'$ further odd departures. These
ranges are separated by linear gaps within a level and
between levels since $N'/k=O(1/R)$. They have linear gaps
from zero as well. Across two final alternatives the two
lists have a linear gap by the choice of $j$, and the
two exponents within either list differ by $\gg B^{3/4}$
when
$$
                  |j-j'|\ge 4N+B^{3/4}.                        \tag{2}
$$
Consequently the [[research/models_computation/prime_lifts/separated_visits|joint visit law]]
applies to the rows needed for
$$
 \mathbb P(E)=\sigma+o(1),\quad
 \mathbb P(E A_j)=\sigma\tau+o(1),\quad
 \mathbb P(E A_j A_{j'})=\sigma\tau^2+o(1)\quad\text{under (2)}. \tag{3}
$$
Juxtaposition of events denotes intersection. These
estimates are uniform over the choices at fixed $m,r,R$
and include the weights above. The pairs excluded by
(2) have fraction $O(1/R)+o(1)$. For ordinary integers
we get
$$
          \mathbb E {\bf1}_E
         \left(L^{-1}\sum_j{\bf1}_{A_j}-\tau\right)^2
                                     \ll 1/R+o(1).             \tag{4}
$$

## 3. One prime requirement

Let $p_j=2^{k_j}n_{r-1}+m=2^t n+b$, $t=N+k_j$,
$0<b<2^t$ odd. In the event $E A_j$ every tested start
has the form $2^s n+a$ with $s\le t$ and $0\le a<2^s$.
The key reduction is
$$
             2^{t-s}(2^s n+a)=p_j+(2^{t-s}a-b).                 \tag{5}
$$
The extra $t-s$ halvings avoid both fixed targets. Thus
each visit test is a mark of a fixed translate of $p_j$.
Use its first entrance into $[1,v]$ including nonentrance.
The entrance site determines every later visit, including
any visit to one or $v$.

Apply [[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402]]
at scale $Y=2^t X$ and class $b\bmod2^t$. Here
$t\le 2\kappa B<(\log_2 Y)/100000$, every shift in (5)
has absolute value below $2^t$, the number of shifts is
fixed, and $v\le Y^{1/4800}$ eventually. Replacing the
octave in $p_j$ by $(Y,2Y]$ costs at most one point at
each end in this class. The estimate (D) gives
$(2+o(1))X/\ln Y$ primes in the class by removing the
$O(\sqrt Y\ln^2 Y)$ contribution of higher powers and
dividing by $\ln Y+O(1)$. Thus the relative comparison
of L15402 and (3) give
$$
 \mathbb E Z\asymp\sigma\tau,\qquad
 Z={\bf1}_E\sum_j{\bf1}_{A_j}{\bf1}_{p_j\ {\rm prime}},
$$
where expectation is over ordinary integer $n$.

## 4. Two prime requirements

For two distinct heights $k,l$ on the final list set
$$
            D=m(2^{|k-l|}-1),\qquad
            S(D)=\prod_{p\mid D,\ p>2}(1-1/p)^{-1}.
$$
Their prime forms have one common root at odd primes
dividing $D$ and otherwise two distinct roots. Indeed
the inner substitution $n_{r-1}=2^N n+b_{r-1}$ is
invertible modulo each odd prime. Let $h(p)$ be this
number of roots divided by $p$ and $g(p)=h(p)/(1-h(p))$.
Extend both multiplicatively on odd squarefree integers.

Set $U=X^{1/8}$. On odd squarefree indices through $U$
put
$$
     G=\sum_a g(a),\qquad y_a=\mu(a)g(a)/G,\qquad
      \lambda_b=h(b)^{-1}\sum_{b\mid a}\mu(a/b)y_a,
$$
with $\mu$ the Möbius function and zero weights off this
range. Inversion gives $\lambda_1=1$ and
$\sum_{a\mid b}\lambda_b h(b)=y_a$ with summation over
$b$. Thus by $1/h((b,b'))=\sum_{a\mid(b,b')}1/g(a)$,
$$
             \sum_{b,b'}\lambda_b\lambda_{b'}h([b,b'])
                     =\sum_a y_a^2/g(a)=1/G .
$$
Use the weight $G(\sum_{b\mid p_jp_{j'}}\lambda_b)^2$.
Its model mass in (1) of the word estimate equals one by
this identity. Its coefficients satisfy the required bound.
Indeed $G\le\prod_{2<p\le U}(1-h(p))^{-1}=X^{o(1)}$,
$|\lambda_b|\le g(b)/h(b)=X^{o(1)}$, and for each modulus
$q=[b,b']\le X^{1/4}$ there are at most the square of its
divisor count many pairs and at most $2^{\omega(q)}$ root
classes, with $\omega$ counting distinct primes.

For the lower bound use the product over $2<p\le U^{1/10}$.
Under the probability proportional to this expansion, primes
are included independently with probabilities $h(p)$.
The expected log of their product is at most
$2\sum_{p\le U^{1/10}}(\ln p)/p<(\ln U)/2$ for large $U$ by
[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_proof|the elementary estimates in L15466]].
At least half the mass lies below $U$. Each factor with
two roots is at least $(1-1/p)^{-2}$, so
$G\gg B^2/S(D)$. On two primes the weight is exactly
$G$. Thus for pairs satisfying (2) the probability of
$E A_j A_{j'}$ and both primes is at most
$$
                 O(S(D)/B^2)(\sigma\tau^2+o(1))
$$
by (3). For other pairs use $O(S(D)/B^2)$.

For $a=1,2$ one has
$$
                \sum_{i\le K} S(2^i-1)^a\ll K .
$$
Expand into nonnegative squarefree divisor terms with
prime coefficient $(1-1/p)^{-a}-1$. An odd divisor
$b$ occurs only at multiples of the order of two modulo
$b$, taking order one at $b=1$. For orders through $u$
all primes divide $\prod_{i\le u}(2^i-1)$ of log
$O(u^2)$. The sum of coefficients there is
$O((\ln(2u))^a)$ by the Euler product, splitting at
$(u+1)^3$ and bounding the larger primes by this log
bound. In dyadic order ranges the additional reciprocal
order factor from counting multiples gives a convergent
sum.

Each positive difference of heights occurs at most $2K$
times. Use $S(D)\le S(m)S(2^{|k-l|}-1)$, the first divisor
estimate for the pairs in (2) and Cauchy–Schwarz with the
second for the other pairs. Including the diagonal gives
$$
       \mathbb E Z^2\ll \sigma\tau+\sigma\tau^2 S(m)
                               +O_m(R^{-1/2})+o(1).
$$
Choose $R$ sufficiently large for fixed $m,r$ and then
$B$ sufficiently large. Cauchy–Schwarz gives
$$
      \Pr(Z>0)\gg \frac{\sigma\tau}{1+\tau S(m)}
                                \gg \sigma/m
$$
since $\tau\gg1/m$ and $S(m)\le m$. With $R$ also large
enough for (4), at most half this lower bound is lost
on requiring $L\tau/2$ successful heights. This gives
the reported counts since $d\gg1/m$ and $d_1\gg1$.
Only the final level uses a prime requirement.
