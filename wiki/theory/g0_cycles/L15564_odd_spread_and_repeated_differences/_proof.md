---
name: theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_proof
desc: |
  Order all dyadic lifts and prove convexity at spread at
  most four. Encode groups of marks as ternary and binary
  letters. A positive kernel on each Hamming sphere uses
  both the changed positions and the signs at those positions.
  Its distance bound forces repeated differences.
tags: []
sources: []
created: 2026-12-26T12:13:58Z
updated: 2026-12-26T12:13:58Z
---

# theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_proof

***

We prove [L15564](_index.md) directly. Sections 1–3 set up the
labels and words. Sections 4–6 prove the coding estimate.
Sections 7–9 give the applications. All logs are binary except
where marked. Write $\theta=\log 3$.

## 1. The translation of ranks

Take the odd sites $x$ of a positive integer cycle of least
odd period $K$, minimum $m$, and maximum $Sm$. Write
$e(x)=v_2(3x+1)$ and $A=\sum_x e(x)$. We need only sequences
with $K\to\infty$ and $\limsup S\le4$. Eventually $S<5$,
so $m\to\infty$ by distinctness. Multiplying the odd steps gives
$$
  0<\Delta=A-K\theta
    =\sum_x\log(1+1/(3x))\le K/(3m\ln 2).
$$

In fact $K=o(m)$. The shortcut halves an even integer and
sends an odd $x$ to $(3x+1)/2$. All its cycle sites lie in
$[m,8m]$. From each odd site take $d=\lfloor\log m\rfloor$
shortcut departures. If $k$ are odd, then the log ratio of
the endpoints is $k\theta-d+O(d/m)=O(1)$. Each parity word
fixes the start modulo $2^d$, since $2^d$ times the endpoint
is $3^k$ times the start plus a constant depending only on
the word. Each word therefore occurs $O(1)$ times. For binary
entropy $H$, the number of words is at most
$2^{dH(1/\theta)+o(d)}=o(m)$ since $1/\theta>1/2$.
Here and below $\log\binom di=dH(i/d)+O(\log(d+1))$.
Indeed the term at $i$ in the binomial law with success
probability $i/d$ is maximal and lies between $1/(d+1)$ and
one. Thus $\Delta=o(1)$.

Order all $2^l x$ for $l\in\mathbb Z$ as $Y_j$, with
$Y_0=4m$. Write $H_j=2^l$ for the mark of the lift.
Oddness gives distinctness and each octave has $K$ entries.
Doubling translates by $K$. The map $Y_j\mapsto3Y_j+H_j$
is a bijection onto the lifts, since on each site it shifts
the exponent by $e(x)$ and passes to the next odd site.
It is increasing. Indeed for $Y_i<Y_j$ a drop of mark requires
$H_i/H_j<S<5$, hence $H_i-H_j\le3H_j$. The gap is at least
$H_j$ in this case, and injectivity excludes equality of the
images. Consequently the map is a translation. Its $K$th
power multiplies every lift by $2^A$, so
$$
 Y_{j+A}=3Y_j+H_j,\qquad (A,K)=1.                          \tag{1}
$$
Coprimality follows from the single orbit on odd sites.
The error $\log(Y_j/(4m))-j/K$ is $K$-periodic. Starting from
zero and taking $i$ steps of (1), $0\le i<K$, its value is
a partial sum of the positive log corrections minus $i\Delta/K$.
Thus
$$
          |\log(Y_j/(4m))-j/K|\le\Delta
                      \qquad (j\in\mathbb Z).              \tag{2}
$$

## 2. Convexity up to spread four

Suppose $S\le4$. For $0\le j<K$ we have $4m\le Y_j<8m$,
with marks in $\{2,4\}$ since $4m$ itself is even. Write
$$
  D_j=Y_{j+2}-2Y_{j+1}+Y_j,\qquad
  B_j=H_{j+2}-2H_{j+1}+H_j.
$$
Then $D_{j+A}=3D_j+B_j$. A shift by $K$ doubles both
differences, so test signs with $0\le j<K$.

