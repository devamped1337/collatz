---
name: theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_proof
desc: |
  Separate products of Taylor coefficients by binary valuation.
  Translate toward one later state at infinity and pair each
  ordinary coefficient with its original at the finite places.
  At an exact zero a leading coefficient or a derivative saves
  one of the required factors.
tags: []
sources: []
created: 2026-12-25T22:02:25Z
updated: 2026-12-25T22:02:25Z
---

# theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_proof

***

Use the notation of
[[theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_index|the polynomial tests]].
All logarithms are binary. Enlarge $S$ by $2,3$ for the local
proof. This preserves every violation. Use $|p|_p=1/p$.
The only imported estimate is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

## 1. Two kinds of witnesses

Write $J_t$ for the number of odd departures before $t$ and
$g_t=3^{J_t}2^{-t}$. Choose one witness for each marked date.
We reduce these to polynomials $Q$ of two kinds, always using
the original tuple. Write $X=(x_{a_j})_j$, $h=\log\|Q\|_\infty$.

- In type I, $Q(X)\ne0$ and
  $P=V(Q(X))>Bh+CD+eH/2$. Here $P$ denotes precision.
- In type II, $Q(X)=0$ and
  $Q((x_{a_j}+g_{a_j}Y)_j)$ is a nonzero polynomial in $Y$.
  Also $E>FD+eH$ and $h\le\delta(e)H+O_d(1)$.

Condition (i) gives type I directly. Under (ii), take a
partial derivative of least order nonzero at $X$ and undo its
last differentiation. The resulting polynomial $Q$ vanishes
at $X$ with a nonzero first partial there. Such a derivative
exists in characteristic zero. Differentiation costs at most
a factor $d!$ in coefficient size.

If the polynomial along the displayed line is identically
zero, then
$$
                 \sum_j g_{a_j}\partial_j Q(X)=0 .
$$
Choose the latest date $a_j$ with a nonzero partial.
There must be at least two such dates, and all are distinct.
Multiply by $2^{a_j}$. Every earlier term has binary valuation
greater than $CD+eH$, so the same holds for $\partial_j Q(X)$
since its multiplier is odd. This partial gives type I in
place of $Q$ for large $H$, since $B\delta(e)<e/2$.
Otherwise we have type II.

In type I, $P\le dH+h+\log B$. Since $B-1\ge d$ and
$C\ge d$, a violation implies
$$
          h\le H+O(1),\qquad dE>eH/2-\log B .
$$
In type II we have $E>H/2$ since $F\ge1$. Thus every large
mark has $h\le H+O(1)$ and $E\ge cH$ with $c=e/(4d)$.

## 2. Selecting dates

Take marks of heights in $[M,2M]$ separated by more than
$GM$, where $G=2A+3$, in an interval of length $LM$.
It suffices to bound the cardinality for each type. A maximal
separated sublist then gives the asserted cover.

Fix a type and a number $l$ of tests to be specified. From
sufficiently many such marks use the first, at $s$, as origin.
Choose $l$ more marks at $t_1<\cdots<t_l$, then a last one
at $t_*$. For any prescribed $K$ we can require for
$T_i=t_i-s$, $T_*=t_*-s$ that
$$
     \left|v_*T_*+\sum_{i=1}^l v_iT_i\right|>KM             \tag{4}
$$
for every nonzero integer coefficient list bounded by $ld+1$
in absolute value. Indeed add offsets in order. Each forbidden
combination with nonzero new coefficient rules out one interval
of length at most $2KM$, hence at most $1+2K/G$ marks.
The number of combinations at each stage is bounded in terms
of $l,d$. Take the first available later mark at every step.
The number needed is independent of $L,S$.

