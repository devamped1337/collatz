---
name: theory/models_computation/L15425_digit_packing/_proof
desc: |
  Group nonzero digits for one congruence. For two rows,
  cut at the nearest zeros of an integer combination.
  On most scales one of the two packing numbers grows.
  Summing over nested cubes gives the reciprocal bound.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15425_digit_packing/_proof

***

Use the notation of
[[theory/models_computation/L15425_digit_packing/_index|L15425]].
Under (H) the input is
[[theory/models_computation/L15422_moving_subspace_scales/_index|the single congruence bound of L15422(b)]].
Here is the form we need.

Fix an integer $B\ge2$, finitely many primes away from $B$, a
constant $C_0\ge1$, and $0<\eta\le1/2$. For a positive integer
$h$ let $N=h\log_2 B$. Take integers $v_1,\ldots,v_d$, not all
zero, with $2\le d\le R$, $R\ge16$, at integer times
$0=j_1\le\cdots\le j_d\le j_{d+1}=h$. Require
$$
 B^{j_i}m_i\mid v_i,\qquad |v_i|\le B^{j_i}m_i 2^{H_i},\qquad
 B^h\mid\sum_i v_i .
$$
Here $H_i\ge0$ and the positive integers $m_i\le2^{C_0N}$
have all prime factors among the fixed primes. If
$$
 \sum_{i=1}^d H_i+
 \log_2 B\sum_{\substack{1\le i\le d\\v_1+\cdots+v_i=0}}
       (j_{i+1}-j_i)\le(1-\eta)N,                              \tag{6}
$$
the possible $N$ occupy $O(R^7\ln(2R))$ scales. The bound counts
scales for the union over all the data at fixed $B$, prime set,
$C_0$, $\eta$, and $R$. In particular equal times cost nothing
even if there is cancellation between entries at that time.

## 1. One list and its prefixes

Split an ordered set of marks at the gaps greater than $w$.
Write $[u,v]$ for the interval from the first to the last mark
of a group. The sum of the lengths $v-u$ is $W_S(w)$.
For integer digits $d_i$ with $|d_i|<b$ the contribution on
any such interval can be written
$$
 \sum_{i=u}^v b^i a^{L-1-i}d_i=b^u a^{L-1-v}G,\qquad
 G=\sum_{i=u}^v b^{i-u}a^{v-i}d_i .
$$
Thus $|G|\le(b-1)b^{v-u}/(1-a/b)\le b^{v-u+2}$.
If $d_u\ne0$, reduction modulo $b$ leaves $a^{v-u}d_u\ne0$
modulo $b$. Even when the first position is unmarked, the sum
is nonzero if any digit is nonzero, by starting at the first
such digit.

Reverse the list of (1) to get $d_i=c_{L-1-i}$. This preserves
the gap sum $W=W_S(L/P)$ and gives a final mark at $L-1$.
The number $g$ of groups at width $L/P$ is at most $P+1$ since
the $g-1$ separating gaps have sum below $L$.

Take $B=b$, $h=L$, $C_0=1$, and the prime factors of $a$.
Use the negative of the full sum as a first entry of modulus
one with $H_1=\log_2(Ca^L)$. Follow it by the $g$ contributions
at times $u$, with $m_i=a^{L-1-v}$ and
$H_i=(v-u+2)\log_2 b$. The total is zero, and every proper
prefix is nonzero since it is minus the remaining tail.
The last advance has length at most $1+W$. The left side
of (6) is at most
$$
 \log_2 C+L\log_2 a+(2g+1+2W)\log_2 b .
$$
If $W\le\delta L$ this is at most $(1-2\delta)N+O_{b,C}(P)$.
Omit $L$ below a sufficiently large fixed multiple of $P$,
including $L<P$. This omits $O_{a,b,C}(\ln(2P))$ scales.
Apply (6) with $\eta=\delta$ and $R=\lceil P\rceil+2$.
Each exceptional scale for $N$ meets at most two scales in
the variable $L$ after dividing by $\log_2 b$. This proves (1).

For $n\le L$ write $T_n=\sum_{i<n} b^{n-1-i}a^i c_i$.
By separating the tail of $T_L$ and summing a geometric series,
$$
 |T_n|\le b^{n-L}Ca^L+\frac{b-1}{b-a}a^n
         \le \left(C+\frac{b-1}{b-a}\right)a^n .
