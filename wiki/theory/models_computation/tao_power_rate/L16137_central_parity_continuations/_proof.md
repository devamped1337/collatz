---
name: theory/models_computation/tao_power_rate/L16137_central_parity_continuations/_proof
desc: |
  Cut at maximum contraction. Rigidity at one inverse
  target handles short remainders. For long remainders
  estimate two convolutions using a recursion on seven
  trits, then construct a large fiber at a single image.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16137_central_parity_continuations/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16137_central_parity_continuations/_index|L16137]].
All logs are binary. Write $H$ for binary entropy,
$\theta=\log 3$, $b=\theta-1$, $v=1/\theta$,
$f(q)=H(q)-\theta q$, $\beta=.70244$ and $B_*=1-b/2$.

## 1. Reduction to atypical words

For a parity word $D$ of length $d$ with ones at
$0\le i_1<\cdots<i_j<d$ put
$$
 P_D=\sum_{c=1}^j2^{i_c}3^{j-c}.
$$
Iteration gives $2^d T^d x=3^j x+P_D$ on $D$ and
$0\le2^{-d}P_D\le(3/2)^j-1$ by $i_c\le d-j+c-1$.
The word corresponds to one residue $-3^{-j}P_D\bmod 2^d$.
Indeed, adding $2^d$ preserves $D$ and changes $T^d x$ by
the odd integer $3^j$, so both one-letter extensions occur
on the two lifts of that residue, starting at $d=0$.
Thus $P_D$ determines the word at fixed $d,j$. For uniform
$u$ the $m$ free parities are independent fair bits and the
test at time $m$ is a prescribed continuation.

Fix $\beta<\gamma<\theta/2$. Choose $0<\rho<1$ and
$0<\delta<.04$ with $\theta(1/2-\delta)\rho>\gamma$.
Divide the first $\lfloor\rho m\rfloor$ letters into a
fixed number of nearly equal consecutive blocks and keep
the remainder as a final block. Make the number large enough
that the length of each earlier block times $4\theta$ is
less than $1-\theta(1/2+\delta)$ times the final length.
The event $\mathcal T$ that every block has odd proportion
within $\delta$ of $1/2$ has exponentially small complement,
by the binomial bound on each block of linear length.

We use exactly the following part of
[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_proof|L15505, The typical contribution, (3)]].
With these blocks, for any union of typical count lists,
the probability of the union and the prescribed continuation,
multiplied by $2^\ell$, equals the probability of the union
up to $O_P(m^{-P})$ for every $P>0$, uniformly for
$\ell\le\gamma m$, $x_0\ge1$, $K=o(m)$. Take the lists of
total count $k$. To prove the first estimate of (1) it
suffices to bound the number of successful atypical words
by $2^{m-\ell-cm}$ for some fixed $c>0$ when $\ell\le\beta m$.

Suppose this fails. Pass to a sequence with at least
$2^{m-\ell-o(m)}$ such words. Keep a single offending block
and sign of deviation, losing only a constant factor. Further
choices from polynomially many cases can be made the same way.
All sublinear ranges have fixed envelopes. We pass to
subsequences so bounded ratios under discussion have limits.

## 2. The contraction cut

Fix a common maximizer $r$ of $i-\theta J_i$ on $0\le i\le m$
and a common $j=J_r$. Put
$$
 z=T^r x,\quad h=m-r,\quad q=j/r,\qquad s=(k-j)/h
                    \quad\text{if }h>0.
$$
Then $r\ge m-\theta k\gg m$, all suffixes of the first $r$
letters have $\theta$ times their count at most their length,
and all prefixes of the next $h$ letters have the reverse
inequality. Thus $s\ge v$ when defined and $q\le1/2+o(1)$.
All possible $z$ lie in a common interval of $2^B$ consecutive
integers, where we may take
$$
 B=h+\lceil\theta(j+K)\rceil+2,\quad n=h+\ell,\quad
 e=n-B=\ell-\theta j+o(m).
