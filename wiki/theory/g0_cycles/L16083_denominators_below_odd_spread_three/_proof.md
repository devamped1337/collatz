---
name: theory/g0_cycles/L16083_denominators_below_odd_spread_three/_proof
desc: |
  A count of gaps gives a small logarithmic error.
  Four sums on different ranks then give a restriction
  on binary words. A signed fourth moment handles the
  words at a common rank.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16083_denominators_below_odd_spread_three/_proof

***

We prove [L16083](_index.md) by contradiction using
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
with its stated inputs. Write $\log=\log_2$ and set
$$
 \theta=\log 3,\quad p=\theta-1,\quad \beta=1/20000,\quad
 \xi=A^{-\beta},\quad S_0=3-\xi,\quad w=\log S_0.
$$
Suppose $A\to\infty$, $X\le S_0M$, and $b\le A^{8/5}$.

## 1. Height and a first count

A nonzero cycle must visit an odd numerator. Its sign
$\sigma$ is constant since nonnegative sites remain
nonnegative and zero is fixed. The denominator can only
decrease by divisibility, so is constant and prime to
six. Write the absolute odd sites as $x_i=y_i/b$, where
the $K$ numerators $y_i$ are distinct positive odd
integers. With $e_i\ge1$ the shortcut gaps between these
sites, we have
$$
 2^{e_i}y_{i+1}=3y_i+\sigma b,\qquad
 A=\sum_i e_i,\qquad
 \Delta=A\ln2-K\ln3=\sum_i\ln(1+\sigma/(3x_i)).                 \tag{1}
$$
For $\sigma=-1$, $3M-1\ge2M$, so $M\ge1$. Thus in either
case $|\Delta|\ll K/M$. Put
$g=\gcd(A,K)$, $Q=K/g$, $a_0=A/g$. The input gives
$|\Delta|/g>2^{-53}Q^{-79/19}$, hence
$$
 X\ll Q^{98/19}.                                                \tag{2}
$$
Also $A/K\le\log(3+b)$ by (1), since $x_i\ge1/b$.
Consequently $K\gg A/\log A$, $A=K^{1+o(1)}$, and
$bX$ is polynomially bounded in $K$.

Take $t=\lceil\log_3(bX+1)\rceil=O(\log K)$.
Each word of $t$ gaps determines the final numerator
modulo $3^t$ by (1), hence exactly. There are $K$ words
on the lap. A word of any length with total gap $E$
also determines the first numerator modulo $2^E$ by
the same identity.

Cover $[M,X]$ by $O(A^\beta)$ intervals of logarithmic
width $\eta=\xi/100$. For either sign the possible words
of length $l$ from a single interval form a tree with
at most two children per node, when read in the following
direction. On the positive side read forward. At fixed
previous gaps the logarithmic width does not increase,
since $x\mapsto(3x+1)/2^e$ decreases ratios. The next
powers of two thus lie in a range of ratio at most
$2^\eta S_0<4$. On the negative side read backward from
a terminal interval. The map $x\mapsto(2^e x+1)/3$
also decreases ratios, and the range of powers has ratio
at most
$$
 2^\eta\frac{3X-1}{3M-1}
 \le 2^\eta\frac{3S_0-1}{2}<4.
$$
Here $M\ge1$ and $2^\eta\le1+\eta$ by convexity.

We first show $M>K^{1/50}$ eventually.

* On the negative side no node has all sixteen possible
  paths through four binary levels. Following the larger
  gap four times would use $e\ge2$ throughout, increasing
  the site by a factor exceeding $(4/3)^4>3$. Grouping
  in fours gives $K\ll A^\beta 15^{t/4}$.
* On the positive side with $M\le2$, we have $X<6$.
  In $l$ gaps, (1) gives $2^E\ge(19/6)^l/S_0$.
  At $l=\lceil\log_{19/6}(S_0(bX+1))\rceil$ we can
  therefore identify starts. This gives $K\ll A^\beta 2^l$.
* On the positive side with $M>2$, consider the phase
  $\{\log(x_i/M)+\eta\}$, with braces denoting fractional
  part. At a two-way choice of $e$ or $e+1$,
  $\log((3x_i+1)/M)$ lies between $e+1-\eta$ and
  $e+w+\eta$ on either continuation, by the width bound
  and the existence of both gaps. The next phase is thus
  at most $w-1+2\eta<p$. Here $\theta-w\ge\xi/(3\ln2)$.
  The increment before reduction modulo one is
  $\log(3+1/x_i)-1\in[p,\log(7/2)-1]$. The phase must
  have crossed an integer. Each path has at most
  $1+t(\log(7/2)-1)$ such crossings. Contracting forced
  edges gives $K\ll A^\beta 2^{t(\log(7/2)-1)}$.

