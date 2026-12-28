---
name: theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_proof
desc: |
  Translate each class modulo q to consecutive starts of the
  ordinary shortcut, which carries the residue estimates over.
  Average the label law over one step inside a class, then over
  the orbit of the class under 2 and 3. Remove a power of two in
  the modulus by the exact prefix map.
tags: []
sources: []
created: 2026-12-25T06:24:06Z
updated: 2026-12-26T01:44:11Z
---

# theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_proof

***

For [[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]]
use the notation of the statement. Write $T=T_1$ for the ordinary
shortcut on the positive integers, $J_t(x)$ for the number of odd
sites among the first $t$ sites of the orbit of $x$, under the map
at hand, $Z_t(X)=(T^tX,J_t(X))$ and $\theta=\log_23$. Fix $q$.
Constants implied by $\ll$ may depend on $q$.

The proof uses these statements of the paper:
`def_state_offset_correction` (the offset of a parity word lies
between $0$ and $(3/2)^J-1$), `lem_binomial_estimates` (ii) and
(iii), `eng_residue_lemma` with its part (iii) in
`paper/parts/p07_machinery/ternary_digits.tex`, and
`walk_averaging` and `landing_law_and_densities_rotation` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
Part (c) also uses
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 (1)]].
Sections 3 and 4 follow the proof of `landing_law` in the same file.
That proof uses these properties of $T$: equal parity proportions
on an interval, an odd image lying in one class modulo three, the
growth bound $Ty\le2y$, at most two preimages per site, the sparsity
of the fixed points of the label, and the residue lemma on
consecutive integers. Each is proved for $T_q$ in Sections 1 to 3,
inside a single class modulo $|q|$ where the comparison needs it.
The remaining steps concern only the fair walk and use no property
of a map.

## 1. Elementary facts

**1.1. Steps.** For $x\ne0$, $T_qx\ne0$ since $3\nmid q$.
Also $|T_qx|+|q|\le2(|x|+|q|)$. A site $z$ has at most the two
preimages $2z$ and $(2z-q)/3$. The second is an integer only if
$2z\equiv q\bmod3$, so a multiple of three has the single preimage
$2z$, and the sites whose orbits reach it are the numbers $2^hz$.
For odd $x$, $2T_qx=3x+q\equiv q\bmod3$. Modulo $|q|$,
$$
 T_qx\equiv x/2\ (x\text{ even}),\qquad
 T_qx\equiv3x/2\ (x\text{ odd}),\qquad
 T_q^nx\equiv x\,2^{-n}3^{J_n(x)} .
$$
In particular every site of the orbit of $x$ lies in a class of
$O(x)$.

**1.2. Prefixes.** For the prefix identities and the class
translations in this section extend $T_q$ by $T_q(0)=0$.
For integers $x,k$, $j\ge0$ and $0\le i\le j$,
$$
 T_q^i(x+2^jk)=T_q^ix+3^{J_i(x)}2^{j-i}k ,
$$
and the two orbits have the same parities before step $j$. Indeed
for $i<j$ the added term is even, and halving or the odd branch
turns it into $3^{J}2^{j-i-1}k$ or $3^{J+1}2^{j-i-1}k$. Hence:

1. The first $j$ parities depend only on $x\bmod2^j$, and every
   word of $j$ parities occurs for exactly one residue. If two
   residues differ by $2^lk$ with $l<j$ and $k$ odd, the identity
   at $j=l$ shows that their sites at step $l$ differ by the odd
   number $3^{J_l}k$, so their parities at step $l$ differ. Counting
   gives the bijection.

2. $T_q^j(x+2^jk)=T_q^jx+3^{J_j(x)}k$.

3. The branches of $T_q$ are $y/2$ and $3y/2+q/2$, those of $T$ are
   $y/2$ and $3y/2+1/2$. Along a word with $J$ odd steps,
   $T_q^jx=3^J2^{-j}x+qU$, where $U$ is the offset of the same word
   for $T$. By `def_state_offset_correction`,
   $0\le U\le(3/2)^J-1$.

