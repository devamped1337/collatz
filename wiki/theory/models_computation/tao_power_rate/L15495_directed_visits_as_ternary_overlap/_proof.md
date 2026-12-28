---
name: theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_proof
desc: |
  The complete ternary value recovers each independent gap.
  A synchronized pair of shortcut inputs separates the original
  law from certain nonidentity affine images. Removing prefixes
  then gives the affine criterion and the exact directed mass.
tags: []
sources: []
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_proof

***

For [[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_index|L15495]]
we derive the two needed facts directly. The first separates
laws conditional on different prefixes. The second produces
a pair of prefixes from an ordinary integer shift.

## 1. Recovery from the complete value

Write $G_v$ for the sum of the letters of a word $v$ of
length $n$. Use
$$
 F_v(z)=\frac{M_v+3^n z}{2^{G_v}},\qquad
 p_v=3^n4^{-G_v},\qquad M_{\varnothing}=0.
$$
For $v$ obtained by appending $r$ to $v^-$,
$$
 M_v=2^r M_{v^-}+3^{n-1}.
 \tag{3}
$$
Thus each nonempty word has positive odd numerator.
At length $n\ge2$, the valuation at two of
$M_v-3^{n-1}$ gives the final gap. Repeating and using the
total for the first gap recovers the word from $n,G_v,M_v$.