For $j\le K-3$ a negative $D_j$ is at most $-2$ and $B_j\le4$.
At $j=K-2,K-1$ the next two marks beyond the lap are $8$ and
either $4$ or $8$, so $B_j\le8$. Here $2K\le j+A<3K$ for
large $K$ and $3D_j+B_j$ is divisible by four. If $D_j<0$
it is at most two, hence nonpositive.

For $j\le K-3$, a zero $D_j$ requires that the endpoint marks
agree, by reduction modulo four. The only such triple with
$B_j>0$ is $(4,2,4)$, which makes $D_j$ nonzero modulo eight.
At $K-1$ we always have $B_{K-1}<0$.

To exclude $D_{K-2}=0$, take $1\le q<K$ with $qA=PK-1$.
Starting from rank $K-1$, the first $q$ translations end
at $K-2$ modulo $K$, with all intermediate ranks in
$[0,K-3]$ modulo $K$. Work back from the supposed zero.
At any intermediate predecessor $B_j$ must be divisible by
three. Its possible values $0,\pm2,\pm4$ force zero and hence
three equal marks, and $D_j=0$ as well. At rank $K-1$ the
only triple giving divisibility by three is $(2,8,8)$.
The gap
$$
          d=Y_K-Y_{K-1}=Y_{K-1}-Y_{K-2}
$$
therefore changes by multiplication by three and the single
additive correction $8-2=6$ at the first step. The terminal
rank is $K-2+PK$. Hence
$$
          2^P d=3^q d+6\cdot3^{q-1}=3^q(d+2).
$$
The positive odd divisor $2^P-3^q$ of $2\cdot3^q$ is prime
to three and equals one. Modulo eight this is impossible
for $P\ge3$. The only smaller possibility $P=2,q=1$ would
give $A/K=2-1/K$, whereas $A/K\to\theta$.

Thus a nonpositive second difference would propagate through
the lap by (1). But
$\sum_{j=0}^{K-1}D_j=Y_1-Y_0>0$. This proves strict convexity
at every integer rank. The $K$ successive gaps starting at
rank zero are strictly increasing positive even integers
summing to $4m$, so $m\gg K^2$.

## 3. Words of marks

Fix an integer rank $j$ and a family of offsets in $[0,L]$
with $L<K$. Use $t$ consecutive translations by $A$ starting
there. At each date $0\le i\le t$ cut the offset interval
where $\lfloor(j+iA+a)/K\rfloor$ changes with the offset $a$.
Keep a part with most offsets. This costs a factor at most
$t+2$, since there is at most one cut per date.
With $q_i$ the common floor on that part, put
$$
  (Z_i(a),M_i(a))=2^{-q_i}(Y_{j+iA+a},H_{j+iA+a}),
  \qquad f_i=q_{i+1}-q_i\quad(i<t).
$$
Thus $4m\le Z_i<8m$, $M_i\in\{1,2,4\}$, and
$$
   2^{f_i}Z_{i+1}=3Z_i+M_i,\qquad
   f_i+\log(M_{i+1}/M_i)=e(Z_i/M_i)\ge1.                  \tag{3}
$$
At every date (2) and the derivative of the exponential
give a diameter bound for the $Z_i$,
$$
                   8m\ln(2)(L/K+2\Delta).                 \tag{4}
$$

Take $t\to\infty$. The $f_i$ are ones and twos, with
isolated ones since $3/2<A/K<2$. Pair each one with the
following two, except possibly for a last one. By telescoping
$q_t-q_0=tA/K+O(1)$, the numbers of pairs and single twos are
$rt+o(t)$ and $st+o(t)$, respectively, for
$$
                r=2-\theta,\qquad s=2\theta-3.
