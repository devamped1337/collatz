---
name: theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/_proof
desc: |
  Synchronize all short inverse paths and their shifts.
  Remove long arrivals and shallow odd histories. Compare
  the three residue weights before truncating.
tags: []
sources: []
created: 2026-12-25T05:53:09Z
updated: 2026-12-25T05:53:09Z
---

# theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/_index|L15311]].
We use L13804 (2) for coalescence and L13814 (1) twice for
strict arrivals. Let $\eta$ be the constant in the latter.
Fix $0<\rho<\min(\eta,1/4)$ and put $l=\lfloor\rho k\rfloor$.
Take $\delta$ sufficiently small in terms of these absolute
constants and the bound in L13804. In particular $G<k/10$ and $G\le\eta k$.

## One family for all visitors

Write $y=a+2\cdot3^G v$ with $a$ a least positive odd
representative modulo $2\cdot3^G$ satisfying $a\equiv-1\bmod3^n$.
Fix the class. For each possible inverse word of length
$g\le G$ from $y$ to an odd source $x$, put $i=J_g(x)$.
Include the empty word. Then
$$
 x=\frac{2^g y-C}{3^i}=x_0+2^{g+1}3^{G-i}v .
$$
Here $0\le C\le3^g-2^g$, by maximizing the additive numerator
at the all-odd word. Every partial inverse has this form.
The class decides integrality and parity throughout, since
changing $v$ adds even integers at each step. All partial
inverses are positive on the octave and exceed $2^G$ since
$(X-3^G)/3^G>2^G$.

For $|h|\le2^G$ the first $g+1$ parities of $x+h$ are fixed
by the class. Writing $j=J_{g+1}(x+h)$ gives
$$
 T^{g+1}(x+h)=3^b v+c,\qquad b=G-i+j .
$$
Indeed a shift by $2^m z$ preserves the first $m$ parities
and shifts the final site by $3^{J_m}z$, by induction.
Here $0\le b\le2G+1$ and $c=T^{g+1}(x_0+h)$ using the
same formula on signed integers. Thus $|c|\le 2^{6G+5}$,
since $|x_0|\le 2^{G+1}3^G+3^G$ and $|Tz|\le2|z|$.
The reference from $g=h=0$ is $Ty$, with count $G+1$.

Apply L13804 (2) with $u=6G+5$ and length $l$. We have
$u\le c_0 l$ for its constant $c_0$ by taking $\delta$
small enough. A fraction at least $\exp(-O(1+G^2/k))$ of
$v\bmod 2^l$ gives simultaneous equality of sites and
adjusted counts, where each track starts with count $b$.
The result applies on every positive lift of the tracks
since equal adjusted counts give equal slopes on the unread
quotient. Equality persists to $p-1\ge l$ steps after the
restart. For each path separately the count identity reads
$$
 G-i+J_{g+p}(x+h)=G+J_p(y).
$$

Each retained residue gives one odd class modulo $2^{l+1}3^G$.
Apply L13814 (1) at target one with parameters $l,G$.
Subtracting its counts through $X$ from those through $2X$
gives $\gg X/(2^l3^G)$ strict arrivals per class, uniformly.
Both endpoints are even. Strictness gives $2^{H(y)/128}<y$.
The common state $T^p y\ge X/2^p>2$ reaches one and cannot
be periodic. No path could have reached one before that state.
This proves (1).

The $3^{G-n}$ choices of $a$ give disjoint classes. Hence
there are at least
$$
 \frac X{3^n}\exp(-O(1+G^2/k))\ge\frac X{3^n}2^{-n/10}
$$
candidates for all sufficiently large $k$. The constants are
independent of $\delta$ and $G^2/k\le10^6\delta n$.

## Long arrivals

Any start visits at most $1+128(k+1)$ candidates since after
visiting the first it reaches one within $128(k+1)$ steps.
Remove targets visited from any positive integer
at most $R$, losing $O(kR)$ targets. Every site on the way
to a remaining target exceeds $R$.

