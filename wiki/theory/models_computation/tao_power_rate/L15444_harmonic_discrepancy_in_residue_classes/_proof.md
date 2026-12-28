---
name: theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_proof
desc: |
  Compare a whole harmonic tail on its binary residue classes.
  Bound the remaining frequencies by spacing and prime counts.
  For a single prescribed class, cube estimates give the finite
  lists without an arithmetic hypothesis. For several classes
  use two copies in the affine comparison.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_proof

***

For [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_index|L15444]] we use
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/sieve|elementary sieve bounds]] in §§2–3 and the
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/affine_labels|affine label comparison]] in §4.
The estimate for [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/products|exact representatives]]
uses §1 and that comparison. Only the affine comparison
and the product argument assume the finite-place rational
Subspace Theorem.

## 1. Labels and infinite sums

Use the notation of the statement. The completed label
$\Lambda$ for a finite set $F$ gives the first site visited
in $F$, including time zero, or the component on a miss.
Use different symbols for hits and components. Two starts
are in the same component if their paths meet, possibly at
different times. By
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
each hit has a density and the components have densities
summing to one. Indeed each is invariant and the law of
the tilted minimum has total mass one. Subtract the masses
of the hits in each component to get the miss masses.
These give convergence in total variation since the limiting
masses on the countable label space sum to one. Every bounded
function invariant under $T$ off $F$ is a function of this
label. The converse follows by deleting the first step
outside $F$.

Now take bounded real $f$ with $|f(x)-f(Tx)|\ll1/x$.
We show it is a uniform limit of such marks. On any orbit
segment of distinct sites, count the sites in $[2^s,2^{s+1})$.
Omit the last $s$ sites of the segment when finite. At most
$O(2^{(1-\epsilon)s})$ sites in the band have more than
$3s/5$ odd departures in the next $s$ steps, for an absolute
$\epsilon>0$. Indeed the parity words permute the residues
modulo $2^s$ since each new input bit switches the next
parity. Use the binomial tail. At every remaining site
the endpoint after $s$ steps is at most $3\cdot3^{3s/5}$.
In fact
$$
       T^s x=2^{-s}3^{J_s(x)}x+U_s(x),\qquad
       0\le U_s(x)\le3^{J_s(x)}