Suppose the selection occurs along $M\to\infty$ for fixed
$L,S$. Use subscripts $i$ for the tests and $a_{ij}$ for
their argument dates. Each argument lies between $s$ and
$t_*$ since $|a_{ij}-t_i|\le2AM$. Throughout this interval
$m_t\ge cM$ by the mark at $s$. Normalize by
$$
 f_t=2^{-\lfloor m_s\rfloor}g_s/g_t,\qquad
 Z_t=f_t x_t,\qquad U=Z_{t_*}.
$$
We have $1\le Z_s<2$. Each increment is zero or $f_t/3$,
so each ratio is at most $1+1/(3x_t)$. Multiplying at most
$LM$ ratios gives $1\le Z_t\le3$ for large $M$ and
$\log f_t=-m_t+O(1)$. From each individual argument onward
the floor is at least $E_i$. Summing the increments gives
$$
 |Z_{a_{ij}}-U|\le 2^{-E_i+o(M)},\qquad
 |\xi_{ij}|\le 2^{D_i+o(M)},\qquad
 \xi_{ij}=(Z_{a_{ij}}-U)/f_{a_{ij}} .                         \tag{5}
$$
No upper bound on intermediate heights was needed.

## 3. Products and their ranks

For separate indeterminates $Y_j$ take the coefficients
$$
 f_{t_i}^d Q_i\big((x_{a_{ij}}+Y_j/f_{a_{ij}})_j\big)
       =\sum_{|\alpha|\le d} V_{i\alpha}Y^\alpha .
$$
An option $V_{i\alpha}$ has weight $w_i=d-|\alpha|$.
In type II add an option $1$ of weight zero at each index.
The ordinary coefficients have the form
$$
 V_{i\alpha}=L_{i\alpha}N_{i\alpha}(X_i),\qquad
 L_{i\alpha}=f_{t_i}^d\prod_j f_{a_{ij}}^{-\alpha_j},
 \qquad N_{i\alpha}=\partial^\alpha Q_i/\alpha! .
$$
By the binomial formula $N_{i\alpha}$ has integer coefficients
of log size at most $h_i+O_d(1)$ and degree at most $w_i$.
Translating all variables by $-U$ changes $V_{i\alpha}$ to
$\widetilde V_{i\alpha}=L_{i\alpha}N_{i\alpha}(\xi_i)$.

For an integer cutoff $k\ge0$ use the span of the list
$$
      U^j\prod_{i=1}^l V_i,\qquad
      j\ge0,\qquad j+\sum_i w_i\le k,                         \tag{6}
$$
choosing one option per test. Work on one subsequence where
each fixed rational combination of the countable list across
all $k$ is eventually zero or eventually nonzero. To obtain
it, retain an infinite set of zeros or nonzeros at each step
and take the diagonal. Take limits also of $H_i,E_i,h_i$,
$m_{t_*}$, and in type I $P_i$, all divided by $M$.
Use bars for these limits and the corresponding ones for
$D_i$. Ranks are over the rationals on sequences modulo
eventual equality. Multiplication by an eventually nonzero
sequence preserves rank.

The spaces with different $(j,w_1,\ldots,w_l)$ form a direct
sum for $K$ sufficiently large in terms of $l,d,r,A$ only.
Indeed divide any fixed combination in one such space by
$U^j\prod_i f_{t_i}^{w_i}$. Each remaining product uses at
most $l$ integers of log size at most $2(d+1)M+O(1)$ and
at most $ld$ ratios $f_{t_i}/f_{a_{ih}}$ whose exponents
of two and three have absolute value at most $2AM$.
Multiplying by $6^{\lceil 2AldM\rceil}$ and a fixed
denominator clears the sum. The resulting integer has log
size at most
$$
          (2l(d+1)+4Ald\log 6)M+O(1)
$$
when nonzero. Thus a nonzero part before division has binary
valuation within $K_0M$ of
$$
           j v_2(U)+\sum_i w_iT_i .
$$
Take $K_0>2l(d+1)+4Ald\log 6+2ld+1$, absorbing the
$\lfloor m_s\rfloor$ in $v_2(f_{t_i})$. The fixed rational
coefficients affect only the onset.