Remove also those targets for which odd visitors arriving after
$G$ weigh more than $2^{-n/4}X^{-s}$. To bound the total of
these late weights, sources above $U=X2^{16n}$ contribute
$O(kU^{1-s})$ by the same multiplicity bound. For the others
$T^G x>R$ forces $J_G(x)>3G/5$, since otherwise
$$
 T^G x\le 3^{3G/5}(2^{-G}U+1)<R .
$$
For the first bound each odd departure at date $j<G$ adds
at most $2^{j-G}3^{J_G(x)}$ to the final site.
For the second use $\log_2 3<1.6$ and $G<k/10$.
The first $G$ parities are uniform over all starts through $U$.
Indeed each extra input bit flips the next parity by the shift
identity, and $2^G$ divides $U$. Taking the mean of
$(3/2)^{J_G}$ bounds the exceptional proportion by
$$
 (5/4)^G(3/2)^{-3G/5}=(3125/3456)^{200n}<2^{-28n}.
$$
The additional weight is $O(kU2^{-28n}R^{-s})$.

Dividing by the threshold and including the first removal,
the lost count is
$$
 O\left(kX\left(2^{-2n}
 +2^{-(16/7-1/4)n}+2^{-(12-2s-1/4)n}\right)\right).
$$
All three exponents exceed $\log_2 3+1/10$, so at least
$X/4^n$ targets remain.

## Truncation

Fix one such $y$. Let $E$ be all its positive odd visitors.
Visits are unique since $y>2$ reaches one. The positive odd
source $2^n(y+1)/3^n-1$ takes $n$ odd steps in succession
to $y$, so
$$
 W(E)\ge (3/2)^{ns}w(y).
$$
Every odd parent $x$ of $z\in E$ also belongs to $E$.
For $Sx=z$ write $2^a z=3x+1$. Then
$$
 w(x)(1+1/(3x))^{-s}=(3/2^a)^s w(z).
$$
Summing the coefficients over allowed $a\ge1$ gives zero
for $z=0\bmod3$, and respectively
$$
 3^s/(4^s-1)<P=0.90551,\qquad 6^s/(4^s-1)<Q=1.99953
$$
for residues one and two by the even and odd progressions.
The bounds follow from $10^6(3^s,4^s,6^s)$ having floors
$(3509792,4876054,7750250)$ by seventh powers.
Since $x>R$, the parent weights sum to less than $2w(z)$
for large $k$.

Thus visitors within $\lfloor n/2\rfloor$ odd returns weigh
$O(2^{n/2}w(y))$. Together with the late weight bound,
$$
 W(E\setminus A)/W(E)=O(2^{-0.16n}),
$$
since $s\log_2(3/2)>0.66$. The set $A$ is nonempty and
$x\le2^g y$ makes it finite. Membership in $E$ changes under
$S$ only at $y$. Applying the triangle inequality at both ends
of each edge and using the parent bound gives
$$
 B(A)\le w(y)+3W(E\setminus A)\le 2^{-n/10}W(A)
$$
eventually.

## Weight and delay of disagreements

Put $Z_j=W(\{x\in E:x\equiv j\bmod3\})$. The parent identity
sums over $E\setminus\{y\}$ on the left. Thus for all large $k$
$$
 L W(E)\le P Z_1+Q Z_2,\qquad L=0.99996,
$$
since $(1-s/(3R))(1-w(y)/W(E))\to1$. For $x\in E$
divisible by three we have $x\ne y$, so $S(4x+1)=Sx\in E$.
The injection $x\mapsto4x+1$ gives $Z_1\ge rZ_0$ with $r=0.205$
since $(4+1/R)^{-s}>r$ eventually. Write $\Delta=Z_2-Z_0$.
Then
$$
 (Q-L)\Delta\ge (2L-Q)Z_0+(L-P)Z_1.
