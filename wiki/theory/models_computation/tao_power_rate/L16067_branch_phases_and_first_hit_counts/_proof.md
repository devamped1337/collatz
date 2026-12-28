---
name: theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/_proof
desc: |
  Couple two odd returns with the same binary input. After the
  ternary coordinate disappears, averaging a unit phase over
  finite permutations gives an equality on each permutation.
  Apply this to logarithmic class means at the starting modulus.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/_proof

***

For [[theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/_index|the two assertions of L16067]]
use the finite ternary densities of L13779, then the first-site
limit of L14719 and the lower bound of L15327. All measures on
compact groups below are Haar probabilities unless specified.

## 1. Returns to the odd part

Write $x=(b,v,r)\in\Omega_Q$. The binary map restricted to
either parity sends the conditional Haar measure to Haar measure.
For example on $b=2w+1$ the image is $3w+(3+d)/2$.
On the other coordinates the even branch preserves Haar measure.
The odd branch is a permutation modulo $Q$ and takes the ternary
Haar measure to the uniform probability on $2v\equiv d\bmod3$.
Thus inverse images of null sets are null, and we may iterate an
almost everywhere branch equation.

Under binary Haar measure the successive parities are independent
fair bits. They determine $b$, since the inverse of each binary
branch multiplies differences by twice a unit. Conditional on a
given word the next binary state is Haar, by the same branch
calculation. Condition now on starting odd. The gaps $g_i$
between consecutive odd dates are independent with
$\Pr(g_i=l)=2^{-l}$ for $l\ge1$. Almost surely there are infinitely
many odd dates. At $H_n=\sum_{i=1}^n g_i$ the binary state is
uniform on odd points independently of $g_1,\ldots,g_n$ and the
initial $v,r$. Those gaps generate the binary information in the
limit, including the intervening even parities.

On either remaining coordinate set
$$
 f_l(w)=(3w+d)2^{-l},\qquad
 P_n=f_{g_n}\circ\cdots\circ f_{g_1},\qquad
 c_n=u_1^n u_0^{H_n-n}.
$$
Let $A(v,r)$ average $\psi(b,v,r)$ over odd $b$.
The branch equation up to date $H_n$ gives
$$
 \mathbb E(\psi\mid g_1,\ldots,g_n,v,r)
   =\overline{c_n}\,A(P_n v,P_n r).                                \tag{2}
$$
These conditional expectations converge in $L^1$ to $\psi$
by martingale convergence.

Given the gaps, $P_n v$ is uniform in one class modulo $3^n$,
since its slope is $3^n2^{-H_n}$. Its constant term divided by
$d$ is
$$
 \sum_{j=1}^n3^{n-j}2^{-(g_j+\cdots+g_n)}.
$$
Reversing the gaps in law makes this
$Y_n=\sum_{i=1}^n3^{i-1}2^{-H_i}$. The output $P_n r$ is uniform
independently of the gaps and the ternary output. Thus their
joint density at $(w,t)$ is $R_n(w/d)$, where
$R_n(z)=3^n\Pr(Y_n\equiv z\bmod 3^n)$. By
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|the convergence in mean of L13779]]
one has $R_n\to R$ in $L^1$, and $d$ is a ternary unit.

## 2. Removal of the two infinite coordinates

Give two inputs the same odd $b$ and the same $r$ but independent
ternary coordinates $v,v'$. In (2) the phases agree and
$P_n v\equiv P_n v'\bmod3^n$. Let $A_n$ average $A$ over the
classes modulo $3^n$ at fixed $r$. Replacing $A$ by $A_n$ gives
identical right sides at the two inputs. The expected total cost
of replacement is at most
$$
 2\int |A-A_n|(w,t)R(w/d)\,dw\,dt
       +4\|\psi\|_\infty\|R_n-R\|_1 .
$$
This tends to zero by almost everywhere martingale convergence
and boundedness of $A_n$. By (2) the two values of $\psi$ agree
almost surely. Averaging over $v'$ writes $\psi=\psi_*(b,r)$
almost everywhere on odd points.

Now $A(v,r)=\eta(r)$ almost everywhere. Taking the first return
and averaging gives
$$
 \eta(r)=\sum_{l\ge1}2^{-l}\overline{u_1u_0^{l-1}}\,
                              \eta(f_l(r)).
$$
Each summand without the weight $2^{-l}$ is a vector of the
same Euclidean norm as $\eta$ on $\mathbb Z/Q\mathbb Z$. Their
weighted mean is $\eta$, so the mean squared distance to $\eta$
is zero. Every weight is positive. It follows that
$\eta(f_l(r))=u_1u_0^{l-1}\eta(r)$ for all $l,r$. Hence
$\overline{c_n}\eta(P_n r)=\eta(r)$, and (2) gives
$\psi=\eta(r)$ on the odd part.

Put $B=f_1$ and $A_0=f_2 f_1^{-1}$ on the finite coordinate.
These are $B(r)=(3r+d)/2$ and $A_0(r)=r/2$, with phases
$u_1,u_0$ respectively. The commutator
$A_0 B A_0^{-1} B^{-1}$ translates by $-d/4$ and has phase one.
Its translations generate the multiples of $e=\gcd(Q,d)$.
Consequently $\eta$ factors through reduction modulo $e$.
The two relations there are exactly the ones in (a). Almost
every even $b$ becomes odd after $j=v_2(b)$ steps. Iterating
back gives $\overline{u_0}^j\eta(2^{-j}r)=\eta(r)$ there too.
Conversely the relations immediately give the branch equation.

