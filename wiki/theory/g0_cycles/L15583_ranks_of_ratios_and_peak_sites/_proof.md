---
name: theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/_proof
desc: |
  Compress weighted valuation columns to a square matrix
  with large trace. For the field estimates use a power
  series for a product of shifted roots and a binary test
  that forces a nonzero coefficient beyond its polynomial
  part.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/_proof

***

Use the notation of
[[theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/_index|L15583]].

## 1. Laps and heights

Write $A_{i,j}=\sum_{0\le s<j}g_{i+s}$. Iteration gives
$$
 2^{A_{i,j}}X_{i+j}=3^j X_i+Q C_{i,j},\qquad
 C_{i,j}=\sum_{0\le s<j}3^{j-1-s}2^{A_{i,s}}.
$$
On a lap $x_i=C_{i,p}/(2^S-3^p)$. The denominator before
reduction is prime to six. The first and last terms show that
$C_{i,p}$ is odd and prime to three. The common divisor with
$2^S-3^p$ is independent of $i$ by the one-step identity.
A repeated label forces the same outgoing gap by oddness,
then the same future. Primitivity rules this out. Conversely
a smaller period of the gaps would force the labels to repeat
by the formula just proved. A nontrivial positive integer lap
omits the fixed point one, so multiplication of $3+1/x_i$
puts the total strictly between $p$ and $2p$ in binary logs.

On a lap we have
$$
               p\le M\le p3^p2^{2p},\qquad Q\le M.
$$
The first lower bound follows from distinctness and common
sign. If positive labels were all below one, every $3+1/x_i$
would exceed four. At a negative label of smallest magnitude
$u$ the next label gives $3u-1\ge2u$. Thus some magnitude
is at least one in either case. In particular $H\le5p$,
and the short windows in the statement fit on the lap.

For any $j\ge1$ the greatest common divisor of $|X_i|$ and
$|X_{i+j}|$ divides $C_{i,j}$ since the first is coprime to
$Q$. Hence
$$
             \log\gcd(|X_i|,|X_{i+j}|)\le3j+A_{i,j}.             \tag{3}
$$
Also $|X_{i+1}|\le2\max(|X_i|,Q)$. If the terminal magnitude
is at least $2^H$ and $Q<2^{H-h}$, the preceding $h$ steps
all have magnitude at least $2^{H-h}$ by backward induction.
When the terminal site is maximal, their total gap is at most
$2h$ by multiplying $|3+Q/X_i|\le4$ over the steps.

## 2. Rank from the trace

For any finite list of positive rationals $w_i$, form the
real matrix $L_{iq}=v_q(w_i)\log q$, dropping zero columns.
If each row has sum of absolute values at most $R$, then
$$
              R\operatorname{rank}L\ge\sum_q\max_i|L_{iq}|.       \tag{4}
$$
Assign each column to a row attaining its maximum magnitude,
changing the column sign to make that entry positive. Sum the
columns assigned to row $i$ to give column $i$ of a square
matrix, using zero for an empty sum. This cannot increase
rank or absolute row sums. Every eigenvalue has modulus at
most $R$, by applying the eigenvector equation at a largest
coordinate. The number of nonzero eigenvalues with algebraic
multiplicity is at most the rank since the nullity is at most
the algebraic multiplicity of zero. Taking the trace gives
(4). Real column scaling preserves the rank, which for the
original integer entries agrees with rational rank.

Apply (4) with $w_i=1/z_i=|X_i|/|X_{i+l}|$ on selected dates
$I$. Here $R=2(H+1)$ suffices. Put $P_i$ equal to the log of
the reduced numerator of $w_i$ and $h_i$ to its height, the
larger of the logs of its reduced numerator and denominator.
Let
$$
        D(I)=\sum_{i<j,\ i,j\in I}\log\gcd(|X_i|,|X_j|),
$$
ordering dates along the window. For each prime separately,
keep the largest positive entry if one exists. Each other
positive entry costs at most the contribution of that prime
to the gcd of its numerator and the maximizing numerator,
even before reduction. Each pair is charged at most once
at this prime. The same argument for the negatives uses
$I+l$. The two retained magnitudes sum to at most twice the
column maximum. Thus for the rank $r$ on the selected dates,
$$
 \begin{aligned}
 Rr&\ge\sum_{i\in I}P_i-D(I),\\
 2Rr&\ge\sum_{i\in I}h_i-D(I)-D(I+l).                             \tag{5}
 \end{aligned}
$$

Write $a=g_i$, $b=g_{i+l}$ and $w_i=r_0/s_0$ in lowest
positive terms. Put
$$
 \frac uv=2^{a-b}w_{i+1}=\frac{3x_i+1}{3x_{i+l}+1}
$$
in lowest positive terms as well. The two quotients differ
since the labels are distinct. Solving gives
$$
          x_i=\frac{r_0(v-u)}{3(us_0-r_0v)}.
