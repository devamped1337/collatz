---
name: theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits
desc: |
  A prescription modulo any odd Q has arbitrarily small polynomial
  cost in the joint endpoint law for a fixed list of affine inputs.
  The intercepts are unrestricted and the slopes can share factors
  with Q. A quantitative variant states its extra hypothesis.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits

***

## Erasing an odd residue class

Use the map and binary logs of
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]], extending $T$ to all integers.
Fix $0<\rho<1$, an integer $n$ tending to infinity and an interval
$\mathcal J$ of length $2^w$, $w\ge2n$. Start with $y$ uniform on
its integers. Take $r$ rows $x_i=a_i y+I_i$ with positive integer
slopes $a_i\le2^{n^\rho}$ and arbitrary integer intercepts. Prescribe
any one class of $y$ modulo an odd $1\le Q\le2^{n^\rho}$. For fixed
$r$ and each $C>0$ the cost in total variation for the record
$$
 \left(y\bmod 2^t,\ (T^n x_i,J_n(x_i))_{i=1}^r\right),
 \qquad 0\le t\le n^\rho,
$$
is $O_{C,\rho,r}(n^{-C})$. This holds also after conditioning both
laws on the same particular binary prefix of length $t$. The only
arithmetic input needed is the finite-place rational Subspace
Theorem specified on the card. No coprimality of $Q$ with any slope
is needed.

There is a separate quantitative implication. Under hypothesis (D)
below put $F=(\log n/\log\log n)^{1/7}$. The cost is at most
$n^{-c_\rho F/r^3}$ for $1\le r\le c_\rho F^{1/3}$ with a positive
constant and sufficiently large $n$. An effective bound in (D)
gives an effective constant here. The fixed-list assertion suffices
for the permanent disagreement and family laws.

## The cost of a displacement

For a Haar pair $z,3^d z+q$ start the second count at $d\ge0$.
Write $D$ for second adjusted count minus first, $\tau$ for the
first date of equality of sites and adjusted counts,
$P=\psi(d,q)$ for the limiting mean absolute gap. Use
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, part 1]]
for the pair estimates. For integral $q$ write $I$ for the current
ordered intercept and $G=(|I|/(1+3^{|D|}))^{1/2}$. Stop at $T_a$,
the earlier of $\tau$ and a hit of $|D|=a$, $a>d$ integral. Then
$$
 \Pr(|D_{T_a}|=a)\le P/a,\qquad
 \mathbb E T_a\ll a(1+P)+G_0 .
$$
Indeed the remaining distance is a nonnegative martingale
dominating $|D|$. Stopping also at a deterministic bound gives the
first inequality in the limit. Up to the truncated stop, the mean
number of moves from level $i$ equals the mean increment of
$|D-i|$ and is at most $P+|i|-|d-i|\le2P$. Each entry to $i\ne0$
costs at most $4+v_2(|i|)$ expected dates including the next move.
Sum over $0<|i|<a$, using $\sum_{j<a}v_2(j)\le a$ for positive $j$.
At zero even the total expected occupation before absorption is
$O(1+G_0)$ by the same part of L15406. Remove the truncation.
With $a=\lceil\sqrt n\rceil$ this proves
$$
 \Pr(\tau>n)\ll(1+P)/\sqrt n+G_0/n
$$
by Markov's inequality, also trivially for $d\ge a$.

For a translation, $d=0$, allow $q\in\mathbb Z[1/3]$.
Write $q=b/3^j$ in lowest terms with $j\ge0$ and put
$h(q)=\log\max(1,|b|,3^j)$. Then
$$
 \Pr(\tau>n)\ll\sqrt{(1+h(q))/n}.
$$
Indeed wait for $j$ odd steps of the translated row. At that date
$l$, of mean $2j$, the ordered intercept is integral and
$\log(2+G_l)\ll1+h(q)+l$ by the word formula. Wait another
$\lceil C_0(1+h(q)+l)\rceil$ dates with $C_0$ sufficiently large.
The drift $\mathbb E(G_{i+1}\mid\mathcal F_i)\le\kappa G_i+1$,
$\kappa<1$, gives bounded mean $G$ at this restart. A delay over
$n/2$ costs $O((1+h(q))/n)$. Use the integral estimate on the
other paths. The mean remaining distance is at most
$P\ll\sqrt{1+h(q)}$ by L15406. We may suppose $n\ge1+h(q)$.

