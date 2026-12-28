---
name: theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/_proof
desc: |
  Cut in the middle of a long interval without exceptions.
  On a translated torus the ternary exponents then prohibit
  distinct powers of the conductor character in any one class.
  Divisibility would give equality of the two sums before reduction.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/_proof

***

Use the [[theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/_index|lag, conductor and denominator of L15573]].
The proof uses Levin's outside-place estimate in Section 3 and
the two-sided power separation of L328 in Section 5. All logs
are binary. The translate argument follows the method of
[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_proof|L15356, Sections 3 to 5]].
Here the choice of the cut rules out a common factor directly.

## 1. A signed sum at any cut

Put $A_0=0$, $A_{t+1}=A_t+e_t$ and $A_{t+k}=A_t+\ell$.
Write $D=2^\ell-3^k$, $d=|D|$ and
$$
 C=\sum_{t=0}^{k-1}2^{A_t}3^{k-1-t}.
$$
Iteration gives $x_0=C/D$. At the next cut the numerator $C'$
satisfies $2^{e_0}C'=3C+D$. Since $d$ is prime to six,
$\gcd(d,C)$ and $q=d/\gcd(d,C)$ are independent of the cut.
All numerators at these cuts are odd, for only the first term
is odd. The labels have the sign of $D$.

For $1\le h<k$ set $I=\{0\le t<k:A_{t+h}-A_t\ne b\}$. At
any cut,
$$
 G=\sum_{t\in I}(2^{A_t+b}-2^{A_{t+h}})3^{k-1-t}
   \equiv(2^b-3^h)C\pmod d .                                  \tag{1}
$$
Indeed one can sum over all dates. In the second sum replace
$t+h$ by its residue modulo $k$, using $2^\ell\equiv3^k$
on each wrap. We use $1\le b<\ell$, automatic as soon as
$k>|I|$ because some sum of $h$ gaps equals $b$. Thus
$$
 \frac{d}{\gcd(d,G)}=\frac{q}{\gcd(q,2^b-3^h)}=Q.             \tag{2}
$$

Crucially, $G\ne0$ **as an integer at every cut**. If the two
full sums in (1) were equal, their least binary exponents would
agree by taking the valuation at two. The two exponent lists
$A_t+b$ and $A_{t+h}$ are strictly increasing and the corresponding
odd coefficients agree. Delete the equal first terms and repeat.
This would give $A_{t+h}-A_t=b$ for every $t$, so $kb=h\ell$.
Coprimality and $0<h<k$ exclude this. In particular $I\ne\varnothing$.

## 2. Choice of cut and unit coordinates

Suppose some $\delta>0$ and fixed $T$ allow
$\log\gcd(d,G)\ge\delta\ell$ with $|I|\le T$ along a sequence
with $k$ strictly increasing. Keep a subsequence with $|I|=j$
constant. A cyclic distance between successive members of $I$
is at least $k/j$, counting distance $k$ for a singleton.
Rotate to put the cut in the middle of that gap. By (2) this
keeps the large gcd, and now
$$
 \min_{t\in I}\min(t,k-1-t)\longrightarrow\infty .            \tag{3}
$$

Let $U=2^\ell3^{-k}$ and take $2j$ further coordinates $V_i$,
the unsigned terms of (1) in date order, positive sign first
at each date. Thus $G=\sum_i \sigma_i V_i$ with fixed signs
$\sigma_i$, and both terms at date $t$ have
$v_3(V_i)=k-1-t$. All coordinates are rational units outside
$\Sigma=\{\infty,2,3\}$, of logarithmic height $O(\ell)$ since
$A_{t+h}<2\ell$. For $f=U-1=D/3^k$ the sum of the smaller
valuations of $f,G$ at rational primes greater than three,
weighted by the logs of the primes, is exactly $\log\gcd(d,G)$.

## 3. The outside-place input and a minimal translate

We use [[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin (2019), Theorem 3.2, gcd outside a finite set of places]]
over $\mathbb Q$. For fixed coprime polynomials $F,H$ over
$\mathbb Q$ with coefficients in $\mathbb Z[1/6]$, for each
$\varepsilon>0$ and tuples $z$ of rational $\Sigma$-units,
$$
 \sum_{p>3\ {\rm prime}}\min(v_p(F(z)),v_p(H(z)))\log p
   <\varepsilon\max_i {\rm ht}(z_i)
$$
outside a finite union of translates of proper algebraic
subgroups of the coordinate torus. Here $v_p(0)=+\infty$ and
$\operatorname{ht}(a/b)=\log\max(|a|,|b|)$ in lowest terms.
The values are integral outside $\Sigma$, so the positive part
in the outside-place formulation changes nothing. Changing the
log base scales both sides equally.