**1.3. The class translation.** Let $p\ge0$ and $r\in\mathbb Z$.
Since $2^p$ is invertible modulo $|q|$ there are integers $c,h$ with
$qc=r+2^ph$. The pair $(c+2^pk,h+qk)$ also works for every integer
$k$. For $x=r+qn$ put $X=n+c$, so $x=qX-2^ph$. If $X\ge1$, then for
$0\le i\le p$
$$
 T_q^ix=qT^iX-3^{J_i(X)}2^{p-i}h ,                             \tag{1}
$$
and $T_q^ix$, $T^iX$ have the same parity for $i<p$. Indeed, write
$s=qS-3^J2^{p-i}h$ with $S=T^iX$ and $i<p$. The second term is even
and $q$ is odd, so $s$ and $S$ have the same parity. If both are
even, $s/2=q(S/2)-3^J2^{p-i-1}h$. If both are odd,
$(3s+q)/2=q(3S+1)/2-3^{J+1}2^{p-i-1}h$. Consequently:

1. $(T_q^px,J_p(x))=(qY-3^Jh,J)$ with $(Y,J)=Z_p(X)$, a one-to-one
   function of $Z_p(X)$ that depends only on $q$ and $h$.

2. $x\equiv qX-2^ph\bmod3$ and $q$ is invertible modulo three, so
   the classes of $x$ and $X$ modulo three correspond one to one.

3. Let $Q$ be positive and odd with $q\mid Q$ and let
   $a\equiv r\bmod|q|$. Then
   $q$ divides $a+2^ph\equiv qc$, and $x\equiv a\bmod Q$ exactly
   when $X\equiv(a+2^ph)/q\bmod Q/|q|$.

Over a finite range of $n$ one can choose $k$ so that $X\ge1$
throughout. As $n$ runs over consecutive integers, so does $X$.

**1.4. Removing a class.** Let $I$ consist of $D\ge2$ consecutive
members $r+qn$ of a class modulo $|q|$ and let $t\ge1$. Put
$V_t(x)=(T_q^tx,J_t(x))$, with $x$ uniform on $I$. For every $A>0$:

1. If $D\ge\max(3,2^t)$ and $b\in\mathbb Z$, then
   $\|\mathcal L(V_t\mid x\equiv b\bmod3)-\mathcal L(V_t)\|_1
   \ll_At^{-A}$.

2. If $Q$ is positive and odd, $q\mid Q$, $a\equiv r\bmod|q|$,
   $u=\min(t,\log_2D)$
   and $Q/|q|\le2^{\epsilon_*(A)u}$, then
   $\|\mathcal L(V_t\mid x\equiv a\bmod Q)-\mathcal L(V_t)\|_1
   \ll_Au^{-A}$.

Apply 1.3 with $p=t$ and $X\ge1$ on $I$. Then $X$ is uniform on $D$
consecutive positive integers, the conditions on $x$ become one
class of $X$ modulo three, respectively modulo the odd number
$Q/|q|$, and $V_t(x)$ is a fixed one-to-one function of $Z_t(X)$.
`eng_residue_lemma` (iii), respectively its main bound, with
exponent $A$ gives the estimate for $Z_t(X)$. A function of the state cannot increase the
first norm of a difference of laws.

## 2. The label

Let $E$ be the set of fixed points of $\Lambda$ and $t=t(x)$ the
label time.

**(a)** For $s>16\log_2|x|$ the tilted value $2^{s/16}|T_q^sx|$
exceeds $|x|$, since $|T_q^sx|\ge1$. So the minimum exists and
$t\le16\log_2|x|$.

**(b)** Every value before time $t$ strictly exceeds the minimum.
For $0\le k\le t$ the tail from $T_q^kx$ has its first minimum at
time $t-k$, after division by $2^{k/16}$. Thus
$\Lambda(T_q^kx)=\Lambda(x)$ and $t(T_q^kx)=t-k$. Taking $k=t$ shows
$\Lambda(x)\in E$. A point $z$ of $E$ has label time zero, since
a return to $z$ at a positive time has a larger tilted value. Also
$t(T_q^kx)>0$ for $k<t$, so $t$ is the first time the orbit is in
$E$. In particular $\Lambda(T_qx)=\Lambda(x)$ for $x\notin E$.
Halving multiplies the tilted value by $2^{1/16}/2<1$, so every
point of $E$ is odd.