In order, the lower bounds for $\log(bX)/\log K$ up to
$o(1)$ are
$$
 (1-\beta)\frac{4\theta}{\log15},\qquad
 (1-\beta)\log(19/6),\qquad
 (1-\beta)\frac{\theta}{\log(7/2)-1}.
$$
All exceed $1.62$, as checked in Section 7. Since
$b\le K^{8/5+o(1)}$ and $X\le3M$, the assertion follows.

## 2. Counting cumulative gaps

Now $t/M=o(\eta)$. For both signs read forward. In one
initial interval $z\le\log(x_0/M)\le z+\eta$, the
cumulative gaps $E_j=\sum_{i=0}^{j-1}e_i$ satisfy
$$
 z+j\theta-w-O(t/M)\le E_j\le z+j\theta+\eta+O(t/M)
 \qquad(1\le j\le t).
$$
Thus $U_j-\theta<E_j\le U_j$ for $U_j=z+j\theta+3\eta/2$.
This interval admits two integers only when $\{U_j\}<p$.
Since the fractional parts advance by $p$, this requires
a crossing of an integer in the step from $\{U_{j-1}\}$
by $p$, at most $pt+1$ times. The $E_j$ determine the word.
Therefore $K\ll A^\beta 2^{pt}$, giving
$$
 M\ge K^{c-8/5-o(1)},\qquad c=(1-\beta)\theta/p.               \tag{3}
$$
We have $c-8/5>1+\beta$ and $(c-8/5)19/98>0.215$.
It follows from (1)–(3) that $\Delta=o(\xi)$ and
$\liminf\log Q/\log K>0.215$.

## 3. Keeping all sites of a rank

Set $x_0=M$ and extend $E_{i+K}=E_i+A$. For an integer
rank $j$, its lifts are the $g$ classes $i\bmod K$ with
$a_0 i\equiv j\bmod Q$. Put
$$
 H_{j,i}=2^{1+E_i-(ia_0-j)/Q},\qquad
 Y_{j,i}=H_{j,i}y_i .
$$
These are independent of the representative of $i$,
and both double upon increasing $j$ by $Q$. By (1),
$$
 Y_{j+a_0,i+1}=3Y_{j,i}+\sigma b H_{j,i},\qquad
 \log\frac{Y_{j,i}}{2bM}=\frac jQ+O(|\Delta|).                 \tag{4}
$$
Indeed for $0\le i<K$ the error is the first $i$ logarithmic
corrections less $i/K$ of their total, divided by $\ln2$.
They all have the same sign.

Write
$$
 \rho=\xi/128,\quad J=-\lceil\rho Q\rceil,\quad
 L=\lfloor\rho Q/4\rfloor,\quad \alpha=p-\xi/8,\quad
 D_j=2^{\lfloor(j-J)/Q\rfloor},\quad z=\{(j-J)/Q\}.
$$
At a base $j,i$ use each offset $0\le d\le L$ with
any class $s\bmod K$ satisfying $a_0s\equiv d\bmod Q$.
The value and mark of this choice are
$$
 Z(d,s)=Y_{j+d,i+s}/D_j,\qquad B(d,s)=H_{j+d,i+s}/D_j .
$$
By (4) and $1/Q=o(\xi)$,
$$
 z-2\rho\le\log(Z(d,s)/(2bM))\le z-\rho/2 .
$$
Hence $1/2<B(d,s)<4$ since $y_{i+s}\in[bM,bX]$.
The marks are powers of two, so are one or two and
the values are integers. If $z\ge\alpha$, every mark
is two, since $1+\alpha-2\rho>w$.

Advancing the base by $j\mapsto j+a_0$, $i\mapsto i+1$
moves $z$ by $p'=a_0/Q-1$ modulo one. With
$f=\lfloor z+1+p'\rfloor$, (4) gives
$$
 2^f Z'(d,s)=3 Z(d,s)+\sigma b B(d,s).                        \tag{5}
$$
The prime means the new base. The normalized arrays
repeat after $K$ steps, which cover every pair of
rank modulo $Q$ and lift exactly once.