On $G_e r$ the value at $2^i3^k r$ is forced to be
$\overline{u_0}^i(u_1\overline{u_0})^k\eta(r)$. A nonzero choice
is consistent precisely when the multiplier equals one for
$2^i3^k\equiv1\bmod(e/\gcd(e,r))$. This is the character condition.
Each such character pulls back to $G_e$, and $r=1$ realizes the
full group. This proves (a).

## 3. Logarithmic means and pullback

Fix $q=2^a3^b Q$ with $\gcd(Q,6)=1$, using $a,b$ here as
exponents only. Every class modulo $q$ defines a clopen set of
$\Omega_Q$. More generally clopen sets are finite unions of
classes modulo some $2^A3^B Q$. Denote product Haar probability
by $\lambda$. For a bounded function $f$ on integers of sign
$s$, extend by zero to other integers and put
$$
 M_X(f,C)=\frac1{\ln X}\sum_{\substack{0<s x\le X\\x\in C}}
                                   \frac{f(x)}{|x|}.
$$
Here integers are read by their three coordinates in $\Omega_Q$.
By summing reciprocals in progressions,
$M_X(1,C)\to\lambda(C)$ on that sign. From any sequence
$X\to\infty$, extract a subsequence with limits on all clopen
sets by countability. For locally constant test functions $g$
these limits define a linear functional of norm at most
$\|f\|_\infty$ for the $L^1(\lambda)$ norm, by applying the
progression limit to $|g|$. By density and $L^1$ duality they
have the form $\int g\psi_f\,d\lambda$ for a bounded $\psi_f$.
In particular multiplication by a locally constant $g$ sends
$\psi_f$ to $g\psi_f$ along the same subsequence.

The profile of $f\circ T$ on this sign is $\psi_f\circ T$.
Indeed split $C$ into its two parity parts $C_0,C_1$.
On the evens substitute $x=2w$. The result differs from
$\tfrac12 M_X(f,T C_0)$ by $O(1/\ln X)$ from the cutoff.
On the odds substitute $x=(2w-d)/3$ with $2w\equiv d\bmod3$.
The result differs from $\tfrac32 M_X(f,T C_1)$ by
$O_d(\|f\|_\infty/\ln X)$. Only boundedly many terms can
change sign, the cutoffs differ by a bounded factor for large
$X$, and the weight differs from $3/(2|w|)$ by
$O_d(|w|^{-2})$ for $|w|>|d|$. Both images are clopen, since
the branch maps are homeomorphisms onto clopen images.
Their Haar change of variables has exactly the factors
$1/2,3/2$ by Section 1. This proves the pullback assertion.
In particular a branch equation holding off finitely many
integers gives the same almost everywhere equation for the
profile.

## 4. First sites and the two clocks

Reflecting $x$ to $sx$ changes the offset to $sd$ and the target
set to $sF$. Thus
[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|L14719(d) on positive starts]]
gives the natural density $p$ of $S$ on its sign. Partial
summation gives $M_X(1_S,\Omega_Q)\to p$. In the singleton
case with $sy>0$ and $3\nmid y$, the strict visits in
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327(a)]]
already give the asserted lower bound.

Return to $a$ denoting the starting class. The branches satisfy
$2Tx\equiv3^{x\bmod2}x\bmod |d|$. Thus for each hit
$$
 2^{h(x)}y\equiv3^{K(x)}x\pmod{|d|}.
$$
Modulo $e=\gcd(Q,d)=\gcd(q,d)$ this forces $x\bmod e\in J$
and $(h,K)\in C_a$ when $x\equiv a\bmod q$.
Writing $f_0=e/\gcd(y,e)$, the map
$(i,k)\mapsto 2^i3^{-k}\bmod f_0$ has kernel $L$, and its
values act freely and transitively on $J$ by multiplication
of $y$. This proves the coset assertion.

Off $F$ and the finitely many sign crossings, $1_S(Tx)=1_S(x)$
on this sign. By Sections 2 and 3 every subsequential profile
is constant on each orbit modulo $e$. It vanishes off $J$ by
the exact congruence. Hence on $J$ it equals $pe/|J|$.
Every eligible class therefore has limiting logarithmic mass
$pe/(q|J|)$.

For $z|_L=1$ the phase on this class is exactly $z(i_0,k_0)$.
Otherwise consider $f(x)=z(h(x),K(x))$ on $S$ and zero
elsewhere. Away from the same finite set it satisfies the
branch equations with
$u_0=\exp(-\mathrm i\alpha)$ and
$u_1=\exp(-\mathrm i(\alpha+\beta))$, since a step removes
one date and possibly one odd departure. Again the profile
is supported on $J$. By (a), a nonzero profile would give a
character $\chi$ of $G_{f_0}$ with
$\chi(2^i3^{-k})=z(i,k)$, impossible on the kernel $L$.
Thus every such profile vanishes. Extraction from arbitrary
sequences proves (1).

Finally the characters of any fixed finite quotient pull back
to characters of $\mathbb Z^2$. The normalized uniform law on
the projected coset has their mean $z(i_0,k_0)$ if $z|_L=1$
and zero otherwise, by translation within that coset. Finite
Fourier inversion proves the claim.