$$
A mark one requires $Z_i\le Sm$ and is impossible for
$S\le4$. In the application allowing $S>4$ we have
$L=o(K)$. Then (2) forces the fractional rank
$\{(j+iA+a)/K\}$ to be $o(1)$ whenever $M_i(a)=1$.
The ranks on the retained part differ by at most $L/K$ in
these fractional coordinates, without crossing a cut. Use
any retained offset as reference. In a block of any fixed
length $B$, at most one date can allow a mark one eventually,
since $\|hA/K\|$ stays away from zero for $1\le h<B$ by
irrationality of $\theta$. Letting $B$ grow shows that
$o(t)$ dates are affected, uniformly in the starting rank.

Fix all marks on such dates, their paired dates, and the
possible final unpaired one-clock date by retaining a largest
class. This costs a factor $2^{o(t)}$. Each remaining pair
has marks in
$$
                        (2,2),\ (2,4),\ (4,4),
$$
since (3) rules out $(4,2)$ when $f_i=1$. Each remaining
single mark is two or four. This gives ternary and binary
blocks of sizes $rt+o(t)$ and $st+o(t)$.

Suppose twice the terminal diameter is less than $3^t$.
The word determines $Z_t$ modulo $3^t$ by (3), since the
coefficient of $Z_0$ after clearing powers of two is $3^t$.
Thus it determines $Z_t$ exactly and identifies the offset.
Record two ordered words by leaving a blank at coincidences
and recording both letters, in order, elsewhere. A common
record gives the same signed differences of all $t$ marks.
It gives the same difference of terminal labels by the
doubled diameter bound, and hence the same signed label
differences at all preceding dates by (3). Undoing the
common powers of two preserves the equalities. A nonblank
record gives disjoint ordered pairs of offsets. Indeed at a
differing letter the two sides cannot share an offset, and
a given signed label difference determines a partner uniquely.

## 4. A bound on record multiplicity

Write $N$ for the number of distinct words, $\mu$ for the
largest multiplicity of any nonblank record, and $n_q$ for
the block length at alphabet size $q=2,3$. Suppose there are
nonnegative functions $W_q$ of Hamming distance $i$ on
the full block, with row mean one, satisfying
$$
  W_q(0)\le 2^{n_q d_q+o(n_q)},\qquad
  W_q(i),\quad (L_q-i)W_q(i)
       \ \text{positive semidefinite},\quad
  L_q=n_q\ell_q+o(n_q).                                    \tag{5}
$$
Positivity refers to the two matrices indexed by all words.
Put
$$
 D=r d_3+s d_2,\qquad
 E=r\theta(1+\ell_3)+s(1+\ell_2).
$$
Then
$$
   \liminf\frac{\log N}{t}>D
      \quad\Longrightarrow\quad
         2\log N\le Et+\log\mu+o(t).                       \tag{6}
$$

In fact the product kernel $W$ has row sum $M=3^{n_3}2^{n_2}$.
The constant vector gives eigenvalue $M$ and the remaining
eigenvalues are nonnegative by the tensor product. Applying
this to the code indicator gives a sum at least $N^2$ on
code pairs. The diagonal costs $N2^{Dt+o(t)}=o(N^2)$ at
most. Write $Z$ for the off-diagonal sum. Weight distinct
ordered pairs by $W/Z$. The expected distance in each block
is at most $L_q+o(t)$ by applying the second matrix in (5)
in that block and the first matrix in the other. Indeed the
removed diagonal costs $o(tN^2)$ in this comparison.

At distance vector $\mathbf i=(i_2,i_3)$ each ambient word
has $V=\prod_q\binom{n_q}{i_q}(q-1)^{i_q}$ possible partners.
Hence $W(\mathbf i)\le M/V$. At most $V\prod_q q^{i_q}$
records are possible, by also choosing the first letters at
disagreements. The probability $p_{\mathbf i}$ is therefore
at most $\mu M\prod_q q^{i_q}/Z$. On the positive probability
classes take logs and average. This yields
$$
 \log Z\le\log(\mu M)+\sum_q \mathbb E i_q\log q+
                      \sum_{\mathbf i}p_{\mathbf i}\log(1/p_{\mathbf i}).
$$
The last term is $O(\log t)$ by concavity of the log and the
polynomial number of classes. This proves (6).