$$
Indeed the affine term varies by at most $2^h3^{j+K}$ and the
offset is at most $3^j$, independently of the translate.
There are at most $2^h$ possible residues for $z\bmod 2^n$
by the continuation condition. For $e\le0$ this gives at
most $2^{h-e}$ values of $z$. For $e>0$ it gives at most
$2^h$ and each suffix of length $h$ fixes at most one $z$.

At a single $z$ the log number of possible prefixes is at most
$$
                          r f(q)+o(m).                           \tag{3}
$$
In fact for $q$ tending to zero the binomial bound suffices.
Otherwise we use
[[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/_index|L15431, Exact counts and interior observations]]
on the uniform law of these prefixes at the fixed target $z$.
In its notation the maximum suffix excess $A$ is zero. If
$q>1/2$, prepend $2j-r=o(m)$ zero letters by multiplying
each start by $2^{2j-r}$. This preserves $A=0$ and the target.
The new density is $1/2$. The input bounds the entropy by
length times $f$ of the density, up to a sublinear error,
uniformly for densities in $[q_0,1/2]$ for each $q_0>0$. Continuity
gives (3). A word and target determine the start. The bound
holds even for targets varying with $m$, by taking the
maximizing choice in each row.

If $h=o(m)$ then $e<0$ eventually and $q\to1/2$.
The assumed total and the bound on possible $z$ give a
target with log count at least
$m-\ell-h+e-o(m)=r f(q)-o(m)$. At near equality the same
input gives marginals tending uniformly to the prescribed
density after deleting $o(m)$ positions. Hence the mean
number of ones in the offending block differs from half
its length by $o(m)$, since only $o(m)$ letters there can
lie after the cut. This contradicts the fixed sign and
linear deviation on every word.

Now $h\gg m$ and $q$ stays strictly below $1/2$ since
$s\ge v>1/2$. If $\max(e,0)=o(m)$ the total log count is
at most
$$
 r f(q)+h-e+o(m)=m-\ell-r(1-H(q))+o(m),
$$
again impossible. We may therefore assume $h,e\gg m$.
In particular,
$$
             \theta s h-e=\theta k-\ell+o(m)\gg m.              \tag{4}
$$

## 3. The required suffix estimate

Use the constants
$$
 p=.77,\quad a=3/7,\quad \lambda=.01687,\qquad
 H_p(s)=-s\log p-(1-s)\log(1-p).
$$
Here $a$ denotes an interpolation parameter. The
continuation residue stays fixed. Put
$$
 C_0(s)=\frac{H(s)}{\theta s},\qquad
 C_1(s)=\frac{2H_p(s)/(\theta s)-a+2\lambda}{2-a},\qquad
 C(s)=\min(C_0(s),C_1(s)).
$$
Both functions decrease on $[v,1]$, as follows by
differentiating $H(s)/s$ and $H_p(s)/s$ on the interior.
Both are nonnegative there, since $2\log(1/p)/\theta>a-2\lambda$
(use $p^3<1/2$, $\theta<1.585$ and $2/(3\cdot1.585)>a-2\lambda$).
Also $C\le1$. We will show that the log number of possible
$z$ in this case is at most
$$
           \max\{h-e,(\theta s h-e)C(s)\}+o(m).                 \tag{5}
$$

The first branch gives the same contradiction as above.
For the second branch, $r/m=(s-1/2)/(s-q)+o(1)$.
Together with (3) it suffices to check
$$
 \frac{s-1/2}{s-q}f(q)
       <1-\beta-(\theta/2-\beta)C(s)
       \quad(0\le q\le1/2,\ v\le s\le1).                       \tag{6}
$$
The strict margin is uniform by compactness, and smaller
$\ell/m$ only increases the right side with $\ell/m$ in
place of $\beta$.

