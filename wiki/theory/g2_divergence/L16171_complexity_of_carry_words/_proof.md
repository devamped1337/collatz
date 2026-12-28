---
name: theory/g2_divergence/L16171_complexity_of_carry_words/_proof
desc: |
  Assign short paths a weight according to phase and growth.
  A single set of odd sites meets all simple nonmechanical paths.
  Rotation floors determine prefixes up to one change, and a common
  rational slope bounds the possibilities on repeated laps.
tags: []
sources: []
created: 2026-12-27T10:45:17Z
updated: 2026-12-27T10:45:17Z
---

# theory/g2_divergence/L16171_complexity_of_carry_words/_proof

***

For [[theory/g2_divergence/L16171_complexity_of_carry_words/_index|L16171]] we
first cover certain lists by a finite set of odd labels. Appendix B bounds the
cost via a separation estimate. The
[[theory/g2_divergence/L16171_complexity_of_carry_words/evidence/_index|finite checks]]
include its rational mesh.

Write $\lg=\log_2$, $\theta=\lg 3$, $\beta=\theta-1$. On positive integers the
shortcut $T$ halves evens and sends odd $x$ to $(3x+1)/2$. Write $x_t=T^t x$.

Let $t_j$ be the successive dates of odd departures and $y_j=x_{t_j}$. For an
integer resolution $r\ge1$ read the increments between odd dates of
$$
 K_r(t)=rt+\lfloor r\lg(x_t/9)\rfloor .
$$
Write $\omega=r\theta$. Call a length-$N$ word mechanical if it is
$(\lfloor u+(j+1)\omega\rfloor-\lfloor u+j\omega\rfloor)_{0\le j<N}$
for some real $u$. Set
$$
 d_N=\min_{1\le q\le N}\|q\omega\|_{\mathbb R/\mathbb Z},\qquad
 L_N=1+\max(0,\lg(1/(Nd_N))).
$$
For all $r,N\ge1$ the following bounds have absolute implied constants.

There is **one set of $O(rN L_N)$ odd integers** meeting the departures of
every nonmechanical word with distinct departure sites. This includes words
starting anywhere on any escape. On mutually disjoint simple odd rays the
combined number of exceptional odd starting positions is $O(rN^2 L_N)$.

Across **all positive integer starts**, allowing mergers and arbitrary
repetitions, there are $O(rN^2 L_N)$ different length-$N$ words. Here
$L_N=O(\log(2rN))$, and for each $r$ it is bounded by an absolute constant
along infinitely many $N$.

Thus at fixed resolution a length-$N$ word admits a description in
$2\lg N+\lg\lg(2N)+O_r(1)$ bits, given $N,r$. This concerns the clock read at
odd dates. It does not encode the intervening halving lengths.

Let $F$ take odd $y$ to its next odd site. The gap is $g=v_2(3y+1)$ and
$F(y)=(3y+1)/2^g$. Odd departures continue indefinitely because a positive
integer cannot be halved forever. Put $c(y)=\lg(1+1/(3y))$. Escape means
tending to infinity. An escape has distinct departure sites.

## 3. A date partition adapted to a short arc

In this section $N,r$ are fixed, $\omega=r\theta$ and $\delta=d_N/2>0$ since
$2^a=3^b$ is impossible for positive integers $a,b$. Use real lifts
$$
 z_i=r\lg(y_i/9)+rt_i,\qquad
 C[i,j)=\sum_{i\le l<j} c(y_l),\qquad
 z_j-z_i=(j-i)\omega+rC[i,j).
$$
The last identity follows by multiplying $2^{g_l}y_{l+1}=3y_l+1$
over $i\le l<j$, with $g_l=t_{l+1}-t_l$. Every interval of odd indices
$[i,j)$ is a list of **departures**, excluding
the terminal site $y_j$. Call it simple when these departures are distinct.
Call it marked if $1\le j-i\le N$ and either
$$
 \begin{array}{ll}
 {\rm (a)} & C[i,j)\ge 1/(rN),\\
 {\rm (b)} & rC[i,j)\ge\delta,\qquad \{z_i\}+rC[i,j)\ge1 .
 \end{array}                                                     \tag{8}
$$
An interval of type (b) crosses a floor boundary when its entire correction is
applied at its initial phase. Its endpoint therefore gives a wrong initial
floor if one subtracts just the rotation.

