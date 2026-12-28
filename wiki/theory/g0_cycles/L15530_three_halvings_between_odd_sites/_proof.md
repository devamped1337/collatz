---
name: theory/g0_cycles/L15530_three_halvings_between_odd_sites/_proof
desc: |
  A frequent exceptional window gives a large set of words.
  Project their signed carry differences onto a fixed number
  of pieces. Two bounds on the entropy of a pair give a
  differential inequality for the mean projection entropy.
tags: []
sources: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15530_three_halvings_between_odd_sites/_proof

***

We prove [L15530](_index.md) using the
[weighted counts](transfer.md), the projection argument of
[[theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/_proof|L15529]],
and the multiplicity estimate of
[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|L15528]].
All logs and entropies are binary unless a base is given.

## 1. Many starts with the same window length

Fix a lower or upper endpoint $p_0$ with its saving $\chi$
and spread bound $S_0$. It suffices to treat the endpoints
tested directly in the [calculation](evidence/_index.md).
Each omitted test follows by imposing a smaller spread
bound. Put $t=\log_3 M$, $b=\log K$, and
$\theta=\log 3$. On one lap suppose that at least
$K^{1-\chi-o(1)}$ starts have a window of length between
$\lceil3t/2\rceil$ and $\lceil2t\rceil$ with frequency
at most $p_0+o(1)$ for a lower endpoint, or at least
$p_0-o(1)$ for an upper one. All errors here are uniform.
If the asserted positive tolerance fails, take successively
smaller tolerances for both the frequency and the exponent
of the count to get such a sequence.

The $K$ odd sites are distinct and lie below $5M$ eventually.
Together with the height hypothesis this lets us pass to
$$
           \frac{\log M}{b}\to\beta,\qquad 1\le\beta\le3.
$$
There are $O(t)=O(b)$ lengths. Retain starts of a common
length $n_0$ and pass to $n_0/t\to\rho\in[3/2,2]$ without
changing the lower exponent for their number.

Let $A=\sum_{i=0}^{K-1}e_i$ and $\omega=A/K$. Use the rank
construction of L15529, Section 1, valid for $4\le S_0<8$.
Double both its labels and its marks so $Y_0=4M$. Thus
$Y_j=H_j x$ with $H_j$ a power of two, $x$ an odd site, and
$$
 \begin{aligned}
 Y_{j+K}&=2Y_j,\qquad Y_{j+A}=3Y_j+H_j,\\
 \left|\log(Y_j/(4M))-j/K\right|&\le
       \Delta=A-K\theta=O(K/M)=o(1).
 \end{aligned}                                                    \tag{1}
$$
The ranks modulo $K$ correspond bijectively to odd sites.
In particular rank shift $A$ advances one odd date.

One of $O(b)$ rank intervals of length at most $K/b$ still
has at least $K^{1-\chi-o(1)}$ selected starts. Thin to
$K^{1-\chi+o(1)}$ and denote the offsets from its initial
rank $j$ by $a$. Choose $\xi=o(1)$ larger than
$2(\Delta+1/b)$. At rank $j+iA+a$ divide label and mark by
$2^{\lfloor(j+iA)/K+\xi\rfloor}$, writing the results as
$Z_i(a),h_i(a)$. Put
$$
 y_i=\{(j+iA)/K+\xi\},\qquad f_i=\lfloor y_i+\omega\rfloor .
$$
For every offset, suppressing $a$, (1) gives
$$
 \begin{aligned}
 y_i-2\xi&<\log(Z_i/(4M))<y_i,\\
 2^{f_i}Z_{i+1}&=3Z_i+h_i,\qquad e_i=f_i+\log(h_{i+1}/h_i).
 \end{aligned}                                                    \tag{2}
$$
The odd dates in the last identity are relative to that
start. Since $Z_i=h_i x$ with $M\le x<5M$ and $h_i$ a
power of two, the bounds $4M2^{-2\xi}<Z_i<8M$ force
$h_i\in\{1,2,4\}$.
In particular $Z_i$ is integral. If $h_i=1$, then
$y_i<\log(S_0/4)+o(1)<\lambda$ for the phase cutoff in the
[transfer table](transfer.md). We can thus use its alphabet.

