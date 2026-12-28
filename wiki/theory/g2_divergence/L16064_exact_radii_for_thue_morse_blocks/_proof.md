---
name: theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/_proof
desc: |
  Pair the geometric series at even shifts and bound the odd shifts
  directly. Two forbidden patterns force a pairing in the converse.
  Integer rounding relates the resulting block condition to powers
  of 9/8. The two periodic starts have explicit reduced denominators.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/_proof

***

Use the notation of
[[theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/_index|the radius and block statements]].
All steps below follow from the geometric series, the substitution,
and the indicated integer recurrences.

## 1. The maximum over all shifts

Complementation replaces $Z_r$ by $1-Z_r$. Consequently it suffices
to minimize $Z_r$ over tails starting with 1. Pairing consecutive
digits gives
$$
 Z_r(\mu v)=\frac{r}{1+r}+\frac{1-r}{1+r}Z_{r^2}(v).
 \tag{1}
$$
In particular the right side is strictly increasing in $Z_{r^2}(v)$.

Let $V_k=\mu^k(1\,0^\infty)=B_k A_k^\infty$.
Every shift $u$ of an element of $\mathcal B_k$ starting with 1
satisfies $Z_r(u)\ge Z_r(V_k)$. For $k=0$ this is the bound
$Z_r(u)\ge1-r$. Induct simultaneously for all $0<r<1$.
At an even shift we have $u=\mu v$, where $v$ starts with 1
and is a shift of an element of $\mathcal B_{k-1}$. Use (1)
and induction at $r^2$. At an odd shift we have $u=1\,\mu v$
for some $v$, so
$$
 Z_r(u)\ge1-r+\frac{r^2}{1+r}
 =\frac1{1+r}\ge Z_r(V_k),
$$
where the last inequality is (1) with $Z_{r^2}\le1$.

Thus the worst deviation is $1-Z_r(V_k)$, attained at zero
on $V_k$ and its complement. Iterating (1) in centered form gives,
with $q=r^{2^k}$,
$$
 2Z_r(V_k)-1=(1-2q)\prod_{h<k}
             \frac{1-r^{2^h}}{1+r^{2^h}} .
$$
The denominator product is $(1-q)/(1-r)$. This gives $\rho_k(r)$
as stated. Directly,
$\rho_0(q)-\rho_1(q)=q^3/(1+q)>0$. Applying the $k$ increasing
affine maps (1) to the corresponding two values of $Z_q$ proves
strict decrease from level $k$ to $k+1$.
The product $P(r)$ is positive since $\sum_{h\ge0}r^{2^h}<\infty$.
Taking the limit gives $\rho_\infty(r)$.

The Thue–Morse word $t$ beginning with 0 lies in all
$\mathcal B_k$, since $\mu t=t$. The complements of $V_k$
start with the $2^k$-letter prefix of $t$, so their series differ
from $Z_r(t)$ by at most $r^{2^k}$. Thus the deviation at zero on
$t$ attains the limiting bound.

## 2. The converse at the same radius

Suppose $k\ge1$ and every shift has deviation at most
$\rho_k(r)\le\rho_1(r)=r-r^3/(1+r)$. Abbreviate the latter
by $\rho$. A shift beginning with 0 has $Z_r\le\rho$, and a shift
beginning with 1 has $Z_r\ge1-\rho$. We have
$$
 \rho<\frac{1}{1+r}
 \quad\text{since}\quad
 1-r-r^2+r^3=(1-r)(1-r^2)>0 .
 \tag{2}
$$
This argument allows $\rho$ to exceed $1/2$.

The factor $0111$ is impossible. For a tail $0111v$ put $z=Z_r(v)$.
The initial 0 and the last 1 give
$$
 r-r^4+r^4z\le\rho,\qquad 1-r+rz\ge1-\rho ,
$$
forcing $z\le1-1/(r(1+r))$ and $z\ge r^2/(1+r)$, incompatible
by (2). Complementation excludes $1000$.

Also $100(10)^j100$ is impossible for every integer $j\ge0$.
A tail starting this way agrees for $2j+5$ letters with
$V_1=100(10)^\infty$. The remaining tail starts with 0, giving
$Z_r\le\rho$, whereas the reference tail is $(10)^\infty$ with
$Z_r=1/(1+r)$. By (2) the whole tail would then have
$Z_r<Z_r(V_1)=1-\rho$. Its complement is excluded as well.

Under these exclusions, if the word is not eventually periodic, every run after
the first has length one or two, and infinitely many have
length two. Otherwise an alternating tail would remain. Between
successive length-two runs after the first run there cannot be
an odd number $2j+1$ of singleton runs. That would give the
second forbidden pattern or its complement, including the letter
just before the first of the two double runs. Hence the starting
indices of these double runs all have the same parity. Starting
one place after the first such index and grouping into pairs
gives only $01$ and $10$, i.e. a suffix $\mu v$.

The word $v$ is not eventually periodic, since otherwise $\mu v$
would be. At even positions of this suffix, (1) and
$V_k=\mu V_{k-1}$ transfer the threshold $1-\rho_k(r)$ for
first letter 1 to $1-\rho_{k-1}(r^2)$ for $v$. Complementation
does the same for first letter 0. Induction from the unrestricted
level zero now gives a suffix of $v$ in $\mathcal B_{k-1}$,
hence one of the original word in $\mathcal B_k$.

## 3. Followers and shortcut blocks

