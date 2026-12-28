---
name: theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/_proof
desc: |
  Split the harmonic kernel at even shifts. Group sources
  by the excess at first arrival and evaluate a walk occupation
  difference. A projection onto fewer binary digits gives
  the lower bound at every positive depth ratio.
tags: []
sources: []
created: 2026-12-26T11:25:05Z
updated: 2026-12-26T11:25:05Z
---

# theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/_index|the moving-center criterion]].
The argument uses L15523 for the harmonic kernel, L15521
and L13897 for cancellation, and L15059 for the number of
occupied labels in Section 7.

## 1. The small terminal sum

Use the card's notation and put $m=n-i$, $p=b_n$. Include
the case $i=0$, $a=0$, $B_0=1$ for comparison. On the whole
grid each $y+a3^{k-l}$ is uniform modulo $2^i$ at fixed $l$.
On the odd grid the first parity is fixed and the remaining
$i-1$ parities are fair, by the parity bijection. Thus
$$
 \mathbb E B_l(y)=
 \begin{cases}
   p_i(l)&\text{whole grid},\\
   p_{i-1}(l-[y\text{ even}])&\text{odd grid}.
 \end{cases}                                                    \tag{4}
$$
In both cases $\sum_{s=1,2}\mathbb E B_l(s)=2p_i(l)$,
so $\mathbb E M=1$. Put
$$
 U=\frac1{np}\sum_{0<|y|\le2^i}\frac1{|y|}
                           \sum_{l=0}^i p_m(k-l)B_l(y).
$$
For each $y$ the expected inner sum is $p$ by convolution,
using $p_{n-1}(k)=p_{n-1}(k-1)=p$ in the odd case. Hence
$$
 U\ge0,\qquad \mathbb E U=\frac2n\sum_{y=1}^{2^i}\frac1y
                         =2\rho\ln2+O(1/n).                    \tag{5}
$$

## 2. A finite split at even shifts

Use the harmonic kernel $K$ and the signed weight
$w(y)=3[2y\equiv1\bmod3]/|y-1/2|-1/|y|$ of L15523.
All signed sums below run over nonzero integers in order
of increasing absolute value. For integral $h,q$, set
$$
 R_t(q,h)=2^{-t}\sum_{x\bmod 2^t}
                     K(x/2^t)[J_t(x+h)=q].
$$
Translating the representative by $a2^m$ and using boundedness
of $P-K$ from
[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_proof|L15523, proof Section 1]]
gives $npH_n(a/2^i)=R_n(k,a2^m)+O(p)$.

