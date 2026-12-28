---
name: theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_proof
desc: |
  Sieve the local model on exact gcd atoms. Recover the final
  gap with two profile refinements, impose the two small primes,
  and sum the duration rows. Failed multiplier tests cost only
  a subexponential number of actual starts.
tags: []
sources: []
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_proof

***

For [[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_index|L15509]] start in the experiment
of [[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]] at fixed $r,m$ and $z=0$.
Write $P$ and $P_*$ for those row laws. We use the prime
estimates in [[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_proof|Section 5 of its proof]].

## 1. Grouped inclusion and exclusion

For the moment retain the progressions and prescribed bits.
At $5\le p\le Z$ call the prime active if $p\mid xyL$, with
the corresponding test on $X_p,Y_p,L_p$ in the model. Given
the carries $C_p$ and the word, the activations are independent
with probabilities at most $3/p$ by the slope argument of
L15508. Group the primes by
$$
             Z^{2^{-j-1}}<p\le Z^{2^{-j}},\qquad j\ge0 .
$$
The probability sum in each group is bounded by an absolute
constant by the reciprocal prime sum. Its probability of no
activation is bounded below by a positive constant, since each
probability is at most $3/5$. The argument below works just as
well with an arbitrary subset removed, with data already fixed
at disjoint primes, and with a fixed bound $b/p$ for any fixed
$b$ if each probability is bounded away from one.

Let $s\ge1$ be integral and set $k_j=2(s+j)$. Bound the indicator
$I_j$ of a blank group above and below by its inclusion-exclusion
polynomials $U_j,V_j$ truncated at degrees $k_j,k_j-1$
respectively. Indeed on $t>0$ activations the sum through
degree $k$ is $(-1)^k\binom{t-1}k$ and on zero it is one.
In particular $U_j\ge0$. Telescoping against $\prod I_j$ gives
$$
 \prod_jU_j-\sum_j(U_j-V_j)\prod_{i\ne j}U_i
           \ \le\ \prod_j I_j\ \le\ \prod_jU_j .                 \tag{3}
$$
Use only nonempty groups. The conditional expectation of
$U_j-V_j$ is bounded by $C^{k_j}/k_j!$ by expanding the elementary
symmetric function and using the group probability sum. Divide
by the lower bound on the group blank probability. For a larger
constant $C$ the resulting ratios sum to at most
$\Delta_s=\sum_{j\ge0}C^{k_j}/k_j!\to0$. Independence across
groups bounds the upper mean divided by the true mean by
$e^{\Delta_s}$ and the gap divided by the true mean by
$e^{\Delta_s}\Delta_s$. Both estimates persist on integrating
with any restriction on the carries and the profile.

Each product in (3) expands into tests $\mathcal A(q)$ for
squarefree $q$ with
$$
            \log q\le\sum_j k_j2^{-j}\log Z=4(s+1)\log Z.
$$
A given $q$ occurs at most once in each product. There are
$O(1+\log\log(2Z))$ products. Choose $s$ so this modulus bound
is within the level of L15508. Then the two bounds transfer
with errors $O_F(m^{-F})$ summed in absolute value over profile
and gcd atoms for every $F>0$. Here $\log Z=O(m)$, so the
number of products costs only a logarithm.

## 2. Sifting the displacement on exact atoms

To require $p\nmid xy(y-x)$ for every $5\le p\le Z$ first
retain just the gcd atoms with no prime factor in that range.
On these atoms the no-activation event is exactly the desired
test. For the additional restriction $G=1$ keep only that atom.
Write $\mathcal B'$ for either version.

Before tilting, $X_p,Y_p$ are independent uniform residues,
since the change from $X_p,C_p$ has unit determinant at $p$.
Their residues must be nonzero and distinct. At $p\mid D$
this already forces $C_p$ to be a unit since
$2^m(Y_p-X_p)=DX_p+C_p$. Hence the two model probabilities,
independent of the profile, are
$$
 V(Z)=\prod_{5\le p\le Z}(1-1/p)(1-2/p),\qquad
 V(Z)\prod_{\substack{p\mid D\\p>Z}}(1-1/p)