## 4. Sums at distinct offsets

At any one base, two sums of $l$ values cannot agree
if $1\le l\le4$ and all $2l$ offsets are distinct.
To prove this, translate the least offset and its lift
to zero, adding them to the base and subtracting them
from all choices. This rescales the equality by a common
factor. Keep the translated choices fixed as the base
advances. Write $F,R$ for the signed sums of values and
marks, with $l$ terms of each sign. Then
$$
 2^f F'=3F+\sigma bR,\qquad |R|\le4.                          \tag{6}
$$

Call a date active when $z<\alpha$. Write $r=1-p'$.
Since $p'=p+O(|\Delta|/K)$, we have $r<\alpha<p'<2r$
eventually. From $z<r$ the next phase is $z+p'$, inactive,
and $f=1$. From $z\ge r$ it is $z-r$ and $f=2$.
Thus runs of active dates have length one or two.
The sequences of $f$ through the first following inactive
date are $(1,2)$ and $(2,1,2)$ respectively.

A zero of $F$ at the start of such a run gives
$8\mid 3\sigma bR$ in the first case and
$32\mid 3\sigma b(3R+4R')$ in the second, by (6)
and $R=0$ on inactive dates. Since $b$ is odd,
$|R|\le4$, and $|3R+4R'|\le28$, the relevant expression
$R$ or $3R+4R'$ vanishes. Thus $F$ is zero after the
following inactive step. A zero on the second date of
a double run works by the single-date calculation.
A zero at an inactive date propagates immediately.
By periodicity the assumed equality forces zero at
every run start on the whole lap.

For $\alpha-r\le z<\alpha$ the date cannot be second
in a double run. Hence $4\mid R$ there, since a first
date of a double has $3R+4R'=0$. This holds at every
lift. We now show $H_{j,i}/D_j=2$ for all lifts whenever
$z\ge\alpha-r$. Restrict $J\le j<J+Q$ and descend in
ordinary integer order. The assertion holds at
$z\ge\alpha$. At a remaining rank, $z+L/Q<1$, so
$D_{j+d}=D_j$ for every offset. All positive offsets
have mark two by induction. The sole zero offset has
coefficient $1$ or $-1$. As the coefficients sum to
zero, $4\mid R$ forces its mark to be two too.

In particular $R=0$ on first dates of doubles, which
have $z\ge r>\alpha-r$, and hence on their second dates.
Now $R=0$ everywhere, so $F=0$ everywhere by (6).
Sum $2^{-j/Q}D_j F$ over $J\le j<J+Q$ and all lifts.
The contribution of each choice, before its sign, is
$2^{d/Q}$ times the same positive sum of $2^{-j/Q}Y_{j,i}$.
Indeed translation by $(d,s)$ permutes the pairs modulo
the period, and $2^{-j/Q}Y_{j,i}$ is periodic in $j$.
The resulting signed sum of powers cannot be zero.
Its polynomial has distinct exponents below $Q$, whereas
$2^{1/Q}$ has degree $Q$ by Eisenstein at two.
This proves the assertion.

## 5. Binary words with labels

Follow (5) for $t'=\lceil\log_3(8bX+1)\rceil$ dates
from a common base. At each offset $d$ record all $g$
words of marks minus one on the active dates. Call $d$
the label. The common word length $n$ is at most
$p't'+1=pt'+O(1)$, since an active phase is below $p'$
and therefore follows an integer crossing under addition
of $p'$. Inactive marks are fixed. By (5) the word
determines the terminal value modulo $3^{t'}$, hence
exactly since it is at most $2bX$. Its odd part identifies
the terminal odd numerator, hence also $s$ and $d$.
Thus all words are distinct. The same congruence determines
a sum of at most four terminal values from the corresponding
coordinatewise word sum. Section 4 now excludes equal sums
of $l$ words with all $2l$ labels distinct, $1\le l\le4$.

A vector $D=X_1+X_2-X_3-X_4$ has $O(g^3)$ ordered
representations by words with all four labels distinct.
Indeed fix one such representation. Every other one must
share a label with it, by the four-sum exclusion after
moving negative terms across. Choose a shared label,
its role, and its word in $O(g)$ ways. After subtraction,
repeat for three roles and for two. At each stage two
representations with disjoint labels would give the
corresponding forbidden equality, since the remaining
roles have fixed signs. The last word is forced.

Put $U=\log(L+1)$, $V=\log g$, $B_*=\log K$. Pass to a
subsequence with $\log Q/B_*\to q$ and $n/B_*\to s$.
Then $U/B_*\to q-\beta$, $V/B_*\to1-q$. Distinctness,
(2), and the bound on $n$ give
$$
 0.215<q\le1,\qquad
 1-\beta\le s\le s_*(q)=\frac p\theta
                  \left(\frac85+\frac{98}{19}q\right).        \tag{7}
$$

## 6. Signed fourth moment

Let $H_2$ be binary entropy, $a=3-\theta$. Fix
$0<\tau,\delta<1/2$ with $\delta>1/2-\sqrt{\tau(1-\tau)}$.
We show that at least one of the following holds.
$$
 \begin{aligned}
 2q+(1-q)/4-2\beta
 &\le\bigl(a-1+H_2(\tau)+(\theta-3/2)\delta
              +\tfrac14\log(5/4)\bigr)s,\\
 1+3q-4\beta&\le(a+p\delta)s .
 \end{aligned}                                                \tag{8}
$$

### A function on subsets

On the binary cube of subsets $S$ of $\{1,\ldots,n\}$
use characters $\chi_T(S)=(-1)^{|T\cap S|}$. Write
$\phi_i=\binom ni^{-1/2}\sum_{|T|=i}\chi_T$.
These functions are orthonormal under uniform measure.
Multiplication by $|S|$ in this basis has diagonal $n/2$
and entries $-\sqrt{(i+1)(n-i)}/2$ between $i$ and $i+1$.
Indeed $2|S|=n-\sum_j\chi_{\{j\}}(S)$ and multiplying
by a singleton character toggles one index.

For $m=\lfloor\sqrt n\rfloor$ put $b_i=\sin(\pi j/(m+1))$
at $i=\lfloor\tau n\rfloor+j$, $1\le j\le m$, and
zero elsewhere. Let $P=\sum_i b_i\phi_i$.
In $(\delta n-|S|)P$ the coefficient at $i$ is at least
$c_0 n b_i$ for some fixed $c_0>0$ and large $n$.
On the support, the two neighboring coefficients of
$P$ sum to $2\cos(\pi/(m+1))b_i$, and each off-diagonal
multiplier after sign reversal is
$(n/2)(\sqrt{\tau(1-\tau)}+o(1))$ uniformly. Outside
the support both contributions are nonnegative.

It follows that
$$
 k(S)=\left(1-\frac{|S|}{\delta n}\right)
                \frac{P(S)^2}{P(\varnothing)^2}
$$
has nonnegative Fourier coefficients, since a product
of characters is a character. They sum to $k(\varnothing)=1$.
With $R_*=2^n\sum_i b_i^2/P(\varnothing)^2$ we have
$$
 \sum_S k(S)\gg R_*,\qquad \sum_S k(S)_+\le R_*,\qquad
 R_*\ge2^{(1-H_2(\tau)-o(1))n}.                               \tag{9}
$$
The first estimate uses the coefficient bound and
orthogonality. The second drops the linear factor on
the nonnegative range. For the last apply Cauchy–Schwarz
to $P(\varnothing)=\sum_i b_i\sqrt{\binom ni}$ and use
$\sum_{i:b_i>0}\binom ni\le 2^{(H_2(\tau)+o(1))n}$,
by the binomial theorem at probability $i/n$ for each term.

### Lower bound and shared labels

For $D\in\{-2,-1,0,1,2\}^n$ let $W(D)=0$ if any entry
has magnitude two, and otherwise put
$W(D)=2^{-|S|/2}k(S)$ with $S$ its support.
There is an angle law $\mu$ with
$W(D)=\int\exp(i\,D\cdot u)\,d\mu(u)$. Choose $T$ by
the Fourier coefficients of $k$. Given $T$, take
independent angles with equiprobable signs, of magnitude
$3\pi/4$ on $T$ and $\pi/4$ elsewhere. Their first
complex moments are the corresponding signs of the
singleton characters divided by $\sqrt2$, and their
second moments vanish.

Take four independent uniform codewords $X_i$ and let
$F$ be the characteristic function of one. For
$D=X_1+X_2-X_3-X_4$ we have
$E=\mathbb E W(D)=\int|F|^4\,d\mu$. This is convex
in the word law and invariant under complementing any
subset of coordinates for all words at once. Averaging
the law over these flips gives the uniform cube, hence
a lower bound on $E$. In that law a coordinate of $D$
has magnitude zero or one with probabilities $3/8$ and
$1/2$, respectively. Therefore
$$
 E\ge 2^{-an}\sum_S k(S)(2\sqrt2/3)^{|S|}
   \gg 2^{-(a+(\theta-3/2)\delta)n}R_* .                     \tag{10}
$$
The weight multiplying $k$ decreases with $|S|$.
Replacing it by its value at $\delta n$ can only
decrease the sum, by the signs of $k$.

For a fixed label $l$, let $F_l$ use the $g$ equiprobable
words with that label. We have
$$
 \int|F_l|^4\,d\mu\le\int|F_l|^2\,d\mu
 \le J_*:=g^{-1/4}(5/4)^{n/4}.                               \tag{11}
$$
Indeed $|k|\le1$ by its Fourier expansion. For any fixed
word $x$, $|W(x-y)|^4\le 2^{-2|x-y|_1}$, summing to at
most $(5/4)^n$ over the cube. Apply Hölder over the $g$
distinct choices of $y$ and average over $x$.

If the first inequality in (8) fails, (7), (9)–(11)
give $2^{-2U}J_*/E=o(1)$, since the upper exponent
in base $K$ is at most the right side minus the left
side of that inequality. Consider the contribution to
$E$ of quadruples having any equal labels. Use
inclusion-exclusion on the six pair equalities. A
nonempty intersection constrains $r$ positions in
$j$ blocks of size at least two, with probability
$2^{-U(r-j)}$. Conditional on these blocks' labels,
the words in them are independent within their specified
labels. Unconstrained words retain the full law.
Hölder on the angle integral bounds the absolute value
of the signed contribution of this intersection by
$$
 2^{-U(r-j)} J_*^{r/4}E^{1-r/4}
 \le E(2^{-2U}J_*/E)^{r/4},
$$
since $2j\le r$. Thus the total signed contribution
of repeated labels is $o(E)$.

### Upper bound

All-distinct labels carry at least $E/2$ in positive
weight for sufficiently large $K$. Each quadruple has
probability $2^{-4U-4V}$. There are at most $2^{|S|}$
vectors of nonzero weight per support. By the
representation bound and (9),
$$
 E/2\ll 2^{-4U-V}\sum_S k(S)_+ 2^{|S|/2}
 \le 2^{-4U-V}R_* 2^{\delta n/2}.
$$
Using (10) yields $4U+V\le(a+p\delta)n+O(1)$.
Division by $B_*$ gives the second inequality in (8).

## 7. Strict comparisons

For each row below, replace $s$ on the right of (8)
by $s_*(q)$. Both left sides exceed the resulting
right sides by more than $1/10000$, including the
$\beta$ terms. The differences are affine in $q$,
so only the endpoints are needed.

| Lower $q$ | Upper $q$ | $\delta$ | $\tau$ |
| ---: | ---: | ---: | ---: |
| 0.215 | 0.220 | 0.392 | 0.0120 |
| 0.220 | 0.239 | 0.388 | 0.0128 |
| 0.239 | 0.276 | 0.380 | 0.0147 |
| 0.276 | 0.320 | 0.370 | 0.0173 |
| 0.320 | 0.405 | 0.360 | 0.0202 |
| 0.405 | 0.560 | 0.340 | 0.0264 |
| 0.560 | 1 | 0.320 | 0.0340 |

Here is a rational recipe for all these comparisons,
including Sections 1 and 2. Check
$(1/2-\delta)^2<\tau(1-\tau)$ directly. For $1\le y\le2$
put $u=(y-1)/(y+1)$. By integrating the geometric series,
$$
 0\le\ln y-2\sum_{j=0}^{11}\frac{u^{2j+1}}{2j+1}
 \le \frac{2u^{25}}{25(1-u^2)} .
$$
Remove integer powers of two before taking the ratio
to $\ln2$. For entropy use the positive combination
$\tau\log(1/\tau)+(1-\tau)\log(1/(1-\tau))$.
Use the lower endpoint for each subtracted $\theta$
and the upper one for each added $\theta$ when
bounding the right sides above, with opposite choices
in lower bounds. The [evidence program](evidence/_index.md)
performs the rational comparisons. Every $q$ in (7)
now violates both alternatives in (8), the contradiction.
