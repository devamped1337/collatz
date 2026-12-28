---
name: theory/g2_divergence/L16099_repetitions_with_local_permutations/_proof
desc: |
  Use earliest and latest bases of a difference identity.
  Restrict the comparisons to the marked widths and estimate
  the space occupied by earliest representatives.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16099_repetitions_with_local_permutations/_proof

***

Use the conventions of
[[theory/g2_divergence/L16099_repetitions_with_local_permutations/_index|the local permutation estimates]].
First prove separation directly from the assumed Subspace
Theorem. Then check the inputs to the interval arguments of
L15470 and L14546. Logs are binary.

## 1. A difference identity

Use two trajectories over the same $Q$. Let $Z_t$ be their
numerator difference at date $t$ and $J_t$ the odd count in
the first word up to but excluding $t$. Set $K=J_l$. For a
binary word $V$ of length $m$ and weight $v$ write
$$
 D(V)=\sum_{i:V_i=1}2^i3^{\#\{j>i:V_j=1\}}.
$$
Its branch composition is $u\mapsto(3^vu+QD(V))/2^m$ and
$0\le D(V)\le\sum_{i<m}2^i3^{m-1-i}<3^m$.

Order the permuted intervals from left to right, writing
$a_i,b_i$ for their starts and exclusive ends, $1\le i\le r$.
Let $c_i$ be the difference of the two $D$ values on interval
$i$. There the multiplicative factors on the two inputs
coincide. Between intervals the additive terms cancel at
each step. Thus
$$
 2^l Z_l=z_0+\sum_{i=1}^r z_i,\qquad
 z_0=3^K Z_0,\qquad z_i=2^{a_i}3^{K-J_{b_i}}Q c_i.           \tag{1}
$$
Append the sum as a final row after the original coordinate
rows. Give these rows the nondecreasing times
$0,a_1,\ldots,a_r,l$. At each cut between rows, if the time
of the next row is $t$, the sum on the left is exactly
$2^t3^{K-J_t}Z_t$. This is nonzero for $t<l$. If $Z_l=0$,
the last interval must end at $l$ since a matched final
step has nonzero multiplier and $Z_{l-1}\ne0$. The last
jump then has length at most $w$.

## 2. Separation by fixed rational forms

Suppose along a sequence $l\to\infty$ the asserted left side
in (a) is at most $(1-\epsilon)l$ with fixed $\epsilon>0$,
using either version with its hypotheses. Pass to a subsequence
with fixed $r$. Choose a rational linear subspace $V$ of least
dimension containing the nonzero integer vectors
$(z_0,\ldots,z_r)$ for infinitely many indices and restrict
to those indices. Use as coordinates on $V$ a fixed independent
selection of the original projections. The original rows and
appended sum are now fixed rational forms.

On $V$ choose the earliest independent basis of rows by scanning
from the left, and the latest by scanning from the right.
The former uses only original rows. At any cut the excess of
the number of selected rows on the left for the earliest basis
over the corresponding number for the latest is
$$
 \operatorname{rank}(\text{left})+\operatorname{rank}(\text{right})
     -\dim V .
$$
Indeed each scan exhausts the rank on the side it starts from.
This is the dimension of intersection of the two spans. If
the sum on the left is nonzero on the vector, the intersection
contains that nonzero form, since the appended sum minus all
remaining original rows also represents it. Multiply the excesses
by the times between consecutive rows and sum. By telescoping
the latest basis has sum of times at least $l-w$ greater
than the earliest basis, or at least $l$ greater if $Z_l\ne0$.

Use the earliest basis at infinity and three and the latest
at two, with $|p|_p=1/p$. At infinity and three together
the absolute value product for $z_0$ is at most $|Z_0|$,
and for $z_i$ it is at most
$2^{a_i}Q3^{b_i-a_i}$, by (1). At two every selected row
has absolute value at most two to the negative of its time,
including the appended sum. Thus the product over all
selected forms and places is at most
$2^{-l+w}|Z_0|Q^J3^w$, with the $+w$ in the exponent
omitted if using the stronger terminal hypothesis. In
either case this is at most $2^{-\epsilon l}$.

The integer coordinate vector $u$ on $V$ has
$\|u\|_\infty\le2^{O(l)}$ by (1) and the supposed violation.
For dimension one the product just bounded is at least a
fixed positive constant, since $|u|\,|u|_2\,|u|_3\ge1$.
For dimension $d\ge2$ use
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|the assumed theorem, equation (1.1)]]
over $\mathbb Q$ at $\infty,2,3$. In that normalization the
projective height $H(u)$ is at most the product of the three
local sup norms by integrality, and at most $2^{O(l)}$.
The normalized product is therefore at most
$H(u)^{-d-\epsilon'}$ for some fixed $\epsilon'>0$.
Finitely many proper rational subspaces cover these vectors,
contrary to the minimal dimension of $V$. This proves (a).

## 3. The finite comparison

Suppose the finite assertion in (b) fails. For $j\to\infty$
take $\eta=\delta=1/j$, $M=2j$, and counterexamples
$N=N_j\ge j$. Write $C_j=C+1/j$. For each integer
$N\le n\le jN$ mark the $n$ letters starting at $b(n)\le C_jn$.
The starts are nondecreasing because the set of possible
lengths shrinks. Take one attaining comparison of length
$l\ge n$ at each mark. The first $n$ letters of both copies
lie within the distinct prefix since
$(1+C_j)jN\le(1+C)2jN$. Any excess of $l$ beyond this prefix
is harmless because the definition requires unequal
corresponding departures throughout that comparison.

Let $U(H)$ be the length of the union of marks before $H$.
We verify the profile hypotheses of
[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/_proof|L15470, Sections 1–2]].
Take interior scales $L$, meaning $N/L\to0$ and
$L/(jN)\to0$, allowing subsequences. Put $h_t=\log(|x_t|+Q)$.
The branch inequalities
$$
 |x_t|+Q\le2(|x_{t+1}|+Q)\le3(|x_t|+Q)