Set $r=8/9$, $\lambda=9/8$. On a fixed lattice $d^{-1}\mathbb Z$
with $d$ positive and odd, a follower of $w$ has
$8M_{n+1}=9M_n-w_n$. If $M_0>1$, then
$M_{n+1}-M_n=(M_n-w_n)/8>0$ inductively.
If a tail of $w$ had period $p\ge1$, starting at $i$, then
$$
 d(M_{i+j+p}-M_{i+j})=\lambda^j d(M_{i+p}-M_i)
$$
would be integral for every $j\ge0$. The positive integer on
the right at $j=0$ would be divisible by arbitrarily large
powers of eight. Thus the word is not eventually periodic.

By Section 2 any such follower of radius at most $R_k$ has a
later or equal start in the same lattice, still above 1, that
follows a word of $\mathcal B_k$. Section 1 proves the converse
existence statement. Since $R_k$ decreases strictly to $R_\infty$,
exclusion at some $s>R_\infty$ implies exclusion at some $R_k$.
The reverse follows by taking $s=R_k$.

For integers, integrality of the next state says precisely
$M_n\bmod8=w_n$, since $9\equiv1\bmod8$. Thus $M_{n+1}$ equals
$M_n+\lfloor M_n/8\rfloor$. For $x=2M-7$, the condition $M\equiv0$
or $1\bmod8$ gives $x\equiv9$ or $11\bmod16$, respectively.
The shortcut steps have the following complete cases when the
next block must also start odd.

| First three parities | Fourth parity | $x\bmod16$ | $T^3(x)$ |
| --- | --- | ---: | --- |
| $101$ | $1$ | $9$ | $(9x+7)/8$ |
| $110$ | $1$ | $11$ | $(9x+5)/8$ |

Indeed composing the three branches gives the last column, and
requiring an odd result gives the indicated unique class modulo
16. Substitution checks all the intermediate parities in each
class. In either case $T^3(x)=2M'-7$ for the corresponding
digit step. A binary integer follower above 1 starts at least
at 8 by the residue test. A positive shortcut start with either
block is odd and gives $M=(x+7)/2>1$. This proves the dictionary
for arbitrary infinite concatenations.

## 4. Nearest integers at the same threshold

For $z_n=Z_{8/9}(\sigma^n w)$ we have $8z_{n+1}=9z_n-w_n$.
For an integer follower, put $\xi=(M_0-z_0)/8>0$. Then
$$
 \xi\lambda^n=\frac{M_n-w_n}{8}+\frac{w_n-z_n}{8}.
 \tag{3}
$$
The first term is integral and the second has absolute value
at most $R_0=1/9$. Thus the absolute errors in (3) are the
distances to the nearest integer.

Conversely let $\xi\ne0$ give distances at most $s\le1/9$.
Take its absolute value and write $\xi\lambda^n=H_n+e_n$ with
$H_n$ the unique nearest integer. Then
$$
 a_n=8H_{n+1}-9H_n=9e_n-8e_{n+1}
$$
is integral of absolute value at most $17/9<2$. If $a_n=1$ then
$e_n>0$ and $e_{n+1}\le0$, and the signs reverse for $a_n=-1$.
At a zero $a_n$, the error is multiplied by $\lambda$. Thus
successive nonzero $a_n$ alternate in sign. At least one occurs,
since otherwise integrality of $H_n=\lambda^nH_0$ forces all
$H_n=0$, contradicting unbounded growth.

Choose $w_0=1$ if the first nonzero $a_n$ is positive and
$w_0=0$ otherwise, and set $w_{n+1}=w_n-a_n$. Alternation
keeps all digits binary. Then $M_n=8H_n+w_n$ satisfies the
follower recurrence. It is nonnegative and unbounded, so
$M_0>1$ since 0 and 1 are fixed. Finally $w_n-8e_n$ is a
bounded solution of $8z_{n+1}=9z_n-w_n$. Such a solution is
unique, since any difference is multiplied by $\lambda>1$.
Hence $z_n=w_n-8e_n$ and the follower has radius at most $s$.

## 5. The two periodic points

For any binary block $X$ of length $m$, iteration gives
$8^m N'=9^m N-c_X$. Conversely, if both endpoints are integers,
every intermediate state is integral. Its denominator divides a
power of eight by forward iteration and a power of nine by
backward iteration. So each step has the specified residue.
The affine step for $X$ fixes $x_X=c_X/(9^m-8^m)$.

For $k\ge1$ put $h=m/2$, $U=A_{k-1}$, $V=B_{k-1}$.
Complementation gives $c_U+c_V=9^h-8^h$. Since $A_k=UV$
and $B_k=VU$,
$$
 c_{A_k}=9^h c_U+8^h c_V=(9^h-8^h)(c_U+8^h)
$$
and likewise for $B_k$ with $U,V$ interchanged. Also
$c_{B_k}-c_{A_k}=(9^h-8^h)(c_V-c_U)$.
Iterating down to $c_1-c_0=1$ for the one-letter blocks gives
the stated formula for $\delta_k$ after canceling $9^h-8^h$.

Every prime in its numerator divides $9^h-8^h$, since each
exponent in the product divides $h$. No such prime divides
$9^h+8^h$, since the two numbers are odd and coprime. Thus
$\delta_k$ has full denominator $9^h+8^h$. So do both fixed
points, since $x_{A_k}+x_{B_k}=1$ and their difference has
this denominator. Finally conjugate the affine step by
$y=(N-x_{A_k})/\delta_k$ to get the displayed recurrence,
retaining the image of the integer lattice at every block.
