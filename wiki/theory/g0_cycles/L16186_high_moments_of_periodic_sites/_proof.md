---
name: theory/g0_cycles/L16186_high_moments_of_periodic_sites/_proof
desc: |
  Shift moments, joint separation, the counting exponent and limits of the pair method.
tags: []
sources: []
created: 2026-12-27T11:48:21Z
updated: 2026-12-27T11:48:21Z
---

# theory/g0_cycles/L16186_high_moments_of_periodic_sites/_proof

***

For [[theory/g0_cycles/L16186_high_moments_of_periodic_sites/_index|L16186]]
we bound the number of periodic labels by comparing many windows of the same
orbit.

## 1. Setting and bounds

On positive integers take $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd
$x$. Count primitive cycles once up to rotation. In all sums and in the set
$\mathcal P$ of periodic sites omit the cycle $1,2$. Include even sites in
$\mathcal P$. Write $S$ for a least period, $p$ for its odd count, $m,B$ for
the minimum and maximum odd labels, and put
$$
 \lg=\log_2,\qquad \theta=\lg3,\qquad \kappa=1/\theta,\qquad
 \eta_C=S-p\theta.
$$

Write $J_i(x)$ for the number of odd departures in the first $i$ steps from
$x$. We use the permutation property on $\mathcal P$, the odd identity (1),
the parity bijection (2) and the logarithm enclosure of Section 2 from
[[theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/_proof|the proof of L16185]].
The numerical descent and mass bounds there are unnecessary.

We prove that for some $\gamma<0.9090$,
$$
 |\mathcal P\cap[1,X]|=O(X^\gamma),\qquad
 \sum_{x\in\mathcal P,\ x\ge Y}x^{-s}=O_s(Y^{\gamma-s})\quad(s>\gamma,\ Y\ge1),
 \qquad \sum_C\eta_C^{0.9090}<\infty.
$$
This power sum bound is qualitative. Section 5 gives an obstruction above
0.904 for the pair calculation with full local levels, strengthened to 0.90805
for the common exponential tilt.

## 2. Shift moments with a finite carry calculation

Use counting norms $\|f\|_q=(\sum|f|^q)^{1/q}$. We use Hölder for $q$
nonnegative factors with a common integer order $q$. Normalize each to norm
one and bound their pointwise product by the average of their $q$th powers,
then sum. The arithmetic-geometric mean inequality follows from $\ln u\le u-1$
after normalization by the mean, with zeros immediate. More generally for
weights $w_i>0$ summing to one,
$\sum_x\prod_i a_i(x)^{w_i}\le\prod_i(\sum_x a_i(x))^{w_i}$. Divide each
nonnegative function by its sum and apply $\ln u\le u-1$ with the weights to
obtain the weighted arithmetic-geometric mean inequality at each point.
Vanishing sums are immediate. The two-factor norm triangle inequality follows
by expanding $(f+g)^q$ and applying this Hölder bound term by term to
nonnegative functions. Order two gives Cauchy-Schwarz.

In $\mathbb Z/2^l$ retain residues having $j$ odd departures. Append to each
residue any deterministic integer if desired. Let $P(v)$ count ordered pairs
of the retained symbols with difference $v$, using group subtraction for
residues and ordinary subtraction for any appended integer. Then for
$$
       q=11,\qquad z=167/100,\qquad V=3797930/10^6
$$
we have
$$
                        \|P\|_q\ll V^l z^{-2j}.                 \tag{3}
$$
Appending a coordinate partitions each old shift count into nonnegative
pieces, which cannot increase the sum of $q$th powers. For the residues use
$f_l(x)=z^{J_l(x)}$ and
$$
     C_l(h,w)=\sum_x f_l(x)f_l(3^h x+w)
$$
with all arguments reduced modulo $2^l$, using the inverse of 3 for negative
exponents. At $h=0$ these sums dominate $z^{2j}P(w)$.

Take $m_0=2^9$ and $H=m_0/2$. For fixed $h$ take the norm on offsets
$w\equiv u\pmod {m_0}$. We will bound it by $C V^l X_{h\bmod H,u}$ for a fixed
positive vector. Only $l\ge9$ is needed for the induction. Its base at 9 costs
a constant since all rows have positive weight and there is only one offset
per row. Smaller lengths can be covered by enlarging the constant in (3).