$$
give slopes between $-1$ and $\theta-1$ and $h_0=o(L)$.
Also the increment differs from $-1+\theta(x_t\bmod 2)$ by
$O(Q/(|x_t|+Q))$ since the corresponding multiplicative
identity has additive error at most $2Q$. On any fixed
multiple of $L$ dates the total error is
$O(Q\log(1+L/Q))=o(L)$ by distinctness and $Q\le N$.
Extract locally uniform limits $f,W$ of the linear
interpolations of $h_t/L,U(t)/L$ at $t/L$. These are
nonnegative, vanish at zero, and $W$ and $v-W(v)$ are
nondecreasing. The upper slope of $f$ is at most $1/b_*$,
where $b_*=3419/2000$ and $3^{3419}<2^{5419}$.

For a mark beginning by $O(L)$ with $n$ comparable to $L$,
its attaining length $l$ is $O(L)$. Indeed $w\le l/j$ and
$\log Q=o(l)$, so (a) gives a starting difference of log
size at least $l-o(l)$ while both starting heights are $O(L)$.
In particular $w=o(L)$. Suppose the scaled starts tend to
$i\le s$ and $n/L\to d>0$. Part (a) and the height increments
give
$$
 \max(f(i),f(s))\ge d,\qquad
 f(i+d)-f(i)=f(s+d)-f(s).                                    \tag{2}
$$
For the equality the odd counts in the first $n$ positions
differ by at most $w$, even when this cuts a permuted interval.
We need no permutation comparison at the shortened width.
The argument includes $i=s$ in the limit.

## 4. Coverage of a positive interval

If $f(u)=0$ and $f>0$ between $u$ and $v$, we require
$$
 v-u\le (1+1/b_*)(v-W(v)).                                  \tag{3}
$$
Work in the prefix of length $H=\lfloor vL\rfloor$.
For fixed $\epsilon>0$ omit marks of width below $\epsilon L$,
all within the first $(1+C_j)\epsilon L$ positions.
Of the remaining marks crossing the endpoint keep only the
earliest start, truncating there. Take a minimal subcover of
the union of contained marks. No point is covered three times
in this subcover, since two extreme intervals through it
would cover the third. Thus at most $k\le1+2v/\epsilon$
marks remain. Each begins by $O(L)$. For those with width
possibly much larger than $L$, the same argument using (a)
gives $l=O(L)$ since $l\ge\epsilon L$. Each retained mark,
even truncated, is therefore covered except for $o(L)$
positions by at most $J+1$ intervals translating strictly
earlier to identical words in the prefix.

Take endpoints $a,h$ rounding two fixed scaled dates strictly
inside $(u,v)$. Split the stretch between them into a bounded
number of pieces of size at most $\xi L$, for fixed $\xi>0$.
Use the earliest occurrence of each piece in the prefix.
A representative cannot meet a translated interval trimmed
by $\xi L$ on each side, since it would then fit in that
interval and translate earlier. Thus the representatives'
union has length at most
$$
 H-U(H)+(1+C_j)\epsilon L+2k(J+1)\xi L+o(L).               \tag{4}
$$
Cut the union at all representative endpoints and copy the
subdivision back to the original pieces. Each resulting
cell of the union may now be used many times.