Here and in Section 6 the [finite checks](evidence/_index.md)
are part of the proof. For (6) use $C_0$ on $.63\le s\le .68$
and $C_1$ on $.68\le s\le1$, since $.63<v$.
On a rectangle, upper bound $H(q)$ by the tangent
$H_u(q)$ at the midpoint $u$ of the $q$ interval. In the
first range use $a=\lambda=0$ and replace $H_p(s)$ by
$H_w(s)$ for the midpoint $w$ of the $s$ interval, giving
an upper bound for $C_0$. In the second use $w=p$ and
the displayed $a,\lambda$. With $\theta_-\le\theta\le\theta_+$
the difference in (6) times $s(s-q)$ is bounded below by
$$
 (s-q)\left(
 s\left(1-\beta+\frac{(\theta_-/2-\beta)(a-2\lambda)}{2-a}\right)
 -\frac{1-2\beta/\theta_+}{2-a}H_w(s)
 \right)
 -s(s-1/2)\big(H_u(q)-\theta_-q\big).                           \tag{7}
$$
Use upper bounds for both negative logs defining each tangent.
The resulting polynomial is affine in $q$ and quadratic in $s$.
At both $q$ endpoints its three Bernstein coefficients on
the $s$ interval are positive on the certified subdivision.
The coefficients are its endpoint values and twice its
midpoint value minus their average. The checker covers the
two ranges by 19 and 298 rectangles respectively.

## 4. Separation in the binary group

Work modulo $2^n$. Once piece counts are fixed, a block
beginning at date $u_i$ of the $h$-letter suffix and ending
at cumulative odd count $b_i$ contributes $C_i P_i$ to the
starting residue of $z$, with $P_i$ its local numerator and
$C_i=-2^{u_i}3^{-b_i}$. This follows by splitting the residue
formula of Section 1 for all $n$ letters, including the
prescribed continuation.

Here is a separation fact also valid with either sign for
each $C_i$. Use a bounded number of terms ordered by increasing
$0\le u_i\le B$, with $0=b_0<b_1<\cdots$, all exponents
$O(m)$. For fixed $\tau>0$ let the variables range over
translated integer intervals of lengths $H_i$ with
$$
 \log H_i\le\theta(b_i-b_{i-1})-\tau m,\qquad
                  \sum_i\log H_i\le e-\tau m.                   \tag{8}
$$
For large $m$ distinct tuples give sums at circular distance
greater than $2^B$.

To prove this, keep just the nonzero differences $\Delta_i$
between a colliding pair, renumber them $1,\ldots,l$ and
put $u_{l+1}=n$. The bounds survive deletion. Let $D$ be
the representative of their sum with $|D|\le2^B$, and put
$$
                  z_i=D-\sum_{j\le i} C_j\Delta_j .
$$
For $i\ge1$ the remaining terms and the congruence give
$\nu_2(z_i)\ge u_{i+1}$. At three the last summand has
strictly smallest valuation by (8), so
$$
        -b_i\le\nu_3(z_i)=\nu_3(\Delta_i)-b_i
                       <-b_{i-1}-\tau m/\theta .
$$
Keep $z_0=D$ only when nonzero, in which case
$\nu_2(D)\ge u_1$ and $\nu_3(D)\ge0$.

Use coordinate forms at two and three and the first
coordinate followed by successive differences at infinity.
Each list is independent. The log product of their absolute
values for indices $i\ge1$ is at most
$$
 \sum_i(u_i-\theta b_i+\log H_i-u_{i+1}+\theta b_i)
                   =u_1-n+\sum_i\log H_i .
$$
The optional first coordinate adds at most $B-u_1\ge0$.
Thus the log product is at most $-\tau m$. Multiplying
the vector by $3^{b_l}$ makes it integral without changing
this product. Its height is at most $2^{O(m)}$.

Use the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
in dimension at least two. For fixed independent rational
forms at each of infinity, two and three, the nonzero integral
vectors with product at most the maximum coordinate height
to a fixed negative power lie in finitely many proper rational
subspaces. The height bound supplies such a power. Along any
infinite sequence one can fix the dimension, hence the forms,
and then a nontrivial rational linear relation on a subsequence.
This is impossible since the valuations at three differ
pairwise by a quantity tending to infinity, even after the
common scaling. Dimension one is excluded by the product
formula for a nonzero integer. This proves separation.