$$
respectively. The deficit of the last product from one is at
most $(\log D)/(Z\log Z)=o(1)$ for $Z\ge m^2$.
The exact constant follows from
$$
 V(Z)=\left(\prod_{5\le p\le Z}(1-1/p)\right)^3
              \prod_{5\le p\le Z}\left(1-\frac1{(p-1)^2}\right)
       \sim \frac{27 e^{-3\gamma_{\rm E}}}{(\log Z)^3}
                   \frac43 C_2.                                 \tag{4}
$$
The factors $27$ and $4/3$ restore the omitted primes in the
two products.

For $Z\ge m^2$ with $\log Z=o(m)$ take
$s=\lfloor\sqrt{m/\log Z}\rfloor$, so all terms fit and
$\Delta_s\to0$. On each atom the absolute error is bounded
by the model gap plus the two absolute transfer errors. Summing
and using $V(Z)\gg m^{-3}$ gives
$$
 \sum_\pi\left|P(\Pi=\pi,\mathcal B')-P_\Omega(\pi)V(Z)\right|
                 =o(V(Z)).                                      \tag{5}
$$
For some $c_4>0$ and $m^2\le Z\le e^{c_4m}$, instead take a
fixed $s$ large enough to keep the relative gap below $1/2$,
then $c_4$ small enough to fit the level. On any union of
profiles the mass is bounded above and below by constant
multiples of the corresponding model mass, up to additive
$O_F(m^{-F})$. No division by individual profile masses occurs.

## 3. Restoring two and three

Now take consecutive odd starts, $K=\ell=0$. Denote this row
event with odd endpoint by $E_0$. Every qualifying word begins
with $11$ for $m\ge2$ because $\theta<2$, hence $x\equiv3\bmod4$.
The difference $(y-x)/2$ is odd precisely for $y\equiv1\bmod4$,
specified by a zero at time $m+1$. If $j$ is the final odd
departure before time $m$, then
$$
                        y\equiv2^{-(m-j)}\pmod3.
$$
Thus $x,y,(y-x)/2$ all avoid three precisely for $x\equiv-y\bmod3$.

To read $j$ for arbitrary permitted profiles, split the paired
interval at a predetermined cut near its midpoint, moving by at
most one so no pair crosses. Both pieces have length $\gg m$.
The profile identifies the final nonzero singleton or pair.
If it lies in the first piece, leave only the second piece's
pairs intact and reveal all remaining bits. Otherwise leave
only the first piece's pairs intact. These are two fixed
refinements applied separately on the two profile events.
Each determines the original profile and, on its assigned
event, $j$. Apply (5) or the fixed-$s$ bounds to each and
project back. This works even with all original pairs near
the end. It uses the joint law of the exposed bits.

Split the starts by their class $a\bmod3$. Each unit class
has $M/3+O(1)$ members. Within it use $K=1,\ell=1$ with
the additional zero bit and retain the event $y\equiv-a\bmod3$
from the refinement. Decrease the original $\eta$ to allow
both fixed refinements and the subdivision of the starts. In
particular, by L15508 (1) with and without the extra bit, each
unit class with the extra bit, before imposing the condition
on $y\bmod3$, has mass $1/6+O_F(m^{-F})$ relative to $E_0$.
On the common model word space exactly one of the two unit
classes matches the computed $y\bmod3$. Projecting cannot
increase the sum of absolute errors. Consequently in the
subexponential range
$$
 \sum_\pi\left|\Pr_i(\Pi=\pi,\mathcal R'\mid E_0)
            -\tfrac16 P_\Omega(\pi)V(Z)\right|=o(V(Z)),           \tag{6}
$$
while $\Pr_i(\mathcal R'\mid E_0)\asymp V(Z)$ throughout the
fixed-$s$ range. These proportions are asymptotic statements
about intervals of starts.

## 4. Actual non-descent

Write $n_j$ for the sum of the first $j$ accelerated valuations,
$n_0=0$. The multiplier inequalities are
$$
                    n_j<\theta j\qquad(1\le j\le r).             \tag{7}
$$
They are equivalent to $\Omega_{r,m}$ at the actual duration
$m=n_r$. The tightest prefix test with $j$ odd departures is
at the end of that gap. Every multiplier in (7) is strictly
greater than one, so every positive realization satisfies
$x_j>x$ for $1\le j\le r$.

Conversely, on $\mathcal N_r$ a failed inequality gives
$$
 0<\lceil\theta j\rceil-\theta j\le n_j-\theta j
 \le\sum_{i<j}\log_2(1+1/(3x_i))\le\frac{r}{3x\log 2}.
$$
Here the middle inequality follows by multiplying the accelerated
ratios and using $x_j\ge x$. For every $\xi>0$ the left side
is $\gg_\xi e^{-\xi j}$. Indeed put $X=2^{\lceil\theta j\rceil}$
and $Y=3^j$. Coordinate forms at two and three and the forms
$X-Y,Y$ at infinity have product $(X-Y)/X$. If this were below
$e^{-\xi j}$ infinitely often, the rational Subspace Theorem
would put infinitely many of these pairs on one line, because
$X\le2\cdot3^j$. The ratios $X/Y$ are distinct by unique
factorization. Use $1-2^{-t}\le t\log 2$ for $t\ge0$ to obtain
the claimed gap. Thus at most $e^{o(r)}$ positive starts in all
can pass $\mathcal N_r$ while failing (7), including any with
$y=x$.

## 5. Summing the durations

Each word with an odd endpoint fixes one class of odd starts
modulo $2^{m+1}$ by parity lifting. It occurs at most $M2^{-m}+1$
times. The durations of actual words with odd endpoints are
disjoint for a fixed $r$. Let $S$ be as in L15508 with $S(1)=0$,
and $f(u)=S(u)-u\log 2$. The binomial upper bound and L15508's
rotation lower bound at $m=\lfloor\theta r\rfloor$ give
$$
 w_{r,m}\le e^{rf(m/r)},\qquad
 W_r\gg r^{-3/2}e^{rf(\theta)} .
$$
Here $f'(u)=\log(u/(2(u-1)))\ge f'(\theta)>0$ on $(1,\theta]$.

Choose $1<u_0<\theta$ and take the common row constants for
$[u_0,\theta]$, allowing the reductions in Section 3. Choose
$\epsilon>0$ with
$$
 \epsilon\theta<\eta,\qquad
 \epsilon\log3<\min(f(\theta)-f(u_0),S(\theta)).
$$
Below $u_0 r$ the entire reference sum is
$O(r e^{rf(u_0)})$, and the actual proportion from these
rows is at most this times $1+3^r/M$. Both are exponentially
small relative to $W_r$. The exceptional starts of Section 4
are negligible even relative to $MW_r/r^3$, since
$$
             MW_r\gg r^{-3/2}e^{(S(\theta)-\epsilon\log3)r}.
$$
On the remaining rows the size hypothesis of L15508 holds.
Its mass comparison therefore yields
$\Pr(\mathcal N_r)=W_r(1+O_F(r^{-F}))$ for each $F>0$.
Also the conditional probability that (7) fails or
$\theta r-m>(\log r)^2$ is $O_F(r^{-F})$ by the derivative
bound and summing $O(r)$ rows.

For $Z\ge4r^2$, $\log Z=o(r)$, use (6) on these rows with the
same $Z$, since $m^2\le4r^2$. The errors are uniform and are
averaged with the weights $w_{r,m}/W_r$. Equation (4) gives
(1) of the card. As $V(Z)\gg r^{-3}$, discarded rows and the
exceptional starts remain negligible after conditioning. Divide
(6) by the resulting sifted mass to get the joint duration and
profile law. Without sifting use L15508 at $q=1$ instead.
For $Z=e^{cr}$ with $0<c\le c_4$ the fixed-$s$ bounds apply
for large $r$ since $r\le m$. They give (2) of the card and
the exponential count by the displayed lower bound on $MW_r$.

Finally $U(v)\le 2v$ for $v\ge1$ odd, so $y\le2^r x$. Under the
upper height hypothesis the three logarithms on the sifted event
are at most $(C_0+\log2)r$. Dividing by $cr$ bounds the numbers
of prime factors with multiplicity.