$$
Each difference costs at most the larger of two positive
terms. Thus, for either sign,
$$
          \log\max(|X_i|,Q)\le h_i+h_{i+1}+|a-b|+2 .             \tag{6}
$$

## 3. The short block

Let $I$ have $e\ge(k-1)/2$ internal edges and write
$J=\binom{k}{2}$. Sum (6) only on these edges. Each selected
date is used at most twice.

**Large denominator.** When $Y\ge H/2$, average the sum of
the two rows' internal gaps over all blocks of $k$ dates.
Its mean is $2(k-1)S/p\le4k$. Choose a block with sum at
most $4k$ before choosing $I$. By (3),
$D(I)+D(I+l)\le10kJ$. By (6),
$$
           \sum_{i\in I} h_i\ge e(H/4-1)-2k .
$$
The second inequality of (5) gives
$$
             4(H+1)r\ge(k-1)(H/8-1/2)-2k-10kJ.                 \tag{7}
$$

**Small denominator.** Otherwise use the block ending at
the peak. Section 1 gives $|X_i|\ge2^{H-k}$ and internal
gap sum at most $2k$ in the first row. Hence $D(I)\le5kJ$.
The second row can have arbitrarily large gaps relative
to $k$. Still $h_i\le P_i+k+1$ since
$|X_{i+l}/X_i|\le2^{k+1}$.

If $b\le H/4$ then also $a\le2k\le H/4$ and (6) gives
$P_i+P_{i+1}\ge3H/4-3k-4$. If $b>H/4$ then
$|X_{i+l+1}|\le2^{3H/4+3}$ by one step, so
$P_{i+1}\ge H/4-k-3$. Both bounds give at least $H/5$
on the edge. By the first inequality of (5),
$$
             2(H+1)r\ge(k-1)H/20-5kJ.                           \tag{8}
$$
Since $k\ge8$ and $k^2\le H/256$, we have
$5kJ\le5(k-1)H/512$. Substitution in (7) and (8) gives
$r\ge k/64$ in both cases. This proves (a).

## 4. Two high sites