Let $V_n=(g_1,\ldots,g_n)$, with $V_0$ empty. Conditional
on $V_n=v$, the variable $Z$ equals $F_v(Z')$ where the
remaining gaps give $Z'$ of law $\nu$, independent of $V_n$.
Consequently
$$
 \nu=\sum_{|v|=n}p_v(F_v)_*\nu.
 \tag{4}
$$
For known $v$ the full values $Z$ and $Z'$ determine one
another. By the chain rule for Shannon entropy,
$$
 \mathcal H(V_n\mid Z)
 =\sum_{j=0}^{n-1}\mathcal H(g_{j+1}\mid V_j,Z)
 =n\mathcal H(g_1\mid Z).
 \tag{5}
$$
The gap has finite entropy. In each summand, after fixing
$V_j$, the next gap and the value from the tail have the
original joint law of $g_1,Z$.

Knowing $Z$ and $G_n$ determines the residue of $M_{V_n}$
modulo $3^n$ since $2^{G_n}Z=M_{V_n}+3^n Z'$. Thus
$B_n=\lfloor M_{V_n}/3^n\rfloor$ together with those data
determines $V_n$. Now $\mathbb E G_n=4n/3$ and
$\mathbb E2^{g_1}=3$, so (3) and independence give
$\mathbb E(M_{V_n}/3^n)=n/3$. For a nonnegative integer
variable of mean $m>0$, comparison with the geometric law
of masses $(1+m)^{-1}(m/(1+m))^j$ bounds the entropy in nats
by $\ln(1+m)+m\ln(1+1/m)\le\ln(1+m)+1$. This follows by
nonnegativity of relative entropy. At mean zero the entropy
vanishes. Therefore
$$
 \mathcal H(V_n\mid Z)\le
 \mathcal H(G_n)+\mathcal H(B_n)=O(\ln(n+1)).
$$
By (5) each conditional entropy on the left is zero. The
conditional law of $V_n$ given $Z$ is a point mass almost
surely. The sets where the recovered word is $v$ are disjoint
and each has full measure under $(F_v)_*\nu$, since $p_v>0$.
Thus distinct words of any one length give mutually singular
conditional laws.

## 2. Synchronizing an integer translation

Suppose $\psi(z)=2^e z+b$ with $e\ge0$ and $b$ integers,
$2^e+b$ odd. We will construct words $u,v$ of equal length
such that
$$
 F_u\circ\psi=F_v.
 \tag{6}
$$
Use the shortcut $T(x)=x/2$ for even $x$ and
$T(x)=(3x+1)/2$ for odd $x$. Start it at
$2^e y$ and $2^e y+b$ with $y=2t+1$. For both starts the
first $e+1$ departure bits are fixed. After those steps the
two states are affine functions of $t$ with slopes $3^j$,
$3^{j'}$, where $j,j'$ count odd departures. Indeed, a
change by $2^m$ times an integer at any site preserves the
next $m$ bits and changes the output by that integer times
three to the odd count.

This form persists. Either state has odd slope, so it can be
assigned any low $m$ bits by restricting $t$ to one class
modulo $2^m$. After $m$ more steps, use the quotient within
the class as the new parameter. The slopes are the powers
of three for the updated counts. We can therefore make any
finite list of the choices below and still take both original
inputs positive and arbitrarily large.

Put the state of smaller count first. The pair has form
$x,3^h x+c$ with $h$ the count difference and $c$ integral.
While $h>0$, use these one-step choices.

* For odd $c$ take $x$ odd. The other input is even.
  The new difference is $h-1$ and the new offset is
  $(c-3^{h-1})/2$.
* For nonzero even $c$ take $x$ even to halve $c$.
* For $c=0$ take $x$ odd. The new offset is
  $(1-3^h)/2\ne0$.

At fixed positive $h$ these choices reach odd $c$ in
finitely many steps. Thus eventually the counts agree.

At equal counts sort by value. A zero difference finishes
the construction. An even positive difference $A$ can be
halved by choosing the smaller state even. If $A>1$ is odd,
take the smaller state $1\bmod4$ for $A\equiv1\bmod4$,
and $2\bmod4$ for $A\equiv3\bmod4$. The two states are
$1,2$ or $2,1$ modulo four, respectively. On those classes
$T^2 z$ is $(3z+1)/4$ or $(3z+2)/4$, respectively, with
one odd departure. The new differences in the two cases
are $(3A+1)/4$ and $(3A-1)/4$, both smaller than $A$.
At $A=1$ choose $4,5$ modulo eight. Both $4+8t$ and
$5+8t$ give $2+3t$ in three steps with one odd departure.

Choose a positive lift and continue from the meeting site
to an odd site by halvings if needed. Remove the first $e$
halvings from the first path. The paths from $y$ and $\psi(y)$
now end at one odd site with equal odd counts. Reverse the
successive gaps of the first to get $v$ and of the second
to get $u$. Both words have length equal to that count,
and $G_u=G_v+e$. Thus (6) holds at $y$ and the slopes are
equal, proving the identity everywhere.

For nonidentity $\psi$ we have $u\ne v$. Applying $F_u$
to $\nu$ and $\psi_*\nu$ gives the two singular laws
of Section 1 by (6). Pulling the separating sets back gives
$$
 \nu\perp\psi_*\nu\qquad(\psi\ne\mathrm{id}).
 \tag{7}
$$

## 3. Removing prefixes from the two laws

If $F_v=\phi\circ F_w$, (4) exhibits the common submeasure
$\min(p_v,p_w)(F_v)_*\nu$ of positive mass. For the converse
in (1) assume $\nu\not\perp\phi_*\nu$. Inverting $\phi$
preserves this condition and interchanges the two words
in a prefix identity. The inverse is of the allowed form,
so assume $k\ge0$.

Choose $n\ge1$ with $2^n a\in 2\mathbb Z[1/3]$. Apply (4)
to the first law at length $n+k$ and to the second at length
$n$. Some pair $(F_v)_*\nu,(\phi\circ F_w)_*\nu$ in these
mixtures is not mutually singular. Otherwise for each $v$
intersect the sets of full first and zero second measure
over all $w$, then take the union over $v$. Countability
makes this a separating set for the mixtures.

Both measures in the pair are carried on balls of radius
$3^{-n-k}$, the images of $\mathbb Z_3$ under the two
maps. These balls intersect and hence coincide. In
particular
$$
 F_v^{-1}\circ\phi\circ F_w(z)=2^e z+b,\qquad
 e=G_v+d-G_w,\qquad b\in\mathbb Z_3,
$$
where
$$
 3^{n+k}b=2^{G_v}a+3^k2^e M_w-M_v.
 \tag{8}
$$
When $e\ge0$ the right side belongs to $\mathbb Z[1/3]$.
Thus $b\in\mathbb Z[1/3]\cap\mathbb Z_3=\mathbb Z$. The
first term is even in $\mathbb Z[1/3]$ since $G_v\ge n$,
and both numerators are odd, so $2^e+b$ is odd.

When $e<0$ use the inverse relative map. Its translation
$b'=-2^{-e}b$ still belongs to $\mathbb Z_3$. Multiplying
(8) by $-2^{-e}$ gives
$$
 3^{n+k}b'=-2^{G_v-e}a-3^k M_w+2^{-e} M_v.
$$
This is an odd element of $\mathbb Z[1/3]$, so $b'$ is
an odd integer and $2^{-e}+b'$ is odd.

Mutual singularity is preserved in both directions under
invertible affine maps. The nonsingular pair therefore
rules out (7), forcing the relative map to be the identity.
This proves (1).

## 4. Cancelling the shared suffix

Translating both measures of (2) by $x$ gives $\nu$ and
$\phi_*\nu$ with $\phi(z)=x+3^k2^d(z-y)$. If the measures
are not mutually singular, take a prefix identity from (1).
The valuations at three of its slopes give $|v|=|w|+k$.
Moreover
$$
 r=F_v^{-1}(x)=F_w^{-1}(y).
$$
The inverse gap map $z\mapsto(2^g z-1)/3$ preserves
rationals with odd numerator and denominator. Starting
backwards at $x,y$ shows that $r$ and all intermediate
sites on both paths have this property.

On each forward edge $z\mapsto z'$ we have
$3z+1=2^g z'$ with $v_2(z')=0$, so $g$ is forced. Thus
the two paths from $r$ agree for their first $|w|$ gaps.
In composition order $w$ is a suffix of $v$. Writing
$v=v'w$ and cancelling $F_w$ gives $\phi=F_{v'}$ with
$|v'|=k$ and $F_{v'}(y)=x$. The remaining path starts at
an odd integer, so each edge is its actual odd return.
Consequently $S^k y=x$ and comparing slopes gives
$d=-H_k(y)$.

Conversely those two equalities give $F_{v'}=\phi$ by
reversing the $k$ actual gaps, since value at $y$ and slope
agree. In (4) at length $k$ the summand for $v'$ is
$3^k4^{-H_k(y)}\phi_*\nu$. Every other summand is singular
to $\phi_*\nu$ by Section 1, hence so is their sum.
Translating back proves the decomposition. Its coefficient
$c=p_{v'}$ is at most one. Thus $c\rho$ lies below both
measures, and any measure below both vanishes on a set
carrying the singular remainder and is bounded by $c\rho$
off that set. This proves (2), including the empty word.