Now $|v_2(U)-T_*|\le2M$. Choose $K>2K_0+2(ld+1)+1$.
For two different tuples with $|j-j'|\le ld$, (4)
separates the displayed centers by more than $2K_0M$.
For $|j-j'|\ge ld+1$ the separation is at least
$(ld+1)(T_*-2M)-ldT_*>2K_0M$. A unique least valuation
cannot cancel. This proves the direct sum with $K$ independent
of $k$. Write $r_w$ for the rank at $j=0$. At any allowed $j$
the same rank applies.

## 4. Pairing the bases

At the finite places use one common basis of ordinary products
in (6), allowing the extra ones in type II. At infinity start
from bases within each tuple and translate the chosen products
by replacing each coefficient with its translated version.
Keep $U^j$ and the extra ones unchanged. This gives a basis of
the entire space (6). Indeed the binomial formula changes
each representative only by terms with strictly larger $j$.
Each lost unit of weight adds one power of $U$, so these terms
stay within (6). By the direct sum this change is triangular
with diagonal one. This argument also applies to sums within
one tuple. It does not require translation to preserve a
relation among dependent representatives.

For type I take the same products before translation at both
sets of places. For a paired factor the log of the product of
absolute values at the places is at most
$$
    h_i+w_iD_i-\mathbf1_{\{w_i=d\}}P_i+o(M).                 \tag{7}
$$
Indeed $L_{i\alpha}$ is supported at two and three, so it cancels
across the places. The integer $N_{i\alpha}(X_i)$ costs at most
zero at the finite places and saves $P_i$ when $\alpha=0$.
At infinity use (5) on $N_{i\alpha}(\xi_i)$. The same bound
without $P_i$ holds for ordinary paired factors and the extra
ones in type II. The reference $U^j$ costs at most $jm_{t_*}$
in total by the same cancellation.

For type II, the polynomial obtained by setting all $Y_j=Y$
has zero constant and positive degree $k_i$ by Section 1,
since $1/f_{a_{ij}}$ is a common multiple of $g_{a_{ij}}$.
Pass to fixed $k_i$ on a subsequence. Its leading coefficient
and weight are
$$
       W_i=\sum_{|\alpha|=k_i}V_{i\alpha}\ne0,\qquad
       w_i^*=d-k_i\le d-1.
$$
The corresponding sum of translated coefficients is still
$W_i$. For each translated coefficient we have
$$
 \begin{aligned}
 \log|\widetilde V_{i\alpha}|
 &\le -dH_i+\sum_j\alpha_j m_{a_{ij}}
      +h_i+w_iD_i+o(M)\\
 &\le h_i-w_i E_i+o(M)
 \end{aligned}
$$
with $\log 0=-\infty$. The translated scalar polynomial
vanishes at $U$. Each term of degree below $k_i$ has weight
at least $w_i^*+1$, and $1\le U\le3$. Isolating the leading
term gives
$$
           \log|W_i|\le h_i-(w_i^*+1)E_i+o(M).
$$
At the finite places any nonzero individual summand has log
cost at most $dH_i-k_i E_i+O(1)$ by its unit and integrality.
Pairing one such summand with $W_i$ at infinity therefore
costs at most
$$
                    h_i+dD_i-E_i+o(M).                       \tag{8}
$$

Call a weight tuple eligible if some $w_i=w_i^*$. Choose
just one such index in it. Let $R$ be the rank at the other
weights omitting this index. Begin the real basis before
translation with $W_i$ times a product basis on those other
indices, including the common power $U^j$. These $R$ elements
are independent and $r_w\le bR$ since there are at most $b$
options for the missing factor. Complete with ordinary products.
For each occurrence of $W_i$ choose a summand so the resulting
ordinary products still give a basis. Indeed in any fixed
coordinates on this tuple the nonzero determinant expands by
multilinearity as a sum of the determinants for these choices.
Use one nonzero choice at all finite places. Thus (8) applies
to at least $r_w/b$ positions. All other factors still have
their original paired bounds. In ineligible tuples simply
pair the same ordinary products.