Use [[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_proof|Sections 3 and 4 of the proof of L15375]].
For two rows related by a nonzero shift $l'$ on the lap,
let $T$ be one plus the combined gap sum on a block of $h$
edges. If $Q>2^{100T}$ or both starting magnitudes of the
rational labels exceed $2^{100T}$, its inequality (13) on
all the edges gives
$$
        h/4\le(r_{l'}+1)\log(1+2h(2(H+1)+T)).                    \tag{9}
$$
Take $h=\lfloor\delta^2 H/100000\rfloor$ for large $H$.

If $Y\ge\delta H/2$ take $l'=l$ and average over origins to
get $T\le1+4h$. This meets the first size test. Otherwise
choose two dates as in (b) and let $l'$ be their difference
modulo $p$. It is a multiple of $l$ modulo $p$, so every
ratio at $l'$ is a product of ratios at $l$ by telescoping.
Thus $r_{l'}\le r_l$.

In each row the $m=\lfloor\delta H/4\rfloor$ preceding
edges have all site magnitudes $|X_i|\ge2^{\delta H-m}$ by
the backward growth estimate. This uses $Y<\delta H/2$.
The combined gap sum is at most $4m+2(H+1)$ by the product
formula and the bound on the initial magnitudes. Partition
into $\lfloor m/h\rfloor\ge m/(2h)$ full blocks of $h$
edges and a remainder. Some full block has $T\le1+40h/\delta$
for large $H$. Both rational magnitudes there are at least
$2^{\delta H/4}$, exceeding $2^{100T}$. In either case (9)
gives (b). For $g\le H/2$ take $\delta=1/2$. Either the
denominator suffices or the peak and its $g$-th predecessor
have numerator magnitudes at least $2^{H/2}$.

## 5. A power test at the peak

Let $\epsilon$ be the common sign, $d=B_n$ and
$$
 U=2^d|X_0|,\qquad
 u_j=\epsilon Q\sum_{i=1}^j3^{i-1}2^{d-B_i}\quad(0\le j\le n).
$$
By Section 1 the preceding $n$ edges have $d\le2n$.
Reading backward gives
$$
 U-u_j=3^j 2^{d-B_j}|X_{-j}|,\qquad U\ge2^H.
$$
Thus $u_0=0$, $v_2(u_j)=d-B_j$ for $j>0$, and
$|u_j|\le Q2^d(3^n-1)/2<W=2^{5n}$.

Suppose there is a dependence after adjoining (1) of the
statement, with representatives $0\le e_j<\ell$ not all
zero. The first added column gives $\sum_j e_j=m\ell$,
$1\le m\le n$. At two the valuations of the factors are
$d-B_j$, at three they are $j+v_3(|X_{-j}|)$, and the
other primes are recorded by $V$. Hence for some positive
integer $Z$,
$$
                Z^\ell=\prod_{j=0}^n(U-u_j)^{e_j}.              \tag{10}
$$
We show that (10) is impossible with just these size and
sum conditions on the exponents, for any prime $\ell\le2^n$.

Expand the branch at zero with constant one,
$$
 F(z)=\prod_{j=0}^n(1-u_jz)^{e_j/\ell}=\sum_{h\ge0}c_h z^h .
$$
Then $Z=U^m F(1/U)$ since every factor is positive there.
We have
$$
       \ell^{h+v_\ell(h!)}c_h\in\mathbb Z,\qquad
       \sum_{h\ge0}|c_h|W^{-h}\le2^{n+1}.                       \tag{11}
$$
Indeed for a nonzero exponent the $h$ factors $e_j-i\ell$,
$0\le i<h$, include at least $\lfloor h/q^b\rfloor$
multiples of each prime power $q^b$ with $q\ne\ell$.
This clears the other primes of $h!$. In a product of
coefficients the separate factorials divide the total
factorial. For the absolute sum, when $0<r<1$ the
nonconstant coefficients of $(1-z)^r$ are negative and
have absolute sum one by letting $z$ increase to one.
Apply this to each factor using $|u_j|<W$.

We need a nonzero $c_t$ for some $m<t\le4n$.
Let $j_*$ be the last index with positive exponent.
It is positive because $e_0<\ell$. Divide the nodes on
the support by $2^{d-B_{j_*}}$. Only the last node is now
odd. Each coefficient of degree $h$ has been scaled by
one nonzero factor depending only on $h$.

For odd $\ell$ write $b_h=v_2\binom{e_{j_*}/\ell}{h}$.
Then $b_0=0$ and $0\le b_h\le\log(h\ell)$ for $h>0$.
In the progression count at two, the excess above the
floor is at most one at each power, and no nonzero factor
has magnitude above $h\ell$. Take the first minimum of
$b_h-h$ on $0\le h\le4n$, at $t$. The value at $4n$ is
at most $\log(4n)+n-4n<-n$. This forces $t>m$.
In degree $t$, assigning any $i>0$ degrees to the other
nodes costs valuation at least $b_{t-i}+i>b_t$ by the
choice of the first minimum. The term from the last
factor alone survives.

For $\ell=2$ take $t=m+1$. The last factor alone gives
valuation $-t-v_2(t!)$ after scaling. Every nonzero term
using other nodes has higher valuation, by the even
nodes and the divisibility of the product of factorials
by no higher power of two than divides $t!$. This too
gives $c_t\ne0$.

Return to the original nodes. Put $L=\ell^{2t}\le2^{8n^2}$.
By (11) this clears through degree $t$. Now
$$
 L U^{t-1-m} Z-L\sum_{h<t} c_h U^{t-1-h}
 =\frac{L}{U}\left(c_t+\sum_{h>t}c_h U^{t-h}\right).
$$
The left side is an integer. On the right the tail inside
parentheses is bounded in magnitude by
$2^{n+1} W^{t+1}/U<1/L\le|c_t|$. The whole right side
has magnitude at most $L2^{n+1}W^t/U<1$. Both strict
bounds follow from $8n^2+n+1+5n(4n+1)<128n^2\le H$.
This is a nonzero integer of magnitude below one,
a contradiction.

## 6. Deleting columns and changing the field

For $\ell\le2^n$ deleting three columns loses at most three
dimensions on every subset of rows. For any $m>3$ rows,
the binary case supplies an odd determinant of size $m-3$
in $V$. Each row has sum at most $H+1$, so the magnitude
of the determinant is at most $(H+1)^{m-3}$ by expansion.
If this minor loses $b$ dimensions modulo $\ell>2^n$,
subtract integer lifts of linear combinations of independent
rows from the other $b$ rows. This gives $\ell^b$ dividing
the determinant. Thus $b\le\log(H+1)$ since $m-3\le n$.
This proves (2), which is immediate when $m\le3$.

On a lap quotient the span of all site vectors by the span
of the lag differences. Those differences are the vectors
of $z_i$ because the common denominator cancels. The images
of the sites are constant in each of the $g$ residue classes
modulo $g$. Hence the dimension lost in passing to the span
of the differences is at most $g$ over every field.

Finally the binary rank on integer sites gives at least
$n-2$ independent rational square classes, since a rational
square has even valuation at every prime. Independent
classes give degree two at each successive adjunction.
Indeed, inductively the square-root monomials form a basis
with distinct characters under independent sign changes.
A square root of a nonzero rational in that field would be a
simultaneous eigenvector, hence a rational multiple of one
of the monomials. Independence excludes this for the next
class, proving the degree claim.
