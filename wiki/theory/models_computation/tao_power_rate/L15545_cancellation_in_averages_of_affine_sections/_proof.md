---
name: theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/_proof
desc: |
  Split a block by parity and estimate its ternary class error
  on threshold indicators. The variance of a translation block
  starts the recurrence. Integrating on relative intervals and
  comparing long averages with shorter ones gives each order.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/_index|L15545]].
The fair argument uses the metric, a comparison after fixing an
odd residue, and the mean and upper bounds for translations.
Only Section 5 uses integer marks.

## 1. The norm of a class discrepancy

At date $n$ use a common input $x$ uniform modulo $2^n$. Represent
each label by the indicators
$$
       e_n(j,v;x,s)={\bf1}_{j+J_n(3^j x+v)\ge s},
                      \qquad s=1,2,\ldots .
$$
Take the squared norm by averaging over $x$, summing over $s$,
and dividing by $L$. For a pair of labels the sum of squared
differences over thresholds is the absolute difference of the
two adjusted counts. Its expectation tends to their distance
by [[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (d)]].
Indeed for $i\le j$ put $y=3^i x+v$. It is uniform modulo $2^n$,
and $3^j x+w=3^{j-i}y+w-3^{j-i}v$. The common adjustment $i$
cancels. Expanding squares on a fixed zero-sum combination now
gives precisely the limiting form on the card. We work in this
inner product space, identifying differences of norm zero.

By L14558 (b) right composition by $x\mapsto3^a x+b$ for integers
$a\ge0$ and $b$ preserves the norm. It sends
$E(j,v)$ to $E(j+a,v+3^j b)$. Also, restriction to $x=2y+\epsilon$
for $\epsilon=0,1$ followed by one shortcut step sends a label to
$$
   S_\epsilon E(j,v)=
       E\big(j+(w\bmod2),T(w)\big),\qquad w=3^j\epsilon+v .
$$
At finite date $n+1$ this is exactly the indicated row at date $n$.
Pass to the limit to obtain, for every zero-sum combination $Y$,
$$
       \|Y\|_*^2=\tfrac12\|S_0Y\|_*^2+\tfrac12\|S_1Y\|_*^2.       \tag{4}
$$

Consider any odd divisor $m$ of $N$ with $\ln m=o(\ln N)$.
For every $j\ge0$ and $0\le r<m$,
$$
 \left\|\frac mN\sum_{\substack{0\le v<N\\v\equiv r\bmod m}} E(j,v)
              -\frac1N\sum_{0\le v<N}E(j,v)\right\|_*
          \ll_B(\ln N)^{-B}                                    \tag{5}
$$
for every $B>0$. The constants are independent of $j,r$.

To see this, use the indicators with $n\ge\log_2 N$. At fixed
$x,s$ the difference of the two averages is $O_D((\ln N)^{-D})$
for each fixed $D>0$, by
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]].
Take the interval of length $N$ starting at $3^j x$, slope one,
modulus $m$, and the event that the odd count is at least $s-j$.
One may take a positive representative of $x$ since the first
$n$ parities depend only on the residue modulo $2^n$. The modulus
is below $N^{\delta(D,1)}$ eventually.

For the first absolute moment subtract $e_n(j,0;x,s)$ in each
average. By the triangle inequality it suffices to sum each
pair of indicators in absolute difference over $s$. This gives
the corresponding absolute count gap. After averaging over $x$ and
letting $n$ tend to infinity at fixed $N,j$, these pair means
are at most
$$
       \max_{0\le v<N} L(0,v)\ll\sqrt{\ln(2N)}
$$
by [[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_index|L14665 (b)]].
Multiply twice this estimate by the pointwise bound and take
$D>2B+1$ to prove (5). In particular $N=3^j H$, $m=3^j$ gives
(1) on the card. For fixed $j$ it also works for arbitrary
fixed integral shifts $r$. Reducing $r$ modulo $3^j$ changes the
average by finitely many pairs of endpoints divided by $H$, at
cost $O_{j,r}(t^{1/4}/H)$ in norm by the same bound for shifts.