## 5. Restricting the subset polynomials

On $p$-subsets of an $N'$-set with $2p\le N'$, let an operator
act by averaging its kernel against the uniform measure.
Use $w$ for intersection size. We need row-orthonormal
polynomials $J_j(w)$ with positive semidefinite matrices,
for $0\le j\le p$. Write
$$
 d_j=\binom{N'}j-\binom{N'}{j-1},\qquad
 \lambda_j=\binom{N'-2j}{p-j}\big/\binom{N'}p
$$
with a missing binomial taken as zero. We show that $J_j$
has diagonal $\sqrt{d_j}$ and leading coefficient
$$
                    c_j=1/(j!\lambda_j\sqrt{d_j}).          \tag{7}
$$

Use the nested spaces spanned by the indicators of containing
a specified $j$-set. Nesting follows by summing over extensions.
The indicators at each degree are independent. In a vanishing
combination, compare adjoining either of two points to a
$(p-1)$-set avoiding both. By induction on $j$, starting
with constants, the coefficients at adjacent $j$-sets agree
since their differences give a relation of degree $j-1$ on
the smaller slice. Connectivity makes all coefficients equal,
and then zero.

Project onto each successive orthogonal difference, beginning
with the constants. These projections have ranks $d_j$ and
kernels depending only on $w$ by symmetry. They span all such
kernels, since there are $p+1$ possible intersections.
Their diagonal entries are $d_j$ by symmetry and trace with
the averaging convention. The squared row norms also equal
$d_j$ by idempotence. Dividing by $\sqrt{d_j}$ gives the
positive kernels $J_j$, row-orthonormal by orthogonality of
the projections.

To see (7), expand $\binom wj$ as the sum of products of
the two inclusion indicators for each $j$-set. Its operator
has image in the degree $j$ space and acts by a scalar on
the last layer by the basis just proved. Test on the product
of $j$ differences of membership indicators on disjoint point
pairs. This belongs to that layer since a lower degree test
leaves a pair untouched and a swap reverses the sign.
Evaluate at a reference set containing the first point of
each pair and no second point. Only the $j$-set of first
points contributes, by the same swaps. Its contribution is
$\lambda_j$, the probability to take all those points and
none of their mates. Thus the top coefficient on $J_j$ is
$\lambda_j\sqrt{d_j}$. Induction gives polynomiality and (7).