## Occupied cells

The letter $P$ will now denote an integer at least $10^5$.
For the quantitative implication only use the following statement.

**Hypothesis (D).** For integers $R\ge16$ consider all positive
integers $L$ admitting $2\le d\le R$ nonzero integers $z_i$ with
$$
 M_i=4^{u_i}3^{v_i}\mid z_i,\quad
 0=u_1\le\cdots\le u_d\le L,\quad
 0\le v_i\le2L/\log 3,\quad
 \sum_i\log(|z_i|/M_i)\le1.8L,
$$
where the exponents are integers, no initial sum
$\sum_{i=1}^j z_i$ vanishes and $4^L\mid\sum_i z_i$.
These $L$ occupy $O(R^7\log(2R))$ dyadic intervals
$[2^j,2^{j+1})$ with integral $j$.

Take integers $L>P^2$, odd $Q\ge3$ with
$P(1+\log Q)\le L/1000$, and $h$ with $Q\nmid h$.
Use the centered representative $A_s$ of $4^s h$ modulo $Q3^s$.
Write
$$
 u_s=A_s/(Q3^s)\quad(0\le s\le L),\qquad
 c_s=4u_s-3u_{s+1}\quad(0\le s<L).
$$
The $c_s$ are integers with $|c_s|\le3$. Divide the positions
$[\lceil L/10000\rceil,L)$ into cells of length $\lceil L/P\rceil$,
shortening the last. **At least $P/12000$ cells contain a nonzero
digit** for all sufficiently large $L$ at fixed $P$. Under (D)
this holds off $O(P^7\log(2P))$ dyadic intervals, including the
discard of small $L$. In both cases the exclusions are independent
of $Q,h$.

To prove this, telescope to obtain
$$
 A_L+Q\sum_{s=0}^{L-1}4^{L-1-s}3^s c_s=4^L A_0 .
$$
Here $Q\nmid A_L$, $0<|A_L|<Q3^L<4^L$, so some digit is
nonzero. In increasing order of reversed position $L-1-s$ group
the nonzero digits by cutting at gaps greater than $L/P$.
A group with endpoints $a,b$ contributes
$$
 X_i=Q4^a3^{L-1-b}g_i,\qquad 0<|g_i|\le12\cdot4^{b-a},
 \qquad v_2(g_i)\le1 .
$$
Indeed the first term after factoring is a nonzero digit times
$3^{b-a}$ modulo four, and the size follows by summing a geometric
progression. There are at most $P+1$ groups.

Suppose $\sum_i(b_i-a_i)\le L/1000$. For (D) take
$z=(A_L,X_1,\ldots)$ and the displayed group factors
$4^{a_i}3^{L-1-b_i}$ for their moduli, with first modulus one.
All initial sums equal $A_L$ modulo $Q$. The total logarithmic cost
is at most
$$
 (\log 3)L+(P+2)(4+\log Q)+2L/1000<1.8L .
$$
Use $R=P+3$.

For fixed $P$ there is a direct proof. If the last group starts
above $L-L/(2P)$, move it to the right in the telescoping identity
and put $a_*$ equal to its start. Otherwise put $a_*=L$.
The new right hand side $Y$ is nonzero modulo $Q$, divisible by
$4^{a_*}$ and separated in binary valuation from every retained
$X_i$ by at least $L/P-1$. At least one group remains since
$|A_L|<4^{a_*}$. Use coordinates $x=(A_L,X_1,\ldots,X_j)$
for the retained groups. Take all coordinate forms at infinity
and at three. At two replace the first coordinate form by the
sum, so these forms also are independent. The log of the product
of the absolute values of all the forms at their places is at most
$$
 (\log 3)L+(P+2)(4+\log Q)+2L/1000-2a_*<-L/3 .