$$
Thus one exceptional set in (1) works for **all** prefix
lengths with this enlarged constant. Fix an integer $U\ge2/\delta$,
put $J=\lfloor\log_U L\rfloor$, and take $n=U^j$ for $1\le j\le J$.
On a good scale the short gaps with right endpoints in
$[n/U,n)$ sum to more than $\delta n-n/U\ge\delta n/2$.
There are therefore more than $\delta P/2$ marks in that
interval. The intervals are disjoint and the $n$ lie in distinct
scales. For some effective $K=K(a,b,C)$ we obtain
$$
 \#S\ge \tfrac12\delta P\max(0,J-KP^7\ln(2P)).
$$
Taking $P=c(J/\ln J)^{1/7}$ with a sufficiently small fixed
$c>0$ leaves at least $J/2$ good scales for large $J$. This is (2).

For a 3-adic unit $x$, put $r_0=0$ and take
$r_i\equiv4^i x\bmod 3^i$ with $|r_i|<3^i/2$.
Then $c_i=(r_{i+1}-4r_i)/3^i$ is an integer with $|c_i|<4$,
$c_0=\pm1$, and $T_L=r_L$ for $(a,b)=(3,4)$. Thus $C=1$
suffices. Here $\delta>1/20$ since $3^5<4^4$.
For integral $P\ge10^5$ and good $L\ge P$, discard the gaps
whose right endpoints precede $\lceil L/10000\rceil$.
The remaining short gaps sum to more than $L/25$. Those
ending in one cell have disjoint interiors and lie in that
cell extended to the left by $L/P$. Their sum is at most
$\lceil L/P\rceil+L/P\le3L/P$. Hence more than $P/75$
cells are occupied, which suffices.

## 2. Two rows near a common window

Take the pair conditions of the card. Put $S=S_e\cup S_f$,
$H=\lceil4D\rceil$, and take $j\in S$ with $j\ge H$ or $z_0=0$.
Use the window
$$
 J_j=[\max(0,j-H),j+H).
$$
We prove that for each $P\ge16$, outside
$O_{a,b,p,\mathcal F}(P^7\ln(2P))$ scales of $D$, one has
$$
 W_{S\cap J_j}(D/P)>c_b D,\qquad
 c_b=\frac{1}{24(\log_2 b)^2}.                                \tag{7}