The arithmetic charging these cells is that of L15470,
Section 2. Write $J_t$ for the total odd count before date
$t$, $D_t=2^{t-a}3^{J_a-J_t}$, and $V_t$ for the cell word
used at a subdivision start $t$. For a cell word $V$ of
weight $p$ put $z(V)=Q3^{-p}D(V)$ with $D(V)$ from Section 1.
The magnitudes of the sites from $a$ to $h$ are at least
$2^{cL}$ for fixed $c>0$ and large $L$, by positivity on
this compact interval. A change of sign would require a
magnitude at most $Q$. With the common sign $\sigma$,
telescoping gives
$$
 D_h|x_h|=|x_a|+\sigma\sum_t D_t z(V_t),\qquad
 \frac{D_h|x_h|}{|x_a|}
 =\prod_{a\le t<h,\ x_t\ \mathrm{odd}}(1+Q/(3x_t)).
$$
The product differs from one by $O(LQ2^{-cL})$. The summands
before the sign are nonnegative, hence each is exponentially
small relative to $|x_a|$.

Use Proposition T3, `prop_repeated_summands`, in
`paper/parts/p07_machinery/separation_lemmas.tex`. Omit zero
generators, and take one generator per remaining cell. At
fixed meshes pass to a subsequence fixing the number of
terms and generators, incidences, and sign. The heights are
$O(L)$ and denominators use only two and three. The endpoints
are positive integers and the exponents in $D_h$ have the
required signs. Thus T3 gives
$$
 h-a\le\log |x_a|+
    \sum_V\log^+(|z(V)|\,|z(V)|_2\,|z(V)|_3)+o(L).
$$
Each cell costs at most $\log Q+\theta |V|$ by clearing the
power of three. The number of cells is bounded, so the
total $\log Q$ cost is $o(L)$. Use (4), divide by $L$, and
move the two scaled dates to $u,v$. The initial height tends
to zero. Send $\xi$ to zero before $\epsilon$, obtaining
(3) since $\theta\le1+1/b_*$.

## 5. Two scales and density

Apply the interval contradiction in
[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/_proof|L15470, Sections 3–7]].
We spell out the scope of this input. It rules out sequences
of marks indexed by every integer $N\le n\le jN$ with
nondecreasing starts at most $C_j n$, widths $n$, and the
following limiting data on all interior scales.

* The profiles have the slopes and monotonicities in Section 3.
  Every positive limiting width with bounded scaled start
  has a pair satisfying (2).
* Each positive interval starting from a zero satisfies (3),
  using coverage from the start of the whole prefix.

Indeed the two lower limits in that argument are the infima
of subsequential limits of $b(L)/L$ and $U(L)/L$ over
interior scales. Both are attained by diagonal extraction
and are unchanged as lower bounds under bounded positive
rescalings away from zero. The first is at least $b_*$ by
(2). Section 3 there takes scales attaining first the start
ratio and then the covered fraction, moving the latter to
the beginning of a component. The first mark starts by
$C_j N$. At each subsequent component start $s$ with
preceding width $n$, we still have
$b(n+1)=s$ and $U(s)=U(b(n))+n$ by monotone starts and
strictly increasing ends. Thus the two choices give exactly
its alternatives I and II with common lower limits.
Sections 4–6 there use the slopes, (2), (3), and these
component identities. In Section 7 the same rational
exclusions rule out every common pair of lower limits.
No step of that contradiction translates a mark as a whole
or needs equality of the two marked words. This proves
the finite assertion. At the selected width all starts
through $\lfloor Cn\rfloor$ have their full length-$n$
departures in the distinct prefix, so the requirement of
unequal corresponding numerators costs nothing there.

For a fixed orbit of distinct numerators the finite hypotheses
hold at all large $N$. This gives the upper limit. For the
density conclusion take $N=\lfloor cX/((C+\delta)M)\rfloor$.
Every integer $h$ from the selected $n$ through
$(C+\delta)n/c$ is at most $X$ and satisfies $b(h)>ch$
by monotonicity. This supplies at least
$(C+\delta-c)N/c$ integers. Divide by $X$ and take lower limits.

## 6. Arbitrary translations at positive lower speed

Use the second comparison rule. Exact repetitions guarantee
that the minimum exists, and once more $b(n)$ is nondecreasing.
Put $\rho=1+\beta$. The needed estimate for a bounded family
of marks in a prefix of length $H$ is
$$
                    \rho U\le H+o(H),                         \tag{5}
$$
where $U$ is their union length. Here each mark is covered
apart from $o(H)$ positions by at most $J+1$ disjoint intervals
translating strictly earlier. Truncating such a mark is allowed.