## 2. A recurrence for positive orders

Let $\Delta A_j=A_{j+1}-A_j$ with $H$ unchanged, and put
$$
      u_k(H)=\|\Delta^k A_0(H)\|_*^2,\qquad k\ge1.
$$
Right composition by $3^i x$ gives
$$
           \|\Delta^k A_i(H)\|_*^2=u_k(3^i H).                  \tag{6}
$$
In what follows errors written $O_B(t^{-B})$ hold for every
$B>0$ and may depend on fixed orders and degrees. Equation (5)
approximates $\Delta^k A_0(H)$ to that accuracy in norm by the
average over $0\le l<H$ of right translates by $x+l$ of
$$
           Y_k=\sum_{j=0}^k(-1)^{k-j}\binom kj E(j,0).
$$
Thus $u_k(H)$ is bounded. Changing $H$ by a bounded integer
changes the translate average by $O_k(1/H)$ for a fixed bound,
since each summand has norm $\|Y_k\|_*$. It changes $u_k(H)$
by $O_B(t^{-B})$.

On even inputs there is an exact identity
$$
 S_0 A_j(2H)=\tfrac12 A_j(H)+
       \frac1{2\cdot3^j H}\sum_{0\le v<3^j H} E(j+1,3v+2).
$$
By (5) the second term can be replaced by $\tfrac12 A_{j+1}(H)$
up to $O_B(t^{-B})$ in the norm of the difference. On odd inputs
the list before $S_0$ is shifted by $3^j$ in its intercepts.
The difference of the lists averages $3^j$ pairs of endpoints
with denominator $2\cdot3^j H$. Its norm is $O_j(t^{1/4}/H)$,
and applying $S_0$ costs at most a factor $\sqrt2$ by (4).

Apply $\Delta^k$ and (4). Both restrictions give the midpoint
of $\Delta^k A_0(H)$ and $\Delta^k A_1(H)$ up to the stated errors.
The two vectors have bounded norm and their difference has squared
norm $u_{k+1}(H)$. By (6) and the squared midpoint identity,
$$
 u_{k+1}(H)=2u_k(H)+2u_k(3H)-4u_k(2H)+O_B(t^{-B}).             \tag{7}
$$

## 3. Starting the recurrence by a variance

For a list of labels call half the mean squared distance over
ordered pairs its variance. It is also the mean squared distance
to the list mean. For the translations $E(0,v)$, $0\le v<H$,
this gives
$$
 w(H)=\frac1{2LH^2}\sum_{0\le v,u<H}L(0,v-u)
     =\frac1{LH^2}\sum_{m=1}^{H-1}\sum_{r=1}^m L(0,r)
     \sim K\sqrt t,\qquad K=\frac1{2L\sqrt{\pi\kappa}} .        \tag{8}
$$
Indeed [[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667 (d)]]
makes the inner sum equivalent to
$m\sqrt{\ln m/(\pi\kappa)}$. Summing gives (8), for example by
first restricting to $\eta H\le m<H$ and then letting $\eta$
decrease to zero. A bounded change in $H$ costs $O(\sqrt t/H)$
in $w(H)$ by the bound for each shift.

Use (4) pair by pair on the $2H$ translations. At either parity
one half becomes the list $E(1,3v+2)$ for $0\le v<H$. The
other half becomes $E(0,v+\epsilon)$ for the same $v$ and has
variance $w(H)$. Call the first list's variance $w'$ and its
mean $O_2$. The lists $E(1,3v+r)$ for $r=0,1,2$ all have
variance $w'$, since the distance of two labels at one degree
depends only on their intercept difference. With means $O_r$,
their union has variance
$$
         w(3H)=w'+\tfrac13\sum_{r=0}^2\|O_r-A_1(H)\|_*^2 .
$$
The equality on the left uses right composition by $3x$. Each
summand is $O_B(t^{-B})$ by (5).