We will put nonnegative weights $w(x)$ on the positive odd integers, summing
to $O(rN L_N)$, so every marked interval has weight at least one counting
occurrences. The weights are independent of the trajectory.

### 3.1. Local charge and the open right end

Fix a scale $0<D\le1$. For a shortcut site $x$ use
$$
 n_D(x)=\max(0,\lfloor\lg(xD/4)\rfloor).
$$
Call an odd $x$ good at this scale if $4T^{n_D(x)}x>x$. On any stretch of
trajectory the dates $t+n_D(x_t)$ at odd departures increase strictly. Indeed
$t+n_D(x_t)$ is the maximum of $t$ and the monotone shifted clock
$t+\lfloor\lg(x_tD/4)\rfloor$, both of which increase by at least one at an
odd departure.

Consider a list of consecutive odd departures with correction at least $D$.
Start at the first odd and end the shortcut interval just after the last odd
departure, with exclusive right date $b$. Put $Z=\sum 1/x_t$ over these odd
departures. Since $c(x)<1/(3x\ln 2)<1/(2x)$, $Z>2D$. The sum over all shortcut
departures in the interval is at most $2Z$ because each run of evens before
the next odd has reciprocal sum below that next reciprocal. A nongood site
mapped to a date inside the interval has reciprocal at most one quarter of the
reciprocal there. These sites cost at most $Z/2$ by injection. For an assigned
date outside the interval, $n_D(x_t)\ge b-t\ge1$, whence
$$
 \sum_{t:\ t+n_D(x_t)\ge b}\frac1{x_t}
 \le \frac D4 \sum_{t<b}2^{-(b-t)}=\frac D4
$$
where the right sum extends over all integer dates below $b$. In particular
$$
            \sum_{\rm good\ departures} 1/x_t>3D/4 .            \tag{9}
$$
This argument even allows repeated labels as long as each occurrence is
counted.

### 3.2. Counting good sites

At level $n=n_D(x)\ge1$ we have $4\cdot2^n/D\le x<8\cdot2^n/D$. Over $n$ steps
the multiplicative error relative to $3^{J_n}/2^n$ is bounded by
$$
 \prod_{t<n,\ x_t\ {\rm odd}}(1+1/(3x_t))
 \le \exp\big((2^n-1)/(3x)\big)<2 .
$$
Here $x_t\ge x/2^t$ and the exponent is below $1/12$. Thus good sites have
$3^{J_n}/2^n>1/8$. Each binary parity word of length $n$ corresponds to
exactly one residue modulo $2^n$. Shifting the input by $2^n u$ changes the
image at step $n$ by $3^{J_n}u$, where $J_n$ counts odd steps. Induct from the
empty word. At the next bit the two lifts give opposite image parities by
oddness of $3^{J_n}$. The next shortcut divides the difference of images in
the same lift class by two, with an additional factor three on an odd step.
This proves both assertions.

Summing $\sqrt{8\cdot3^{J_n}/2^n}$ over all parity words bounds the
number of eligible words by
$$
             \sqrt8\,2^n\rho_0^n,\qquad
             \rho_0=\frac{1+\sqrt3}{2\sqrt2}<1 .                \tag{10}
$$
Each interval of length at most a constant times $2^n$ contains at most a
constant number of representatives per word.

For type (a) take $D=1/(rN)$ and give every good odd site weight $2/(Dx)$. For
$n\ge1$ the whole level has length $O(2^n/D)$ and each weight is $O(2^{-n})$.
Its mass is $O(\rho_0^n/D)$. At $n=0$ unrestricted small $x$ would introduce a
harmonic loss. Instead use weight $\min(1,2/(Dx))$ **at all levels**. There
are fewer than $8/D$ sites at level zero. Capping does not spoil coverage by
(9), since a single capped site suffices. Total mass is $O(rN)$.

It remains to handle type (b) below the type (a) threshold. Use
$D=2^{-l}/(rN)$ for $l=1,2,\ldots$ while $2D>\delta/r$. This takes $O(L_N)$
scales and covers $\delta/r\le C<1/(rN)$ by $D\le C<2D$. At one such scale
give the same capped weight only to good sites with $x>1/(8D)$ and
$$
 \big\|r\lg(x/9)-k\omega\big\|_{\mathbb R/\mathbb Z}
                    \le 4rD\quad\text{for some }0\le k<N.      \tag{11}