$$
For $c=0.00881$ multiply the right side by $1-c$ and subtract
$c(Q-L)(2Z_0+Z_1)$. The coefficient of $Z_1$ is positive,
and at $Z_1=rZ_0$ the difference is $160535879 Z_0/10^{12}$.
Hence $\Delta\ge cW(E)$. Pair each $x\equiv5\bmod6$ in $E$
with $x-2$ whenever the latter is also in $E$. Its partner
weighs more, so $W(D(E))\ge\Delta$. Since $A\subset E$,
$$
 W(D(A))\ge W(D(E))-W(E\setminus A)>0.0088 W(A)
$$
for large $k$.

For $x\in D(A)$ the start $x-2$ reaches one at date
$g+H(y)$ by (1). Any visit to $y$ would therefore be at
date $g$. The equal counts at $g+p$ would then give equal
counts at $g$ by subtracting $J_p(y)$, forcing $x-2\in A$.
A visit to any earlier site would also lead to $y$.

## One target for every odd class

Keep the same $y$ and let $\eta$ be the constant of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]].
Set $\lambda=\min(\eta,1/4)$ and $d=\lfloor\lambda n\rfloor$.
In each odd class modulo $6^d$ apply that estimate at target
$y$ with binary parameter $d-1$ and ternary parameter $d$.
Both parameters lie in $[0,6\eta n]$ for large $n$. Subtract
the counts through $2^{6n}y$ from those through $2^{6n+1}y$.
This gives
$$
     \frac{2^{6n}}{2^{d-1}3^d}\bigl(b_y+o(1)\bigr)
                   \gg \frac{2^{6n}}{6^d}
$$
strict arrivals $x$ in each class, uniformly since $3\nmid y$
and $b_y\asymp1$. The first visit time $g$ satisfies
$2^{g/128}y<x\le2^{6n+1}y$, so $g<128(6n+1)<900n$.

Discard centers with $i=J_g(x)\le\lfloor n/2\rfloor$.
Indeed $y\le3^i(2^{-g}x+1)$ by summing the affine offsets.
Since $3^{n/2}=o(y)$, such centers have
$2^g\le2^{6n+2}3^{n/2}<2^{7n}$ for large $n$. At fixed
$g$ each parity word gives at most one start ending at $y$.
The number of words to discard is at most
$$
 \sum_{j\le n/2}\binom gj
 \le 8^{n/2}(9/8)^g < 2^{3n},
$$
using $9^{14}<8^{15}$. Thus even the loss summed over all
dates and classes is $O(n2^{3n})=o(2^{6n}/6^d)$.
The remaining centers belong to $A$.
Keep a most frequent pair $(g,J_g(x))$ separately in each
class. There are $O(n^2)$ choices.

For a retained center $x$ consider even the enlarged range
$x_u=x+u2^{900n}3^d$, $|u|\le2^{70n+1}$. All these starts
are positive and in the same class. Indeed $d\le n/4$ gives
$2^{970n+1}3^d\le2^G<X$. By (1) they all reach $T^p y$
at $g+p$ with count $J_g(x)+J_p(y)$, the same for the
whole class. This site exceeds two since $T^p y\ge X/2^p$.
It reaches one, so it cannot be periodic.

For $0\le t\le900n$ the sites
$$
          T^t x_u=T^t x+u2^{900n-t}3^{d+J_t(x)}
$$
are distinct as $u$ varies, by parity lifting. If
$T^t x_u=T^{t'}x_v$ with $u\ne v$ and $t'\ge0$, we therefore
have $t'\ne t$. Continue from the smaller date to $g+p$,
which is later than $900n$. The common site at $g+p$ would
recur $|t-t'|$ steps later, a contradiction. Taking $u=0$
and $t=g$ shows that only the center visits $y$.

Finally, if two families in the stated range intersect, the
difference of their centers is $u2^{900n}3^d$ with
$0<|u|\le2^{70n+1}$. The enlarged range would then contain
a second visitor to $y$. This proves disjointness.