$$
The group factors were removed by their valuations at two and
three. The maximum coordinate is at most $2^{3L}$. Dividing by
the common gcd to make $x$ primitive cannot increase this product,
since the product of the three absolute values of a positive
integer is at least one. For a primitive vector the product of the
three maximum norms is its height, equal to its maximum real norm.
Thus
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]]
applies with $\epsilon=1/12$. The dimension and forms have only
finitely many choices. Along an unbounded sequence there would be
a fixed nontrivial rational relation. Substitute
$A_L=Y-\sum_i X_i$. Among the nonzero terms of the resulting
relation the smallest binary valuation is unique for large $L$,
since the group starts are separated by more than $L/P$ and
$Y$ has the stated separation. This is impossible.

We have proved that the sum of group widths exceeds $L/1000$.
Deleting the excluded initial positions in the original order
and the one possible straddling gap within a group loses at most
$\lceil L/10000\rceil+L/P$. The remaining gaps have total length
at least $L/2000$. Enlarging each occupied cell by one cell length
in both directions covers them at cost at most $6L/P$ per cell.
This proves the assertion.

## The finite measure on numerators

First take $t=0$, $Q>1$, all slopes odd and include $x_r=y$.
Use uniform $y\bmod2^n$. For the parity word of each row write
$$
 q_i=J_n(x_i),\qquad T^n x_i=2^{-n}3^{q_i}x_i+U_i,\qquad
 P_i=2^n U_i,\quad S_i=a_i3^{q_i}.
$$
Choose the first $A$ maximizing $S_i$. Set
$$
 B_i=S_i T^n x_A-S_A T^n x_i,\qquad Q_i=\lfloor B_i/S_A\rfloor .
$$
The lift of $y$ cancels from $B_i$. At label
$b=((q_i)_i,A,(Q_i)_i)$ let $\mu_b$ be the joint mass of that label
and $P_A\bmod M$, $M=S_A Q$. We aim to average the residue over
all lifts of its reduction modulo $S_A$, with small **summed**
error over all labels.

Use $P$ a sufficiently large constant depending on $C,\rho,r$
for the fixed-list case. Under (D) take $P=\lfloor\epsilon F\rfloor$
with small $\epsilon>0$ depending on $\rho$. Put $D=\delta P/r^3$
for a small constant to be chosen, ensuring $D\ge10$ by increasing
the fixed $P$ or reducing the allowed constant on $r$.
Weight each input by
$$
 \mathbf 1_{\{\max_i |q_i-n/2|\le n^{0.56}\}}
 \prod_i\min(1,(2-U_i/n^D)_+) .
$$
Each row separately has fair bits. The binomial tail and
$\mathbb E U_i=n/4$ bound the mass discarded by $O(rn^{1-D})$.
Use the weighted masses henceforth. For fixed counts, the identity
$$
 B_i/S_A=2^{-n}((S_i/S_A)3^{q_A}I_A-3^{q_i}I_i)
                 +(S_i/S_A)U_A-U_i
$$
bounds the number of labels of positive mass by $n^{r(D+2)}$,
regardless of the offsets of the intervals for $Q_i$.
On retained counts $M\le2^n$ for large $n$. At a given label
and residue the numerator $P_A$ lies in $[0,2^{n+1}n^D]$ in
a single class modulo $M$. Each such numerator at fixed count
determines the parity word, hence $y\bmod2^n$ by oddness.
Thus $\|\mu_b\|_\infty\ll n^D/M$.

## Many separated translations

Fix $\max(\rho,0.56)<\alpha<\beta<1$. Take powers of $10^5$
between $n^\alpha$ and $n^\beta$. Use all in the fixed-list
argument for sufficiently large $n$. Under (D) omit the exceptional
dyadic intervals. Since $P^7\log(2P)\ll\epsilon^7\log n$, at least
a constant times $\log n$ powers remain for small enough $\epsilon$.
For all retained powers $L$ the cell assertion applies.