$$
Every departure of the designated interval satisfies the two restrictions.
Indeed $c(x)\ge1/(4x)$ follows by integrating $1/(1+t)$ and using $\ln2<1$.
Also the initial phase is within $2rD$ of an integer by (8), and the
accumulated correction at any departure is below $2rD$ after scaling. Apply
(9) again.

For fixed $k$ in (11), on any octave in $x$ the function $r\lg(x/9)$ crosses
at most $r+2$ relevant integer translates when $4rD<1/2$. Each inverse
interval has length $O(D\,2^n/D)=O(2^n)$ by the derivative $r/(x\ln 2)$. When
$4rD\ge1/2$ partition the whole octave into $O(r)$ pieces of length $O(2^n)$
instead. Level zero with the lower restriction is covered by at most six
octaves. Therefore all sites allowed on level $n$ lie in $O(rN)$ intervals of
length $O(2^n)$. By (10) their weight is $O(rN\rho_0^n)$ for $n\ge1$, and
$O(rN)$ at zero by direct counting. Summing over levels and then scales,
including type (a), proves the assertion about $w$. The choice of $n_D$ makes
the width of these short intervals comparable to a whole parity modulus. Using
a full-height lookahead in (11) would lose this feature.

### 3.3. From weights to an actual set

In a graph with one successor per vertex, any family of finite simple directed
paths with weight at least one per path admits a set hitting them all of size
at most $3\sum_x w(x)$, provided the total weight is finite. We give the
argument for countable graphs.

Cut one outgoing edge of each directed cycle. A simple path travels through at
most one cut because once on a cycle it stays there and traversing the same
cut twice would repeat a departure. Its vertex list thus splits into at most
two uncut lists. It suffices to hit every uncut list of weight at least $1/2$.
On the uncut graph assign to $x$ the interval
$$
 [a_x,a_x+w(x)),\qquad a_x=\text{sum of weights strictly after }x
$$
along the remaining path to a sink or to infinity. This is finite and such
intervals abut in reverse order along each list. Select vertices whose
intervals meet $h+\tfrac12\mathbb Z$, where $h$ ranges uniformly over
$[0,1/2)$. An uncut list of weight at least $1/2$ contains a grid point in the
union of its abutting half-open intervals, so every required list is hit for
every shift. Each vertex is selected with probability at most $2w(x)$ by
measuring the interval modulo $1/2$. The expected count is at most $2\sum w$
by adding first over finite subsets and then taking increasing limits. In
particular a choice with at most $3\sum w$ exists, with the empty case
immediate. This proof tolerates arbitrary branching upstream. It also applies
when a terminal successor repeats a listed departure, because the terminal
point was excluded.

Apply this lemma on the odd graph of $F$ to the simple marked lists. Denote
the resulting set by $H$. Then
$$
                     |H|=O(rN L_N).                              \tag{12}
$$

## 4. Decoding the carry words

### 4.1. Before the first hit

Suppose a simple list $[0,k)$ of length $k\le N$ avoids $H$. No sublist is
marked. Given the final odd label $y_k$, the fractional part $v=\{z_k\}$ is
known. Predict the earlier floors relative to $\lfloor z_k\rfloor$ by
$$
                         \lfloor v-l\omega\rfloor,\qquad
                         1\le l\le k .                           \tag{13}
$$
The actual values have $rC[k-l,k)$ subtracted inside the floor. If this
subtraction changes the floor, $\{z_{k-l}\}+rC[k-l,k)\ge1$, so by (8) the
subtraction must be below $\delta$. Thus only an $l$ with
$\{v-l\omega\}<\delta$ can change, by exactly one downward. Among
$0\le l\le k$ these fractions are separated on the circle by at least
$2\delta$. There is at most one such index. In case of a change lower $v$ by
slightly more than the exceptional fraction and less than $\delta$. This
alters just the required floor, leaving the terminal floor unchanged. Hence
the word is mechanical, by reading the resulting rotation forwards. For fixed
terminal label it has at most two possibilities. For variable terminal phase
the mechanical words number at most $k+1$ since the forward intercept is
partitioned by the $k$ nonzero thresholds modulo one, with the value at a jump
belonging to the interval to its right.

It follows that every nonmechanical simple list meets $H$. Each site of $H$
belongs to at most $N$ such windows on a union of mutually disjoint simple
rays. Thus the combined number of exceptional positions is at most $N|H|$.
More generally the hitting statement applies to any family of disjoint finite
departure lists, even ones with a common future after their ends.