For $t\ge1$ and even $h$ put $h'=3h/2$. Then
$$
 \begin{aligned}
 R_t(q,h)={}&\tfrac12 R_{t-1}(q,h/2)
              +\tfrac12 R_{t-1}(q-1,h')\\
            &+(\ln3)p_{t-1}(q-1)
              +\tfrac12\sum_y w(y)[J_{t-1}(y+h')=q-1].
 \end{aligned}                                                   \tag{6}
$$
Indeed the even inputs give the first term. At the odd
inverse $u$ of $r$ modulo $2^{t-1}$ the image of $u+h$
is $r+h'$ modulo $2^{t-1}$. Apply
[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_index|L15523 (5)]]
to $K(u/2^t)$, with $B=2^{t-1}$. The term $K(r/B)$ gives
the second term of (6), the constant $2\ln3$ gives the third,
and $B W_{t-1}(r)$ gives the last by periodicity of the count.

Iterate the two $R$ terms for $m$ steps. After $v<m$ steps
with $c$ odd choices, their coefficient is $p_v(c)$, count
$k-c$, and shift $a2^{m-v}3^c$, still even. At each step
the logarithm has total coefficient
$\sum_c p_v(c)p_{n-1-v}(k-1-c)=p$.
The $R$ terms left at the end sum to
$$
                 \sum_{l=0}^i p_m(k-l)R_i(l,a3^{k-l}).
$$
For $0<t<1$, $K(t)=1/t+1/(1-t)+O(1)$ uniformly.
Applying this at nonzero residues gives $npU+O(1)$ for the
last display. Indeed the two reciprocals give the two signs
up to $|y|<2^i$, and the two terms $|y|=2^i$ in $npU$
cost at most $2^{1-i}$. The sum of the $p_m$ coefficients
is at most one. This includes $i=0$.

In the last term of (6) put $j=m-1-v$ and $d=k-1-c$.
The result is
$$
 H_n(a/2^i)=\frac mn\ln3+U+
       \frac1{2np}\sum_{j=0}^{m-1}\sum_y w(y)G_j(y)
       +O(n^{-1/2}),                                           \tag{7}
$$
where, with $u=J_j(y)$ and $z=T^j y$,
$$
 \begin{aligned}
 G_j(y)
  &=\sum_{d=0}^{k-1}p_{m-1-j}(k-1-d)
      [J_{i+j}(y+a2^j3^{k-d})=d]\\
  &=\sum_{l=0}^i p_{m-1-j}(k-1-u-l)B_l(z).
 \end{aligned}                                                   \tag{8}
$$
The shift in the first line preserves the first $j$ parities.
The new site at date $j$ is $z+a3^{k-d+u}$, so the required
remaining count $l=d-u$ gives exactly the second line. Terms
with inadmissible counts vanish.

## 3. Recovering the first-visit excess

For positive $y$ reaching one, let $\tau(y)$ be the first
date of a visit to one, allowing date zero. Write
$$
 L_y=2J_{\tau(y)}(y)-\tau(y),\qquad
 c_r=\sum_{\substack{y\to1\\ L_y=r}}w(y).
$$
At any date $j$ the pair $(u,z)$ of (8) determines the
outcome and this label, when present. If $z=1$ then
$2u-j=L_y$. At $z=2$ the excess is $L_y+1$, even when
the first visit to one is still one step away. Otherwise
the remaining path determines whether there is a visit,
and its excess adds to $2u-j$.

Use the intervals $2^{b-1}<|y|\le2^b$, separately on each
sign, with $b\ge1$, and include $|y|=1$ as $b=0$. For
$j\ge b/4$, on any subinterval the sum of the absolute
weights **after grouping by the pair** is
$O_N((1+b)^{-N})$ for every $N>0$. Take the sign of each
group as the bounded test in
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (2)]]
at offset one. At $j=b$ this also bounds the sum grouped by
label, so the array of label weights converges in first norm.
By the invariant mean in L15521 (3),
$$
       \sum_{r\in\mathbb Z}|c_r|<\infty,\qquad
       \sum_{r\in\mathbb Z}c_r=\lambda d_1.                   \tag{9}
$$

We need an estimate for shorter $j$ as well. On the same
intervals, for all integers $h$ and all $t\ge0$, summing
$w(y)$ against any test bounded by one of $J_t(y+h)$ gives
$O_N((1+b)^{-N})$. Replace $w$ by
$(3[2y\equiv1\bmod3]-1)/|y|$ at a total cost $O(2^{-b})$.
For $t<b/4$ the numerator times the test cancels on whole
periods of length $3\cdot2^t$. Otherwise translate by $h$
and a multiple of $2^t$ to positive starts, which permutes
the trit and preserves the translated count. On any
subinterval of length $D\ge2^{b/2}$,
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
with step one, modulus three, and $t\ge(\log_2 D)/4$ bounds
the unweighted error by $O_N(2^b(1+b)^{-N})$. Smaller
intervals satisfy this by their length. Partial summation
proves the estimate. In particular the first line of (8)
has this bound after weighting and summing, since its
coefficients over $d$ sum to at most one even when the
translations differ.

## 4. Replacing early dates

Replace $G_j(y)$ on a miss by zero. On a hit with label $r$
use the second line of (8) at the pair
$$
          s=1+[j-r\text{ odd}],\qquad
          u'=(j+r+s-1)/2,\qquad z'=s .
$$
Here $u'$ is integral and may be outside $[0,j]$.
The change in (7) costs $O(n^{-1/2})$ in mean absolute
value. We prove this before summing over the labels.