## 5. The rank inequalities

For each fixed $k$, the sum of log products over the bases
is at least $-o(M)$. To see this, use the ordinary finite
basis values as coordinates. Both bases are fixed rational
linear forms on these coordinates by extraction and Section 4.
Multiplying the vector by one common denominator supported on
two and three leaves the product over the places unchanged.
The resulting integer vector has log maximum norm $O_{k,L}(M)$
with other parameters fixed. Indeed all offsets from $s$ are
at most $LM$, and only a fixed number of factors of bounded
degree occur.

In dimension at least two the imported theorem puts nonzero
integer vectors with product at most their maximum norm to
any fixed negative power in finitely many proper rational
subspaces. Here the forms are independent at every place.
A negative linear margin along a subsequence would give such
a power by the norm bound. A recurring proper subspace would
give a fixed relation infinitely often, impossible for a basis
on the extracted sequences. In dimension one the product
formula gives a fixed positive lower bound for the product
since the cleared coordinate is integral. Rank zero contributes
nothing.

Divide by $M$ and take limits in the upper estimates for each
fixed $k$. Sum only the resulting inequalities with weights
$q^k$, $0<q<1$. The ranks grow at most linearly in $k$, so
even with a factor $j$ these series converge. After dividing
by the sum of weighted ranks the law of $w$ has mass
proportional to
$$
                 r_w q^{\sum_i w_i}.
$$
Indeed summing over $j$ and the unused weight gives a factor
$(1-q)^{-2}$. The mean of $j$ is $q/(1-q)$. The total mass
is positive by the product of the constant coefficients in
type I or the extra ones in type II.

**Type I.** From (7) and $\overline m_{t_*}\le2$ we get
$$
 \sum_{i=1}^l\mathbb E\left[
  \mathbf1_{\{w_i=d\}}\overline P_i-\overline h_i-w_i\overline D_i
 \right]\le\frac{2q}{1-q}.                                   \tag{9}
$$
Given other weights of positive marginal mass, let $R$ again
be the rank omitting $i$. For $w_i=v$ the rank is at most
$N_vR$, where $N_v$ counts indices $\alpha$ with $|\alpha|=d-v$.
At $v=d$ the rank is $R$ by the single nonzero constant option.
We have $\sum_v N_v=B$ and $\sum_v vN_v=C$, since $(\alpha,v)$
runs through the weak compositions of $d$ into $r+1$ parts.
After dropping common powers of $q$, the conditional numerator
on the left for index $i$ is at least
$$
     R\big(q^d\overline P_i-B\overline h_i-C\overline D_i\big).
$$
The denominator is at most $BR$. The bracket at $q=1$ is at
least $e\overline H_i/2$, and
$\overline P_i\le(d+1)\overline H_i$. Choose $q<1$ with
$(1-q^d)(d+1)<e/4$. Since $\overline H_i\ge1$, each expectation
is at least $e/(4B)$. Taking $l$ with $le/(4B)>2q/(1-q)$
contradicts (9).

**Type II.** Take $q=1/(32b)$ and $l=n$. Given the other
weights, the rank at $w_i^*$ is at least $R$ by multiplication
by $W_i$. The conditional denominator is between $R$ and $bR$
using the extra one. Thus the conditional probability of
$w_i=w_i^*$ is at least $q^{d-1}/b$. This holds when conditioning
only on earlier weights by averaging. The mass of ineligible
tuples is at most $(1-q^{d-1}/b)^n\le\exp(-2)<1/2$.
Also $\mathbb E w_i\le bq$, since $v q^v\le q$ for each
positive integer weight and the sum of ranks over weights
is at most $bR$.