For $p>0$ condition on including a specified point of the
reference set. This tilts the law of $w$ by $wN'/p^2$.
Delete the point and use primes for parameters $(N'-1,p-1)$.
Then
$$
 J_j(w'+1)=R_j J'_j(w')+T_j J'_{j-1}(w'),\qquad
 R_j=\frac{c_j}{c'_j},\quad T_j=\frac{N'}{p^2}\frac{c'_{j-1}}{c_j}.
                                                               \tag{8}
$$
Omit the first term at $j=p$ and the second at $j=0$.
The first coefficient follows by leading terms. A test of
degree below $j-1$ vanishes by orthogonality after the tilt.
For the second coefficient project against $J'_{j-1}(w-1)$
using the tilt and compare the resulting degree $j$ term.
Consequently multiplication by $w$ has matrix $p^2/N'$
times the Gram matrix of the restriction rows.

If $p/N'\to\alpha$, $j/N'\to z$ with $0<z<\alpha\le1/2$,
then
$$
 R_j\to\frac{(\alpha-z)\sqrt{1-z}}{\alpha(1-2z)},\qquad
 T_j\to\frac{(1-\alpha-z)\sqrt z}{\alpha(1-2z)}.
$$
Indeed $d'_j/d_j\to1-z$, $d'_{j-1}/d_j\to z$, and
$$
 \frac{\lambda'_j}{\lambda_j}=\frac{N'(p-j)}{p(N'-2j)},
 \qquad
 \frac{\lambda_j}{\lambda'_{j-1}}
     =\frac{p(N'-p-j+1)}{N'(N'-2j+1)}.
$$
For $b=\sqrt{z(1-z)}$, the sum of the limits is
$(\alpha+b)/(\alpha\sqrt{1+2b})$.

## 6. Signs on the support

Work on a Hamming sphere of radius $a=\lfloor nx\rfloor$
about zero in a block of length $n$. For ternary letters
choose $0<v<x<1/2$ and $0<u<x-v$. For binary take $v=0$,
$x=1/2$, $0<u<1/2$. Put
$$
 \alpha=\frac{x-v}{1-v},\qquad z=\frac{u}{1-v},\qquad
 U=(\alpha+\sqrt{z(1-z)})
               \sqrt{\frac{1-v}{1+2\sqrt{z(1-z)}}}.
$$
We claim that (5) holds with
$$
 \begin{aligned}
 d_q&=\log q-H(x)-x\log(q-1)+H(v)+(1-v)H(z),\\
 \ell_q&=2x-\frac q{q-1}(v+U^2)-\sqrt v\,U .
 \end{aligned}                                                \tag{9}
$$
Binary gives $d_2=H(u)$ and $\ell_2=1/2-\sqrt{u(1-u)}$.

For supports $I,I'$ of size $a$ use $w=|I\cap I'|$.
In ternary give each nonzero letter a sign $\sigma_l$ or
$\tau_l$ according to its value. Put $C=\sum_{l\in I\cap I'}
\sigma_l\tau_l$. Then $2a-i=(3w+C)/2$ for Hamming distance
$i$. In binary $2a-i=2w$.

For $0\le k\le a$ put $\pi_k=\binom ak/\binom nk$. Take
$0\le j\le a-k$. Use the subset basis of Section 5 with
$N'=n-k$, $p=a-k$ in
$$
 P_{k,j}=\frac{1}{\sqrt{\binom ak\pi_k}}
   \sum_{\substack{D\subseteq I\cap I'\\ |D|=k}}
   \left(\prod_{l\in D}\sigma_l\tau_l\right)J_j(w-k).
                                                               \tag{10}
$$
The empty sum is zero. In binary take only $k=0$ with no
signs. Each summand is positive semidefinite, since it lifts
the subset kernel on supports containing $D$, conjugates by
the sign product, and extends by zero. Rows are orthonormal.
Indeed averaging signs forces the same $D$ in each factor,
then the probability of containing that set is $\pi_k$ and
the residual subset is uniform. The diagonal is
$\sqrt{\binom nk d_j}$ with $d_j$ evaluated at $n-k$.
These kernels form a basis of the functions of $(w,C)$
by dimension, since $0\le w\le a$ allows $w+1$ values of
$C$, and the sign sum depends only on $(w,C)$. In binary
use the functions of $w$ alone.

Multiplication by $w$ preserves $k$ and acts by $k$ plus
the intersection matrix of (8) on the residual slice.
Multiplication by $C$ changes $k$ by one, since it toggles
one index in a product of signs. Its upward entries are
$$
 \langle CP_{k,j},P_{k+1,l}\rangle
  =(a-k)\sqrt{\frac{k+1}{n-k}}\,
       (R_j\,\mathbf1_{l=j}+T_j\,\mathbf1_{l=j-1}).           \tag{11}
$$
Indeed there are $\binom ak(a-k)$ choices in a fixed row
for a $k$-set and an added point. Conditioning on containing
the enlarged set costs $\pi_{k+1}$ and leaves the restriction
in (8). Dividing by the two normalizations in (10) gives
(11). Downward entries are transposes.

Multiplication by $2a-i$ therefore has a symmetric matrix
with nonnegative entries. Restrict it to
$|k-nv|\le\sqrt n$, $|j-nu|\le\sqrt n$, keeping $k=0$ in
binary. These are interior indices in each active dimension
for large $n$. Write $R+T$ for the sum of limits in (8).
Uniformly on this box and its immediate neighbors, the full
row sums divided by $n$ tend to
$$
 \begin{aligned}
 w&:\quad v+(1-v)\alpha^2(R+T)^2=v+U^2,\\
 C&:\quad 2(x-v)\sqrt{v/(1-v)}(R+T)=2\sqrt v\,U
                              &&\text{in ternary}.
 \end{aligned}
$$
The first identity uses the two adjacent columns in (8)
and their transposes. The second uses (11) in both directions.
Uniformity follows since all indices there have the same
limiting proportions. A vanishing fraction of rows loses
neighbors, each row sum being $O(n)$. Thus the largest
eigenvalue $\Lambda$ of the restriction, tested on the
constant unit vector, satisfies
$$
 \Lambda/n\ge q(v+U^2)/(q-1)+\sqrt v\,U-o(1).
$$

Choose a nonnegative unit eigenvector for $\Lambda$, possible
by taking absolute values in the Rayleigh quotient. Expand it
in (10) to give a kernel $P$. Both $P$ and $(2a-i-\Lambda)P$
are positive semidefinite. In the second case coefficients
inside the box vanish and outside are nonnegative.
Entrywise multiplication by $P$ preserves this property by
tensoring Gram vectors. Thus $P^2$ is nonnegative with row
mean one by orthonormality, and both positivity conditions
in (5) hold on the sphere with $L_q=2a-\Lambda$. We can
increase $L_q$ to $n\ell_q+o(n)$ as necessary.
By Cauchy–Schwarz the diagonal of $P^2$ is at most the sum
of $\binom nk d_j$ over the box, at most
$2^{n(H(v)+(1-v)H(z))+o(n)}$ by Section 1.

Extend by zero and average over permutations of coordinates
and independent alphabet permutations in each coordinate.
This gives radial kernels since the orbits of ordered pairs
are exactly the distance classes. The normalized distance
factor commutes with this averaging and both positivity
properties persist. For
$\rho=\binom na(q-1)^a/q^n$, the mean of the averaged square
is $\rho^2$, since both words must lie on the sphere, while
its diagonal gains just one factor $\rho$. Divide by $\rho^2$
and use the binomial estimate to obtain (5) with (9).

## 7. Two rational rows

In ternary use $x,u,v$ in (9). In binary denote the value of
$u$ by $p$. The following bounds are strict.

| $x$ | $u$ | $v$ | $p$ | $D<$ | $E<$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| .09015466 | .00454566 | .00077944 | .02594672 | .48974188 | .97948381 |
| .06736230 | .00259908 | .00043291 | .03011499 | .52832078 | .95788667 |

For $g=0.4471629$, the first row gives
$$
         \max(D,E/2)<0.489741905<\theta g/(1+g).
$$
The second gives $D<\theta/3$ and $2-3E/\theta>0.186922$.
For the [rational checks](evidence/_index.md) reduce the log
argument by powers of two to $1\le y\le2$. For $z=(y-1)/(y+1)$,
$$
  0\le\frac{\ln y}{2}-\sum_{j=0}^{19}\frac{z^{2j+1}}{2j+1}
           \le\frac{z^{41}}{41(1-z^2)}
$$
by integrating the geometric series. Enclose roots on the
grid of step $10^{-15}$ by integer square roots, using a
lower bound for $U$ in (9) and hence an upper bound on
$\ell_3$.

## 8. The uniform bound

Suppose along a sequence that $\delta=4-S>0$ and
$W=K\delta\gg(m/K)^g$. Section 2 gives $m\gg K^2$, so
$W\to\infty$ and $\Delta/\delta\ll K^2/(mW)=o(1)$.
Take every integer offset in $[0,L]$ with
$L=\lfloor W/10\rfloor<K$. At **every** base rank the ratio
of largest to smallest mark on these offsets is at most
$$
         S\,2^{L/K+2\Delta}<4,
$$
by (2) and $\ln(4/S)\ge\delta/4$. Thus dividing the marks
by their common minimum leaves only ones and twos, and the
labels become integers after the same division.

Suppose two pair sums of labels agree at a translate of these
offsets. The signed sum of the four divided marks at the
preceding translate is divisible by three by (1), and is in
$[-2,2]$. Hence it is zero and equality of label sums
propagates backwards. Coprimality and doubling then give
equality for every translate. A mask $c_a$ for this equality
would satisfy
$$
   0=\sum_{j=0}^{K-1}2^{-j/K}\sum_a c_aY_{j+a}
    =\left(\sum_a c_a2^{a/K}\right)
     \sum_{j=0}^{K-1}2^{-j/K}Y_j
$$
by periodicity of $2^{-j/K}Y_j$. This forces all $c_a=0$,
since $X^K-2$ is irreducible by Eisenstein at two and $L<K$.
In particular no two different ordered pairs give the same
nonzero signed difference.

Set $t=\lceil\log_3(100m\delta)\rceil$. By (4) twice the
terminal diameter is less than $3^t$. Section 3 gives
$\mu=1$ and $N\ge(L+1)2^{-o(t)}/(t+2)$. Write
$w=\log W$, $l=\log(m/K)$. Then
$$
 w\ge gl-O(1),\qquad t=(l+w)/\theta+O(1),\qquad
 \liminf\frac{\log N}{t}\ge\frac{\theta g}{1+g}.
$$
This contradicts (6) with the first row. We have proved
$K(4-S)_+=o((m/K)^g)$.

Since $W^{1+g}=o((m\delta)^g)$ on the positive part and
$\delta\le3$, we also get $W=o(m^{0.3089928})$ using
$g/(1+g)<0.3089928$. If $m\le K^{3+o(1)}$, then
$1-2g=0.1056742>0.105674$ gives the second conditional
power on the card. If $m\ll K^{3.0001}$, the corresponding
calculation is
$1-2.0001g=0.10562948371>0.105629$.

## 9. Repeated differences and separations

Assume $m\le K^{3+o(1)}$, $\limsup S\le4$, and take the
family and rank of part (c) on the card. With
$t=\lceil\log_3(100m)\rceil$ the terminal labels lie in
$[4m,8m)$, so twice the diameter is less than $3^t$.
The cost of cutting the interval and fixing exceptional
positions in Section 3 is $K^{o(1)}$ since $t=O(\log K)$.
Hence $\log N=(1-o(1))\log K$ and
$\liminf(\log N)/t\ge\theta/3$. By (6) with the second row,
$$
       \log\mu\ge (2-3E/\theta-o(1))\log K>0.186922\log K
$$
eventually. Section 3 supplies the disjoint pairs and all
their equalities.

Now let $S\le4$. Reverse every pair if necessary to write the
common difference as $Y_{j+v_i}-Y_{j+u_i}>0$, $u_i<v_i$.
List the pairs by increasing $u_i$. The $v_i$ increase too,
and $v_i-u_i$ strictly decrease by Section 2. Indeed moving
the start of a fixed-length difference to the right strictly
increases that difference.

Call a positive separation $h$ a witness if $H_{k+h}=4H_k$
at some integer rank $k$. Compare any two pairs. Their label
differences agree at $j$, but cannot agree at every rank by
the averaging argument of Section 8. Go back by translations
of $A$ to the first mismatch. At this translate the ratio
of extreme marks is less than eight by (2) and $L=o(K)$.
Divide by the smallest of the four marks. The marks now
belong to $\{1,2,4\}$ and their signed sum is a nonzero
multiple of three, by (1) and the mismatch. There must be a
one and a four on opposite sides of the comparison. Without
a four the sum has magnitude at most two, and with both
extremes confined to one side the other two marks must both
be twos, giving magnitude one. The four is at the larger
rank since the ratio of odd sites is at most four.

Consequently at least one of
$$
     v_i-u_i,\quad v_l-u_l,\quad u_l-u_i,\quad v_l-v_i
                     \qquad(i<l)
$$
is a witness. Let $B$ be the number of distinct witness
separations among positive differences of the given offsets.
At most $B$ representatives have their own separation a
witness, by strict decrease. Compare the first remaining
representative to all later remaining ones. The two lists of
displacements are strictly increasing, so there are at most
$2B$ later ones. Thus $\mu\le 3B+1$ as claimed.