For arbitrary length-$N$ words which hit $H$, record the first hit index
$k<N$, the site and one of the two choices in (13). The prefix must be simple
since a previous repetition would prevent a new site from being reached. The
site determines every subsequent symbol by determinism. These words number at
most $2N|H|$. For $k=0$ there is just the empty prefix.

### 4.2. A window containing a repetition but no hit

Assume $N\ge2$ since one departure is simple. Let $k$ be the entry into the
cycle, and let $p$ be its least odd period. A full lap lies among the
departures. Write $S$ for its shortcut length and $a=rS$. The simple lap
avoids $H$, whence
$$
            0<a-p\omega=rC[k,k+p)<1/N .                         \tag{14}
$$
All possible fractions $a/p$ in (14) are identical for this $r,N$. Indeed for
two denominators $p,p'\le N$ both fractions lie strictly above $\omega$ with
respective errors below $1/(Np),1/(Np')$. Their difference is strictly less
than $1/(pp')$, impossible for distinct fractions. Write the common fraction
as $A/B$ in lowest terms.

Let $v=\{z_k\}$. Along the cycle, at distance $l$ from entry, the lifted phase
relative to $\lfloor z_k\rfloor$ differs from $v+lA/B$ by less than $1/N$. On
one lap the error is the difference of two numbers between zero and
$rC[k,k+p)$, and thereafter it repeats. Furthermore the integer floors advance
by exactly $A$ every $B$ steps. To see this, every length-$B$ cyclic list is
simple and avoids $H$, because all its vertices occur on the observed lap. It
is mechanical by Section 4.1. Its floor advance is at most
$\lceil B\omega\rceil=A$ by (14). Tiling a lap beginning at any phase by $p/B$
such lists forces equality in each by the total advance $a$.

For fixed entry index $k$, partition $0\le v<1$ by all jumps of (13), all
thresholds $\{v-l\omega\}=\delta$ for $1\le l\le k$, and all jumps and
distance-$1/N$ boundaries of $v+lA/B$ modulo one for $0\le l<B$. Include
endpoints as individual cells if needed. There are $O(N)$ cells. On each, the
prefix has at most two choices by (13). The cycle floors for the first $B$
residues are determined up to at most three uncertain residues, because the
$B$ fractional parts are spaced by $1/B\ge1/N$ and only distance at most $1/N$
from an integer matters. Each such floor has at most three choices and all
later floors follow by the $B$-step equality. This gives $O(N)$ words per $k$,
hence $O(N^2)$ including all entry dates. Together with simple lists and first
hits this proves the count $O(rN^2 L_N)$. Bounding arbitrary laps by treating
repeated labels as distinct vertices would not justify this step.

### 4.3. Sizes of the separation factor and the code

Appendix B proves $\|h\theta\|\gg h^{-62}$ for every integer $h\ge1$, giving
$L_N=O(\log(2rN))$. There are arbitrarily large denominators $q$ where
$\|q\omega\|$ is a new strict minimum. Indeed among the first $m+1$ multiples
modulo one two occupy the same one of $m$ equal cells, and irrationality rules
out zero distance. For $N=q-1$ let $p$ attain $d_N$. The rationals given by
the nearest integers to $p\omega,q\omega$ divided by $p,q$ differ, since equal
ratios would give larger error at $q$. Their cross determinant gives
$1\le qd_N+p\|q\omega\|<2qd_N$. This bounds $L_N$ absolutely on that
subsequence.

For an effective description, enumerate odd starts in increasing order and
number the length-$N$ words in order of first appearance. Each is computed
with integer comparisons because $\lfloor r\lg(y/9)\rfloor$ is the binary
exponent of $y^r/9^r$. A decoder given a valid index stops when that word
first occurs. The binary length of the index, given $N,r$ and the boundaries
of the message, is at most the claimed bit budget. No running time bound or
termination on invalid indices is required. The description is for the
increments alone.

One consequence for a simultaneous family of disjoint escaping rays is worth
recording. At each odd site $x$ let $m(x)$ be the first nonmechanical length,
infinite if absent. All longer words at that site still fail since prefixes of
mechanical words are mechanical. At fixed $r$ the number with $m(x)\le N$ is
$O_r(N^2\log(2N))$. Therefore for every $\epsilon>0$
$$
 \sum_{x:\ m(x)<\infty}\frac{1}{m(x)^2(\lg(2m(x)))^{2+\epsilon}}
 <\infty .
$$
Indeed the bin $2^{j-1}<m\le2^j$ costs $O_r((1+j)^{-1-\epsilon})$. For all
starts together, (12) handles mergers without counting shared sites
repeatedly.

## Appendix B. An elementary separation estimate

Write $\mathcal L(n)=\operatorname{lcm}(1,\ldots,n)$. Then
$\mathcal L(n)\le4^n$. Indeed $\mathcal L(n)$ divides
$\mathcal L(\lceil n/2\rceil)\binom n{\lfloor n/2\rfloor}$. Each prime power
above $\lceil n/2\rceil$ through $n$ contributes at least one factor of its
prime to the binomial by counting multiples in factorials, and there is at
most one such power per prime. For even $n$ bound the binomial by $2^n$, for
odd $n$ by $2^{n-1}$ using the two equal middle terms. Induct from 1.

For integers $1\le h\le a\le2h$, write $\Lambda=a\ln2-h\ln3\ne0$. Use
$$
 f(t)=\frac{(t-2)^{30}(t-3)^{47}(t-4)^{32}(5t-12)^{12}(11t-24)^2}{t^{61}} .
$$
It is the product of $t-7+12/t$, $t^2-7t+16-12/t$, $5-12/t$, $11-24/t$ to
respective powers $32,15,12,2$ by expansion. For odd $m\ge1$ choose $g=f^m$ or
$tf^m$. Both belong to $\mathbb Z[t,12/t]$ and hence are integral combinations
of $1,t^j,(12/t)^j$ with $1\le j\le62m+1$. For constant coefficient $c_g$ put
$$
 I_g=(a-2h)\int_2^3 g(t)\frac{dt}{t}+(a-h)\int_3^4 g(t)\frac{dt}{t}.
$$
The number $\mathcal L(62m+1)(I_g-c_g\Lambda)$ is integral. The constant
integrates to the stated logarithms and the other integrals are differences of
integer powers divided by $j$ because $2,3,4$ divide 12.

The sign of $g$ in the two interval interiors away from its isolated zeros is
that of $t-3$. Thus $I_g>0$. The degree-$123m$ numerator of $f^m$ has strictly
alternating coefficients with positive leading coefficient, by its linear
factors. Its coefficients at $61m,61m-1$ are respectively positive and
negative. Choose $g$ with $-c_g\Lambda>0$. The integer is then at least one.

Put $D=144\cdot10^{37}$, $u=14/5$, and let $C$ be the expression for $f(u)$
with all numerator subtractions changed to additions. Evaluating the absolute
coefficient polynomial gives $|c_g|\le u C^m$. The integer mesh proves
$|f(t)|<1/D$ on $[2,4]$ by 20,000 cells $[j/b,(j+1)/b]$, $b=10000$. For each
linear factor use the larger absolute endpoint value and for the denominator
use the left endpoint, clearing powers of $b$. Hence $I_g<2hD^{-m}$ by
$t\le4$, $\ln(3/2)<1/2$ and the sum $h$ of the absolute coefficients. The log
bound follows by integrating $1/t$.

Set $\rho=4^{62}/D<1$. A rational comparison gives $4^{62} C\rho^{62}<1$. Take
the least positive odd $m$ with $8h\rho^m\le1/2$. Then
$\mathcal L(62m+1)I_g<1/2$ and $\rho^{-m}\le16h\rho^{-2}$ by minimality,
including $m=1$. Thus
$$
 |\Lambda|\ge(8u)^{-1}(4^{62}C)^{-m}
        \ge(8u)^{-1}\rho^{62m}\gg h^{-62}.
$$
Take $a$ nearest to $h\theta$ and divide by $\ln2$ to conclude.

## Finite comparisons

For all 4,096 odd starts through 8,191, resolutions $1,2,5$, and lengths
$1,2,3,5,8,13,21$, the finite checks test mechanical membership by the spread
of prefix floor advances minus $i\omega$, including zero. A common intercept
exists exactly when this spread is less than one, by intersecting the
half-open intervals for the intercept. In exponential coordinates this is a
maximum-to-minimum ratio below two. All 9,746 nonmechanical cases have a
suffix meeting (8b), as predicted by the floor argument. The count includes
repeated sites and multiple lengths.

The first 24 odd departures from each odd start below 4,096 at scales $2^{-l}$
for $0\le l\le12$ give 26,624 date-injection and overhang checks. In 21,447
cases the reciprocal sum is at least $2D$ and the good-site weight is checked
against $3D/4$.