**(c)** If $3\mid z$ and $\Lambda(x)=z$, then the orbit of $x$
reaches $z$, so $x=2^hz$ by 1.1.

**(d)** For some absolute $0<\epsilon_0<1$, $\#(E\cap[-N,N])\ll
N^{1-\epsilon_0}$. Take the $2^n$ integers with $2^n\le x<2^{n+1}$,
or those with $-2^{n+1}<x\le-2^n$. By 1.2(1) their first $n$
parities run through all words once. By `lem_binomial_estimates`
(iii) at most $2^n\exp(-2(0.07)^2n)\ll2^{(1-\epsilon_0)n}$ of them
have $J_n(x)>0.57n$. For the others 1.2(3) gives
$$
 2^{n/16}|T_q^nx|\le2^{n/16}\bigl(2\cdot3^{J}+|q|(3/2)^{J}\bigr)
   \le(2+|q|)\,2^{(0.57\theta+1/16)n}<2^n\le|x|
$$
for large $n$, since $0.57\theta+1/16<1$. Such $x$ is not in $E$.
Summing over the octaves proves (d).

## 3. One step inside a class

For real $w\ge0$ and a residue $s\bmod|q|$ put
$$
 S_{w,s}=\{x:\ 1\le x\le2^w,\ x\equiv s\bmod|q|\},\qquad
 N_{w,s}=\#S_{w,s}=2^w/|q|+O(1),
$$
and let $\alpha_{w,s}$ be the law of $\Lambda(x)$ for $x$ uniform on
$S_{w,s}$, once $2^w\ge|q|$.

**Lemma 3.1.** For every $A>0$, uniformly in $s$,
$$
 \Bigl\|\alpha_{w,s}-\tfrac12\alpha_{w-1,s/2}
         -\tfrac12\alpha_{w+\theta-1,3s/2}\Bigr\|_1\ll_Aw^{-A}. \tag{2}
$$

*Proof.* Consecutive members of $S_{w,s}$ differ by the odd number
$|q|$, so their parities alternate and each parity has
$N_{w,s}/2+O(1)$ members. Thus each parity has probability
$1/2+O(2^{-w})$.

The even members are $x=2y$ with $y\in S_{w-1,s/2}$, one to one.
Since no even integer lies in $E$, $\Lambda(x)=\Lambda(y)$. This
gives $\alpha_{w-1,s/2}$ exactly.

For odd $x$, $\Lambda(x)=\Lambda(T_qx)$ unless $x\in E$, which by
2(d) has probability $O(2^{-\epsilon_0w})$. Put $w'=w+\theta-1$ and
$$
 S'=\{y\in S_{w',3s/2}:\ y\equiv2q\bmod3\}.
$$
Every $y\in S'$ is $T_qx$ for the odd integer $x=(2y-q)/3$, and
$x\equiv2y/3\equiv s\bmod|q|$ by 1.1. Conversely the odd members of
$S_{w,s}$ are mapped into the class $3s/2\bmod|q|$ and the class
$2q\bmod3$. Their images form a progression with difference $3|q|$
whose ends differ from those of $S'$ by $O(1)$ terms, including the
$O(1)$ members with $3x+q\le0$. So the odd members give the law of
$\Lambda(y)$, $y$ uniform on $S'$, up to $O(2^{-\epsilon_0w})$.