An eligible tuple saves at least $1/(2b)$ per position on
average by (8) and $\overline E_i\ge1/2$. Allow a cost
$d\max_i\overline D_i$ for its one special factor on top
of the ordinary bounds. Since $\overline D_i\le 2/F$ and
$\overline h_i\le2\delta(e)$, the summed inequality gives
$$
 \frac1{4b}
 \le \frac{2q}{1-q}+2n\delta(e)+\frac{2(d+nbq)}F
 \le \frac2{32b-1}+\frac1{32b}+\frac1{16b}
 <\frac1{4b}.
$$
This contradiction completes the local proof. Both choices of
$l$ and hence the selection constants precede $L,S$.

## 6. Neighborhoods on an escape

For dyadic $M\ge1$, high marks with $M\le m_t<2M$ lie in
$I_M=\{t:cM\le\mu_t\le2M\}$. This is an interval since
$\mu_t$ is nondecreasing. These intervals have bounded overlap
depending on $c$, and only $M\le m_N/c$ contribute. Partition
each into parts of length $LM$ with a possible final shorter
part. For fixed $L\ge1$ and all sufficiently large $M$, the
local cover enlarged by $2RM$ costs $O(M)$ integer dates per
part, including any spill beyond the part. The constant is
independent of $L$. Summing costs $O(N/L)+O(m_N)$ by bounded
overlap and the geometric sum of scales.

For fixed $L$ the remaining bounded heights cost only a bounded
number of dates on the fixed escape. Thus for a constant $K'$
independent of $L$ the positive part of the count minus $K'm_N$,
divided by $N$, has upper limit $O(1/L)$. Let $L$ grow.

## 7. Coefficient thresholds

Use the block end as horizon. For the lower bound take $e>0$
so small that $e(1+\theta)/B<\eta$. For (3) use $e=u$.
Apply the local bound for each tolerance with diameter
parameter $4A$, scale $M=(1-\theta)m$, and interval multiplier
$L/(1-\theta)$. Indeed every tested maximum has height in
$[M,2M]$ and the diameter is at most $2Am\le4AH$.
Enlarge each covering interval by $Am$ on both sides. This
discards $O(m)$ centers uniformly in $L,S$, with the onset
allowed to depend on both.

At the remaining centers $D\le2\theta m$. Absence of (i)
gives $a\le Bh_a+2C\theta m+e(1+\theta)m$. Direct evaluation
also gives $a\le h_a+dH+\log B$. These prove (1), with no
choice of exceptional set depending on $a$.

Put $Q=p^{\lceil a/\log p\rceil}$, so $2^a\le Q<p2^a$.
The coefficient vectors in
$\{0,\ldots,\lfloor Q^{1/B}\rfloor\}^{B}$ outnumber the
residues modulo $Q$. Two values coincide modulo $Q$. Their
difference gives a nonzero polynomial of log coefficient
size at most $(\log Q)/B$. Its value is divisible by $Q$.

In one variable write $y$ for the site. If $y>Q^{1/(d+1)}$,
the value cannot be zero. After removing a power of the variable
an integer root would divide a nonzero constant coefficient of
absolute value less than $y$. For $2\le y\le Q^{1/(d+1)}$,
write $Q$ in base $y$ through the first $d$ digits and put
the remaining quotient $\lfloor Q/y^d\rfloor$ at degree $d$.
Each digit is less than $y\le Q/y^d$. This gives value $Q$
with log coefficient size at most $\log Q-dH$. At $y=1$
use the constant $Q$. This proves (2).

For (3) the difference polynomial above has log coefficient
size at most $\delta(u)m/2+(\log p)/B\le\delta(u)H$ for large
$m$, uniformly in the stated range of $a$. The hypothesis on
$\theta$ gives $E>FD+uH$ and every pair distance exceeds
$CD+uH$, since $F\ge C$. A zero value would mark a maximizing
date by (ii). Thus its value is nonzero and (3) follows.