## 5. Partition and direct count

Call a time $i$ of the suffix a cut if
$\theta J_i(z)-i$ is less than every strictly later value
through $h$. Both endpoints are cuts by the prefix condition
and irrationality of $\theta$. Between consecutive cuts the
gain is positive and at most $b$, since the next cut is the minimum after
the current one and one step gains at most $b$. Each union
of consecutive such pieces has nonnegative gain on every
prefix. In a block of this form, length $d_i$ and count $k_i$,
write $W_i=\theta k_i$. Then
$$
 d_i\le W_i,\qquad
 0\le P_i/3^{k_i}=\tfrac13\sum_{c=1}^{k_i}
                   2^{i_c}3^{-(c-1)}\le d_i/3.                  \tag{9}
$$
The prefix just before each one gives the last inequality.

Fix a small $\eta>0$. Keep pieces longer than $\eta m$
individually as large blocks. Between them group successive
pieces until each group first reaches length $\eta^2m$.
These small blocks have length at most $(\eta+\eta^2)m$.
The leftovers, including those at either end, have total
length $O(\eta m)$, since there are $O(1/\eta)$ runs.
Specify their words at this cost. For fixed $\eta$ there
are $O(\eta^{-2})$ blocks. Their locations and counts have
only polynomially many profiles. Fix them and allow all
choices within each block satisfying (9) at the given
length and count, dropping any further restrictions.

We write $o_*(m)$ for errors whose ratios to $m$ can be
made arbitrarily small by first choosing $\eta$ small,
then $\tau$ small depending on $\eta$, then $m$ large.
In particular $O(\sqrt\eta m+\tau m/\eta^2)+O_\eta(\log m)$
is allowed. These choices do not affect the fixed margins
in Sections 1–3. For a set $I$ of blocks write $W_I=\sum_{i\in I}W_i$.

Two consequences of (8) will be used.

* With the other words fixed, the choices on $I$ putting
  $z$ in the required interval cost at most
  $(W_I-e)_++o_*(m)$ bits, where $x_+=\max(x,0)$.
* Let $F_I$ be the convolution of the uniform probability
  on an integer interval of length $2^B$ or $2^{B+1}$ with
  independent uniforms of lengths $3^{k_i}$ or
  $2(m+1)3^{k_i}$ pushed by the coefficients $C_i$ for
  $i\in I$, allowing either sign. With counting norms,
  $$
       \log\|F_I\|_2\le-\tfrac12(B+\min(e,W_I))+o_*(m).         \tag{10}
  $$

Indeed choose $0\le w_i\le W_i$ of sum $\min(e,W_I)$.
Split each numerator interval of length at most
$2(m+1)3^{k_i}$ into intervals of lengths
$2^{t_i}$ with $t_i=\max(0,\lfloor w_i-2\tau m\rfloor)$,
allowing a shorter last one. Terms with $t_i=0$ are fixed
within their cells. The others satisfy (8) because each
increment in cumulative count includes the chosen block.
If any such terms remain, their total log length is
at most $e-2\tau m$. Specifying the cells costs at most
$W_I-\sum_{i\in I}t_i+O_\eta(\log m)$ bits. In each cell
tuple separation allows at most one numerator tuple in
the target interval. Use Section 1 to recover the words.
This proves the first assertion.

For the second, at any prescribed output split the target
uniform interval into at most two parts of length $2^B$.
For each cell tuple and part, separation allows at most
one full input tuple, including the target variable since
$2^B<2^n$. Each has probability at most $2^{-B-W_I}$.
The same cell count bounds the maximum mass by
$2^{-B-\min(e,W_I)+o_*(m)}$, proving (10) by total mass one.

Write $G$ for the width of all large blocks. They have
total length $G+O_\eta(1)$ by their bounded gains.
If $G\ge e$, use the first assertion on the large blocks
and allow one bit per other letter, giving $h-e+o_*(m)$.
Otherwise put
$$
 E=e-G,\quad D=\sum_{\rm small}d_i,\quad L=\sum_{\rm small}W_i,
 \qquad R=L-E,\qquad s'=L/(\theta D).