For every fixed date, even one varying with the cycle,
$$
                 Z_i(a)=Z_*2^{a/K}+O(K),\qquad Z_*\asymp M,
$$
by (1) and $M\Delta=O(K)$. The labels are distinct by
their odd parts. The multiplicity of **any nonzero**
signed difference is at most
$$
          K^{\tau+o(1)},\qquad \tau=(4-\beta)/2.               \tag{3}
$$
For $\beta\le2$ use one match per first offset. Otherwise
apply L15528 with $\delta=3-\beta$, filling unused indices
up to $K/10$ by model values. Its exponent
$\max(\delta,1/2+\delta/4)$ is at most $(1+\delta)/2=\tau$.

## 2. Recovering a pair difference from selected pieces

Fix a sufficiently large integer $J$. Set
$$
 \eta=1/J,\quad m=\lfloor\rho J\rfloor,\quad
 \ell=\lfloor(1+\eta)t/J\rfloor,\quad
 n=\lceil(1+2\eta)\rho t\rceil .
$$
Extend the window to $n$ dates. Use $m$ pieces of $\ell$
marks, with $m+1$ guards of nearly equal lengths before,
between, and after them. Since
$$
   \rho\eta t\le n-m\ell\le
   (\rho\eta+(1+\eta)/J)t+O(J),
$$
each guard has length at least a positive fraction of $t$
for fixed $J$. Extending the window, dropping guards, and
counting only internal transitions change the frequency by
$O(1/J)+o(1)$. All limits in $K$ are taken with $J$ fixed.

Retain a largest class with the same guard marks and the
same count $k_i$ of internal threes in each piece $i$.
This costs $O(t/J)+o(t)$ bits, since there are at most
$(\ell+1)^m$ count lists. Let $\mathcal W_i$ be all allowed
words in that piece with this count. Write $c_i(z)$ for
the number of their ordered pairs with integer carry
difference $z$, using $C$ of [the transfer](transfer.md).
For its rates $c_0,L_0$ take upper bounds
$$
        c\ge c_0+p_0\log r,\qquad L\ge L_0+4p_0\log d .
$$
Then
$$
 \begin{aligned}
 \frac1{m\ell}\sum_i\log|\mathcal W_i|&\le c+O(1/J)+o(1),\\
 \frac1{m\ell}\sum_i\log\sum_z c_i(z)^2&\le L+O(1/J)+o(1).
 \end{aligned}                                                    \tag{4}
$$
In fact the counts are bounded by the corresponding weighted
sums times $r^{k_i}$ and $d^{4k_i}$. Both parameters exceed
one for the lower endpoint and are below one for the upper.

For two retained offsets with piece words $U,V$ put
$D_i=C(U_i)-C(V_i)$. **Any $J$ entries determine $D$**, and
$D$ determines the signed terminal label difference. Indeed
(2) gives integer labels in $(0,8M)$ with distinct odd parts,
and $\sum_{i=s}^{s+h-1}f_i=h\omega+y_s-y_{s+h}$ differs
from $h\omega$ by less than one. The guards are fixed and
every choice of $J$ pieces has length
$$
           J\ell\ge (1+\eta)t-J\ge(1+\eta/2)t
$$
eventually. These are the hypotheses of the projection
argument in L15529, Section 2, with its saving $\eta/2$.
The dimension stays fixed while $K$ grows. In particular a
zero record forces equal terminal labels and hence equal
offsets. Given $U,D$, the terminal label identifies the
offset for $V$. No recovery of the separate marks from a
single carry difference is needed.

## 3. Mean projection entropy

Use the simultaneous grouping of fibers in L15529. For each
subset $B$ of pieces record at each word the integer part of
the log of the size of its fiber under restriction to $B$.
Keep a largest class for all records at once. There are at most
$(1+\lfloor\log K\rfloor)^{2^m}$ classes, a cost of $o(t)$
bits since $J$ is fixed. Write $U$ for a uniform
word of this class. If the record for $B$ is $h$ and the
size before grouping was $N$, there are at most $N/2^h$
projections and each retained fiber has size at most
$2^{h+1}$. Hence
$$
  \log|\operatorname{supp} U_B|=H(U_B)+o(t),                  \tag{5}