$$
The same scales work for every pair and $j$. Since
$D=\log_2\max(A,A')>0$, we have $D\ge1$. Omit $D$ below
a sufficiently large multiple of $P$ depending on $b$.

Both rows have integer digits of magnitude at most
$(a+b)/2<b$. Also $|z_i|\le2^D$ and
$$
 b z_{i+1}=a z_i+A'c'_i-Ac_i .
$$
Move the left endpoint of $J_j$ to the last zero of $z$
from there through $j$ if one exists. Move the right endpoint
to the first zero strictly after $j$ up to and including
$j+H$ if one exists. Call the result $[s,s+l)$. It contains
$j$, has no interior zero of $z$, and $l\le2H\le10D$.

If $z_{s+l}\ne0$, the whole right part is retained, giving
$l\ge H$. If $z_s\ne0$, the original left endpoint could not
have been truncated at zero when $j<H$, since then $z_0=0$.
Again $l\ge H$. If both endpoints vanish, set
$$
 X=\sum_{i=0}^{l-1} b^i a^{l-1-i}c_{s+i},
 \qquad X'=\sum_{i=0}^{l-1} b^i a^{l-1-i}c'_{s+i}.
$$
Telescoping gives
$$
 b^l z_{s+l}=a^l z_s+A'X'-AX.                                 \tag{8}
$$
One row has a mark at $j$, so at least one sum is nonzero by
Section 1. Since $AX=A'X'$ both are nonzero, with $A'\mid X$
and $A\mid X'$. Their larger absolute value is at least $2^D$
and at most $b^{l+1}$. Thus, in all cases,
$$
 D/(2\log_2 b)\le l\le10D
$$
for the retained large $D$.

Use (8) also for nonzero endpoints. Form groups of marks on
the trimmed interval with width $D/P$, numbering positions
locally from zero. Trimming removed only initial and final
marks, so the new sum of widths $W$ is at most the original
one. There are at most $1+10P$ groups.

For (6) take $B=p^{\nu_p(b)}$, with $\nu_p$ the additive
valuation, $h=l$, and $N=l\log_2 B$. Lead with $a^l z_s$
of modulus $a^l$, even if zero. At each group $[u,v]$ enter
the two contributions from $A'X'$ and $-AX$ separately at
time $u$, omitting zero entries. Their moduli are
$$
 A'b^u a^{l-1-v},\qquad A b^u a^{l-1-v}.
$$
On factoring out $B^u$, the remaining factors have primes in
$\mathcal F$ or dividing $ab/B$, all away from $B$. Their
binary logarithms are at most $D+l\log_2 b\le3N\log_2 b$.
The same bound holds at the initial entry. Section 1 gives
the quotient bound $b^{v-u+2}$ even if only one row is
marked at either group endpoint. There is a nonzero group
entry since $j$ is marked. Thus $2\le d_{\rm entries}\le24P$,
and the total is divisible by $B^l$.

Just before a group starting at $i>0$ the prefix equals
$b^i a^{l-i}z_{s+i}\ne0$ by (8) up to that position.
The full sum vanishes exactly when $z_{s+l}=0$. In this
case position $l-1$ is marked. Otherwise
the recurrence forces $z_{s+l-1}=0$, impossible for $l>1$,
and for $l=1$ the sole position is $j$. The final cost is
therefore at most $(1+W)\log_2 B$. The allowance for the first
entry is zero if $z_s=0$ and at most $D\le N/4$ otherwise.

Altogether the left side of (6) is at most
$$
 N/4 + 3W\log_2 b+O_b(P).
$$
If $W\le c_b D$ the middle term is at most
$D/(8\log_2 b)\le N/4$. Our initial cutoff absorbs the last
term into $N/4$. Use (6) with $\eta=1/4$, $C_0=3\log_2 b$,
and $R=\lceil24P\rceil$. Since $N/D$ stays between two
positive constants depending only on $b$, each exceptional
scale of $N$ costs boundedly many scales of $D$. This proves
(7).

## 3. Passing to smaller cubes

Choose an integer $P\ge16$. Subdivide every side into $P$
equal parts at each step and stop at the first side at most
one. Write $s_l=M/P^l$, $I_0=I$, and obtain $I_{l+1}$ by
enlarging $I_l$ on each side by $5Cs_l$. The total enlargement
on either side is at most $5CMP/(P-1)<10CM$.

Let $N_e(l)$ be the maximum number of marks of row $e$ in
$I_l$ separated pairwise by at least $20Cs_l$. These numbers
are positive and nondecreasing. On a level of side $s=s_l>1$
let $g_e=N_e(l+1)/N_e(l)$. Call the level bad if $s/(CP)<1$
or if $[s/(CP),Cs]$ meets an exceptional scale of (7). There
are $O(P^7\ln(2P))$ bad levels. Indeed a scale $[U,2U)$ affects
only $s\in[U/C,2UCP)$, which contains $O_C(1)$ consecutive
sides in our geometric progression. The range $1<s<CP$ also
costs $O_C(1)$ levels.

On every other level and for any two indices $e,f$ in the
same parent cube,
$$
 \max(g_e,g_f)\gg Pd/s,\qquad d=\|e-f\|_\infty .               \tag{9}
$$
For $d<s/P$ use $g_e\ge1$. Otherwise $s/(CP)\le D\le Cs$.
Take a largest old packing on the row with the larger $N_e(l)$
or $N_f(l)$. At each of its marks $j$ apply (7), since the
windows extend at most $\lceil4D\rceil\le5Cs$ each way and
lie in $I_{l+1}$. If $z_0\ne0$, the initial left margin
ensures $j\ge10CM\ge\lceil4D\rceil$.

In a window choose a maximal subset of the union of marks
with separation $r=20Cs/P$. Every mark there is within $r$ of
a selected one. The gaps counted by (7) are of length at most
$D/P\le r$, so intervals of radius $2r$ about the selections
cover all these gaps. By (7) at least $c_bD/(4r)$ points were
selected. Distinct windows are separated by at least $10Cs\ge r$.
Assign each point to one row containing it. These give two
packings at the next level, so
$$
 N_e(l+1)+N_f(l+1)\ge
 \frac{c_bD}{4r}\max(N_e(l),N_f(l)).
$$
This implies (9) by $D\ge d/C$.

Ignore empty children and write $g$ on each other child for
the smallest $g_e$ among its indices. On a good level the
indices in a parent with $g_e\le u$, $u\ge1$, have diameter
$O(us/P)$ by (9). Thus at most $O(u^k)$ of its children
have $g\le u$. Summing $g^{-k}$ over dyadic ranges from one
through $P$ costs $O(\ln(2P))$, and the tail $g>P$ costs at
most one since there are at most $P^k$ children. On bad levels
the sum costs at most $P^k$.

Give the root mass one and each child its parent's mass times
$g^{-k}$. A terminal cube has at most one index $e$ by the
half-open convention. At depth $l_*$ its mass is at least
$$
 \prod_{l<l_*}\left(\frac{N_e(l)}{N_e(l+1)}\right)^k
 =\left(\frac{N_e(0)}{N_e(l_*)}\right)^k
 \ge \#(S_e\cap I^+)^{-k}.
$$
For a nonempty family the logarithm of the left side of (3)
is therefore **bounded above** by a constant times
$$
 \left(1+\frac{\ln M}{\ln P}\right)\ln\ln(3P)
                       +P^7\ln^2(2P).
$$
Take $P=\max(16,\lfloor(\ln M)^{1/8}\rfloor)$. The first term
is $O(\ln E(M))$ and the second is $o(\ln E(M))$ as $M$ grows.
This proves (3), including bounded $M$ by increasing the constant.

## 4. The shifts in base 4/3

For $q_e$ as on the card let $r_i(e)=[3^i q_e]^\pm_{4^i}$.
Since $r_{i+1}(e)\equiv3r_i(e)\bmod4^i$, the digits
$4u_{i+1}(q_e)-3u_i(q_e)$ are integers. For a distinct pair
put $q_f/q_e=A/A'$ in lowest terms with $A,A'>0$. The
relation $A'q_f=Aq_e$ gives
$A'r_i(f)-Ar_i(e)\equiv0\bmod4^i$. Thus the row differences
$z_i$ are integral and $z_0=0$.

The primes in the ratio are among the given odd primes, so
$p=2$ works. Factoring the ratio gives
$$
 d\min_j\log_2 p_j\le D\le d\sum_j\log_2 p_j.
$$
Hence (3) applies with the stated $C$, uniformly in the
initial shift and in the location of the exponent box.

## 5. Choosing a prime for a multiplicative family

Write $\lambda=a/b$ and take $x\ge1$ integral. Set
$$
 t_e=\min_{p\mid b}\left\lfloor
        \frac{\nu_p(xQ(e))}{\nu_p(b)}\right\rfloor,\qquad
 y_e=xQ(e)\lambda^{t_e}.
$$
Then $y_e$ is an integer and $b\nmid y_e$ by coprimality.
Split indices by one minimizing prime $p$, resolving ties by
the smallest prime, and by the **exact** value
$\nu_p(y_e)\in\{0,\ldots,\nu_p(b)-1\}$. For $e,f$ in the
same class the reduced ratio $y_f/y_e=A/A'$ is supported
on the primes dividing $ab\prod_j q_j$ other than $p$.
All other primes of $x$ cancel.

For distinct indices, even across classes, $D=\log_2\max(A,A')$
is comparable to $d=\|f-e\|_\infty$ by constants depending only
on the bases. Indeed each floor changes by $O(d)$ since the
valuation before flooring is affine in the exponents and
$d\ge1$. Thus $|t_f-t_e|=O(d)$, giving the upper bound by
$$
 \frac{y_f}{y_e}=\prod_j q_j^{f_j-e_j}(b/a)^{t_e-t_f}.
$$
For the lower bound form the matrix of prime valuation columns
of $q_1,\ldots,q_k,b/a$. It has full column rank. Otherwise
it would have a rational dependence by rational elimination,
hence a nonzero integer dependence, contrary to multiplicative
independence. Invert a fixed nonsingular square minor. The
valuation vector of the ratio has sup norm at most $D$, so
the inverse bounds $d$ by a fixed multiple of $D$. In
particular the ratio differs from one.

For each class fix a common comparison constant $C$ as in (3).
For a real $y$ write $\langle y\rangle=y-\lfloor y+1/2\rfloor$.
For a common real multiplier $w$ use
$u_i=\langle\lambda^i w y_e\rangle$. These give rows, since
$b\lambda=a$ cancels the unrounded terms in each digit. The
same cancellation gives integral $z_i$ by $A'y_f=Ay_e$.
Every mark forces
$$
 \max(|u_i|,|u_{i+1}|)\ge 1/(a+b).                            \tag{10}
$$

## 6. Fourier transforms

Use $x=1$ and $w=|\xi|$. Comparing with the index $0$ gives
$\log_2 y_e\gg\|e\|_\infty$ since $y_0=1$. At the last index
$j$ with $\lambda^j w y_e\ge1/2$ the nearest integer is
positive, rounding a tie up, and the next one is zero.
Thus $c_j\ne0$. For large $\|e\|_\infty$ we have
$j\gg\|e\|_\infty$ uniformly in $w\ge1$.

On each shell $T\le\|e\|_\infty<2T$ for large dyadic $T$,
split the indices in a class among boundedly many cubes of
side $\epsilon T$, where $\epsilon>0$ is fixed small enough
that all their chosen marks satisfy $j\ge20C\epsilon T$.
We can assume $2\le\epsilon T\le M$. In each nonempty cube
take $I$ to be the closed interval spanned by its chosen marks.

By independence, passing from finite sums to the absolutely
convergent series,
$$
 |\widehat\mu(\xi Q(e))|^2
  =\prod_{r\ge0}
    (1-4v(1-v)\sin^2(\pi\lambda^r wQ(e))).
$$
For each mark of the row, (10) bounds at least one factor,
at $r=t_e+i$ or $t_e+i+1$, by
$1-4v(1-v)\sin^2(\pi/(a+b))<1$. Each factor is charged at
most twice. For nonzero transforms this gives
$$
 \#(S_e\cap I^+)\ll_{a,b,v}-\ln|\widehat\mu(\xi Q(e))|.
$$
So (3) bounds the sum in (4) on this cube by $E(M)^{O(1)}$.
Here $E$ is increasing, as is seen by differentiating
$t\ln\ln t/\ln t$ for $t\ge\exp(\mathrm e)$. The bounded
initial region costs $O(1)$, and $O(\ln(2M))$ shells are
absorbed since $\ln\ln M=o(\ln E(M))$. This proves (4).

## 7. Changes between consecutive digits

Now $a=1$ and $x$ is arbitrary. Use $w=b-1$. Every row has
$u_0=0$ and a mark at zero, since $b\nmid(b-1)y_e$.
For large $M$ partition each class among boundedly many
cubes of side $(M-2)/(10C)\ge2$. Apply (3) with $I=\{0\}$.
Every mark in $I^+$ has index at most $M-2$, so (10) only
uses indices $h\le M-1$.

If $h\ge3$ and the three digits of $y_e$ in positions
$h-3,h-2,h-1$ agree, with common value $d_0$, the fractional
part of $y_e/b^h$ is
$$
 d_0(b^{-1}+b^{-2}+b^{-3})+r,\qquad 0\le r<b^{-3}.
$$
After multiplication by $b-1$ the displayed number is within
$(b-1)b^{-3}<1/(b+1)$ of $d_0$. Hence an index with
$|u_h|\ge1/(b+1)$ either has $h<3$ or uses a triple containing
a change. Each change lies in at most two triples, and each
$h$ serves at most two marks. Thus
$$
 \#(S_e\cap I^+)\le6+4D_b^{[M]}(xQ(e)),
$$
where $D_b^{[M]}$ counts within the lowest $M$ digits of $y_e$,
padding with high zeros. Removing trailing zeros entails no
increase of the full count, and padding adds at most one.
This proves both versions of (5) from (3), with bounded $M$
immediate.

Either threshold on the card contributes at least
$(1+M^\alpha)^{-k}$ per index to the corresponding reciprocal
sum. For sharpness in (5) set $x=1$ and
$0\le e_j\le cM^\alpha$ with $c\sum_j\log_b q_j<1/2$.
The number of digits minus one is then at most $M^\alpha/2$.
Even the possible extra change from padding fits for large $M$.
There are $\gg M^{k\alpha}$ such indices.