A change is possible only at an early date, meaning
$T^j y\notin\{1,2\}$. On positive starts at such a date all
preceding odd inputs are at least three. The same holds at
the first hit of one for the inputs before the hit. Hence
$$
 1\le |T^j y|\le |y|\,2^{-j}(10/3)^{J_j(y)}
$$
at the early dates and through the first hit. On negatives
the factor $10/3$ can be replaced by three. With
$\beta=2/\log_2(10/3)-1>0$ this gives
$$
 2u-j\ge\beta j-O(1+b),\qquad 2u'-j\ge\beta j-O(1+b)
$$
on octave $b$, the latter only when a replacement on a hit
is required. Indeed $\tau(y)>j$ there, so apply the bound
at $\tau(y)$ to $r$.

For $j\ge b/4$ group by $(u,z)$ before taking absolute values.
Both the early event and the replacement are constant within
each group. By (4) the nonnegative expression in the second
line of (8), evaluated at a given pair, has expectation
$$
 \begin{cases}
 p_{n-1-j}(k-1-u)&\text{whole grid},\\
 p_{n-2-j}(k-1-u-[z\text{ even}])&\text{odd grid}.
 \end{cases}                                                    \tag{10}
$$
The same holds at the replacement pair. Each expectation
is $O((n-j)^{-1/2})$. For $j>C(1+b)$ it has the extra
factor $O(\exp(-c j^2/n))$ for absolute $C,c>0$. Indeed
the doubled displacement differs from $-(2u-j)$ or
$-(2u'-j)$ by at most two. For a duration $t$,
$$
 p_t(l)\ll (1+t)^{-1/2}\exp(-c_0(2l-t)^2/(1+t))
$$
by multiplying the ratios of consecutive atoms out from a
central one, using $1-x\le e^{-x}$, and $b_t\ll(1+t)^{-1/2}$.
This includes $t=0$. The bounds sum to $O(1+b)$ over $j$.
The first $C(1+b)$ terms cost at most that much. Afterward,
up to $n/2$ sum a Gaussian of width $\sqrt n$ divided by
$\sqrt n$, and above $n/2$ use the exponential in $n$.
Thus the grouped errors sum over $b$ by Section 3.

For $j<b/4$ the entire octave is early when $b$ is large,
since positive sites satisfy $T^j y\ge2^{-j}y$ and negatives
stay negative. For the original sum use the translated count
bound at the end of Section 3. For the replacement use the
bound grouped by labels in (9) on this octave and the bounded
expectation in (10). There are $O(1+b)$ such dates. Bounded
octaves with these short dates cost a constant. This proves
a total error $O(1)$ before division by $2np\asymp\sqrt n$.

## 5. Walk occupation and the signed mean

For a simple symmetric walk $S$ starting at zero, put
$$
 A_N(v)=\sum_{t=0}^{N-1}\Pr(S_t=v)
       =\mathbb E|S_N-v|-|v|\qquad (v\in\mathbb Z).
$$
Indeed the conditional increment of the absolute distance
has mean one at $v$ and zero elsewhere. It follows that
$A_N$ is $2$-Lipschitz, $0\le A_N(v)\le A_N(0)\le\sqrt N$,
and $|A_N(v)-A_M(v)|\le\sqrt{|N-M|}$ by coupling the walks.
At even $N$ summing the central terms gives $A_N(0)=Nb_N$.
For example this follows by induction from
$(N+2)b_{N+2}=(N+1)b_N$. At odd $N$,
$A_N(0)=A_{N+1}(0)$, so $A_N(0)\sim\sqrt{2N/\pi}$
in both parities.

For a label $r$ and site $s$, the doubled displacement of
the atom at duration $m-1-j$ in the replacement is
$i-2l-r-s$. This has the parity of that duration exactly
when $s=1+[j-r\text{ odd}]$. Summing over $j$ therefore gives
the full occupation kernel. By (7)–(10),
$$
 \begin{aligned}
 H_n(a/2^i)={}&\frac mn\ln3+U\\
   &+\frac1{2np}\sum_r c_r
        \sum_{s=1,2}\sum_{l=0}^i B_l(s)A_m(i-2l-r-s)
       +O_{L^1}(n^{-1/2}).
 \end{aligned}                                                   \tag{11}
$$
Here $O_{L^1}$ bounds the mean absolute value over $a$.
At the origin the double sum reduces to $\sum_s A_n(-r-s)$
and $U=2/n$.

For the bound on $\mathbb E|D|$, compare each kernel in
(11) with the average of $A_n(-r-s')$ over $s'=1,2$.
The difference is at most $\sqrt i+2|i-2l|+2$. After weighting
by $B_l(s)$ and averaging, (4) gives a total $O(1+\sqrt i)$
since $\mathbb E|S_i|\le\sqrt i$. Use (9), (5), and
$\mathbb E M=1$ for the error at the origin. This gives
$\mathbb E|D|\ll\sqrt\rho$ for $i\ge1$.

For the signed correction, an independent walk gives
$$
             \mathbb E A_m(v+S_h)=A_{m+h}(v)-A_h(v)
$$
by symmetry and convolution. In the weighted average over
$l$ at fixed $s$, the argument of $A_m$ on the whole grid
has law $S_i-r-s$. On the odd grid the two laws are those
of $S_{i-1}-r$ and $S_{i-1}-r-3$. Thus the expected double
sum in (11) equals
$$
 \sum_{s=1,2}\big(A_n(-r-s)-A_{i'}(-r-s)\big)+O(1)
$$
uniformly in $r$, by the two continuity bounds above.
Use (11) at the origins of lengths $n$ and $i'$. For $i'>0$
the second error after multiplication by $i'b_{i'}/(np)$
costs $O(n^{-1/2})$. At $i'=0$ the kernel is zero.
Since $(m/n)\ln3+2\rho\ln2=\ln3+\lambda\rho$, this proves
(3). By [[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_index|L15523 (1)]]
at depth zero, $H_n(0)\to\ln3+\lambda d_1$. Stirling now
gives the claimed signed limit at every positive ratio.

## 6. A deficit of fixed sign

Suppose $i\to\infty$ in the stated range. Put
$$
 Q=\frac{\lambda d_1}{2np}\sum_{s=1,2}\sum_{l=0}^i
    B_l(s)\big(A_n(0)-A_m(i-2l)\big).
$$
Then
$$
 D=U-\rho\ln3-Q+o_{L^1}(\sqrt\rho),\qquad
                      0\le Q\le\lambda d_1 M.                 \tag{12}
$$
To see this, subtract the origin formula in (11) with weight
$M$. Removing the shifts by sites $s,s'$ costs $O(1)$ in
mean before division by $2np$. Compare
$A_n(-r)-A_m(i-2l-r)$ with $A_n(0)-A_m(i-2l)$.
For fixed $r$ the change is $O(|r|)$. For all $r$ it is
also $O(\sqrt i+|i-2l|)$ by bounding each difference.
The latter bound is $O(\sqrt i)$ after weighting and
averaging by (4). First restrict to finitely many labels,
then let the omitted first norm in (9) tend to zero.
The cost is $o(\sqrt i)$ before normalization. This uses
no moment of the time to one. The coefficient that remains
is $\sum_r c_r=\lambda d_1$. The inequalities in (12)
follow from $0\le A_m(v)\le A_n(0)=np$.

By (4) and walk convolution,
$$
 \mathbb E Q=\lambda d_1\frac{A_i(0)}{np}
                \sim\lambda d_1\sqrt\rho .
$$
The other two explicit terms in (12) cost $O(\rho)$ in first
norm by (5). Since $d_1>0$ by L15523, this proves the sharp
equivalent in (1) when $\rho\to0$.

## 7. Counts on translates and projected labels

We now work with odd numerators. First, for fixed $\eta>0$
and $N>0$, on every interval of length
$Y\ge2^{(\gamma+\eta)t}$ with
$\theta=\log_2 3$ and $\gamma=1-\theta/2$, the uniform
integer sample satisfies
$$
        \Pr(J_t(x)=l)=p_t(l)+O_{\eta,N}(t^{-N})                \tag{13}
$$
uniformly in $l$ and in the position, allowing both signs.

Use real half-open intervals for the recursion. At a node
of length $Y_v$ after $v<t$ steps, replacing the initial bit
by a fair bit costs $O(1/Y_v)$. Even starts map onto an
interval of length $Y_v/2$. Odd starts map onto the class
$2\bmod3$ in an interval of length $3Y_v/2$, with uniform
weights on that class. Replace this conditional law for the
remaining count by uniform sampling on the latter interval.
If the remaining duration is at least one quarter of its
logarithmic length in base two, L13897 (2) gives any inverse
power of the log length. Translate by a multiple of the
parity period to positive starts, shifting the residue too,
and use a slightly smaller constant than $1/4$ to allow for
rounding. The class has probability bounded away from zero.
For shorter durations $t'$ the period $3\cdot2^{t'}$ gives
error $O(Y_v^{-3/4})$.

Stop the replacements if $Y_v<2^{\eta t/2}$. Along a path
of the fair recursion
$$
 \log_2 Y_v=\log_2 Y-v+\theta X_v,\qquad
                X_v\sim\operatorname{Bin}(v,1/2).
$$
The expectation is at least $\eta t$ through date $t$.
The fair probability of stopping early is exponentially
small by the binomial tail and a union bound over $v$.
For clarity, $\Pr(|X_v-v/2|\ge z)\le2e^{-2z^2/v}$ at
$v\ge1$ follows from the moment bound
$\cosh(s/2)^v\le e^{vs^2/8}$. On the rest of the tree
add the local errors with the fair branch weights. Their
sum over at most $t$ levels is $O_{\eta,N}(t^{-N})$ by
choosing exponent $N+2$. At a stopped node charge at most
one, so the resulting estimate is (13).

Write $V=-a3^k\bmod 2^i$, uniform on odd residues. For a
word $w$ with $l$ ones at increasing positions
$0\le h_1<\cdots<h_l<i$ put
$$
 C_w=\sum_{v=1}^l 2^{h_v}3^{l-v},\qquad
 L(w,y)=C_w+3^l y\bmod2^i.
$$
The affine endpoint at start $x$ has numerator $3^l x+C_w$
over $2^i$. Thus $L(w,y)=V$ specifies the starting residue
$y-3^{-l}V$ modulo $2^i$. By parity lifting there is
exactly one such word of weight $l$ if $B_l(y)=1$, and none
otherwise. Here inverse powers are taken modulo $2^i$.

Fix a large constant $K_0$ and put
$$
 \epsilon=K_0^{-4},\qquad b=\lfloor(1-\epsilon)i\rfloor,\qquad
 h=i-b,\qquad \delta=\gamma\epsilon/4 .
$$
For $w=w'w''$ with prefix length $b$ and suffix weight $u$,
$$
             L(w,y)\equiv3^u(C_{w'}+3^{l-u}y)\pmod {2^b}.
$$
Let $\mathcal A$ be the union of the projected labels at
$y=1,2$ of words with $|u-h/2|\le K_0\sqrt h$.
For either site $s$, the length $b$ shifts $r_l=3^l s$
satisfy $|r_l|\le2\cdot3^l$ and $r_l\equiv r_v\bmod3^v$
for $l\ge v$. Thus
[[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059, residue version at power zero]]
bounds the number of prefix labels by $O(2^b/\sqrt b)$.
Multiplication by $3^u$ is a permutation. Summing over
the allowed $u$ gives
$$
 2^{-b}|\mathcal A|\ll K_0\sqrt\epsilon+o(1).
$$
On $E=\{V\bmod2^b\notin\mathcal A\}$ only atypical words
contribute to $M$. Counting those words at each site gives
$$
                  \mathbb E[M\mathbf1_E]\le4e^{-2K_0^2}.       \tag{14}
$$
Indeed the binomial tail costs $2e^{-2K_0^2}$ and restricting
to odd labels costs at most a further factor two.

In contrast, take a uniform word of length $i$ and independently
a uniform integer $y$ on any interval of length at least
$2^{(\gamma+\delta)b}$. For the prefix alone, at each
$v\bmod2^b$ its label probability multiplied by $2^b$ is
$$
 \sum_{l=0}^b \Pr_y(J_b(y-3^{-l}v)=l)=1+o(1)
$$
by (13) with exponent greater than one. Each shift can use
any integer representative modulo $2^b$. The suffix is
independent of the prefix and of $y$, so multiplication by its
power of three preserves this relative estimate. In particular
$$
 \Pr_{w,y}(L(w,y)\bmod2^b\in\mathcal A)
                       \ll K_0\sqrt\epsilon+o(1).              \tag{15}
$$
This independence is used for a sampled word, before any
restriction on the label.

## 8. Positive absolute error at linear depth

Suppose $\rho\ge\rho_*>0$. Set $\eta=\delta/32$. First retain
in $U$ both signs on $2^{(\gamma+\eta)i}<|y|\le2^i$. Uniformly
in $V$ this gives
$$
 2(1-\gamma-\eta)\rho\ln2+o(1)
                       =\rho\ln3-2\eta\rho\ln2+o(1).           \tag{16}
$$
Indeed $B_l(y)$ tests the count from a translate of $y$.
Apply (13) at time $i$ by partial summation on octaves,
including partial octaves. Subintervals shorter than
$2^{(\gamma+\eta/2)i}$ cost exponentially little relative
to the octave length by the trivial estimate. All others
give any inverse power of $i$ relative to that length.
This absorbs summation over the octaves and counts since
$p_m(k-l)\ll p$ for $m\ge n/2$. The main term uses
$\sum_l p_m(k-l)p_i(l)=p$.

Next take the complete positive octaves $(Y,2Y]$ inside
$$
         2^{(\gamma-2\delta)i}<y\le2^{(\gamma-\delta)i}.
$$
There are $\delta i+O(1)$ of them. Each length $Y$ exceeds
$2^{(\gamma+\delta)b}$ since
$(\gamma-2\delta)-(\gamma+\delta)(1-\epsilon)=\delta(1+\epsilon)$.
By (5) the expected mass per octave before division by $np$
is $(\ln2+o(1))p$. Its part off $E$ is at most
$$
 \begin{aligned}
 &\frac1Y\sum_{Y<y\le2Y}
       \mathbb E\left[\mathbf1_{E^{\mathrm c}}
                    \sum_l p_m(k-l)B_l(y)\right]\\
 &\qquad\le 2 b_m\,\Pr_{w,y}(L(w,y)\bmod2^b\in\mathcal A)
             \ll p\big(K_0\sqrt\epsilon+o(1)\big).
 \end{aligned}
$$
To get the first inequality replace each coefficient by its
maximum, enumerate the words with label $V$ at $y$, and
allow a factor two for restricting to odd labels. The last
step uses (15), with an absolute implied constant on the
leading term. Choose $K_0$ large enough that the loss is at
most $p(\ln2)/3$ for all large $i$. Summing the part on $E$
and normalizing leaves at least $\delta\rho(\ln2)/2+o(1)$.

All omitted terms of $U$ are nonnegative. By (12), (14),
and (16),
$$
 \mathbb E[D\mathbf1_E]\ge
   (\delta/2-2\eta)\rho\ln2-4\lambda d_1 e^{-2K_0^2}+o(1).
$$
The right side stays bounded away from zero for sufficiently
large fixed $K_0$ depending on $\rho_*$, since $\delta$
decreases only as $K_0^{-4}$. This proves the second line
of (1) on odd numerators. On the whole grid their contribution
to the absolute error retains half this bound.

For even $a$, the first steps at the two sites switch their
roles. From one the step uses one odd departure and gives
$2+(a/2)3^{k-(l-1)}$. From two it gives $1+(a/2)3^{k-l}$
with none. Thus $M$ also agrees exactly with the coefficient
after reducing the fraction. Finally, replacing $H_n(0)-\ln3$
by $\lambda d_1$ changes either mean absolute error by at most
$|H_n(0)-\ln3-\lambda d_1|=o(1)$, since $\mathbb E M=1$.
If $i/n$ does not tend to zero, a subsequence has it bounded
below. Applying the two bounds of (1) and the uniform upper
bound proves (2).