For $l>9$ split $w$ into the two lifts $w\equiv u+i m_0\pmod {2m_0}$, $i=0,1$.
On base parity $e$ the second parity is $f=(e+u)\bmod2$. Changing base to
$T(x)$, which parametrizes the shorter group bijectively on this parity, gives
child labels
$$
 h'=h+f-e,\qquad w'=(3^f w+f-3^{h'}e)/2.
$$
The numerator is even in modular arithmetic, with reduction made before
division. On a lift, the map of offsets is injective into the child residue
class since $3^f$ is odd. The row $I(i,e)=(h'\bmod H,w'\bmod m_0)$ is
determined by the parent row and the lift because $3^H\equiv1\pmod {2m_0}$, by
repeated squaring starting with $3^2\equiv1\pmod8$. Apply the triangle
inequality within each lift and sum powers across lifts. The required
inequalities are
$$
 \sum_{i=0}^1 (z^{u\bmod2}X_{I(i,0)}
            +z^{2-(u\bmod2)}X_{I(i,1)})^{11}\le(VX_{h\bmod H,u})^{11}.  \tag{4}
$$
Summing the bounded number of classes gives (3).

The finite calculation constructs a candidate vector by integer iteration at
6, 7, 8 and 9 bits, lifting the preceding values by reduction of both indices.
At each stage the other lift toggles the half-modulus bit in both children. An
integer root table approximates the norm of the two lift sums for generating
candidates only. Explicitly, start with all entries $U=2^{28}$. Make 135
updates at six bits and 85 at each subsequent precision. For each row take the
two child sums on the left in (4) before powering, scaled by $10^4$, in
decreasing order $v,t$. Use the current modulus and its half in place of
$m_0,H$. With $D=2^{16}$ put
$$
 i=\lfloor Dt/v\rfloor,\qquad
 Y=v\left\lfloor\sqrt[11]{(D^{11}+i^{11})(U/D)^{11}}\right\rfloor .
$$
Replace all entries simultaneously by $\lfloor UY/\max Y\rfloor$. The final
test uses the full eleventh powers in (4), clearing $10^4$ in each child sum
and $10^6$ in $V$. The 131072 entries have minimum 95139454 and sum
15520975633496. No accuracy or convergence hypothesis on the iteration is
used.

## 3. Observations of the same orbit

Let $A_n$ count the sites of $\mathcal P$ in $[2^n,2^{n+1})$ and
$\xi=\limsup n^{-1}\lg(1+A_n)$. Assume $\xi\ge0.9090$. Use octaves along which
the count is $2^{\xi n+o(n)}$. At each time $i$, uniformly in $i$, the number
with $T^i x<2^{(1-\nu)n}$ is at most $2^{\xi(1-\nu)n+o(n)}$ for $0<\nu<1$, by
injectivity and summing the smaller octave counts (first use $\xi+\delta$ for
each $\delta>0$). Thus through $Ln$ steps with fixed $L$ a negligible fraction
falls below this threshold. We can retain the exponent while making
$$
               T^i x\ge 2^{n-o(n)}
$$
uniform on each bounded interval of scaled time $i/n$. Indeed use
$L=2,3,\ldots$ and $\nu=1/L$, increasing $L$ only once the loss is less than
half.

Put $\Lambda_i=3^{J_i}2^{-i}$ and $\beta=\theta-1$. Retain a common continuous
limiting profile
$$
 n^{-1}\lg\Lambda_i=F(i/n)+o(1),\qquad F(0)=0,\quad F\ge0,\qquad
                   -v\le F(t+v)-F(t)\le\beta v\quad(v\ge0).       \tag{5}
$$
For details, freeze counts at the first $L$ nonnegative rational times in an
enumeration, using integer parts of the scaled dates. Take the largest class
at each stage and increase $L$ slowly enough that the total log loss is
$o(n)$, which is possible since for fixed $L$ there are only polynomially many
classes. Extract convergence at those rationals by successive subsequences and
a diagonal choice. Bounded sequences have convergent subsequences by repeated
bisection. The step slopes give the stated Lipschitz bounds and hence a unique
continuous extension with uniform convergence on compact intervals, by using
finite rational meshes. By (1) or direct multiplication,
$T^i x/(\Lambda_i x)=1+O(n2^{-n+o(n)})$ on these intervals. This follows from
$1+u\le\exp u$ and $\exp u-1\le2u$ for sufficiently small positive $u$. This
proves nonnegativity in (5). For any fixed finite further selection of dates,
freeze all their counts at polynomial loss so each corresponding $\Lambda_i$
is common.

Set $g(t)=\inf_{s\ge t} F(s)$. This function is nondecreasing with upper slope
bound $\beta$. Indeed any value in $[t,t+v]$ is at least $F(t+v)-\beta v$,
while later values are at least $g(t+v)$. On $F>g$ it is locally constant by
continuity and the definition of the infimum. For a fixed $\epsilon>0$, choose
observations starting at times $t_i$ where $F(t_i)-g(t_i)\le\epsilon$, the
first at zero. Each ordinary observation has width $b>0$ and ends at
$u_i=t_i+b$. Use the first eligible time at or after $u_i$ for the next start.
It exists by approximation to the tail infimum and continuity. The skipped
interval has zero gain in $g$. Write
$$
 d_i=g(u_i)-g(t_i),\qquad s_i=b+d_i,\qquad 0\le d_i\le\beta b .
$$
A final observation has width $b$ for its residue but $u_i=t_i$, $d_i=0$. Thus
always $g(t_{i+1})=g(u_i)$ when there is a next observation.

Use $r_i=\lfloor nt_i\rfloor$, $l=\lfloor nb\rfloor$, and freeze counts at all
$r_i,r_i+l$. At each start use the residue of $T^{r_i}x$ modulo $2^l$. On
ordinary windows append the nearest integer, ties down, to
$$
      2^{ng(u_i)}\left(T^{r_i+l}x/\Lambda_{r_i+l}
                              -T^{r_i}x/\Lambda_{r_i}\right).
$$
By (2) the appended integer is a function of the residue once the counts are
fixed. Indeed increasing the window start state by $2^l$ increases its end
state by $3^{j_i}$, giving identical changes in the two normalized terms. In
all windows the block count $j_i$ satisfies
$$
                    j_i\ge n\kappa(s_i-\epsilon)+o(n),         \tag{6}
$$
by (5) at the endpoints and monotonicity of $g$, including the final residue
window.

### 3.1. Joint separation

Use any difference of two starts or a difference of two such differences.
Write $U_i$ for the signed sum of their states at $r_i$,
$X_i=U_i/\Lambda_{r_i}$, and use the same signs on their symbols in
$\mathbb Z/(2^l)\times\mathbb Z$ on ordinary windows and $\mathbb Z/(2^l)$ at
the terminal observation. Then
$$
 |X_i|\le2^{n+o(n)},\qquad |X_j-X_i|\le2^{-ng(t_i)+o(n)}\quad(j>i).
$$
In fact the change in a single normalized state at step $a$ is the odd
indicator divided by $2\Lambda_{a+1}$, and all subsequent multipliers up to
the fixed construction horizon have the lower bound given by $g$, by (5) and
continuity at the rounded endpoints. This also shows the signed second entry
at $i$ equals
$$
                     2^{ng(u_i)}(X_{i+1}-X_i)+O(2^{o(n)}).    \tag{7}
$$
The gap after the window costs at most $2^{-ng(u_i)+o(n)}$ before scaling. If
the signed symbol vanishes, then $2^l\mid U_i$ and for every later $j$,
$|X_j-X_i|\le2^{-ng(u_i)+o(n)}$.

**Projection lemma.** Suppose the signed symbols vanish on a fixed nonempty
index set $O$ with last index $a$ and
$$
                1+g(u_a)-\sum_{i\in O}s_i+|O|\epsilon<0.       \tag{8}
$$
Then at least one $U_i$ on $O$ is zero for all sufficiently large $n$,
uniformly over the signed combinations.

For a prime $p_0$ write $|z|_{p_0}=p_0^{-v_{p_0}(z)}$ on nonzero rationals and
$|0|_{p_0}=0$. Suppose along a sequence all the indicated coordinates are
nonzero. On the vector of $X_i$ in order, use coordinate forms at 2 and 3, and
at infinity successive differences and the last coordinate. The matrices are
integral unimodular. Each finite product per coordinate is bounded by
$2^{-r_i-l}3^{J_{r_i}}$. The normalized log (base two, divided by $n$, with
$\lg 0=-\infty$) of the product is therefore at most
$$
  1+\sum_{i\in O}(F(t_i)-b)-\sum_{i\in O,\ i\ne a}g(u_i)+o(1),
$$
which is at most the left side of (8) plus $o(1)$. Clear denominators by a
common power of three. This preserves the product and gives integer height
$2^{O(n)}$. In dimension one the product is at least one. Otherwise the
appendix gives a fixed nontrivial rational relation on a subsequence. Indeed
an exponentially small product is at most a fixed negative power of the
height, and finitely many proper subspaces supply finitely many nonzero
annihilating forms.

Here are details of the iteration, since one relation alone need not force a
zero. Maintain consecutive groups in the ordered list $O$, represented by
their last indices. The binary bound is from the representative and the
ternary bound from the first index in the group up to a fixed factor. This
holds for singleton groups. Solve a fixed relation for its last participating
representative $j$. There must be an earlier participant. If $i$ is the
immediately preceding representative, possibly with coefficient zero, the
ternary bound for $j$ improves to the one for the first index of the group of
$i$ up to a constant. This follows from the triangle inequality
$|a+b|_3\le\max(|a|_3,|b|_3)$ by divisibility and monotonicity of $J$. Merge
these two groups retaining $j$. If $h$ began the old group of $j$, deleting
$i$ increases the normalized log bound by at most
$$
                 t_i+b+g(u_i)-\theta J_{r_h}/n+o(1)\le o(1).
$$
Here we lose the binary factor and the outgoing difference at $i$, and remove
the old ternary cost at $h$. All other outgoing differences retain their own
bounds. The last inequality uses $t_h\ge u_i$ and $F(t_h)\ge g(u_i)$. Thus the
fixed negative margin persists until dimension one, a contradiction. This
proves the lemma, including uniformity by the contrary-sequence argument.

### 3.2. From a zero to a bound on completions

A zero gives $|U_i|\le2^{\epsilon n+o(n)}$ at every earlier start by the
difference estimate and (5). At time zero the sharper bound is $2^{o(n)}$.
From a zero on an observed ordinary window, the next later observed start $j$
also vanishes if
$$
                   g(t_j)-g(u_i)+\epsilon<b .
$$
Indeed its signed state is smaller than $2^l$ in absolute value and divisible
by $2^l$. This propagates if at most one ordinary window is skipped and
$\beta b+\epsilon<b$. When the last observation is included, all earlier
signed states are then bounded by $2^{\epsilon n+o(n)}$. For $N$ ordinary
windows their signed residues and the terminal residue have at most
$2^{(N+1)\epsilon n+o(n)}$ joint choices by counting the integer states. Given
these states at all starts, (7) gives only $2^{o(n)}$ joint possibilities for
the signed appended entries for fixed $N$.

## 4. Bipartite counting at high order

For any fixed integer $q\ge2$ with a norm estimate of the form (3), put
$\rho=(1+1/q)/2$. Use large integers $k$, $b=k^{-2}$ and $\epsilon=b^3$. Add
batches of $2qk$ ordinary windows until
$$
        L=\sum_{i=1}^N \big(\rho b-(1-\rho)d_i\big)
                                      \ge 1+k^{-1/2}.
$$
Each summand is at least $(\rho-(1-\rho)\beta)b>0$. Thus $N=O_q(k^2)$, the
overshoot is $O_q(1/k)$ and all times for a fixed construction are finite. Add
the terminal observation. Freeze the terminal residue and the first symbol in
each batch on the family at a total log loss $O_q(n/k)+o(n)$ by (2).

Alternate left and right within each batch. Choose the orientation assigning
the larger batch gain to the side with smaller accumulated gain. The
difference of the side gains remains bounded by the maximum batch gain
$O_q(1/k)$ since the new discrepancy is the absolute difference of the
previous discrepancy and the batch discrepancy. For each side sort its windows
by decreasing gain and distribute cyclically to $q$ lists of equal length.
Their gains differ by at most $\beta b$, since the differences between first
and last in each group of $q$ sum to at most the entire range.

Keep one full side, one list of the other side, and the frozen observations.
Their total size is at least $\rho\sum_i s_i-O_q(1/k)$ with the sum over
ordinary windows. Here size means the sum of $s_i$ over the kept indices. The
final $g$ is $\sum_i d_i$, so (8) follows from $1-L+O_q(1/k+N\epsilon)<0$. No
two consecutive observations are missing, including at batch junctions. Thus
Section 3.2 applies.

Make a bipartite graph of the two vectors of symbols, one per side. If both
vectors agree, (8) gives a zero, hence the two original labels differ by at
most $2^{o(n)}$. This allows keeping a single representative per edge at
subexponential loss. In fact the first residue is also equal, forcing equality
for large $n$. Write $E$ for the number of edges, $P_L,P_R$ for the numbers of
distinct ordered vertex pairs on each side sharing some neighbor, diagonals
included. Then
$$
                            E^2\le P_L P_R.
$$
At a left vertex $x$ the union of its neighbors' neighborhoods contains at
least their average size. Summing gives $P_L\ge\sum_{xy}\deg(y)/\deg(x)$ over
edges and the reverse sum bounds $P_R$ from below. Apply Cauchy-Schwarz to the
square roots of these ratios and their reciprocals.

For a left pair choose witnesses sharing the same right vertex. Among its
realized left shift vectors, fixing one list leaves at most
$2^{(N+1)\epsilon n+o(n)}$ completions. Compare to one reference vector with
the same fixed shifts and take the signed difference of the two differences.
The other side and frozen shifts vanish too, exactly the hypotheses above. For
a fixed shift vector the number of vertex pairs is at most
$\prod_{i\text{ left}} P_i(v_i)$ with the local counts of (3). No witnesses
are charged. Sum this product over realized shift vectors by Hölder, using the
product within each list as one factor. Each $q$th power sum is bounded by the
completion factor times the product of local $q$th power sums on that list, by
projecting and then summing freely. The right pairs obey the same estimate.

Put $e=\kappa\lg z$ and $\Gamma=(\lg V-2e)/(2\rho)$, assuming $z>1$. The
preceding bounds give
$2\lg E\le\sum_i(bn\lg V-2j_i\lg z)+O_q(N\epsilon n)+o(n)$ over ordinary
windows. The freezing loss gives $\lg E\ge \xi n-O_q(n/k)-o(n)$. Using (6) and
first sending $n$ to infinity gives
$$
 \begin{aligned}
 \xi &\le \sum_i(\rho\Gamma b-e d_i)+O_q(1/k+N\epsilon)\\
     &=\Gamma L-\big(e-(1-\rho)\Gamma\big)\sum_i d_i
                       +O_q(1/k+N\epsilon).
 \end{aligned}
$$
For the values in (3), the logarithm bounds from L16185 with $b=81$ (and
$b=121$ for the upper bound on $\ln V$) give $\Gamma<0.9090$ and
$e>(10/22)0.9090$. Hence $k\to\infty$ contradicts the initial assumption. The
order of limits matters because the separation lemma supplies no effective
uniform onset as the number of windows increases.

Take $\xi<\gamma<0.9090$. We have $A_n=O(2^{\gamma n})$. Summing dyadic counts
proves the counting bound and summing again with weights $2^{-ns}$ starting at
$\lfloor\lg Y\rfloor$ gives the tail. For $0<s\le1$,
$(\sum a_i)^s\le\sum a_i^s$ for nonnegative $a_i$, by normalizing the sum to
one. Now (1) and $c(x)<1/x$ give
$\sum_C\eta_C^{0.9090}\le\sum_{x\in\mathcal P}x^{-0.9090}<\infty$. The
argument gives no numerical bound on this sum.

## 5. What the pair hierarchy loses

Let $h=H_2(\kappa)$ where $H_2(u)=-u\lg u-(1-u)\lg(1-u)$. The log checks give
$0.94995552<h<0.94995553$, by bounding $\kappa$ between $0.63092975$ and
$0.63092976$ and using $H_2'(u)=\lg((1-u)/u)<0$ there. Consider the flat
profile, and unrestricted local words with $j=\lfloor\kappa l\rfloor$. Their
number is $A=2^{hl+o(l)}$. Indeed in the binomial distribution at probability
$j/l$ the term at $j$ is largest by ratios of consecutive terms, hence between
$1/(l+1)$ and 1. Taking logs gives the assertion.

Even for the augmented symbols of Section 3, the difference alphabet in this
flat case has at most $2^{l+o(n)}$ entries at a fixed window of length
$l=bn+O(1)$ **if the appended entries have subexponential range**. On the
retained trajectories this range follows from the normalized increments. For
the obstruction one must specify the local relaxation. We use the full residue
pair counts before augmentation, as in (3), or the full level with any
appended coordinate having subexponential range. An arbitrary augmentation on
unrestricted words need not have that property.

For $1/q=\lambda$, the normalized log norm per bit in this relaxation is at
least
$$
                     a(\lambda)=\max(h,\,2h-1+\lambda).
$$
The zero shift alone contributes $A$, and spreading $A^2$ pairs evenly
minimizes the power sum by convexity. For equal lengths the resulting lower
limit on the exponent furnished by the norm calculation is $a(1/q)/(1+1/q)$.
As $q\to\infty$ the ideal local exponent after division tends to $h$, since no
shift has more than $A$ bases. The best continuous value of this lower bound
occurs at $\lambda=1-h$, giving
$$
                    c_*=\frac{h}{2-h}>0.904 .
$$
This applies to even orders $2r$ as well. More blocks refine the gain
balancing, but do not remove the diagonal.

The same obstruction covers unequal widths and fractional choices of lists in
this pair calculation. At flat height write $B_L,B_R$ for total widths. Apply
Hölder with a probability distribution over admissible projection lists on
each side, writing $\lambda_i$ for the inclusion probability of window $i$.
For example the factor for a list is the product of $P_i^{1/\lambda_i}$ over
the list, raised to the probability of the list in the geometric mean. A never
selected window uses the supremum. Indeed the product of the weighted factors
at a shift recovers the product of the local counts for selected windows,
since each such exponent sums to one. Section 2 then bounds the sum by the
geometric mean of the list sums. Free summation after projection gives the
product of the corresponding local norms. The projection test (8) requires
$B_R+\sum_{i\in L}\lambda_i b_i\ge1$ on averaging, and conversely on the
right, up to vanishing boundary losses. Thus the local norm cost in the
geometric mean is at least
$$
         \tfrac12\sum_i b_i a(\lambda_i)
       \ \ge\ \tfrac12 c_*\sum_i b_i(1+\lambda_i)\ \ge\ c_* .
$$
Here $a(\lambda)/(1+\lambda)$ decreases then increases at the stated
breakpoint. This bounds the numerical expression in this particular proof with
free local sums and negligible frozen width. The actual site exponent may be
smaller. Estimates that keep nonzero shifts coupled, use more than two bases,
or exploit a thinner local alphabet fall outside this calculation.

### 5.1. A tighter obstruction for a common exponential tilt

There is a stronger limit on improving (4) by expanding the number of offset
bits. Suppose for a single $z>1$ a local proof bounds the full weighted
residue correlation $C_l(0,\cdot)$ in counting norm of order $q$ by
$2^{o(l)}V^l$. Write $t=\lg z$ and $\lambda=1/q$, allowing the supremum at
$\lambda=0$. Since $C_l(0,0)=(1+z^2)^l$ and $\sum_w C_l(0,w)=(1+z)^{2l}$ by
(2),
$$
 \lg V\ge\max\{\lg(1+z^2),\ 2\lg(1+z)-1+\lambda\}.
$$
For this form of certificate, at **every** order,
$$
              \Gamma=\frac{\lg V-2\kappa t}{1+\lambda}>0.90805 .
$$
To see it, take $c=0.90805$, $u=0.7287$, $v=0.62103$. The elementary
inequality $\lg(1+z)\ge H_2(v)+v\lg z$ follows from the binomial count at
fraction $v$ on multiples of its denominator, and likewise at $z^2,u$. Take
the convex combination of the two lower bounds for $\lg V$ with weights
$1-c,c$. The slope divided by two is $(1-c)u+cv=0.6309302565>\kappa$. The
remaining constant before $c\lambda$ is greater than $c$, since
$$
 H_2(u)>0.84332,\qquad H_2(v)>0.95731,\qquad
 (1-c)0.84332+2c\cdot0.95731-2c=0.000013965.
$$
For a direct rational check of the two log inequalities, set
$L(x)=2\sum_{j=1,3,\ldots,29}((1-x)/(1+x))^j/j$. For
$(x,b_0)=(u,84332),(v,95731)$, direct substitution gives
$10^5(x L(x)+(1-x)L(1-x))>0.693148 b_0$. Section 2 of L16185 with $b=31$ gives
$\ln 2<0.693148$. This proves the obstruction independently of the precision
or implementation of the weighted norm. The same local inequality
$\lg V_i-2\kappa t_i>c(1+\lambda_i)$ can replace $a(\lambda_i)$ in the
preceding width calculation for separate weighted certificates at each window.

If the same single tilt must also absorb all gains by $e\ge(1-\rho)\Gamma$ as
in Section 4, the best possible bound in this scheme tends to **one** as
$q\to\infty$. For bounded $\Gamma$ the tilt parameter $t$ stays bounded, since
$(1+\lambda)\Gamma\ge2(1-\kappa)t$. Along any convergent subsequence with
limiting tilt $t_*$ the absorption inequality gives
$$
             4\kappa t_*\ge \lg(1+2^{2t_*}).
$$
The difference of the two sides is strictly increasing since $4\kappa>2$, and
it vanishes at $\theta/2$. Thus $t_*\ge\theta/2$. On that ray
$\lg(1+2^{2t})-2\kappa t$ is increasing by differentiation, and its value at
the endpoint is one. Conversely take $z=\sqrt 3$. Each correlation is at most
$4^l$ by Cauchy-Schwarz, so $V=4\cdot 2^{1/q}$ works, with $\Gamma=1$ and
$e=1/2$. This proves the limit and distinguishes it from the flat, fixed-count
relaxation above. These limitations are combinatorial and shared whenever the
same full binary alphabet and tilt are used.

## Appendix. A rational separation theorem for the projections

We prove the finite-subspace statement used in Section 3 by a lattice argument
and an auxiliary polynomial. The notation is local to this appendix and logs
are natural. Use a finite set $S$ of places containing infinity and otherwise
primes, with the absolute values of Section 3. For each place $v$ choose a
fixed **integral unimodular** matrix $L_v$ of size $n$. At infinity in Section
3 the difference matrix with a final coordinate has determinant one. At finite
places the matrices are identities. We prove that for $\sigma>0$ the nonzero
integer vectors satisfying
$$
 \prod_{v\in S}\prod_{i=1}^n |(L_v x)_i|_v\le |x|_\infty^{-\sigma}
 \tag{A1}
$$
lie in finitely many rational proper subspaces when $n\ge2$. The vector norm
in (A1) is the maximum norm at infinity. A nonzero integer has product of
absolute values over these places at least one by prime factorization. We
first give a polynomial fact.

### A1. A vanishing bound

Fix $b$ blocks, each with $N$ coordinates. Suppose the following data vary in
a sequence with parameter $D\to\infty$.

* The degrees $d_i\ge1$ satisfy $d_{i+1}/d_i\to0,\ d_1=o(D)$.
* Each $V_i$ is a primitive integer linear form in block $i$, with
$d_i\log H(V_i)\gg D$, where $H$ is largest absolute coefficient.
* $P\ne0$ is integral of block degrees at most $d_i$, with $\log H(P)=o(D)$.

Make independent formal substitutions $X_i=U_i+T_i W_i$ with vector
indeterminates $U_i,W_i$. Over their rational function field expand in powers
of $T_i-z_i$, where $z_i=-V_i(U_i)/V_i(W_i)$. The least weight $\sum k_i/d_i$
of a nonzero Taylor coefficient is $o(1)$.

Here is a proof. In fact this holds for any nonzero polynomial of individual
degrees at most $d_i$ in the $T_i$ with integer polynomial coefficients in the
indeterminates, with the same height bound and total degree $o(D)$ including
all indeterminates. The substitution above preserves these bounds by the
binomial theorem and is injective by setting the $T_i$ to zero. For one
variable, multiplicity $k$ implies divisibility by $(V(U)+TV(W))^k$ in the
integer polynomial ring. Indeed the linear factor is primitive over the
coefficient ring by disjoint indeterminates and primitive integer
coefficients. Clearing denominators preserves divisibility by a primitive
factor, since reduction modulo any irreducible shows a product of primitive
polynomials is primitive (iterate from the integers). Viewing the result as a
polynomial in a coordinate of $U$ with largest coefficient gives height at
least $H(V)^k$ by its top coefficient. This proves the assertion for one
variable.

For induction, denote the polynomial by $F$ and put $t=T_b,\ d=d_b$. Over the
coefficient field decompose
$F=\sum_{\nu=1}^k A_\nu(T_1,\ldots,T_{b-1}) B_\nu(t)$
with both lists independent, by a rank factorization of its coefficient
matrix. Here $k\le d+1$. A divided derivative is a partial derivative divided
by the product of the factorials of its orders, so it acts on monomials by
binomial coefficients. For the first list choose $k$ divided derivatives of
total orders at most $k-1$ giving a nonzero determinant. Indeed the row spans
over the field of rational functions in the variables, using derivatives up to
increasing order, must grow until full rank. A plateau would be closed under
differentiation. Its reduced echelon basis would then have derivatives in the
span and zero pivot coordinates, hence constant entries, giving a constant
linear dependence of the original polynomials. This contradicts independence.
Indeed a rational function over the coefficient field with all its partial
derivatives zero belongs to that field. In each variable differentiate the
relatively prime numerator and denominator. Each would have to divide its own
derivative, forcing constancy in characteristic zero. For the last list use
orders $0,\ldots,k-1$ in $t$ by the same argument. The determinant of the
matrix of mixed divided derivatives of $F$ thus factors as
$A(T_1,\ldots,T_{b-1})B(t)$, the product of these two nonzero determinants.

That mixed determinant is integral of total degree $o(kD)$ and log height
$o(kD)$. Each divided derivative increases the coefficient sum norm by at most
$2^{\deg F}$, the number of variables is fixed, and $\log(k!)=o(kD)$. A
nonzero coefficient in $t$ gives a scalar multiple of $A$ with these bounds. A
nonzero coefficient in the other $T$'s does the same for $B$. Use induction
with degrees $kd_i$ and parameter $kD$. Thus relative to the **original**
degrees both factors have least Taylor weight $o(k)$.

If the weight of $F$ were at least $\beta>0$ along a subsequence, take
$0<\beta<1$ by decreasing it. The coefficients of $(t-z_b)^j$ for
$j<\beta d/2$ in $F$ have weight at least $\beta/2$ in the earlier variables
whenever nonzero. Let their rank be $r$. Extend a basis of these coefficients
to a basis of the first list's span. Changing a basis only scales its
determinant. In $A$, differentiation costs at most $(k-1)/d_{b-1}=o(1)$ per
entry, so the weight bound $o(k)$ forces $r=o(k)$. In the last span at least
$k-r$ basis elements can be chosen with order at least
$h=\lceil\beta d/2\rceil$ at $z_b$, by rank of the projection to the first $h$
coefficients. By elimination take distinct orders throughout the basis. Their
sum, less $k(k-1)/2$ for the differentiations, is at least $(k-r)(h-r)$, since
$r$ orders are at least $0,\ldots,r-1$ and the rest at least
$h,\ldots,h+k-r-1$. This contradicts weight $o(k)$ for $B$ after dividing by
$d$, since $r=o(k)$ and $k\le d+1$. This proves the vanishing bound.

### A2. Lattices and their small subspaces

Suppose (A1) fails to have the asserted finite cover. Choose solutions with
$Q=|x|_\infty\to\infty$ eventually outside each fixed rational proper
subspace, by enumerating those subspaces and avoiding successive finite lists
(bounded sets are finite). Discard a finite initial segment so all coordinates
under the fixed matrices are nonzero. Along a subsequence the ratios
$\log |(L_v x)_i|_v/\log Q$ have limits, since these are nonzero integers of
ordinary size $O(Q)$. Their sum is at most $-\sigma$. Add a common positive
amount to the archimedean limits only, making the total zero, and call the
resulting array $c_{vi}$. At finite places $c_{vi}\le0$.

Define the lattice $\Lambda\subset\mathbb Z^n$ by
$|(L_v z)_i|_v\le Q^{c_{vi}+o(1)}$ at finite places, using as bounds the
**actual** absolute values for $x$. Its index is
$Q^{-\sum_{v\ne\infty,i}c_{vi}+o(1)}$ by unimodularity and independent
congruences at distinct primes. At one prime change integer coordinates by the
unimodular matrix, giving the product of the indicated prime powers as index.
For coprime moduli $a,b$, the two projections modulo $a,b$ are jointly
surjective since the Euclidean algorithm gives $ua+vb=1$ and hence independent
selectors. Iterating gives the required product. Measure lengths after
applying $B=\operatorname{diag}(Q^{-c_{\infty i}})L_\infty$. The transformed
lattice has covolume $Q^{o(1)}$. Choose greedy shortest independent vectors
$y_1,\ldots,y_n$ of $\Lambda$ in this norm, using Euclidean length after
transformation. Write $\lambda_i=|By_i|$.

We recall the elementary volume argument. In any dimension $r$ the product of
these greedy lengths lies between the covolume and a dimension-dependent
multiple of it. The first bound follows by taking the determinant of the
independent vectors. Its absolute value is at least the covolume by the
integer change of basis matrix and at most the product of lengths by
successive orthogonal projection. For the second use orthonormal coordinates
adapted to their successive spans and divide coordinate $i$ by $\lambda_i$. A
nonzero lattice vector with last nonzero coordinate $j$ previously had length
at least $\lambda_j$, hence now has length at least 1. Open balls of radius
$1/2$ around lattice points are disjoint, so the new covolume is at least the
ball volume (cut a ball into translates of parts of a fundamental
parallelepiped). This gives the bound.

After another subsequence $\lambda_i=Q^{l_i+o(1)}$, where
$l_1\le\cdots\le l_n,\ \sum l_i=0$. Indeed lengths are bounded below by
inverse powers from the matrix norm of $B^{-1}$ and the product is controlled.
The vector $x$ has transformed length at most $Q^{-\sigma/n+o(1)}$, so
$l_1<0$. Let $p$ be the last index with $l_p\le0$. Thus $p<n,\ l_{p+1}>0$, and
$U=\langle y_1,\ldots,y_p\rangle_\mathbb Q$ contains $x$.

We show that the height of $U$, defined as the largest absolute primitive
Plücker coordinate (the $p$-minors of a matrix of spanning columns, divided by
their gcd), is at least $Q^\xi$ for some $\xi>0$ along the sequence
eventually. The upper bound $Q^{O(1)}$ follows from the lengths. Call a
varying rational subspace small if it has independent spanning integer columns
of size $Q^{o(1)}$. Height $Q^{o(1)}$ implies this by row reduction at a
nonzero minor and clearing the common denominator. Sums and intersections of
small subspaces are small by elimination in fixed dimension.

For a rational $r$-space $W$ put
$$
 w(W)=\sum_v \min_{I}\sum_{i\in I} c_{vi},
$$
where $I$ consists of $r$ rows of $L_v$ independent on $W$. Use zero for the
zero space. For small $W$ we claim
$$
 {\rm covol}(B(\Lambda\cap W))=Q^{-w(W)+o(1)}
 \quad\text{inside its span}.                              \tag{A2}
$$
Take a small spanning integer matrix $Z$. Its columns have index $Q^{o(1)}$ in
the full integer lattice of $W$, since a nonzero minor bounds that index by
projection onto the corresponding coordinates. The index loss remains at most
this after imposing any subgroup constraints. The archimedean $r$-volume of
$BZ$ (the square root of the Gram determinant, obtained by orthogonalizing the
columns) gives the infinity factor of (A2) by the sum of squares of its
maximal minors (expand the Gram determinant by multilinearity, with repeated
row choices vanishing), since each nonzero unscaled minor is between 1 and
$Q^{o(1)}$.

For a finite prime $v$, write the imposed bounds as $v^{-k_i}$. In coefficient
space $\mathbb Z^r$ the congruence subgroup is the dual lattice of the lattice
generated by the coordinate rows and the rows $v^{-k_i}(L_v Z)_i$, since
pairing integrally with those rows is exactly the requirement. Its index is
the reciprocal covolume of that row lattice, since the dual basis is given by
the inverse transpose and a full sublattice of the integer lattice has index
equal to its covolume. The latter follows by taking one unit fundamental cell
per coset. This covolume is the positive gcd of its maximal minors, after a
common denominator is cleared and the scaling undone. Indeed for integer
generators, integer row operations from the Euclidean algorithm reduce one
column to a single nonzero entry and then proceed on the remaining rows,
giving a triangular basis with other rows zero. The gcd of minors is unchanged
by these invertible operations. Here one minor is 1 and denominators are
powers of $v$, so only the smallest $v$-valuation matters. It equals
$-\max_I\sum_{i\in I} k_i+o(\log Q)$ over full independent row choices, since
nonzero minors before scaling have size $Q^{o(1)}$, and any independent
partial selection extends to a full choice with $k_i\ge0$. Combine the indices
by the Chinese remainder theorem. This proves (A2).

Consequently $w(W)\le -\sum_{i\le r}l_i+o(1)$ by the volume argument, since
restricted greedy lengths are no smaller. For $W=U$ there is equality if $U$
is small, by the spanning shortest vectors. Also $w$ is supermodular,
$$
 w(W+V)+w(W\cap V)\ge w(W)+w(V).
$$
At each place order row costs increasingly. Greedily taking independent rows
shows that the minimum is the largest cost times dimension minus the sum, over
successive cuts, of the cost jump times the rank of the preceding rows on the
space. Ranks of a fixed linear image are submodular by the dimension formula,
proving the assertion.

If the height lower bound fails, pass to a subsequence where $U$ is small.
There are finitely many possible weights. Its weight is eventually
$M=-\sum_{i\le p} l_i$, the maximum of the negative partial sums, strictly
larger than each with index above $p$. Freeze one such $U_*$ of weight $M$.
The current $U$ eventually differs from it since it contains $x$. Their
intersection has weight at most $M+o(1)$, whereas their sum has weight
strictly below $M$ by a fixed margin since it has dimension greater than $p$.
Both spaces are small. This contradicts supermodularity and proves the height
claim.

### A3. Producing many small points on a high hyperplane

Put $r=n-p,\ N={n\choose r}$ and use exterior $r$-th powers, with coordinates
indexed by increasing $r$-subsets. For clarity a wedge of $r$ columns is the
list of their $r$-minors. A linear map acts on this list by its matrix of
$r$-minors, by expanding determinants of products. This preserves composition
and unimodularity. The determinant of the induced matrix is the original
determinant to power ${n-1\choose r-1}$, as seen on diagonal and elementary
addition matrices, which generate the invertible matrices by elimination
(interchanges are products of additions and a sign change).

Use forms $M_v=\bigwedge^r L_v$ with weights $c'_{v,I}=\sum_{i\in I}c_{vi}$,
of total sum zero. The $N$ integer wedge columns from the $y_i$ obey the
finite-place bounds
$$
 |(M_v z)_I|_v\le Q^{c'_{v,I}+o(1)}
$$
by determinant expansion. At infinity transform the columns by
$\bigwedge^r B$. Their entries in column $j$ have size at most $Q^{s_j+o(1)}$,
with $s_j$ the corresponding sum of $r$ exponents $l_i$, in increasing order.
We have $\sum s_j=0$ and $s_N>s_{N-1}$, since the largest subset is uniquely
$\{p+1,\ldots,n\}$. The transformed determinant has absolute value $Q^{o(1)}$
by the volume argument and determinant formula. The first $N-1$ original wedge
columns span the hyperplane $V$ given by wedging with
$y_1\wedge\cdots\wedge y_p$ to zero, since precisely these columns share an
index with the first $p$. Its primitive normal has height equal to that of $U$
by complementary minors.

Here are the details of balancing these columns. Divide transformed column $j$
temporarily by $Q^{s_j}$. All entries are at most $Q^{o(1)}$ in magnitude, and
the absolute determinant is $Q^{o(1)}$ with the same two-sided convention for
nonzero quantities. A row permutation makes every leading square minor have
magnitude $Q^{o(1)}$, by expanding along the last column and choosing a
sufficiently large cofactor at each stage. Pass to a fixed permutation and
keep that row order at infinity. Restore the column scales.

By subtracting integer combinations of earlier columns we can make the entry
in row $i$, column $j$ at most $Q^{s_{\min(i,j)}+o(1)}$ in absolute value.
Proceed in increasing $j$. Solve over the reals to cancel the first $j-1$
entries using the already adjusted earlier columns. The earlier leading
determinant has not changed. On dividing those columns by their respective
scales, the inverse leading matrix has entries $Q^{o(1)}$ in upper bound by
cofactors, so the required multipliers are $O(Q^{s_j-s_i+o(1)})$ for column
$i<j$. Round to nearest integers. Rounding leaves the early rows within the
stated bounds by induction, and the later rows stay within $Q^{s_j+o(1)}$ by
the multiplier bounds and $s_j\ge s_i$. These operations on the original
integer columns preserve the finite-place bounds and the hyperplane of the
first $N-1$.

Choose $\nu=(s_N-s_{N-1})/(2N)$. Put $t_i=-\nu$ for $i<N,\ t_N=(N-1)\nu$. The
differences $t_i-s_i$ are nonincreasing and sum to zero. Multiply transformed
row $i$ by $Q^{t_i-s_i}$. Its entry in column $j$ is now at most
$Q^{t_j+o(1)}$ by the preceding bounds, using monotonicity for $i>j$.
Equivalently, change the archimedean weights to
$w_{\infty i}=c'_{\infty i}-(t_i-s_i)$ in the fixed row order. Leave finite
weights $w_{vi}=c'_{vi}$. We have proved the following along a sequence of
$Q$'s.

* The fixed integral unimodular matrices $M_v$ and real weights $w_{vi}$
satisfy $\sum_{v,i}w_{vi}=0$.
* Each hyperplane $V$ has primitive normal of height between $Q^\xi$ and
$Q^{O(1)}$. It is spanned by integer columns $z$ with
$$
 |(M_v z)_i|_v\le Q^{w_{vi}-\nu[v=\infty]+o(1)} .             \tag{A3}
$$

### A4. The auxiliary polynomial contradiction

Fix a sufficiently large number $b$ of blocks. Select successive groups
$Q_1,\ldots,Q_b$ from the sequence with $\log Q_1\to\infty$ and
$\log Q_{j+1}/\log Q_j\to\infty$. Put
$D=(\log Q_b)^2,\ d_j=\lfloor D/\log Q_j\rfloor$. These satisfy A1, with
$d_j\log Q_j=(1+o(1))D$. Use $V_j$ for the primitive normal form at $Q_j$.

Construct an integer polynomial $P$ homogeneous of degree $d_j$ in each block
of $N$ variables. At each $v$ write it in coordinates $M_v X_j$. Impose zero
coefficients on monomials of exponent arrays $m_{ji}$ for which
$$
       \sum_{j,i} w_{vi} m_{ji}/d_j
         > b\bar w_v+b\nu/(4|S|),\qquad
       \bar w_v=N^{-1}\sum_i w_{vi}.                         \tag{A4}
$$
These are fewer than half as many linear conditions as unknowns, for $b$
sufficiently large. In fact in a uniformly chosen monomial the block
compositions are independent. Each weighted average has mean $\bar w_v$ by
symmetry and is bounded by $C=\max(1,\max|w_{vi}|)$. The variance of their sum
is at most $bC^2$, so by averaging squared deviations the fraction removed at
each place is at most $16|S|^2 C^2/(b\nu^2)$. Sum over $S$.

There is a nonzero solution with $\log H(P)=O(\sum d_j)=o(D)$. The
transformation matrices have integral inverses, and the entries of the linear
system have size $\le\exp(O(\sum d_j))$ by multinomial expansion. The number
$A$ of unknowns also has this bound. If entries are bounded by $B_0\ge1$, the
vectors with coefficients in $\{0,\ldots,H_0\}$ have at most
$(2AB_0H_0+1)^{A/2}$ images. For $H_0=\lceil4AB_0\rceil$ this is below
$(H_0+1)^A$. Subtract two vectors with the same image.

Now substitute into block $j$ an arbitrary formal linear combination of its
$N-1$ spanning vectors from (A3), plus an independent indeterminate vector
$Y_j$. The resulting polynomial is integral. Consider any coefficient of
degree $k_j$ in $Y_j$ in each block, with $\sum k_j/d_j\le\tau$ for a fixed
small $\tau>0$. In coordinates at $v$, each term producing this coefficient
uses a monomial surviving (A4), with exactly $k_j$ factors in block $j$ taken
from $M_v Y_j$ instead of the small vectors. Therefore the log of the absolute
value at $v$ of any nonzero such coefficient, divided by $D$, is at most
$$
 b\bar w_v+b\nu/(4|S|)-b\nu[v=\infty]+(C+\nu)\tau+o(1).
$$
Indeed removing a factor loses at most $(C+\nu)\log Q_j$ in the log bound. At
finite places all expansion coefficients are integral, and at infinity the sum
of coefficient norms apart from the factors in (A3) is bounded by $\exp(o(D))$
by the height bound, fixed matrices and multinomial expansion. The estimates
are uniform in monomials and $b,N$ are fixed. Sum over the places, using
$\sum_v\bar w_v=0$, and take $|S|(C+\nu)\tau<b\nu/4$. The result is negative.
A nonzero integer has product of absolute values over $S$ at least 1, so all
these coefficients vanish.

Over the rational function field in A1 the vector $U_j+z_j W_j$ lies in the
kernel of $V_j$, hence is a linear combination of the spanning vectors. Set
$Y_j=(T_j-z_j)W_j$. The just-proved vanishing forces least Taylor weight
greater than $\tau$, contradicting A1. This proves (A1), completing the
separation argument used in Section 3. $\square$
