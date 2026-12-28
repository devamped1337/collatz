---
name: theory/g2_divergence/L16065_rational_followers_from_block_collisions/_proof
desc: |
  Map each collision to a pair of integers. A determinant forces
  one line, and counting fibers of a map on the digit box gives
  a lower bound for the offset of its lattice generator.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16065_rational_followers_from_block_collisions/_proof

***

Use the notation of
[[theory/g2_divergence/L16065_rational_followers_from_block_collisions/_index|the collision and follower statements]].
Only the final translation to power distances uses another
claim, [[theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/_index|the exact radius equivalence of L16064]].

## 1. From a collision to two integers

For a pair $(q,a)$ initially allowed to be real, write
$$
 Z_i=\frac{9^i a-q C_i}{8^i},\qquad Y_j=Z_{j+k}-Z_j
 \quad(0\le i\le L,\ 0\le j<k).
$$
Iteration gives $8Z_{i+1}=9Z_i-qw_i$. With integral endpoints
and integral $q$, each $Z_i$ has denominator dividing both a
power of eight by forward iteration and a power of nine by
backward iteration. Thus the integral pairs giving entirely
integral paths are precisely
$$
 \Gamma=\{(q,a)\in\mathbb Z^2:a\equiv q u\bmod 8^L\},
 \qquad u\equiv9^{-L}C_L\bmod 8^L .
 \tag{1}
$$
In particular every determinant of two such pairs is divisible
by $8^L$.

There is always a collision. For nonzero $b$ in the difference
box, let $j$ be its first nonzero index. After division by $9^j$,
$J(b)$ becomes $b_j8^{k-1-j}$ modulo 9, which is nonzero.
So $J$ is injective on $\{0,\ldots,8\}^k$. Mapping these $9^k$
vectors to their dot products with $A$ modulo $D<9^k$ gives
two distinct vectors with the same residue. Subtract them.

For any collision let $m=b\cdot A/D\in\mathbb Z$ and put
$$
 N(b)=\sum_{j<k} b_j 8^{k-1-j} C_j+8^{k-1}m .
$$
The block identity $8^kY_j=DZ_j-qA_j$, obtained by iterating
$k$ steps from $j$, gives
$$
 8^L b\cdot Y=D\big(aJ(b)-qN(b)\big).
 \tag{2}
$$
Indeed multiply the block identity by $8^{k-1}b_j$, sum, and
insert $Z_j$. At $(q,a)=(1,u)$ the left side is divisible by
$8^L$. Since $D$ is odd, (1) gives $(J(b),N(b))\in\Gamma$.

Write $\sigma_i=C(w_i\cdots w_{L-1})/9^{L-i}$, including
$\sigma_L=0$. Then $8\sigma_{i+1}=9\sigma_i-w_i$,
$0\le\sigma_i<1$ by the geometric sum, and $\sigma_0=\sigma$.
Thus
$$
 Z_i=\lambda^i(a-q\sigma)+q\sigma_i.
 \tag{3}
$$
At $(q,a)=(1,\sigma)$, (2) gives
$$
 N(b)=\sigma J(b)-\kappa S(b),\qquad
 S(b)=\sum_{j<k}b_j(\sigma_{j+k}-\sigma_j),\qquad |S(b)|<H(b).
 \tag{4}
$$

## 2. One line