$$
using $H(U_B)=H(U)-H(U\mid U_B)$ and $H(U)=\log N-o(t)$.

Pass to simultaneous limits of $H(U_B)/t$ for fixed $J$,
calling them $F_B$. Average over $|B|=j$ and interpolate
linearly at $v=j/J$, $0\le j\le J$, to obtain $F_J(v)$.
Agreement on $J$ pieces gives the zero difference record
by Section 2, so
$$
 F_J(0)=0,\qquad F_J(1)=\lim H(U)/t=R+O(1/J),\qquad
 R=(1-\chi)\theta/\beta .
$$
Each increment is the mean conditional entropy gained by
adding one uniformly chosen outside piece, divided by $t$
in the limit. The increments decrease since conditioning
on more pieces reduces entropy. The first slope is at most
$c+O(1/J)$ by (4) and $J\ell/t\to1+\eta$. Thus a subsequence
as $J\to\infty$ converges uniformly to an increasing concave
Lipschitz function $F$ and the first slopes converge to some
$P\le c$. In particular $F(v)\le Pv$ and $F(1)=R$.

For uniform $B$ of fixed size $j\le J$, the variance of
$F_B$ is $O(1/J)$. Indeed one swap changes it by at most
$(1+\eta)\theta/J$, by the three possible marks per date.
Expose the indices in random order. For any two choices
of the next index, transposing those indices couples the
completions with at most one swap. Thus each successive
conditional expectation changes by at most this bound.
The increments are orthogonal, giving the variance estimate.

## 4. Two ways to specify the second word

Fix $2/3<u<3/4$ and $0<v\le u$. Take $B$ uniform of size
$\lfloor vJ\rfloor$. For each fixed $B$, sample $V$ as
a conditionally independent copy of $U$ given $U_B$.
Form $D$ as above. For $i$ uniform outside $B$ let $d_v,g_v$
be subsequential limits of the respective averages of
$$
                  H(D_i)/\ell,\qquad
                  \mathbb E\log c_i(D_i)/\ell .
$$
Compute entropies for fixed $B,i$ before averaging.
Take the limits in $K$ and then $J$ as above. The quantities
are bounded by the alphabet size per date in bits for two
words. Separate subsequences at each $v$ suffice.

The outside index is marginally uniform. For fixed $B,i$
let $\mu$ be the law of $D_i$. By Jensen's inequality,
$$
 H(D_i)+2\mathbb E\log c_i(D_i)
 =\mathbb E\log\frac{c_i(D_i)^2}{\mu(D_i)}
 \le\log\sum_z c_i(z)^2 .
$$
Averaging and using (4) gives
$$
                        d_v+2g_v\le L .                        \tag{6}
$$
Also, at differentiability points of $F$,
$$
                        F'(v)+P\le d_v+g_v .                   \tag{7}
$$
Indeed
$$
 H(U_i\mid U_B)+H(V_i)\le H(U_i,V_i)
           \le H(D_i)+\mathbb E\log c_i(D_i).
$$
For the left inequality condition $U_i$ on both $V_i$ and
$U_B$ and use conditional independence. The marginal of
$V_i$ agrees with that of $U_i$. In the inner limit, the
two terms on the left averaged and divided by $\ell$ give
the forward and first slopes of $F_J$ divided by $1+\eta$.
Uniform convergence and concavity squeeze the forward slope
between neighboring secants, giving (7).

The pair determines $D$, and $U,D$ determine $V$. Thus
$$
         2H(U)-H(U_B)=H(U,V)=H(D)+H(U\mid D).
$$
Since $D_B=0$, give $J-|B|$ uniformly chosen outside entries
to specify $D$. Subadditivity gives a limiting cost per $t$
of at most $(1-v)d_v$. To give $U$ knowing $D$, first give
$U_A$ on a uniform set $A$ of $\lfloor uJ\rfloor$ outside
pieces. Such sets fit because $u+v<3/2\le\rho$. Their
averaged cost is at most $u g_v$, by counting the compatible
ordered word pairs in each selected piece. The remaining cost
is at most $R-F(u)$ since $H(U\mid D,U_A)\le H(U\mid U_A)$
and $A$ is marginally uniform. These random sets are chosen
independently of the words given $B$. We obtain
$$
        2R-F(v)\le(1-v)d_v+u g_v+R-F(u).                       \tag{8}
