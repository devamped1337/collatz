---
name: theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_proof
desc: |
  Cut the reflected path at the first maximum of its tilted
  multiplier. Lift the reverse word to a strict positive arrival.
  Compare two distant indices in each group of equal counts.
tags: []
sources: []
created: 2026-12-26T09:39:16Z
updated: 2026-12-26T09:39:16Z
---

# theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_index|L15369]].
All estimates concern positive starts except for the auxiliary
reflected map $S$. Put $L=\log R$ and $\mathcal I=[V/2,2V]\cap\mathbb Z$.

## 1. Two translated inputs

Take integers $a,k>0$, $0\le j=O(L)$, $Q=3^j$, $W=QR$, and set
$$
 Y=Qc+a,\qquad Y'=Y+k,
 \qquad a\asymp W,\quad k\asymp W
$$
with fixed comparison constants. Allow $c$ to be uniform
on any one class modulo an odd $M$ with $\log M=o(L)$ in the
given intercept interval. The joint law of $G_F(Y),G_F(Y')$
tends uniformly to $\mu_F^{\otimes2}$.

Indeed, let $c_0$ be the first admissible intercept. The variable
$u=Q(c-c_0)/M$ is uniform on the multiples of $Q$ in $[0,N)$,
where $N=Q$ times the number of admissible intercepts. Thus
$$
 MN=W/8+O(QM),\qquad \log N-\log Q=L-o(L).
$$
The two inputs are positive forms of slope $M$ in $u$.
Apply [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
on these $N$ integers with modulus $Q$, supported on three
alone. Along any sequence take a subsequence on which
$L/\log N\to\zeta\in(0,1]$. Take $\beta=1-\zeta/2$ and
$\xi=\zeta/3$. Eventually $Q\le N^\beta$, $0<\xi<1-\beta$,
$N^\xi>2^{L/4}$ and $\log M=o(\log N)$. Observe the endpoints
at $\lceil(\log Q)/\gamma+\log N\rceil$, and the first entries
into $[1,N^\xi]$ including absence. The endpoints determine the
components. A visit to $F$ or to $[1,2^{L/4}]$ requires such an
entry, from which the rest of the path is determined. Thus we
may remove the condition on $u$ at cost $o(1)$ for these labels
and any prescribed deadlines for such visits. The subsequence
argument gives uniformity.

With $u$ unrestricted, add one common independent uniform
$d\in\{0,\ldots,M-1\}$ to both forms. At $m=\lfloor L/4\rfloor$
steps each original input agrees in endpoint with its shifted
copy except with probability
$$
 O\left(\sqrt{\frac{1+\log M}{m}}+\frac{2^m}{N}\right)=o(1).
$$
This is [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
on complete blocks of $2^m$ consecutive $u$, since $M$ is odd.
Equal counts make agreement independent of the high lift of
each low word. No visit in question occurs through $m$ by
repeated halving. The new first input is uniform on $MN$
consecutive integers starting at $a+Qc_0$. The pair law follows
from [[theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_index|L14165]]
by adding a third translate at $2k$ and projecting. After division
by $W$ the intervals lie in a fixed compact subset of $(0,\infty)$
and their lengths tend to $1/8$. A fixed fine grid approximates
their endpoints uniformly, with error tending to zero as the
mesh tends to zero. The one-input comparison to the ordinary
interval also works without a second form.

## 2. Groups of indices

Here is a criterion for arrays. On any subset of $\mathcal I$
take integers $0\le j_v=O(L)$ and integral shifts $a_v$ with
$\max_v |a_v|/(3^{j_v}R)=o(1)$. Set
$$
 Y_v=3^{j_v}(bv+c)+a_v .
$$
Partition the indices into groups $g$ with $j_v$ constant in
each. All these choices precede the draw. Suppose
$$
 \lim_{\delta\downarrow0}\limsup_{n\to\infty}
 \frac1V\sum_g\sup_{|J|\le\delta V}\#(g\cap J)=0,              \tag{1}
$$
where $J$ is a real interval. For prespecified real weights
$|w_v|\le1$ and intervals $I$ put
$$
 Z_g(I)=\frac1V\sum_{v\in g\cap I}
 w_v\big(\delta_{G_F(Y_v)}-\mu_F\big).
$$
With the supremum over weights outside the expectation,
$$
 \sup_{|w_v|\le1}\mathbb E_c\max_I
 \left(\sum_g\|Z_g(I)\|_1\right)^2=o(1).                       \tag{2}
$$

For a fixed label set $A$ let
$f_v=\mathbf1_{G_F(Y_v)\in A}-\mu_F(A)$. Put $N_g=\#g$ and
omit empty groups. For fixed $I$, Cauchy-Schwarz gives
$$
 \mathbb E_c\left(\sum_g|Z_g(I)(A)|\right)^2
 \le\frac{\#\mathcal I}{V^2}
 \sum_g\frac1{N_g}\sum_{v,v'\in g}|\mathbb E_c f_v f_{v'}|.
$$
Pairs with $|v'-v|\le\delta V$ cost at most a constant times
the expression in (1) at $2\delta$. For $v'>v+\delta V$ in
one group the shift is
$$
 Y_{v'}-Y_v=3^{j_v} b(v'-v)+a_{v'}-a_v\asymp_\delta 3^{j_v}R .
$$
The smaller input at $c=0$ is comparable to $3^{j_v}R$.
By §1 the expectations of centered products are uniformly
$o_\delta(1)$. Send $n$ to infinity and then $\delta$ to zero.
For a maximum over $I$ first use a finite grid of mesh $\lambda V$.
Changing both endpoints to grid points costs $O(\lambda+1/V)$
in summed absolute mass. Next let $\lambda$ decrease to zero.
This proves the estimate for any finite list of singleton
labels. Off the list the expected error, even with the maximum,
is at most $(2\#\mathcal I/V)$ times the omitted $\mu_F$ mass
plus $o(1)$ by §1 and the triangle inequality. All norms summed
over groups are bounded, so this suffices for (2).

One variant drops the sum of norms over groups and uses the norm
of the sum. It suffices then that for each $\epsilon>0$, apart
from $\epsilon V$ indices, the $j_v$ lie in a bounded number
depending on $\epsilon$ of intervals of length $O_\epsilon(\sqrt L)$.
For fixed $\lambda>0$ subdivide into groups of diameter at most
$\lambda\sqrt L$. With $j$ the least exponent in a group and
$d=j_v-j$, replace $Y_v$ by
$$
 Y_v^*=3^j(bv+c)+\lfloor a_v/3^d\rfloor .
$$
Now $Y_v=3^dY_v^*+i$ with $0\le i<3^d$. By L13744(b1) the
two paths meet by $m=\lfloor L/4\rfloor$ steps except with
probability $O((1+d)/\sqrt m)+O(2^m M/R)$, using the odd
step $3^jM$ and $i/(1+3^d)<1$. Again no fixed target occurs
before the meeting on success. The expected error of replacement
in summed mass is $O(\lambda+\epsilon)+o(1)$. For fixed
$\epsilon,\lambda$ the new array satisfies (1) since the
number of groups is bounded. Apply (2), then let $\lambda$
and $\epsilon$ decrease to zero. This variant controls labels
without retaining the original exponents.

## 3. A cut on the reflected path

We prove (1) for the groups of common $(j_v,y_v)$ in the
statement. For each $v$ choose the **first global maximum** at
$t$ of
$$
 F_i=15i/16-\theta J_i^-(v),\qquad
 y=S^t v,\qquad h=J_t^-(v).
$$
Indeed $1\le S^i v\le3^{J_i^-(v)}2^{-i}v$ gives
$F_i\le n+1-i/16$, so $t\le H=16(n+1)$.
Read the $t$ departures in reverse order as
$\epsilon_1,\ldots,\epsilon_t$. Write
$$
 k_i=\sum_{\ell=1}^i\epsilon_\ell,\quad
 A_i=2^i3^{-k_i},\quad
 U_i=\sum_{\ell=1}^i\frac{\epsilon_\ell}{3A_\ell}.
$$
For $1\le i\le t$, $F_t>F_{t-i}$ gives $A_i>2^{i/16}$.
Reverse iteration gives $S^{t-i}v=A_i(y+U_i)$, with a plus
sign for the reflected rule. We have
$U_i\le\sum_{\ell\ge1}2^{-\ell/16}/3<8$ since
$25^{16}<2\cdot24^{16}$. In particular
$$
 v=A_t(y+U_t),\qquad y\le2V,\qquad A_t\le2V/y.              \tag{3}
$$

For fixed $y$ set $z=3^H2^{15H+9}-y$. The ordinary reverse
states $A_i(z-U_i)$ have the required parities. Their sums
with the reflected states are $A_i(z+y)$, even integers at
positive depths. Also
$$
 1-2^{i/16}/A_i\ge 2^{-15i}/16
$$
by $3^{16k_i}<2^{15i}$ and $1-r^{16}\le16(1-r)$ for
$0\le r\le1$. Since $z>128\cdot2^{15H}$, the ordinary states
exceed $2^{i/16}z$ at positive depths. Thus
$s=A_t(z-U_t)$ reaches $z$ strictly at time $t$ with count
$h$ and offset $U_t$. For fixed $y$ this is injective in
$v$, even across times. A strict arrival is a first visit,
including the empty word, so $s$ recovers the time and word,
then (3) recovers $v$.

Use `strict_uniform_upper` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
for the positive starts $s\le2Vz/y$. It bounds the number
of indices for each $y$ by $O(V/y)$ uniformly, even for this
moving $z$. After the cut $F_{t+u}\le F_t$ gives
$\theta J_u^-(y)\ge15u/16$ for every $u\ge0$. In
$[2^l,2^{l+1})$ the first $l$ reflected parities take every
word once. Indeed lifting by $2^i$ toggles the next bit after
$i$ fixed departures since the multiplier numerator is odd.
As $15/(16\theta)>1/2$, the binomial tail at $u=l$ bounds the
fraction of possible $y$ there by $O(e^{-c_1 l})$ for some
$c_1>0$. Summing $O(V/y)$ on these sites shows that indices
with $y>Y$ have proportion tending uniformly to zero as
$Y\to\infty$.

## 4. Intervals within a group

Fix a bound $Y$ on $y$. By (3),
$$
 t-\theta h=n+O_Y(1),\qquad t\asymp n,\qquad
 2h-t=2(\gamma t-n)/\theta+O_Y(1).                          \tag{4}
$$
Only $O_Y(1)$ counts $h$ occur per $t$. Use the same paper
section's `strict_bands_rows`. For a real interval $J$ let
$D_t^J(h;z)$ count strict arrivals to $z$ at these parameters
with offset in $J$, weighted by $3^h2^{-t}=1/A_t$ each.
For fixed width $0<w\le1$, put $B_*(w)=w(1+\log(1/w))$.
Also allow $J=[0,8]$ with $B_*(8)=1$. Uniformly in position
and $z$, for sufficiently large $n$ depending on $w$,
$$
 D_t^J(h;z)\ll_Y
 \frac{B_*(w)}{\sqrt n}
 \exp\left(-c_2\frac{(\gamma t-n)^2}{n}\right)+n^{-5} .     \tag{5}
$$
In fact take $m=\lfloor n^{1/4}\rfloor$, $P=20$ in
`strict_bands_convolution`, so eventually
$m\ge\max(1,24\log(1/w))$. The row is the convolution of
the length $m$ row with the fair length $t-m$ binomial
up to $O(n^{-5})$ in sum norm. Its initial mass is
$O(B_*(w))+O(n^{-5})$ by `strict_bands_measure`. At early
counts $0\le i\le m$, the binomial index $h-i$ has imbalance
$2h-t+O(m)$. Use (4) and `first_arrivals_uniform_gaussian`,
absorbing $O_Y(1+m)$ by decreasing $c_2>0$. This proves (5).

For $J=[0,8]$ sum (5) over $t>D$ and the counts in (4).
The sum is $o_Y(1)$ since $(\gamma D-n)/\sqrt n\to\infty$.
Multiplication by $A_t\le2V/y$ thus discards only $o_Y(V)$
indices over bounded $y$. On the rest, $(y,t,h)$ determines
$$
 j_v=h+J^-_{D-t}(y),\qquad y_v=S^{D-t}y .
$$
Choose one interval of length $\delta V$ for each group in
(1). For each triple the condition on $v$ becomes a single
interval on $U_t$ of width at most $w=2(Y+8)\delta$ by (3)
and $v\ge V/2$. Pad it to this width, taking $\delta$ small
enough that $w\le1$. Sum (5) over $t,h$ as in (4). The full
Gaussian sum including $1/\sqrt n$ is bounded, so the count
is $O_Y(V B_*(w))+o_Y(V)$ at fixed $\delta$. First send
$n$ to infinity, then $\delta$ to zero, then $Y$ to infinity.
This proves (1).

## 5. The sample and the restriction to reduced classes

By Sections 3 and 4 of the
[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_proof|proof of L15360]]
the sample indices run from $V-\lfloor2^Dc/q\rfloor$ through
$2V-1-\lfloor2^Dc/q\rfloor$. They belong to $\mathcal I$.
All states through $D$ exceed $R/4$ for large $n$, and
$$
 T^D x=3^{j_v}(bv+c)-y_v,\qquad y_v\le 2^{1-D}3^{j_v}R .
$$
Thus §2 applies with $a_v=-y_v$, and the completed label
cannot change on the prefix. Taking unit weights and the actual
interval in (2) proves the asserted mean square estimate,
since the sum of norms there is twice the stated distance.

For the early fraction use the one-input comparison of §1 at
each $v$, with $w=L+\theta j_v\asymp L$. Equations (5) and
(7) of the same proof of L15360 apply on the resulting ordinary
interval. Indeed the remaining deadline is bounded above by
$k=\lfloor(D+L+2+s)/\gamma\rfloor-D$ and
$$
 w-\gamma(k+16r)\ge\gamma D-n-s-16\gamma r-3 .
$$
An entry by $k$ forces the first tilted minimum by $k+16r$.
The margin divided by $\sqrt w$ tends to infinity, so the
ordinary probability tends uniformly to zero. Sum over all
$\mathcal I$ and divide by $V$. This bounds the expected
sample fraction, hence also its second moment.

Finally start with $c\equiv a\bmod M$ and
$\gcd(a,\gcd(M,q))=1$. Put $P=L/\sqrt{\log L}$ and let $U$
be the product of primes $p\le P$ dividing $q$ but not $M$.
Then $\log U=O(P)$ by summing dyadically the bound
$\prod_{u<p\le2u}p\le4^u$ from $\binom{2u}u$ for integral $u$.
Use the estimates in each of the $\varphi(U)$ classes modulo
$MU$ avoiding these primes and agreeing with $a\bmod M$.
This is allowed since $\log(MU)=o(L)$. In each class, every
remaining prime $p>P$ dividing $q$ but not $M$ discards a
proportion at most $1/p+O(MU/R)$. There are $O(L/\log P)$
such primes since $\log q=O(L)$. The further loss is uniformly
$o(1)$. This proves the conditional assertions. Counting
$R/(8MU)+O(1)$ intercepts in each class before that loss gives
the stated asymptotic since $\sum_{p\mid q,\ p>P}1/p=o(1)$.
Distinct intercepts give distinct residues by $R/8<q$ and
oddness of $q$.