The union of two lists of the same size has variance equal to
half the sum of the two variances plus one quarter the squared
distance of the means. Expand around the two separate means
to see this. Here $O_2$ can be
replaced by $A_1(H)$, and the other mean by $A_0(H)$ by the
single endpoint bound. The distance of the replacement means
is bounded by Section 2. Thus
$$
       w(2H)=\tfrac12 w(H)+\tfrac12 w(3H)+\tfrac14 u_1(H)
                                                +O_B(t^{-B}).
$$
Consequently (7) holds also at $k=0$ on setting $u_0(H)=-w(H)$.

## 4. From integrals to individual lengths

Put $U_k(s)=u_k(\lfloor e^s\rfloor)$ and $C_0=-K$.
We prove $U_k(t)\sim C_k t^{1/2-k}$ by induction from (8).
The bounded changes of length already estimated allow $3H$
and $2H$ in (7) to be read at $s+\ln3$ and $s+\ln2$. For fixed
$0<a<b$ integrate over $at\le s\le bt$. For each fixed $c>0$,
$$
 \int_{at}^{bt}(U_k(s+c)-U_k(s))\,ds
        =\int_{bt}^{bt+c}U_k(s)\,ds-\int_{at}^{at+c}U_k(s)\,ds .
$$
Use the induction hypothesis on just these boundary intervals.
The multipliers in (7) give $2\ln3-4\ln2=-4\kappa$. With
$B>k+2$ the integrated error is negligible. We get
$$
 \int_{at}^{bt}U_{k+1}(s)\,ds
   \sim 4\kappa C_k\big(a^{1/2-k}-b^{1/2-k}\big)t^{1/2-k}
   = C_{k+1} t^{1/2-k}\int_a^b y^{-1/2-k}\,dy .               \tag{9}
$$
At $k=0$ this gives $C_1=2\kappa K$ as stated.

For $m=k+1$ let $Z_M$ be the average of the first $M$ right
translates of $Y_m$ from Section 2. For $M\ge N$ divide into
complete blocks of $N$ terms and a remainder. Right invariance
and the triangle inequality give
$$
          \|Z_M\|_*\le\|Z_N\|_*+\frac NM\|Y_m\|_* .
$$
Hence for $s<t$ in fixed relative ranges bounded away from zero,
$$
        U_m(t)\le U_m(s)+O_m(e^{s-t})+O_B(s^{-B}).
$$
The estimate uses boundedness of the norms when squaring.
Average this inequality for $s\in[(1-2\delta)t,(1-\delta)t]$
with $0<\delta<1/2$ to bound $U_m(t)$ above. For a lower bound
use $t$ as the smaller argument and average the larger argument
over $[(1+\delta)t,(1+2\delta)t]$. In either case the errors
are $o(t^{1/2-m})$ for $B>m$. Divide by $C_m t^{1/2-m}$ and
use (9). The two averages of $y^{1/2-m}$ tend to one as
$\delta$ decreases to zero. This proves the induction without
subtracting pointwise asymptotics.

By (5) and the endpoint estimate replace every fixed row in
$Y_H$ by $A_{j_i}(H)$ to arbitrary inverse powers of $t$ in norm.
Expanding $P$ at one gives the resulting vector exactly as
$\sum_{k\ge1}p_k\Delta^k A_0(H)$. Each higher degree in this
expansion has smaller norm by at least a factor of order
$t^{-1/2}$ relative to the first nonzero term. This proves (2)
and the assertion for $P=0$.

## 5. Integer marks and phases

Under the Subspace Theorem on the card, use the constant-coefficient
second moment of
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]].
Combine duplicate maps and apply the formula to the real and
imaginary parts separately. Its quadratic form is $L$ times the
squared norm here. This gives the claimed limit of $\mathcal E_X$
at fixed $H$, including the zero vector. Polarization gives the
inner products.

For $q=2^h$, $0\le r<q$ put $j_r=J_h(r)$ and $v_r=T^h r$.
The first $h$ parities depend only on the residue, and the
change in the input is multiplied by $3^{j_r}/q$. Thus
$$
          T^h(qy+r)=3^{j_r}y+v_r,\qquad 0\le v_r<3^{j_r}.      \tag{10}