Let $K$ be a large absolute constant and $W=\lceil Kr^2\rceil$.
At each power sample $\lfloor P/(10^6 W)\rfloor$ cells one after
another uniformly among cells of index more than $W$ away from
all those already selected at this power. Use independent samples
across powers. At most $(2W+1)P/(10^6W)$ cells are forbidden at
any stage. Take $P$ large enough relative to $W$ in the fixed
case, while $P/W\to\infty$ under (D). In increasing order write
$[s_i,t_i]$ for the selected cells with both endpoints included,
and $L_i$ for their powers. With $2s_{m+1}=n$,
$$
 m\asymp_{\rho,K}P\log n/r^2,\qquad
 2s_{i+1}-2s_i\ge W L_i/P .
$$
Across powers the second bound uses $L_{i+1}\ge10^5 L_i$.
Take independent fair bits $\xi_{is}$ and let
$$
 V_i=\sum_{s=s_i}^{t_i+1}\xi_{is}(4/3)^s .
$$
The $S_A V_i$ are integral on retained counts.

Write $e(z)=\exp(2\pi i z)$. For $Q\nmid h$ the character on a
single summand $S_A(4/3)^s$ at $h\bmod M$ is $e(u_s)$ from the
cell calculation. A nonzero digit forces
$\max(|u_s|,|u_{s+1}|)\ge1/7$. Averaging over the corresponding
bit bounds the modulus of the mean character by $\cos(\pi/7)$.
At every selection at least $P/24000$ occupied cells remain for
this $h$, among at most $P+1$ possible cells. Thus for an absolute
$c_0>0$ independent of $K$ we have
$$
 \mathbb E\prod_{i=1}^m |e(hS_AV_i/M)-1|^2\ge c_0^m .
$$
Indeed restrict first to the event that all selected cells are
occupied, then average each squared difference over its bits.

## Cancellation

Write $\mathcal T_v$ for translation of a measure by $+v$.
For all choices of the cells and bits, if $K$ is large enough,
$$
 \nu_b=\prod_i(\mathcal T_{S_AV_i}-1)\mu_b,\qquad
 \sum_b\|\nu_b\|_1\le(c_0/8)^m .
$$
The norm sums absolute masses. For a subset $S$ of the shifts
in the expansion change $y$ to $y+V_S$, $V_S=\sum_{i\in S}V_i$,
preserving uniform measure modulo $2^n$. With the same lift of $y$
throughout, use exact rational arithmetic in $\mathbb Z[1/3]$.
Each term records the label at $y+V_S$ and the residue
$$
 P_A(y+V_S)+S_A(y+V_S)V_S\bmod M,
$$
where $S_A(y+V_S)$ denotes the selected slope. The $B_i$ still
agree with their values for integer lifts by cancellation.

For the $i$th choice start at $Y$ obtained by adding any subset
of the earlier shifts. Compare $Y$ with $Y+V_i$ in all rows by
date $2s_{i+1}$. Later shifts are divisible by $2^{2s_{i+1}}$
in the dyadic integers. In row $k$ the words through $2s_i$
coincide. If the common count is $h$, the displacement there is
$$
 a_k3^{h-s_i}\sum_{l=0}^{t_i+1-s_i}\xi_{i,s_i+l}(4/3)^l .
$$
When $|h-s_i|\le n^{0.56}$ this has log height
$O(n^{\max(\rho,0.56)}+L_i/P+1)=O(L_i/P)$ by clearing powers of
three. Conditional on the prefix, each first site has fresh
uniform bits by its odd slope. The displacement bound gives
conditional probability at most $C_1 r/\sqrt W\le C_1/\sqrt K$
that some row fails to achieve counted coalescence in the time
available.

On success, equal counts and sites at the comparison date are
preserved under any common later shifts by the word formula.
Thus the terminal labels agree. Row $k$ has terminal numerator
difference $-S_k V_i$. The translated coordinates agree exactly
if the counts pass the cutoff and the difference of weights is at
most
$$
 n^{-D}\sum_k2^{-n}S_k|V_i|\le2^{-\gamma n+o(n)}.