To see (5), in the single-step calculation of
[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_proof|L14546, Section 1]]
the representatives of mesh size $q=\lfloor\xi H\rfloor$
have union length at most $H-U+2k(J+1)q+o(H)$ for $k$ marks,
by the trimming argument of Section 4. Positive lower speed
makes the magnitudes exponential throughout the suffix from
$q$ through $H$, so the same T3 bound applies there. The
initial height is $O(q+1)$. The cell cost is at most
$\theta|V|$, or $p\theta |V|+o(H)$ with limiting frequency
$p$ since all prefix odd counts differ from their linear
approximation by $o(H)$ uniformly on the prefix. In detail,
$3^{-p_V}D(V)$ for an actual cell of weight $p_V$ is a
sum over odd positions $i$ of $2^i3^{-1-p_i}$, with $p_i$
the number of preceding ones in that cell. As
$p_i=p\,i+o(H)$ the geometric ratio $2/3^p<1$ bounds this
sum by $2^{o(H)}$, and clearing $3^{p_V}$ gives the stated
cost. The number of cells is bounded at fixed mesh. Thus
$H\le\gamma(H-U)+O_{k,J}(q)+o(H)$ with $\gamma=\theta$
or $p\theta$, as applicable. Let $\xi$ decrease to zero,
using $\rho=\gamma/(\gamma-1)$, to get (5).

For a single raw comparison of length $l$ at start $s=O(l)$,
apply (5) with $H=s+l$. This gives $s\ge\beta l-o(l)$.
In particular if $b(n)=O(n)$ the attaining $l\ge n$ is
$O(n)$, whence $A\ge\beta$. Also for marks starting by $H$
all attaining lengths are $O(H)$, since otherwise the
single-mark bound would fail on a subsequence. Thus even
after restriction to the marked width or truncation at $H$
the omitted letters number $o(H)$ uniformly. This justifies
(5) for the selected marks.

These are the inputs to
[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_proof|L14546, Sections 2 and 4]].
For the four tested widths at starts at most four times
their widths, (5) at each component end yields
$\beta u+\rho V\le s+o(N)$ for a component of start $s$,
length $u$, and total earlier coverage $V$. Connecting
marks one through three, starting a component at two that
includes three, or starting at three and including four
would respectively require
$$
 10\beta\le16+o(1),\quad
 10\beta+4\rho\le24+o(1),\quad
 15\beta+6\rho\le40+o(1).
$$
All fail for the base $\beta$. Then the fourth is isolated
and at least $16N$ letters are covered earlier, requiring
$15\beta+16\rho\le60+o(1)$, also false.

If $B<\infty$, mark the last width of each constant run of
$b$. For the full union before $H$, discard starts below
$\epsilon H$ at cost $O(\epsilon H)+O(1)$ by $A\ge\beta$.
Each remaining width is at least $\epsilon H/(B+1)$.
Keep only the earliest mark crossing the boundary and a
minimal subcover of the contained marks. Their number is
bounded at fixed $\epsilon$ as in Section 4. Applying (5)
and then sending $\epsilon$ to zero gives the same estimate
for the full union.

For completeness write $s_j,u_j$ for successive component
starts and lengths, $U_j$ for cumulative coverage through
component $j$. All components are finite since $\rho>1$.
Applying (5) at their ends gives
$\beta u_j+\rho U_{j-1}\le s_j+o(s_j)$, first using the same
bound to get $u_j=O(s_j)$. For last width $m$ in component
$j$, we have
$$
 s_{j+1}=b(m+1)\le(B+o(1))m,\quad m\le u_j,\quad
 s_j+u_j=b(m)+m\ge(A+1-o(1))m .
$$
Put $y_j=U_j/s_{j+1}$, $y=\liminf y_j$, and $v_j=u_j/s_j$.
Then $v_j$ is bounded away from zero by the displayed bounds.
We have $\beta v_j+\rho y_{j-1}\le1+o(1)$, so
$y<1/\rho$ and $A\ge\beta/(1-\rho y)$ since each width
in the component is at most $u_j$ and its start at least $s_j$.
Also
$$
 (B+o(1))y_j\ge U_j/m\ge
 (y_{j-1}+v_j)\max\{1/v_j,(A+1)/(1+v_j)\}-o(1).
$$
For $0\le y_{j-1}<1$ the maximum after multiplication is
minimized at $v_j=1/A$, by opposite monotonicities. Taking
lower limits gives $(B-A)y\ge1$. Combining gives
$A>\beta$ and $B\ge A(A+1)/(A-\beta)$. The latter is at
least $(\sqrt\beta+\sqrt{1+\beta})^2>8.723411$ by the
single-step comparison in L14546, Section 5.