$$
For the upper bound use $y=-1$ and the fact that negative
integers stay negative. When applying (10) to $f$, sufficiently
large positive inputs avoid all defects through the fixed
prefix, since each step keeps at least half its input.
Finitely many exceptions do not change the limit in $X$.

Write $v=q(d_0 l+u)+r$ with $0\le l<H$, $0\le u<d_0$. In
$B_a$ the resulting row at fixed $r,u$ has intercepts
$3^{j_r}(d_0 l+u)+v_r$. They are one class modulo $3^{j_r}d_0$
in the full block for $A_{j_r}(d_0 H)$. By (5) the vector for
$B_a$ agrees up to $O_B(t^{-B})$ in norm with
$$
      Z_a=\frac1p\sum_{r=0}^{q-1}\sum_{u=0}^{d_0-1}
                  a_{qu+r} A_{j_r}(d_0 H).                    \tag{11}
$$
Its polynomial is $P_a$, and $\ln(d_0 H)\sim t$.

For the sliding block write $x=qy+s$, $0\le s<q$. At each
possible phase $e=y\bmod d_0$ use the function of **all** $y$
$$
      F_{s,e}(y)=\frac1{pH}
             \sum_{s\le v<s+pH} a_{qe+v}f(qy+v).
$$
This agrees with $U_a(qy+s)$ on that phase. Shifting the
summation back to $[0,pH)$ costs at most $q$ matched endpoint
pairs with the same coefficients. After (10) the two labels in
each such pair are at the same degree with intercept difference
$3^{j_r}d_0 H$. The cost is $O_{p,a}(t^{1/4}/H)$ in norm.
The shift by $qe$ permutes the weights at each $r$ in (11).
Thus every $F_{s,e}$ differs from the same $Z_a$ by
$O_B(t^{-B})$ in norm.

For fixed $s$, bound the squared error on each phase by the
sum over all $y$ of that phase's squared error, then sum over
the fixed number of phases. The change from $X$ to $X/q$
in the logarithm is asymptotically negligible, and each $s$
carries weight $1/q$. Thus
$$
    \limsup_{X\to\infty}
        \mathcal E_X\big(U_a(x)-Z_a(\lfloor x/q\rfloor)\big)^{1/2}
                    \ll_B t^{-B}.
$$
Here $Z_a$ is evaluated by $f$. Its own limiting square under
this substitution is $\|Z_a\|_*^2$. This proves both bounds for
the sliding block by the triangle inequality. For $d_0=1$
there is just one phase at each $s$, giving an actual inner
limit. For a single character, factoring out $a_x$ leaves a
fixed zero-sum combination of translations with the same
absolute value, also giving a limit.

For $p=q$ and $a_n=\exp(-2\pi i b n/q)$ the coefficient of
$z-1$ is $\widehat J_h(b)$. Each parity at date $i<h$ is balanced
on each class modulo $2^i$, because changing the next bit changes
the site at date $i$ by an odd number. In particular the mean of
$J_h$ is $h/2$ and $\widehat J_h(q/2)=-1/2$. For odd $b$ only
the last parity contributes. Its polynomial with these bits
as coefficients has degree below $q$. Vanishing at a primitive
$q$th root would give divisibility by $X^{q/2}+1$, irreducible
by Eisenstein at two after shifting by one. This would make the
two halves equal, whereas the paired bits are opposite. For
even $b\ne0$ reduce the fraction $b/q$. The later parities have
conditional mean $1/2$ on each lower residue, so they contribute
zero and the reduced odd case applies.

Each block at frequency $b$ therefore gives
$\widehat J_h(b)\Delta A_0(H)+o(t^{-1/4})$ on every alignment,
with the same variable $y$. In the inner products the common
factor from counting the alignments cancels. Apply (2) with
$k=1$ to get (3), with a positive limiting denominator after
normalization for all sufficiently large $H$.