Choose a translate of a connected subtorus of least dimension
$m$ containing infinitely many retained tuples. The full torus
is available. $U$ varies since its valuations determine the
totals, so $m\ge1$. Use one such tuple with totals $\ell_0,k_0$
as base point. After dividing by it, the characters trivial on
the subtorus form a saturated lattice, since a character of finite
image on a connected group is trivial. Extend a basis to a basis
of the ambient character lattice. The remaining $m$ characters
give coordinates on the subtorus with monomial inverse. By a
further unimodular change on the nonzero exponent vector of $U$
we can write
$$
 U=\gamma z_1^a,\qquad \gamma=2^{\ell_0}3^{-k_0},\qquad
 a\ge1,\qquad V_i=c_i z^{w_i}.
$$
Here $w_i\in\mathbb Z^m$ and each $c_i$ is the corresponding
base coordinate. All $z$ at the retained points are rational
$\Sigma$-units of height at most $C_*\ell$ for a fixed $C_*$,
since the change and base point are fixed.

The polynomial $F=\gamma z_1^a-1$ is irreducible over $\mathbb Q$.
Every root has modulus $\gamma^{-1/a}$. A rational factor of
degree $u>0$ has absolute constant to leading coefficient ratio
$\gamma^{-u/a}$. Rationality forces $a\mid u\ell_0$ and
$a\mid uk_0$. Hence $a\mid u$ by coprimality. Irreducibility
persists on adjoining the remaining variables.

## 4. Why the signed sum cannot be divisible on this translate

Clear the negative powers in $\sum_i\sigma_i c_i z^{w_i}$ by
multiplication by one monomial to get a polynomial $H$. This
preserves every valuation outside $\Sigma$. Divide the terms
into classes by their exponent vectors modulo
$\mathbb Z(a,0,\ldots,0)$. Within any one class, for two terms
$i,i'$ there is a fixed integer $r$ such that
$$
 V_i/V_{i'}=(c_i/c_{i'})\gamma^{-r}U^r .
$$
At dates $t,t'$ of the respective terms this implies
$$
 t'-t=v_3((c_i/c_{i'})\gamma^{-r})-rk .
$$
By (3), $k-|t'-t|$ tends to infinity. Therefore $r=0$.
All terms in a class actually have the same exponent vector.

In the remainder modulo $F$ one replaces $z_1^a$ by
$\gamma^{-1}$. Different classes give distinct monomials in
the remainder. Each class has its coefficient sum multiplied
by a common nonzero scalar. If $F$ divided $H$, all those sums
would vanish, so $H$ itself would be zero. This would force
$G=0$ at the retained tuples, contradicting Section 1.

Thus $F,H$ are coprime. Apply Section 3 with
$\varepsilon=\delta/(1+C_*)$. The large gcd puts all retained
points in the exceptional union. Each proper algebraic subgroup
has finitely many connected components of dimension below $m$.
The monomial chart takes their translates back to translates of
smaller connected subtori in the original torus. One must contain
infinitely many of our tuples, contrary to minimality. This proves
$\log\gcd(d,G)=o(\ell)$ uniformly at fixed $T$.

## 5. Scale and periodic pieces

By [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's two-sided estimate]],
$|\ell-k\log 3|>1/(360k^{13.3})$. With $u=|\ell-k\log 3|$
we have $d/\max(2^\ell,3^k)=1-2^{-u}\gg\min(u,1)$.
Thus $\log d=\max(\ell,k\log 3)-O(\log k)$ for either sign.
Now (2) and $Q\le q\le d$ give both limits.

For the residue assertion put $E=\max_{0\le i<k}(i\ell-kA_i)$,
$r_i=(E-i\ell\bmod k)$ in $[0,k)$ and
$E-i\ell+kA_i=r_i+kc(r_i)$. By coprimality the residues run through
the whole interval. For boundedly many pieces with bounded
positive periods choose $s$ to be their least common multiple.
It stays bounded. Eventually $s<k$, so choose $0<h<k$ with
$h\ell\equiv s\bmod k$ and set $b=\lfloor h\ell/k\rfloor$.
Then
$$
 A_{i+h}-A_i=b+[r_i<s]+c(r_{i+h})-c(r_i),\qquad
 r_{i+h}=(r_i-s\bmod k).
$$
Outside the first $s$ positions of each piece, both residues
are in the same piece and their depths agree. Thus at most $s$
times the number of pieces are exceptional, proving the claim.