$$
By (4), $R=\theta s h-e+o_*(m)\gg m$ for sufficiently
small parameters. Hence $D\gg m$. The large blocks have
density $v+o(1)$ in aggregate when their length is linear.
More directly $G$ differs from their length by $O_\eta(1)$,
and the leftovers have length $O(\eta m)$, so
$s'\ge s-O(\eta)-o_\eta(1)$.

Use the first assertion on the large blocks together with
small blocks of total width at most $E$. Charge each remaining
block at most $d_i H(k_i/d_i)$ bits by the binomial bound.
To maximize the saved charge, take small blocks in decreasing
order of charge divided by width, allowing a fraction of
the last block for the moment. Moving width to a higher
ratio cannot decrease the saving, so this saves at least
as much as taking the common fraction $E/L$. Dropping the
fractional block costs $O(\eta m)$. Concavity now gives
the log bound
$$
 \frac{R}{L}\sum_{\rm small}d_i H(k_i/d_i)+o_*(m)
               \le R C_0(s')+o_*(m).                            \tag{11}
$$
When $E\le R$ this suffices for $h-e+o_*(m)$.
Indeed $H(s')\le 2-\theta s'$ by the tangent at $3/4$.
Since $H(s')\le1\le\theta s'$ and $E\le L/2$,
$$
 E(\theta s'-H(s'))\le L(1-H(s')),
$$
which gives $RC_0(s')\le D-E=h-e+o_*(m)$.
For $E>R$ we need the alternative $R C_1(s')+o_*(m)$.

## 6. A convolution estimate on trits

Let $r_0=7/5$, so $a=2/r_0-1=3/7$. Take independent
positive gaps of law $p(1-p)^{g-1}$ for $p=.77$.
On the group of residues modulo $3^j$ let $Y_j$ denote
the law of
$$
             \sum_{c=1}^j3^{c-1}2^{-g_1-\cdots-g_c}.
$$
Use normalized probability norms on functions in this section,
with convolution by a measure summing against its actual masses.
We claim
$$
                  \|f*Y_j\|_2\ll 3^{\lambda j}\|f\|_{r_0}.      \tag{12}
$$

Set $M=3^7$. At $j\ge7$ define unnormalized measures on
residues modulo $3^{j-7}$ by
$\mu_{j,y}(v)=Y_j(y+Mv)$ for $0\le y<M$.
Let $A_j(y)$ be their convolution operator norms from $r_0$
to two. They vanish at multiples of three. For a nonnegative
vector $z$ vanishing at such states and each unit $y$ put
$$
 U_{y,d}(z)=
 \sum_{\substack{g\ge1\\2^g(y+dM)\equiv1\bmod3}}
     p(1-p)^{g-1}
     z\left(\frac{2^g(y+dM)-1}{3}\bmod M\right),\quad d=0,1,2 .
$$
Define $\mathcal A z(y)$ to be the same type of norm for
convolution on three points with these three masses, and
set it to zero at nonunits. The operator is monotone and
homogeneous since nonnegative kernels can be tested on
nonnegative functions.

We have $A_{j+1}\le\mathcal A A_j$. Indeed, after the first
gap the random residue has the form $2^{-g}(1+3Y'_j)$,
where $Y'_j$ is an independent sample of law $Y_j$.
Fixing the low eight trits at $y+dM$ requires exactly the
condition and the low seven-trit state in the sum above.
Above those trits the action on the remaining variable is
multiplication by $2^{-g}$ followed by translation. These
preserve the convolution norm. Thus the high part for digit
$d$ has norm at most $U_{y,d}(A_j)$ by the triangle inequality.
For an input function split by its low digit, the high output
at each low digit is a sum over low input digits. Each term
is convolution by the corresponding high kernel translated by
the carry. Its two-norm is bounded by the kernel norm times
the $r_0$-norm of the input section. Apply the three-point
norm to the vector of these input norms. The normalized norms
factor over sections, proving the assertion without any
independence assumption on higher digits.

The [integer certificate](evidence/_index.md) gives a vector
$z$ positive on the 1,458 units and zero elsewhere with
$\mathcal A z\le1.0187 z$. Here are the exact tests.
For each mass sum the first 32 terms, add
$(1-p)^{32}\max z$ and round up to an integer $u_d$.
Round $1.0187 z(y)$ down to $V$. Put
$A=(\sum u_d)^2$, $B'=3\sum u_d^2-A$. The tests give
$2A>B'\ge0$ and $V>0$. For a three-point real function
$g$ the squared output norm is
$$
            A(\mathbb E g)^2+(B'/2)\operatorname{Var}g .
$$
This follows by expansion since both nonzero shifts give
the same sum of pairwise products. A nonnegative maximizer
on the $r_0$ unit sphere has no zero component. Increasing
one would give a linear improvement from the positive mean
coefficient and only higher order cost. Stationarity gives
$$
    c g_i^{r_0-1}-(B'/2)g_i=(A-B'/2)\mathbb E g,\qquad c>0,
$$
where positivity of $c$ follows by multiplying by $g_i$
and averaging. Strict concavity of the left side as a
function of $g_i$ gives at most two distinct entries.
By homogeneity and symmetry it suffices to test $(1,1,x^5)$
for $x\ge0$. Raising the squared inequality to the seventh
power, the checker proves positivity of
$$
 81V^{14}(2+x^7)^{10}
          -\left(A(2+x^5)^2+B'(1-x^5)^2\right)^7              \tag{13}
$$
for every state. Substitution $x=t/(1-t)$ and multiplication
by $(1-t)^{70}$ converts each coefficient of $x^i$ into
a Bernstein coefficient after division by $\binom{70}i$.
Exact midpoint subdivision gives only positive coefficients
on a finite cover. No numerical approximation to the norm
is used as an upper bound.

Since $A_7$ is bounded, iteration gives
$A_j(y)\ll(1.0187)^{j-7}z(y)$. Split inputs and outputs
again, now by their $M$ low classes. The remaining low-class
convolution has norm at most
$M^{1/r_0-1/2}\sum_y A_j(y)$ by the triangle inequality
and comparison of normalized norms on $M$ elements.
As $1.0187<3^\lambda$ by rational log bounds and $M$ is
fixed, this proves (12), increasing the constant for $j<7$.

## 7. Transfer to the binary group

Return to counting norms. On a block satisfying (9) of
length $d$ and count $j$, put $\Omega=3^j$ and $M'=m+1$.
Give the allowed words their original independent $p$-biased
masses and let $\mu$ be the resulting measure on numerators,
supported on $0\le P<M'\Omega$. Modulo $\Omega$ it is dominated
by the push of $Y_j$ by $2^d$. Indeed, reading backwards to
successive ones gives $2^{-d}P=\sum_c3^{c-1}2^{-g_1-\cdots-g_c}$,
and discarding the probabilities of unused zeros can only
increase the mass. Let $U$ be uniform probability on the
integers $0\le t<\Omega$. For a coefficient $C$ modulo $2^n$
write $C\mu$ for the push by multiplication. For $f\ge0$,
$$
 \|f*(C\mu)\|_2
 \ll (M'+1)^{a/2}\Omega^\lambda
       \|f\|_2^{1-a}\|f*(CU)\|_2^a .                            \tag{14}
$$

First take the integer line with $C=1$ and $f$ supported on
$M'\Omega$ consecutive integers. For each residue $u$ modulo
$\Omega$ fold $f$ to $g(u)=(\sum_i f(u+i\Omega)^2)^{1/2}$.
Folding the convolution gives at most the convolution of
$g$ with the reduced measure, since carries merely shift the
index $i$ and the two-norm satisfies the triangle inequality.
Using (12) in counting norms gives
$$
 \|f*\mu\|_2\ll
 \Omega^{\lambda+1/2-1/r_0}\|g\|_{r_0}
 \le\Omega^{\lambda-a/2}\|f\|_2^{1-a}\|f\|_1^a .
$$
Here $\|g\|_2=\|f\|_2$, $\|g\|_1\le\|f\|_1$, and interpolation
is Hölder's inequality. Use
$\|f\|_1=\|f*U\|_1\le\sqrt{(M'+1)\Omega}\|f*U\|_2$.
For general finite support split into successive intervals of
length $M'\Omega$. Outputs overlap at most twice. Sum squares
by Hölder, bounding the sum of squared smoothed norms by
the full squared smoothed norm using positivity.
Finally on each coset of the subgroup generated by $C$
copy the function in $C$ order onto arbitrarily many periods
on the line and extend by zero. Squared norms divided by
the number of periods converge to the corresponding squared
norms on the coset because the kernels have fixed finite
support in this limit. Sum over cosets by Hölder to get (14).

## 8. Two independent choices

Retain $E>R$ in Section 5 and put $W=R/(2-a)$, $t=aW$.
Split the small blocks into families $B_1,B_2,A$ in
proportions $W/L,W/L,1-2W/L$. These are feasible since
$2W<2R<L$. Require both lengths and widths to agree with
these proportions up to $O(\sqrt\eta m)$. Independent
assignment with the indicated probabilities gives variance
$O(\eta m^2)$ for each sum, by the maximum small block
length. Chebyshev's inequality for the six sums gives a
choice for each fixed profile. Include the large blocks in
$A$ as well. Then
$$
 W_{B_j}=W+o_*(m),\qquad W_A=e-t+o_*(m).
$$
Once both $B_j$ choices are fixed, the first assertion
of Section 5 bounds the number of completions by $A$ by
$2^{o_*(m)}$. Write $\nu_j$ for the convolution of the
measures $C_i\mu_i$ from Section 7 for $i\in B_j$.
These are subprobabilities. Each pair of underlying choices
has the same weight
$$
                    2^{-2W H_p(s')/(\theta s')+o_*(m)},         \tag{15}
$$
by the length and width proportions, regardless of collisions
among the sums.

Put $D_0=2^B$, $V_i=(m+1)3^{k_i}$. Let $F$ be the convolution
of the uniform probability on $0\le u<2D_0$ with
the pushes by $C_i$ of the uniforms on $0\le u<2V_i$ for $i\in A$.
Then
$$
                    \log\|F*\nu_j\|_2
                          \le -n/2+\lambda W+o_*(m).            \tag{16}
$$
Indeed apply (14) successively to the blocks of $B_j$.
Taking logs gives an average over independent choices to
replace a block by its pushed uniform of length $3^{k_i}$
with probability $a$, or omit it with probability $1-a$.
The added cost is $\lambda W_{B_j}+O_\eta(\log m)$.
If a kernel vanishes there are no successful pairs and
we can stop. The expected width of replacements is
$t+o_*(m)$ and its mean absolute deviation is $O(\sqrt\eta m)$
by the variance bound. Together with $A$ the total width
differs from $e$ by $o_*(m)$ in first absolute mean.
Now apply (10) to obtain (16). The same estimate holds
if either distribution is reflected through zero since
(8) allows arbitrary coefficient signs and translated intervals.

For a successful pair with sums $x_1,x_2$ there is a fixed
constant $c_0$ from the interval and frozen data such that
in the binary group
$$
               x_1+x_2-c_0=u-\sum_{i\in A}C_iP_i,
                 \qquad 0\le u<D_0,\quad 0\le P_i<V_i .
$$
For independent $F_1,F_2$ of law $F$, the probability that
$F_1-F_2$ equals this particular difference is at least
$$
        (4D_0)^{-1}\prod_{i\in A}(4V_i)^{-1}
                         =2^{-n+t+o_*(m)} .
$$
Each integer difference of absolute value below $V_i$
has at least $V_i$ representations in two copies of the
doubled interval, and likewise for $D_0$. Pushing these
representations into the group preserves the lower bound.
On the other hand, sum the probability of
$x_1-F_1=c_0-x_2-F_2$ over all pairs with their weights.
By Cauchy–Schwarz applied to these two convolution laws and
(16) it is at most $2^{-n+2\lambda W+o_*(m)}$.
Consequently the successful pairs have total mass at most
$2^{-t+2\lambda W+o_*(m)}$. Divide by (15) and include
the completion cost. The log count is at most
$$
 W\left(2H_p(s')/(\theta s')-a+2\lambda\right)+o_*(m)
                     = R C_1(s')+o_*(m).
$$
Taking the better of this and (11), using monotonicity
and continuity at $s'\ge s-O(\eta)-o_\eta(1)$ and
then (4), proves (5). More explicitly, for any prescribed
positive error times $m$, fix the two small parameters so
the total limiting error is smaller, then take $m$ large.
The number of profiles is polynomial at fixed parameters.
Thus Section 3 contradicts the assumed bad sequence and
proves the rapid additive estimate.

## 9. Thin slices and the common image

Stirling's formula gives an inverse polynomial bound for
$\pi_k$ throughout the stated square-root range since
$1-H(k/m)=O((k/m-1/2)^2)$. Division by any $\pi_k\ge m^{-A}$
after increasing the power in (1) gives the relative estimate.
For the log count the upper bound follows from the additive
one. For the lower bound force $d=|2k-m|=o(m)$ first letters,
all ones if $2k>m$, all zeros otherwise. They select a single
residue $u_0\bmod 2^d$. Taking $0\le u_0<2^d$ and writing
$u=u_0+2^d w$, the site at time $d$ is
$$
 T^d(x_0+3^K u_0)+3^{K+J_d}w,\qquad 0\le w<2^{m-d}.
$$
The new exponent is sublinear and the remaining count is
exactly $(m-d)/2$. Since $\ell\le\gamma(m-d)$ eventually,
the typical estimate in Section 1 gives
$\gg 2^{m-d-\ell}/\sqrt m$ successes, as required.

For the obstruction choose fresh lengths and count
$$
 j=\lfloor(m-k)/2\rfloor,\qquad h=k-j,\qquad r=m-h .
$$
Thus $j,h=m/4+o(m)$, $r=3m/4+o(m)$, $j/r\to1/3$.
Set $A=3^j x_0/2^r$ and $Q=3^{j+K}$. Choose
$A+Q/4\le z<A+Q$ with $3\nmid z$ and $z\equiv-1\bmod 2^h$.
There are many such choices since $\theta j-h\gg m$ and
the progression cycles through the residues modulo three.
The next $h$ departures are odd by
$T^i z+1=(3/2)^i(z+1)$ through $i=h$.

Take an even integer $c\ge0$ with $x_0+2^r c\equiv1\bmod3^K$.
Then $z'=z+3^j c$ is an odd positive unit modulo three.
Use [[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505 (2)]]
with target $z'$, length $r$, count $j$, strict arrival
exponent zero, gap bound $r$ and start class one modulo
$3^{\max(1,K)}$. The modulus is subexponential, the gap
bound tends to infinity, and $1/3$ is interior to the
allowed range since $1/3<v$ and $f(1/3)=2b/3>0$.
Uniformly in this target, the lower bound gives at least
$$
                  2^{r f(j/r)-o(m)}=2^{bm/2-o(m)}
$$
starts. Translate each back by $2^r c$, preserving its
first $r$ departure bits, so its target becomes $z$.
Indeed for its word $D$ the translated start equals
$2^r3^{-j}(z-2^{-r}P_D)$. Since
$0\le2^{-r}P_D/Q\le2^{-j}<1/4$, it is at least
$x_0$ and less than $x_0+2^r3^K$ and is congruent to $x_0\bmod 3^K$.
These starts are positive and distinct within the sample.
All have count $k$ and the same image $T^h z$ at time $m$.
This gives one lower bound for every continuation length.
The average over the $2^\ell$ residues gives the other,
since $\binom mk=2^{m-o(m)}$. This proves (2).