$$

If $F(v)<R$, the variance estimate puts $F_B$ a fixed
distance below $F_J(1)$ for all but a vanishing fraction
of the subsets as $J\to\infty$. For every such low projection
the conditional pair has
$$
       \Pr(U=V)=|\operatorname{supp}U_B|/|\operatorname{supp}U|
             \longrightarrow0
$$
in the inner limit by (5). The equality follows by summing
over fibers. For $D\ne0$ the terminal difference is nonzero,
so (3) bounds the number of possible ordered pairs.
For $D=0$ and for the exceptional subsets the cost per $t$
is bounded. This gives the alternative inequality
$$
     2R-F(v)\le(1-v)d_v+\tau\theta/\beta
                         \qquad\text{if } F(v)<R .              \tag{9}
$$

## 5. The two strict tests

Use the rational lower bound $\theta_*$ of the
[transfer calculation](transfer.md). Write
$R_0=(1-\chi)\theta_*/3\le R$. The
[finite checks](evidence/_index.md) give $u\in(2/3,3/4)$
for each endpoint and verify, with $\nu=3-2/u$,
$$
 0<2\nu<1-\chi,\qquad
 \frac{\theta_*}{3}(1/u-1/2-\chi)>(1-u)L.                     \tag{10}
$$
Then $F(u)=R$. Otherwise average (8) and (9) at $v=u$
with weights $1-\nu,\nu$. Since $(1-\nu)u=2(1-u)$,
(6) gives
$$
        R+\nu(R-F(u))\le (1-u)L+\nu\tau\theta/\beta .
$$
The coefficient $1-\chi-2\nu$ is positive, so
$$
 R-\nu\tau\theta/\beta
 =\theta((1-\chi-2\nu)/\beta+\nu/2)
 \ge\frac{\theta_*}{3}(1/u-1/2-\chi),
$$
contradicting (10).

Put $w=1-u/2$, $X=u-w>0$, and set
$$
 \begin{aligned}
 B&=Lu/2-2R_0,\qquad A=cw+B,\qquad W=3c-L,\\
 G&=R_0+B-(L-2c)X.
 \end{aligned}
$$
The second test verifies
$$
                 0<A<WX,\qquad G>0,\qquad G^2>4WAX .           \tag{11}
$$
For $v=w+x$, $0<x<X$, add $2x$ times (7) to (8).
The coefficients of $d_v,g_v$ become $x+u/2,2(x+u/2)$.
By (6) and $F(u)=R$,
$$
         2xF'(w+x)-F(w+x)\le (L-2P)x+B
$$
almost everywhere. Thus
$(F(w+x)-(L-2P)x+B)/\sqrt x$ is nonincreasing on every
closed subinterval of $(0,X]$ by absolute continuity.
Apply this between $x_0=A/W$ and $X$ and use
$F(w+x_0)\le P(w+x_0)$. We get
$$
 R_0\le F(u)\le (L-2P)X-B+
       \sqrt{X/x_0}\big(Pw+B+(3P-L)x_0\big).
$$
The coefficient of $P$ on the right is
$\sqrt{X/x_0}(w+3x_0)-2X\ge2\sqrt{3wX}-2X>0$ since $X<3w$.
Replacing $P$ by $c$ gives $G\le2\sqrt{WAX}$, contrary to
(11). This excludes the many starts assumed in Section 1.

## 6. All long intervals

For the resulting tolerance $\epsilon>0$, an interval of
$H\ge K^{1-\chi}$ starts contains at most
$(1+H/K)K^{1-\chi-\epsilon}$ exceptional starts by splitting
into full laps and one remainder. Their proportion is
$O(K^{-\epsilon})$. Average the frequency on windows of
length $\lceil2t\rceil$ starting there. This differs from the
interval frequency by $O(t/H)=o(1)$, by shifting the two
ends of the interval. The fixed positive tolerance therefore
gives the strict bounds in the statement.

If the lap frequency tends to zero and $\liminf S\le4.77$,
pass to a subsequence attaining that lower limit. The
positive lower bound at $4.77$ on the whole lap is a
contradiction.