$$
If they fail the cutoff both weights vanish. Pair terms at the
first success along a branch, with identical later choices. These
disjoint cancellations cost at most $2^m 2^{-\gamma n+o(n)}$.
For a fixed branch the shifts are deterministic. The exceptional
prefix counts have probability $O(rm\exp(-c n^{0.12}))$ by the
marginal binomial laws. Each failure is known at the start of the
next comparison. Successive conditioning bounds failure throughout
with good counts by $(C_1/\sqrt K)^m$. Sum over $2^m$ branches.
Since $m=O_{\rho,K}(P\log n)$, taking $2C_1/\sqrt K<c_0/16$
proves the estimate.

## Averaging the lifts

Use $\widehat\mu_b(h)=\sum_z\mu_b(z)e(hz/M)$ with the modulus
of the label in each sum. Parseval and the character bound give
$$
 \sum_b\sum_{Q\nmid h}|\widehat\mu_b(h)|^2
 \le c_0^{-m}\sum_b M\mathbb E\|\nu_b\|_2^2
 \ll 4^{-m}n^D
$$
by $\|\nu_b\|_\infty\le2^m\|\mu_b\|_\infty$ and cancellation.
Averaging by all multiples of $S_A$ deletes exactly these
frequencies. Cauchy–Schwarz within each label bounds the square
of the mass norm of the change by the deleted energy. Applying it
over labels gives total error
$O(2^{-m}n^{(D+r(D+2))/2})=O(n^{-D})$ by choosing $\delta$
small enough after $K$. Restore the discarded mass. This yields
any prescribed power saving by increasing fixed $P$, or the
asserted exponent under (D) by reducing $c_\rho$.

To see what has been preserved, take a representative $p$ of
$P_A\bmod S_AQ$. We know
$$
 T^n x_A\equiv2^{-n}(p+3^{q_A}I_A)\pmod{S_A}.
$$
Hence $Q_i$ and the least nonnegative remainder of $S_i T^n x_A$
modulo $S_A$ give every $B_i$. For the identity row the value
$$
 R(p)=\big(S_r(p+3^{q_A}I_A)-2^n B_r\big)/S_A
$$
is integral. It equals $P_r$ for the true numerator $p=P_A$,
and replacing $p$ by $p+S_A j$ adds $S_r j$. Thus the uniformized
coordinate gives all lifts of $U_r\bmod S_r$ to $S_rQ$ equally,
by reducing $2^{-n}R(p)$ modulo $S_r Q$. The division by $S_A$
was exact before reduction, even for shared factors.

On the original interval the low $n$ bits are uniform up to
$O(Q2^{n-w})$ with or without the prescription. Given those bits,
$T^n y$ is uniform in $S_r2^{-n}\mathcal J+U_r$ in the class
$U_r\bmod S_r$, or in $U_r+S_r2^{-n}a\bmod S_rQ$ for prescription
$a$. Remove the translation of the interval keeping the class.
This costs $O(Q2^{n-w})$ since $0\le U_r<S_r$ by the word sum.
Now average the lifts as above. The class sizes differ by at most
one so the mixture gives the unrestricted law up to the same
endpoint cost. The $B_i$ determine all other terminal sites from
$T^n y$, solving first for $T^n x_A$. Increasing $T^n y$ by $S_r$
increases site $i$ by $S_i$, preserving integrality.

Finally condition on $y\bmod 2^t$ and write $y=2^t Y+y_0$.
For $s_i=v_2(a_i)$ and $s_*=\max_i s_i$ the prefix through
$t+s_i$ in row $i$ is fixed, leaving slope
$3^{J_{t+s_i}(x_i)}a_i/2^{s_i}$, odd, and integer intercept.
Apply the proved case with the identity adjoined to these rows
for $n'=n-t-s_*$ steps. The new interval has log length
$w-t\ge2n'$. Use exponent $(1+\rho)/2$ to accommodate log
slopes $O(n^\rho)$ and the odd modulus. Restore the fixed counts
and continue row $i$ another $s_*-s_i$ steps. This proves the
conditional claim after adjusting constants. The binary prefix
weights change in total variation by $O(Q2^{t-w})$, completing
the joint claim.