Let $d=\lfloor\sqrt w\rfloor$ and let $y$ be uniform on $S'$ or on
$S_{w',3s/2}$. Every atom is $O(2^{-w})$. By 1.1 the sites before
time $d$ lie in $[-2^{w+d+1},2^{w+d+1}]$ for large $w$. Each site
is reached at a given time $i<d$ from at most $2^i$ starts. By 2(b)
and 2(d),
$$
 \Pr\{\Lambda(y)\ne\Lambda(T_q^dy)\}
   \ll2^{-w}2^d\,2^{(w+d+1)(1-\epsilon_0)}\ll2^{-\epsilon_0w/2}
$$
for large $w$. The set $S_{w',3s/2}$ consists of $D\asymp2^w$
consecutive members of a class modulo $|q|$, and $D\ge\max(3,2^d)$
for large $w$. By 1.4(1) with $t=d$ and exponent $2A$, the laws of
$T_q^dy$ under the two samplings differ by $O_A(d^{-2A})=O_A(w^{-A})$
in first norm. Applying $\Lambda$ cannot increase this. Hence the
law of $\Lambda(y)$ on $S'$ is within $O_A(w^{-A})$ of
$\alpha_{w',3s/2}$. Adding the errors proves (2).

## 4. Convergence inside a class

Let $e=\varphi(|q|)$, so that $2^e\equiv3^e\equiv1\bmod|q|$. Iterating
(2) with $A=2$ for $n=\lfloor w/2\rfloor$ steps, every intermediate
height is at least $w/3$ for large $w$, so
$$
 \Bigl\|\alpha_{w,s}-\mathbb E\,
   \alpha_{w-n+\theta B_n,\ s2^{-n}3^{B_n}}\Bigr\|_1\ll w^{-1}, \tag{3}
$$
where $B_n$ counts successes in $n$ fair trials. An even step
lowers the height by one and divides the residue by two. An odd step
adds $\theta-1$ and multiplies the residue by $3/2$.

**4.1. Bounded changes of height.** For every $M>0$,
$$
 \limsup_{w\to\infty}\ \max_s\sup_{|u|\le M}
     d_{TV}(\alpha_{w+u,s},\alpha_{w,s})=0 .
$$
Fix $0<\delta<1$ and $|u|\le M$. Apply
`landing_law_and_densities_rotation` to $u/e$ with $\delta/e$. It
gives an integer $0\le i'<b(\delta/e)$ and an integer $\ell'$ with
$0<u/e+\theta i'-\ell'<\delta/e$. Put $i=ei'$ and $\ell=e\ell'$.
Then $0<u-\ell+\theta i<\delta$, and $i,|\ell|$ are bounded in terms
of $M$, $\delta$ and $q$. Apply (3) for $n$ steps from $(w,s)$ and
for $n+\ell$ steps from $(w+u,s)$. As in the proof of
`landing_law`, `lem_binomial_estimates` (ii) gives a coupling with
$B_{n+\ell}=B_n+i$ outside probability $O((|\ell|+i)n^{-1/2})$. On
this event the two residues are
$$
 s2^{-n}3^{B_n}\quad\text{and}\quad
 s2^{-n-\ell}3^{B_n+i}=s2^{-n}3^{B_n}\cdot3^i2^{-\ell},
$$
which agree because $e$ divides $i$ and $\ell$. The two heights
differ by $u-\ell+\theta i\in(0,\delta)$. For $a\le b\le a+1$,
$$
 d_{TV}(\alpha_{a,s},\alpha_{b,s})\le1-\frac{N_{a,s}}{N_{b,s}}
     \ll b-a+2^{-a} .
$$
So the limit superior is $O(\delta)$, with an absolute implied
constant, and $\delta$ is arbitrary.

**4.2. The orbit of the class.** By (2) and 4.1,
$$
 \epsilon_w=\max_s\Bigl\|\alpha_{w,s}-\tfrac12\alpha_{w,s/2}
   -\tfrac12\alpha_{w,3s/2}\Bigr\|_1\longrightarrow0 .
$$
Fix an orbit $O$ and put $(Pg)(s)=\frac12g(s/2)+\frac12g(3s/2)$ for
functions $g$ on $O$, with values in $\ell^1$. The maps
$s\mapsto s/2$ and $s\mapsto3s/2$ permute $O$, so $P$ is a doubly
stochastic matrix. It is irreducible. In the finite group of units
modulo $|q|$ the semigroup generated by $2^{-1}$ and $3\cdot2^{-1}$
is the subgroup they generate, which contains $2$ and $3$, and
multiples of $s$ by this group fill $O$. By the ergodic theorem for
finite irreducible chains, the averages
$A_K=K^{-1}\sum_{k<K}P^k$ converge to the matrix with all entries
$1/|O|$. Put $\eta_K=\max_s\sum_{s'}|A_K(s,s')-1/|O||$. With
$f(s)=\alpha_{w,s}$ and $\|g\|=\max_s\|g(s)\|_1$, $P$ does not
increase $\|\cdot\|$, and $f-P^kf=\sum_{j<k}P^j(f-Pf)$. Hence
$$
 \max_{s\in O}\bigl\|\alpha_{w,s}-\bar\alpha_{w,O}\bigr\|_1
   \le K\epsilon_w+\eta_K,\qquad
 \bar\alpha_{w,O}=\frac1{|O|}\sum_{s\in O}\alpha_{w,s}.
$$
Letting $w\to\infty$ and then $K\to\infty$, the left side tends to
zero.

**4.3. The average over an orbit converges.** Averaging (2) over
$s\in O$, again using that the two maps permute $O$,
$$
 \Bigl\|\bar\alpha_{w,O}-\tfrac12\bar\alpha_{w-1,O}
       -\tfrac12\bar\alpha_{w+\theta-1,O}\Bigr\|_1\ll w^{-2}.
$$
Fix a large $r$ and put
$m(w)=d_{TV}(\bar\alpha_{w,O},\bar\alpha_{r,O})\in[0,1]$. By the
triangle inequality and convexity,
$m(w)\le\frac12(m(w-1)+m(w+\theta-1))+Cw^{-2}$ for $w>r$.
`walk_averaging` (b) gives
$$
 \sup_{w>r}m(w)\le\sup_{r-1\le w\le r}m(w)+O(r^{-1}),
$$
which tends to zero as $r\to\infty$ by 4.1. So $\bar\alpha_{w,O}$ is
a Cauchy family in $\ell^1$. Its limit $\varpi_O$ is nonnegative
with mass one. By 4.2, $\alpha_{w,s}\to\varpi_{O(s)}$ in total
variation for every residue $s$.

**4.4. Proof of (a).** Each $\alpha_{w,s}$ is carried by $E$. For
$z\in E$ divisible by three, 2(c) gives
$\alpha_{w,s}(\{z\})\le(1+w)/N_{w,s}\to0$, so $\varpi_O(\{z\})=0$.
Thus $\varpi_O$ is carried by the heads. For $x$ uniform on the
positive integers through $2^w$ the law of $\Lambda(x)$ is
$\sum_sN_{w,s}\alpha_{w,s}/\lfloor2^w\rfloor$, with weights tending
to $1/|q|$. This proves (a), with $X=2^w$.

## 5. Invariant sets and progressions

**5.1. Classes modulo $|q|$.** If $B$ is invariant, then $x\in B$
exactly when $\Lambda(x)=T_q^{t(x)}x\in B$. Hence
$\#(B\cap S_{w,s})/N_{w,s}=\alpha_{w,s}(B)$, and
$|\alpha_{w,s}(B)-\varpi_{O(s)}(B)|$ is at most the total
variation distance, which does not depend on $B$. The same holds
for all positive integers with $\varpi$. Countable additivity of
$d=\varpi$ on disjoint invariant sets is countable additivity of a
measure. This proves the first half of (b) and its second half for
$m=|q|$.

For $q\ge-1$ let $B_+$ be a set of positive integers with
$x\in B_+$ exactly when $T_qx\in B_+$, for $x\ge1$. Let $B$ be the
union of $B_+$ and the negative integers whose orbits meet $B_+$.
For $x\ge1$, $T_qx\ge1$ and the defining property holds. For $x<0$
the orbit of $x$ meets $B_+$ exactly when the orbit of $T_qx$ does.
If $T_qx>0$, this happens exactly when $T_qx\in B_+$, since
membership in $B_+$ is constant along positive orbits. So $B$ is
invariant with $B\cap[1,\infty)=B_+$.

**5.2. Odd moduli.** Let $Q$ be odd with $q\mid Q$, let $a\bmod Q$
be a class and $r=a\bmod|q|$. Take $X=2^w$, $t=\lfloor w/2\rfloor$
and $I=S_{w,r}$, a set of $D=N_{w,r}\ge2^t$ consecutive members of
the class. For invariant $B$, $x\in B$ exactly when $T_q^tx\in B$,
a property of $V_t(x)$. For large $w$, $\min(t,\log_2D)=t$ and
$Q/|q|\le2^{\epsilon_*(1)t}$, so 1.4(2) gives
$$
 \left|\frac{\#\{x\in I\cap B:\ x\equiv a\bmod Q\}}
            {\#\{x\in I:\ x\equiv a\bmod Q\}}
       -\frac{\#(I\cap B)}{\#I}\right|\ll t^{-1},
$$
uniformly in $B$. The last ratio tends to $\varpi_{O(r)}(B)$
uniformly in $B$ by 5.1, and $O(a)=O(r)$. This proves (b) for odd
$m$.

**5.3. All moduli.** Write $m=2^jQ$ with $Q$ odd. Then $q\mid Q$.
Let $a_0$ be the least positive member of the class $a\bmod m$ and
$x_k=a_0+mk$ for $k\ge0$. By 1.2(2), with $Qk$ in place of $k$,
$$
 T_q^jx_k=v_0+3^iQk,\qquad v_0=T_q^ja_0,\quad i=J_j(a_0).
$$
For invariant $B$, $x_k\in B$ exactly when $v_k=v_0+3^iQk\in B$.
The positive members of the class $v_0\bmod3^iQ$ are the $v_k$ with
$k\ge k_1$ for some integer $k_1$, so for every $K$ the counts of
$k$ with $v_k\in B$ over $0\le k<K$ and over $k_1\le k<K$ differ by
$O(1)$. Hence the relative density of $B$ in the class $a\bmod m$
equals that in the class $v_0\bmod3^iQ$, with the same uniformity.
The modulus $3^iQ$ is odd and divisible by $q$, so by 5.2 this
density is $\varpi_{O(v_0)}(B)$. By 1.1,
$v_0\equiv a_0\,2^{-j}3^i\bmod|q|$, so $O(v_0)=O(a)$. This proves (b).

## 6. Positivity

**6.1. The lower bound.** Let $y\in B$ be positive and prime to
three, and let $z$ be its odd part. Halving and invariance give
$z\in B$, and $z\le y$ is prime to six, as is $q$.
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 (1)]],
with $c=q$ and the single class modulo $2^03^0$, gives absolute
$c_1>0$ and $m_0$ such that for $\log_2(X/(z+|q|))\ge m_0$ at least
$c_1X/(z+|q|)$ integers in $(X/2,3X/4)$ have orbits reaching $z$.
All of them lie in $B$. By (b),
$d(B)\ge c_1/(z+|q|)\ge c_1/(y+|q|)$.

**6.2. No member prime to three.** Suppose $B$ has no positive
member prime to three, and let $x\in B$ be positive with odd part
$m$. Then $m\in B$, so $3\mid m$. Also $T_qm=(3m+q)/2\in B$ is prime
to three by 1.1, so it is not positive. As $3m+q\ne0$, $3m<-q$.
There are $O(1)$ such $m$, so $\#(B\cap[1,X])\ll1+\log_2X$ and
$d(B)=0$. For $q>0$ no such $m$ exists, so every invariant set
meeting the positive integers has a positive member prime to three.

**6.3. The example $q=-23$.** Let $C$ be the cycle
$-7,-22,-11,-28,-14$ and $B$ the set of nonzero integers whose
orbits reach $C$. It is invariant. Negative integers have negative
images, since $(3x-23)/2<0$ for odd $x<0$. A positive orbit stays
positive until it reaches an odd site $x$ with $3x<23$, that is
$1$, $3$, $5$ or $7$. These map to $-10$, $-7$, $-4$ and $-1$.
Direct computation gives:

- $-10$ lies on the cycle $-10,-5,-19,-40,-20$, which is disjoint
  from $C$;
- $-4\to-2\to-1$, and $-1\to-13\to-31\to-58\to-29\to-55$, where
  $-55$ lies on a cycle of length $43$ whose sites all have absolute
  value at least $41$, so it is disjoint from $C$.

An orbit that enters another cycle never reaches $C$. Hence a
positive integer lies in $B$ exactly when its orbit visits $3$. By
1.1 the integers whose orbits visit $3$ are the $3\cdot2^j$, all
positive. So $B\cap[1,\infty)=\{3\cdot2^j:\ j\ge0\}$, in agreement
with 6.2 since $3\cdot3<23$.