$$
by summing the added halves with the succeeding multipliers.
The endpoints are distinct and $3^{3/5}<2$.
Summing the reciprocal costs on all bands above $Y$ thus
gives $O(Y^{-\epsilon'})$ for some $\epsilon'>0$.

Use $f$ at the first visit to $[1,Y]$. On a miss use its
value at the minimum of the eventual cycle, or its limit on
an escaping path. A path with no repetition escapes every
finite set, so the bound proves existence of the limit.
The total error is $O(Y^{-\epsilon'})$, including the case
of a cycle by stopping at the first visit to its minimum.
This defines a mark with defects confined to $[1,Y]$.
Consequently $f$ has a natural probability law $\mu$, by
compactness and uniform approximation against continuous
tests. Let $b,V$ be its mean and variance. The same argument
applies to a fixed finite list of such functions jointly.
The uniform approximation is for finite lists of values.
We now control the infinite sums directly.

For $A>0$ there exists $\eta_A>0$ such that uniformly in
$Z\ge Y\to\infty$, $R\le Y^{\eta_A}$ and classes $i\bmod R$,
$$
 R\sum_{\substack{Y<x\le Z\\x\equiv i\bmod R}}\frac{f(x)}x
    =\sum_{\alpha Y<y\le\alpha Z}\frac{f(y)}y
         +O_A((\ln Y)^{-A}),\qquad
 \alpha=2^{-h}3^{J_h(i)},\quad h=v_2(R).                         \tag{1}
$$
Use a positive lift for $i$. For odd $R$, take any subinterval
of $(U,2U]$ of length at least $\sqrt U$ and use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
with step one, delay $\lfloor(\log_2 U)/4\rfloor$, delay
constant $1/8$ and exponent $A+2$. Taking the modulus at
most a sufficiently small power of $U$ meets its size
condition. Replacing $f$ by its value at that delay costs
$O(U^{-3/4})$ per site as $T^v x\ge2^{-v}x$. The difference
between $R$ times the class sum without weights and the
ordinary sum is $O_A(U(\ln U)^{-A-2}+R)$, including rounding.
Shorter intervals cost $O(\sqrt U+R)$ directly. Use partial
summation with $1/x$ and sum over successive doublings
starting at $Y$. This proves (1) for odd $R$.

For general $R$, on this class put $y=T^h x=\alpha x+u$.
Here $u$ is fixed with $0\le u\le3^{J_h(i)}$.
The new progression has odd step $R\alpha$. Replacing
$R f(x)/x$ by $R\alpha f(y)/y$ costs $O(R2^h/x^2)$ per
term, hence $O(2^h/Y)$ in all. Take $\eta_A$ sufficiently
small that $R\alpha$ qualifies for the odd comparison at
$\alpha Y+u\ge Y/2^h$, using $\alpha\le3^h$. After that
comparison remove $u$ at both endpoints at cost
$O(2^h/Y)$ in the ordinary sum. This proves (1).

Write $g=f-b$ and
$H(v)=\sum_{x\le e^v}g(x)/x$. The ordinary mean gives
$H(v+t)-H(v)=o(1)$ uniformly on bounded $t$ by partial
summation. On evens reindex by $y=x/2$ and on odds by
$y=(3x+1)/2\equiv2\bmod3$. The two summands become
$g(y)/(2y)$ and $3g(y)/(2y)$ respectively, up to errors
$O(y^{-2})$. The shift by $1/2$ in the second upper
endpoint costs $O(e^{-v})$. By (1) at modulus three the
centered class discrepancy from any lower cutoff to any
higher one is $O((\ln Y)^{-3})$ at lower cutoff $Y$.
It therefore converges from the start. We get
$$
 H(v)-\tfrac12 H(v-\ln2)-\tfrac12 H(v+\ln(3/2))
                          =C+O(v^{-3})\qquad(v\to\infty).
$$
The bounded-shift estimate forces $C=0$. Integrate the
left side from $-\infty$ to $v$. By the same estimate
this integral equals $\tfrac12\ln(4/3)H(v)+o(1)$.
Its limit exists, so the ordinary series for $g$ converges.

In particular the right side of (1) for $g$ is uniformly
$o(1)$. For a constant function the ordinary main sum in
(1) differs from the unscaled one by $O(2^h/Y)$. Thus
$$
 \sup_{\substack{Z\ge Y,\ R\le Y^{\eta_A}\\i\bmod R}}
 \left|\sum_{Y<x\le Z}\frac{f(x)}x(R1_{\{x\equiv i\bmod R\}}-1)\right|
                         \longrightarrow0.                       \tag{2}
$$
This includes convergence for every fixed modulus by the
Cauchy criterion.

## 2. Controlling the harmonic tail

Let $D=M^{o(1)}$, $1\le a\le D$, $Q=Dq$, $I=a+Dr$ as
in the statement. Let $H_{q,a}(L,r)$ denote the discrepancy
with lower cutoff $DLM$ in place of $Q$. For fixed $p\ge2$
and $L\ge4$ we prove
$$
 \limsup_{M\to\infty}\mathbb E_q\mathbb E_r|H_{q,a}(L,r)|^p
 \ll_p
 \begin{cases}
  1/L&\text{all integers},\\
  \ln(2L)/L&\text{primes}.
 \end{cases}                                                     \tag{3}
$$
Constants may depend on $f$. Stop at $DM^C$ for sufficiently
large fixed $C$ by (2), with uniform $o(1)$ error.
Choose $A>p+2$ and $\eta>0$ small enough that
$Ds\le(DM)^{\eta_A}$ for $s\le M^\eta$.

Let $s_q=2^{v_2(q)}$. Discard $s_q>M^\eta$ at negligible
cost by the trivial $O(\ln M)$ bound and the fraction
$O(M^{-\eta})$ of such moduli, zero for large primes.
Project the entire truncated discrepancy onto $r\bmod s_q$
by averaging in that class. The result is the discrepancy
with the same cutoffs, modulus $Ds_q$ and representative
$a+D(r\bmod s_q)$, hence $o(1)$ uniformly by (2).
This removes precisely the frequencies of binary power
denominator, including the constant.

For each block $DZ<x\le DZ'$ with $Z\ge LM$, $Z'\le2Z$,
the discrepancy is $O(1)$ even before projection, by plain
counting. Put $\beta=a/D$, $e(v)=\exp(2\pi i v)$ and
$$
 P(t)=\sum_{Z<n+\beta\le Z'}\frac{f(Dn+a)}{n+\beta}e(nt).
$$
At every surviving frequency $h/q$ the normalized Fourier
coefficient in $r$ is $P(h/q)$ up to choice of sign.
For each $s\le M^\eta$ with odd part greater than one,
$$
       \sum_{1\le h<s,\ (h,s)=1}|P(h/s)|^2
                                 \ll_A(\ln M)^{-2A}.
$$
Indeed, sum the coefficients of $P$ on $n\equiv u\bmod s$
and multiply by $s$. This is the left side of (1) at
modulus $Ds$ on $a+Du$. Its main term depends only on
$u\bmod 2^{v_2(s)}$, so contributes nothing at primitive
frequencies. Use Parseval on the error.

For any list of points on the circle with at most $B_0$
entries on each arc of length $1/Z$, we have
$\sum_t|P(t)|^2\ll B_0$. Indeed bound each value by
the average of $|P|^2$ on such an arc around it plus
the integral of $2|P P'|$ on the arc. Sum using overlap
at most $B_0$ and use Cauchy–Schwarz and Parseval with
$\|P\|_2^2\ll1/Z$, $\|P'\|_2^2\ll Z$.

For integer $q$, each reduced fraction of denominator
$s\le2M$ has average multiplicity $O(1/s)$. In a dyadic
range $S\le s<2S$ distinct reduced fractions have spacing
at least $1/(4S^2)$, giving $B_0\ll1+S^2/Z$. Thus the
averaged squared norm of a residual block is at most
$$
     O_A\big((\ln M)^{1-2A}+M^{-\eta}+M/Z\big)
$$
by Parseval in $r$, summing the primitive estimate first
and then $O(1/S+S/Z)$ over the larger dyadic ranges.
For primes, apply (5) of the [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/sieve|sieve bounds]]
up to $Z=M^{5/4}$ and plain spacing above that, dividing
by the prime count. The squared norm bounds are respectively
$$
       O((M/Z)\ln(Z/M)),\qquad O((1/M+M/Z)\ln M).
$$
The uniform block bound gives a $p$-norm bounded by a
constant times the $p$th root of each square bound.
Sum these norms over doublings of $Z$ starting at $LM$,
allowing a shortened last block. The logarithmic error
for integers still tends to zero after $O_C(\ln M)$ terms.
So do the powers of $M^{-1}$, including the second prime
bound above $M^{5/4}$. The remaining geometric sums give
(3) by the triangle inequality.

## 3. One prescribed class

First keep only the coordinate $r/q$ and a finite list
of labels. For a fixed interval $J\subset[0,1]$, the
conditional mass of $r/q\in J$ and any prescribed label
tuple at $I+jQ$, $0\le j\le k$, differs by $o(1)$ in
first mean over $q$ from $|J|$ times the product of the
natural masses. We prove this without an arithmetic
hypothesis.

Use integer $q$ first. Expand the indicators about their
means. The constant term gives the assertion up to $O(1/M)$.
For any nonempty subset of the indices let $g_j$ be their
centered indicators. We must show
$$
 \mathbb E_q\left|\mathbb E_r 1_{\{r/q\in J\}}
                    \prod_j g_j(a+D(r+jq))\right|=o(1).          \tag{4}
$$
Discard $r<\epsilon q$ and eventually decrease $\epsilon$.
Write $h=v_2(D)$ and $A=3^{J_h(a)}D/2^h$. Taking $h$
actual steps gives arguments
$$
                 A(r+jq)+T^h a .                                \tag{5}
$$
All intervening sites are at least $r$, so the labels are
unchanged. The slope $A$ is odd and $A+T^h a=M^{o(1)}$.

Introduce independent uniform $U,V'$ on $[0,1)$ and set
$z=(r+U)/M$, $v=(q+V')/M$. In (5) replace the arguments
by $\lfloor AM(z+jv)\rfloor$. At fixed $U,V',q$ this
is a constant shift of size $M^{o(1)}$ in a progression
of odd step. At $m=\lfloor(\log_2 M)/2\rfloor$ bits, the
low residues on the retained interval have mass at most
$O(2^{-m})$ relative to the original sample. Thus
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives equal sites and counts by $m$ except at cost $o(1)$,
before a possible defect. Indeed equality is determined
by the low bits alone since each lift by $2^m$ adds
$3^{J_m}$ to the endpoint. Identical arguments cost nothing.

Multiply by the sign of the original inner mean before
making these replacements. The resulting average is an
integral over $1\le v<2$, $z/v\in J\cap[\epsilon,1]$
with a bounded mask depending only on $v$. It includes
the sign at $q=\lfloor Mv\rfloor$ and the factor
$M^2/(q\,\#\{q\})$. Replacing the cell domain by these
straight boundaries costs $O(1/M)$ in area. For the least
retained index $j_0$ set $x=z+j_0v$. Approximate this
bounded polygon in $(x,v)$ by a fixed finite union of
rectangles with arbitrarily small area error. On each
rectangle the integral has factors
$$
 F(x)=1_{D_0}(x)g_{j_0}(\lfloor AM x\rfloor),\quad
 B(v),\quad F_j(x+(j-j_0)v)\quad(j>j_0)
$$
for the retained $j$, with $D_0$ an interval. The mask
$B$ includes the cut on $v$. All arguments with the two
cuts imposed lie in a fixed interval $[0,K]$, using
rectangles inside the polygon.

Use a circle of fixed period $P>4(k+2)(K+1)$ and normalize
the factors to have modulus at most one. Extend $F,B$
by zero and the other functions arbitrarily with that bound.
The integral is unchanged up to a fixed factor with
probability Haar measure. It is bounded in modulus by
$\|F\|_{U^s}$ on this circle, where $s$ is the number of
factors other than $F$. Here the $2^s$ power of the norm
is the integral of the product at all vertices
$x+\sum_{i\in E}t_i$ over uniform independent $x,t_1,\ldots,t_s$,
using real functions. To see the bound, eliminate one
factor at a time. For $B$ average over the translation
$(x,v)\mapsto(x+t,v)$, and for a factor on $x+cv$ over
$(x,v)\mapsto(x-ct,v+t)$. All copies of the chosen factor
from earlier steps are invariant with earlier shifts fixed.
Cauchy–Schwarz in the base and earlier shifts removes
these factors. Expanding the remaining square and translating
the base back by one shift doubles the remaining list with
a new independent shift difference. Its effect on $F$
is a uniform increment, since multiplication by a nonzero
integer preserves Haar law. Iteration gives the bound.

For $s=1$ the mean of $F$ tends to zero by ordinary
averaging. For $s\ge2$ use the real interval estimate
at the end of
[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_proof|L14164, proof §4]]
with $Y=AM\to\infty$. The circle cube integral is
$P^{-s-1}$ times the one on the line. In a nonzero cube
lift the base and its neighbors to $D_0$ and take their
differences as increments. No vertex can then lie in a
nontrivial period translate of $D_0$. This proves (4)
on decreasing the rectangle error and $\epsilon$.

For prime $q$ the following transfer also works for any
fixed number of classes considered together. Each
conditional probability above changes by $o(1)$ uniformly
under $q\mapsto q+u$, $0\le u<\lceil(\ln M)^3\rceil$.
The range endpoints, the cut on $r/q$ and the denominator
change the mass by $O((1+u)/M)$. After discarding
$r<\epsilon q$ the shifts in (5) are $Aju=M^{o(1)}$
for each row. Apply the same low-bit comparison and then
decrease $\epsilon$. Add such a uniform $u$ to a prime
sample. By (4) of the [[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/sieve|sieve bounds]],
Cauchy–Schwarz bounds the first mean of the error after
the shift by a constant times its second norm on integers,
extending to the right by $\lceil(\ln M)^3\rceil$ sites.
This norm tends to zero by boundedness and the integer
first mean result. This proves the transfer.

## 4. Several classes

Here assume the finite-place rational Subspace Theorem.
At fixed $j$ let $\nu_M$ be the comparison law on the
list of labels for the classes on the card. Again the
conditional mass of $r/q\in J$ and any prescribed tuple
for $0\le j\le k$ differs by $o(1)$ in first mean from
$|J|$ times the product over $j$ of those masses.
We need only prove this on integers by the last paragraph.

Compute the first and second moments of the conditional
probability using one or two independent copies $r,r'$
given $q$. In the respective sums, divide the coordinates
by $M$. The weights $(M/q)^d$ for $d=1,2$ are continuous
on $1\le q/M\le2$. The remaining domain is bounded by
straight cuts including the conditions on $r/q$ and $r'/q$
when present. Omit coordinates $r/M,r'/M$ below $\epsilon$
at cost $O(\epsilon+1/M)$. Approximate the domain and
weights by finitely many fixed positive boxes with constant
weights, to arbitrary first norm accuracy for volume and
hence for all sufficiently fine grids.

Take the prefix (5) for each row. Apply the
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/affine_labels|affine comparison (1)]]
on each box with $X=M$. The forms are $r+jq$ or $r'+jq$,
primitive and distinct across different indices $j$ or
different copies. Within one copy at fixed $j$ the groups
and exponents are exactly those of $\nu_M$. Thus each
moment is within $o(1)$ of the corresponding power of
the proposed mass, by letting the box error and $\epsilon$
decrease. This proves vanishing second moment of the
difference even for varying $\nu_M$.

## 5. Passing to the infinite law

In either case take a fixed list of indices $0\le j\le k$.
The conditional law of $r/q$ and the indicated $f$ values
has vanishing mean $p$th power of Wasserstein distance to
the finite model. To see this first for marks, partition
$[0,1]$ into a fixed number of equal intervals. Match the
label tuples and bins exactly up to the summed absolute
errors. It suffices to match on a fixed finite set of
tuples of arbitrarily high target mass by the fixed
countable marginal laws. On matched samples only the bin
width costs distance. On the rest use boundedness. Increase
the number of bins after taking the limit. For $f$ use
the uniform approximants of §1 on both sides. Indeed one
can sample the joint natural law of $f$ and its approximant
independently on each cluster. Their uniform bound on the
difference persists in that law. Replacing $r/q$ by
$I/Q$ for any row costs at most $1/q$.

At fixed cutoff $DLM$ each row has model discrepancy
$$
        \sum_{1\le j\le u-t}\frac{Z_j}{j+t}-b\ln u,\qquad
        v=q/M,\quad u=L/v,                                     \tag{6}
$$
with its own $Z_j$ and common $t$. Indeed take the list
through at least $\lceil L\rceil$. In the actual sum
the denominators use $I/Q$ and the cutoff is $j+I/Q\le u$.
The ordinary part tends uniformly to $b\ln u$ by §1.
At fixed $L$ the discontinuities in (6) are harmless even
for moving $u$. A strip of width $\delta$ about a boundary
has uniform model probability at most $2\delta$. Outside
the strips use a coupling with coordinate errors at most
$\delta$, allowing the vanishing probability of larger
errors by the preceding paragraph. Decrease $\delta$.

Write $c(t)$ as on the card. Its defining sum converges
uniformly by comparison with $1/j^2$ and integrates to zero
by termwise integration. The infinite model minus (6) is
$$
       b C_u(t)+\sum_{j\ge1,\ j+t>u}\frac{Z_j-b}{j+t},
 \qquad C_u(t)=c(t)+\ln u-\sum_{1\le j\le u-t}\frac1{j+t}.
$$
Integral comparison gives $\sup_t |C_u(t)|\ll1/u$.
The centered sum converges in every fixed finite $p$-norm
and has norm $O_p(u^{-1/2})$. At any even order $2m$
expand the moment conditionally on $t$. The rows are
independent across $j$, and each surviving term has no
singleton index, giving a bound
$O_m((\sum_{j>u-1}j^{-2})^m)$ by boundedness.
Use the same argument on finite tails for convergence.

Apply the triangle inequality first for the conditional
Wasserstein distance and then in $p$-norm over $q$.
By (3) and the model bound the errors vanish on increasing
$L$, proving the joint law. For $1\le p<2$ use the result
at two. This argument also retains any fixed cutoff (6)
together with the full discrepancy by keeping it at every
larger truncation.

## 6. Moments and separation

A coupling with mean squared distance tending to zero
gives convergence of the second moments in mean absolute
error over $q$ by Cauchy–Schwarz, since the model second
moments are uniformly bounded. This works also on differences
and products by polarization. In one row the model has
mean zero and second moment
$$
 b^2\int_0^1 c(t)^2\,dt+V\int_0^1\sum_{j\ge1}(j+t)^{-2}\,dt
                     =b^2\int_0^1 c(t)^2\,dt+V .
$$
Its product with $Z_j-b$ has mean zero at $j=0$ and
$V\ln(1+1/j)$ for $j\ge1$. For the fixed tail above (6),
the variance contribution integrated in $t$ is
$V\int_u^\infty x^{-2}\,dx=V/u$. This gives the asserted
tail formula, including the deterministic square.

For two rows let $\rho_M$ be their probability of remaining
distinct at time one. This is one in different groups.
Within a group reflection for the difference motion of
variance rate two gives
$\rho_M=\operatorname{erf}(|e_1-e_2|\sqrt{\gamma/\log_2 M})$.
The deterministic terms cancel. At each $j$ the difference
of the two marks has variance $2V\rho_M$, giving precisely
$2V\rho_M$ after integration and summation.

Suppose $V>0$ and $\liminf\rho_M>0$. At fixed $t$, the
characteristic function of the model difference is
$$
       \prod_{j\ge1}
        \big(1-\rho_M+\rho_M|\phi(w/(j+t))|^2\big),
$$
where $\phi$ is the characteristic function of $\mu$.
Since $|\phi(z)|^2=1-Vz^2+o(z^2)$ at zero, the factors
with $j>C|w|$ alone bound the product by
$O(\exp(-c|w|))$ for positive fixed $c$ and large fixed
$C$, uniformly in $t$ for large $M$. Thus the mass of
any interval of radius $\delta$ is $O(\delta)$.
For example majorize its indicator by a constant times
a translated Gaussian of width $\delta$ and integrate its
Fourier representation against the characteristic function.
Couple at fixed tolerance $\delta$ as above. The probability
of a larger error tends to zero in mean over $q$. Enlarge
each interval by $\delta$, then decrease $\delta$ to prove
the concentration assertion with the supremum inside the mean.

Finally, a fixed $m$ reaching one has
$J_h(m)=h/2+O_m(1)$ by the cycle. Otherwise all odd
departures are at least three, giving
$$
           1\le T^h m\le m\,2^{-h}(10/3)^{J_h(m)} .
$$
Since $1/\log_2(10/3)>1/2$, this separates the two
cases when comparing with one and $h/\sqrt{\log_2 M}$
diverges. The indicator of visiting five has positive
variance. The predecessor sets of $5$ and $85$ each have
positive density by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
and are disjoint, since the two sites go respectively to
$8$ and $128$ and then down the powers of two.