Suppose $16k|J(b)|<D$ and $16k|J(b')|<D$ for two collisions.
By (4) and $H\le8k$ the absolute determinant of their pairs is
at most
$$
 8k\kappa\big(|J(b)|+|J(b')|\big)<\kappa D=8^L.
$$
It is zero by (1). If the set of such pairs is nonempty, they
lie on a single line through the origin with nonzero first
coordinate away from zero. Take $(q,a)$ on that line in
$\Gamma$ with least positive first coordinate. Division with
remainder on first coordinates shows every lattice point on
the line is an integral multiple of $(q,a)$. In particular
$q\mid J(b)$ for each such collision. By (2) and (4),
$$
 b\cdot Y(q,a)=0,\qquad
 |J(b)|\,|a/q-\sigma|<\kappa H(b).
 \tag{5}
$$
No cancellation of a common factor at the entrance has been made.

Now suppose $k\ge6$ and $F(w)$ fails. Then every collision has
$|J|<9H\le72k$. We have $D\ge1152k^2$ since at $k=6$ the two
sides are $269297$ and $41472$, and increasing $k$ by one multiplies
$D$ by more than nine and $k^2$ by less than four. Therefore **all** collisions satisfy
the small determinant condition. Since one exists,
$1\le q<72k$. From (5) and $q\le |J|$ we get
$\Xi=|a-q\sigma|<8k\kappa$.

## 3. Lower bound by counting

Keep this pair and let $g=\gcd(q,D)$. On $\{0,\ldots,8\}^k$
consider the map
$$
 c\longmapsto (c\cdot Y,\ c\cdot A\bmod D).
$$
The integral first coordinate has range of length at most
$8\sum_j|Y_j|$. For each fixed first coordinate there are at
most $g$ possible second coordinates, because
$q(c\cdot A)\equiv-8^k(c\cdot Y)\bmod D$.

Distinct points in one fiber differ by a collision $b$. Thus
their $J$ values are distinct and congruent modulo $q$. In a
fiber of size $s$ the extreme values differ by at least $q(s-1)$.
The same difference is less than $72k$ by failure of $F(w)$,
also trivially when $s=1$. Consequently
$$
 9^k < \left(8\sum_j|Y_j|+1\right)g\left(\frac{72k}{q}+1\right)
 < \left(8\sum_j|Y_j|+1\right)\frac{144kg}{q}.
$$
On the other hand, (3) and $\sum_{j<k}\lambda^j=8(\lambda^k-1)$
give
$$
 \sum_j|Y_j|
 <8(\lambda^k-1)^2\Xi+qk.
$$
Combining the two inequalities proves
$$
 64(\lambda^k-1)^2\Xi+8qk+1>\frac{9^k q}{144kg}.
$$
Since $q/g\ge1$, the stated window follows. The upper endpoint
equals $k(64/9)^k/(1-(8/9)^k)$. For fixed $q$, the lower
endpoint $\ell_k(q)$ is asymptotic to $(64/9)^k/(9216k)$
by dividing its formula by $\lambda^{2k}$ in numerator and
denominator.

An equivalent test uses the last numerator $y=Z_L$. By (1)
the possible $y$ are exactly the integers with
$y\equiv-q8^{-L}C_L\bmod 9^L$, since then
$a=(8^L y+q C_L)/9^L$ is integral. Equation (3) gives
$\Xi=\lambda^{-L}|y|$.

## 4. Two comparisons

**Exterior height.** For $k\ge10$, $\ell_k(72k)>216k$.
Indeed, using $(\lambda^k-1)^2<\lambda^{2k}$, it suffices that
$$
 (64/9)^k>144k(576k^2+1+13824k).
$$
At $k=10$ the left side exceeds $330654658$ and the right is
$282011040$. The right side grows by a factor at most
$(11/10)^3<64/9$. Since $\ell_k(q)$ decreases in $q$, a pair
in the window then has $|a/q-\sigma|>3$. As $0\le\sigma<1$,
this places $a/q$ outside $[-2,1]$. Its height is below
$8k\kappa+72k$ by the upper bounds on $\Xi$ and $q$.

**Narrow interval.** Suppose $qL_k<a<U_k$. Write
$p_j=A_j/D\in[0,1]$ by the geometric sum. For a collision use
$m=b\cdot A/D$ and $G_i=\sum_{j<k} b_j Z_{i+j}$ at $i=0,k$.
Then
$$
 8^k(G_k-qm)=9^k(G_0-qm).
$$
Both differences are integers, hence $8^k\mid G_0-qm$.
Since $a>q$ and the digits are binary, $q<Z_j\le\lambda^j a$
by induction. Thus
$$
 |G_0-qm|\le\sum_{j<k}|b_j|\,|Z_j-qp_j|
 \le64a(\lambda^k-1)<8^k
$$
by $a<U_k$. Consequently $G_0=G_k=qm$. Apply (3) to $G_k$
and divide by $q$ to get
$$
 \frac{\lambda^k(a/q-\sigma)J(b)}{8^{k-1}}
 =\sum_{j<k}b_j(p_j-\sigma_{j+k}).
$$
The right side has absolute value at most $H(b)$. Since
$a/q-\sigma>(64/9)^k/72$, this gives $|J(b)|<9H(b)$
for every collision. This proves failure of $F(w)$.

## 5. Two distinctions

At $k=6$ take $w=11111111010$ and $b=(1,7,-7,0,0,0)$.
The first three blocks are all ones, giving $m=1$. Substitution
gives $J=N=512$ and $16k|J|<D$. The pair $(512,512)$ stays at
numerator 512 for the first eight steps, then has numerators
$576,584,657$. Thus no proper divisor of 512 can be its multiplier
on the same line, since the final numerator would have to be scaled
by the same factor. This is the generator, yet the reduced entrance
$(1,1)$ fails to follow the final three digits.

For the converse to the window test take $k=8$, $w=(01)^7 0$
and $(q,a)=(493,232)=29(17,8)$. The numerators alternate
$232,261$, ending at 261. Thus $\Xi=261(8/9)^{15}$.
Substitution gives
$\ell_8(493)<38<44<\Xi<45<64\kappa$, and $493<576$.
Nevertheless $A_0=A_2$ makes $b=(1,0,-1,0,0,0,0,0)$ a
collision with $|J|=17\cdot8^5>9H$. Hence a pair in the
window alone does not imply failure.

## 6. Fixed block languages

Fix $j\ge0$ and suppose an integer sequence starting above 1
follows a word in $\mathcal B_j$. It grows without bound since
$M_{n+1}-1\ge\lambda(M_n-1)$ and satisfies $M_{n+1}\le\lambda M_n$.
For sufficiently large $k$ it starts below $L_k$. At the first
$n$ with $M_n>L_k$ we have $M_n\le\lambda L_k<U_k$, since
$$
 U_k-\lambda L_k=
 \frac{(512/81)^k}{64(1-(8/9)^k)}-\frac98>0
$$
for large $k$. The length-$L$ factor beginning here violates
$F$ by Section 4 at $q=1$. Thus $F$ on all the indicated
factors for unbounded $k$ excludes the integer follower.

If instead the window is empty on all such factors for
unbounded $k$, fix any odd $d\ge1$ and suppose a follower
with $M_n\in d^{-1}\mathbb Z$, $M_0>1$, exists.
Use $B=(64/9)^k$, and take the first $n$ with $dM_n>2B$.
For sufficiently large $k$ this is a positive index, and
$dM_n\le2\lambda B$ by the same growth bounds. For the
corresponding factor, $(q,a)=(d,dM_n)$ is a follower with
$q<72k$. Section 3 gives, for all sufficiently large $k$,
$$
 \ell_k(d)<B<2B-d<\Xi\le2\lambda B<8k\kappa .
$$
This contradicts emptiness even along an unbounded subsequence.
Finally, by [[theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/_index|L16064, the equivalence for integer followers]],
integer exclusion gives the strict power exceedance at $R_j$.
