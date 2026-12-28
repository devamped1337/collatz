---
name: theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_proof
desc: |
  Cut at the two binary lengths, separate the remaining
  rational maps and bound the affinity of long matches.
  Recover the directed visit criterion by translation.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_proof

***

We prove the [claim](_index.md) first for rational
coefficients. A quantitative bound on those overlaps
then helps exclude all other coefficients.

## 1. Reading the inverse bits

Write $\theta=\log_2 3$. The function $H_2(p)/p$ decreases
strictly from infinity to zero, by differentiation.
At $p=1/2$ its value is $2>\theta$. Thus every bias
here is strictly greater than $1/2$.

Let $J_u$ count the ones in a binary word $u$ of length
$m$. Composition gives
$$
 g_u(z)=2^{-m}(3^{J_u}z+C_u),\qquad
 C_u=\sum_{k:u_k=1}3^{J_{u_1\ldots u_{k-1}}}2^{m-k}.
                                                               \tag{4}
$$
In particular $0\le C_u\le3^m-2^m$, by maximizing
each term with the all-one word. The reversed word
is the forward parity word of the shortcut
$T(x)=(3^e x+e)/2$, $e=x\bmod2$, on the binary class
$$
                x=-3^{-J_u} C_u\bmod 2^m.                     \tag{5}
$$
Indeed each successive input bit toggles the next parity
since the numerator slope is odd, giving a bijection.
The final iterate on this class is $g_u(x)$. These facts
also hold for binary integer inputs, that is, in $\mathbb Z_2$.

Given the prefix $u$, the code $Z$ is $g_u$ of
an independent copy of $Z$. Once $u$ is known the code
and remaining tail determine one another. Hence the
conditional entropy chain rule gives
$$
 H(B_1,\ldots,B_n\mid Z)=n H(B_1\mid Z).
$$
By [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]] on independent bits the left hand side
divided by $n$ tends to $(H_2(p)-p\theta)_+=0$.
The bit and in turn every prefix are thus measurable
from $Z$ almost surely. Choose a Borel decoder. This
also shows that $\mu_p$ has no atoms and that the
measures $(g_u)_*\mu_p$ at one length are pairwise
mutually singular. Each prefix has positive probability.
We may require every remaining decoded tail to lie in
any prescribed full set, since there are countably many
cuts and each tail has law $\mu_p$.

## 2. A separated countable group

Take
$$
 G=\{x\mapsto 3^d x+D: d\in\mathbb Z,\ D\in\mathbb Z[1/3]\}.
$$
For each $r\in G$ other than the identity we claim
$\mu_p\perp r_*\mu_p$. It suffices to find words of the
same length with $g_u=g_v r$. They are necessarily
distinct. Apply the injective $g_v$ and use Section 1.

Run the shortcut on binary inputs $x,r(x)$. With $x$
uniform in $\mathbb Z_2$, each input separately has fair
independent forward parities by (5), since $r$ has odd
unit slope and is integral at two. On a fixed low-bit
class $x=x_0+2^m z$, with $0\le x_0<2^m$, the two
iterates are affine functions of $z$ with slopes powers
of three and constants in $\mathbb Z[1/3]$. Choose $m$
and the class so both slopes have nonnegative exponent
and both constants are integers. Indeed, arbitrarily many
odd steps occur on each track almost surely. On the second
track the factor $3^{J_v}$ in (4) clears both original
powers of three in denominators, and binary integrality
then clears the factor $2^m$. The first track already
has the needed form.

Take the iterate with smaller slope as $y$. The other
is $3^l y+I$ with $l\ge0$, $I$ integral. The variable
$y$ covers every binary residue. If the tracks do not
already agree, [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] at fixed $(l,I)$ gives a
further residue on which their sites and adjusted
counts agree. Indeed the failure probability tends
to zero. The adjusted counts give equality of slopes
there, so equality at one lift gives equality on the
whole residue. One can take positive integer lifts of
both tracks at this stage. The final affine functions
of the initial $x$ are identical. Reading the two full
words in reverse gives $g_u=g_v r$ as required.

By countability we obtain a Borel set $S_p$ of full
$\mu_p$ measure such that
$$
 z,z'\in S_p,\quad z'=r(z),\quad r\in G
                    \quad\Longrightarrow\quad r=1_G.           \tag{6}
$$
Indeed for each nonidentity $r$ choose $E_r$ of full
measure with $\mu_p(r^{-1}E_r)=0$, and intersect the
sets $E_r\setminus r^{-1}E_r$.

## 3. Rational maps with unit slope at two

Let $f(x)=ax+b$ with $a=A/Q,\ b=B/Q$ for integers
$A,B,Q$, with $A,Q$ odd and $Q>0$. Use a measure on
$Y=f(X)$ with the two marginals dominated respectively
by $\mu_p,\mu_q$. For example, pull the common part
back through $f$ to get such a measure with mass equal
to the overlap. Read the inverse prefixes $u,v$ at length
$m$ on $X,Y$. Their tails $z,z'$ lie in $S_p,S_q$
almost everywhere by marginal domination. They satisfy
$$
 z'=Kz,\quad K=g_v^{-1} f g_u,\qquad
 Kx=a3^r x+D,\quad r=J_u-J_v,\quad
 D=\frac{aC_u+2^m b-C_v}{3^{J_v}}.                              \tag{7}
$$
Here $D\in Q_0^{-1}\mathbb Z[1/3]$, where $Q_0$ is $Q$
stripped of all factors of three.

For the finite list of distinct $K$ at length $m$, put
$E_K=S_p\cap K^{-1} S_q$ and $F_K=S_q\cap K S_p$.
Each point belongs to at most $Q_0$ sets $E_K$.
In fact classify $K$ by $3^{-r}D$ modulo
$\mathbb Z[1/3]$. There are at most $Q_0$ classes
since three is invertible modulo $Q_0$. In one class
$K_2 K_1^{-1}\in G$, so (6) for $S_q$ gives the
bound. Applying this argument to $f^{-1}$ shows that
the multiplicity of $F_K$ is at most $A_0$, the part
of $|A|$ prime to three. Both bounds are independent
of the cut.

For fixed $K$ the pairs are part of a permutation of
the words. Indeed $K$ is integral with unit slope at
two and
$$
 3^{J_v}K(x)+C_v=a(3^{J_u}x+C_u)+2^m b.
$$
The reversed words occur on $x,K(x)$ by (5). For these
forward words the next bit on the right equals the
next bit on the left, possibly flipped by a bit known
from the preceding bits. This follows either by
lifting the classes or by following the odd unit
slope through each halving.

The mass of the pair $u,v$ is at most
$$
 \sqrt{P_p(u)P_q(v)}\sqrt{\mu_p(E_K)\mu_q(F_K)},               \tag{8}
$$
by taking the geometric mean of the two marginal bounds
and using the independent tail under each original law.
For $p\ne q$, the sum of the first factor on the
permutation is at most $\lambda^m$, where
$$
 \lambda=\max\{\sqrt{pq}+\sqrt{(1-p)(1-q)},
                 \sqrt{p(1-q)}+\sqrt{(1-p)q}\}<1.
$$
Indeed these are the two possible one-step sums, both
strict by Cauchy and $p,q>1/2$. The weight is unchanged
by reversal. Sum (8) and use Cauchy over $K$ and the
two multiplicity bounds. The total is at most
$\sqrt{Q_0 A_0}\lambda^m$, so there is no positive
overlap.

For $p=q$ restrict to pairs with at least $l$ different
letters. Now the sum of the first factor on those pairs
for fixed $K$ is at most $\rho^l$, $\rho=2\sqrt{p(1-p)}<1$.
To see this, generate the left forward word with bias $p$
at an agreement and $1/2$ at a flip. The geometric mean
weight equals the probability of the path times $\rho$
for each flip. Thus the total paired mass with at least
$l$ disagreements through $m$ is at most
$\sqrt{Q_0 A_0}\rho^l$.

Let $m$ and then $l$ increase. Almost every pair agrees
eventually. Then at some cut the two coded tails agree,
so $Kz=z$. A nonidentity affine map has at most one fixed
point and the tail law has no atoms. Excluding these null
events over all cuts and words leaves $K$ the identity
at some cut. By (5) this forces $u=v$ at that cut,
and hence $f$ itself is the identity.

## 4. The two prescribed lengths

For arbitrary rational $a\ne0,b$ use the lengths $h,t$
in the statement. For each pair of prefixes of these
lengths the slope of $g_v^{-1} f g_u$ is
$a2^{t-h}3^{J_u-J_v}$, a binary unit. Its intercept is
$$
        (a2^{t-h} C_u+2^t b-C_v)/3^{J_v},
$$
integral at two. By Section 3 the two corresponding
components of the mixture are mutually singular except
for equal biases and identical maps $f g_u=g_v$.
These exceptions give a partial one-to-one matching
by (5). The measures within either mixture are
pairwise singular. This proves both formulas on the
[card](_index.md), by taking the lesser weight or the
geometric mean on each common component. Any match
at any lengths gives positive common mass at equal
biases by the prefix decomposition.

Equivalence requires all words to be paired on both
sides. Thus $2^h=2^t$. The count difference $J_v-J_u$
is constant on the pairs and the counts range over
all of $0,\ldots,t$ on each side. Hence this difference
is zero. The slopes force $a=1$ and pairing the all-zero
words forces $b=0$.

For the assertion on a full set, repeat the construction
of (6) over all nonidentity rational maps in Section 3
with $p=q$. Require all decoded tails to lie in the
resulting full set. If two points there satisfy a
rational affine relation, cut them at $h,t$ as above.
The relation on their tails is in the normalized family
and hence is the identity. Equal tail values give equal
tail bits by the decoder, taken consistent at every cut.
Conversely a common tail gives the map $g_v g_u^{-1}$.

## 5. The cost of long matches

Fix a compact set of the allowed biases. Work first with
the rational matches in (2) and (3) on the card. Write
$l=\min(h,t)$, $n=\max(h,t)$. If there is a match then
$$
 a=2^{h-t}3^d,\qquad j-i=d,\qquad
        2^t b=C_v-3^d C_u,\quad i=J_u,\quad j=J_v.              \tag{9}
$$
The integer $d$ is fixed by $f$. If $l>0$ then $t>0$
and $t>-v_2(a)$, hence $2^t b$ is a unit at two. By (5)
the reversed input residues satisfy
$$
       y=x+B_j\bmod 2^l,\qquad B_j=-2^t b\,3^{-j}.               \tag{10}
$$
The possible counts $j$ lie in an interval of length
at most $l$, since $i=j-d$ and $0\le i\le h$.

For length $k$ write $A_k(1,B)$ for the sum over $x$
modulo $2^k$ of the geometric mean of the probability
weights of the two forward words on $x,x+B$. For one
integer $Q\ge2$ we have uniformly
$$
                 \sum_{B\bmod 2^k} A_k(1,B)^Q\ll1             \tag{11}
$$
by [[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389]](a). Increasing its exponent is allowed since
each sum of geometric means is at most one.

For large $l$ take $k=3+\lceil\log_2(l+1)\rceil< l/2$.
All shifts (10) are distinct modulo $2^k$. Indeed for
$r\ge1$ one has $v_2(3^r-1)\le 2+\log_2 r$, by factoring
off successive differences of squares. For odd $r$ the
valuation is one. For even $r=2^e r_0$ with $r_0$ odd
the first squaring gives three and each further one
adds one.

Let $z$ be the total count on the shorter word, using
$v$ in a tie. The probability of any particular initial
$k$ forward letters together with count $z$ under the
original Bernoulli law on this word is at most their
weight times
$$
                    C l^{-1/2} e^{-c(z-pl)^2/l}.              \tag{12}
$$
In fact the remaining count is binomial of length $l-k$.
For length $L$ the mass at $r$ is at most
$C L^{-1/2}\exp(-c(r-pL)^2/L)$, by Stirling's bounds
when $r/L$ stays a fixed distance from both ends, and
the exponential binomial tail bound outside this region
with a smaller $c$. The distances can be chosen uniformly
on the compact set. If the first $k$ letters have count
$z_0$, the new squared displacement is at least
$(z-pl)^2/2-k^2$. This gives (12), since $k^2/l$ is
bounded. On the longer side with prescribed count use
$C n^{-1/2}$ times the initial weight.

At fixed $j$, pair the initial $k$ forward letters by
(10). Over each such pair apply Cauchy to the geometric
mean sum for the complete matches. It is a partial
one-to-one pairing, so the two factors are bounded by
the square roots of the original masses just estimated.
On summing over the residues, the contribution $R_j$
at this count satisfies
$$
 R_j\le C(nl)^{-1/4} e^{-c(z-pl)^2/l} A_k(1,B_j).
$$
The counts $z$ are distinct as $j$ varies. Apply Hölder
with (11) to the shifts and sum the Gaussian weights
over $z$. This gives
$$
 R_p(f)\ll(nl)^{-1/4}l^{(1-1/Q)/2}
          =(l/n)^{1/4} l^{-1/(2Q)}\le n^{-1/(2Q)}.             \tag{13}
$$
For bounded $l$ there are at most $2^l$ pairs and
each term is at most $p^{n/2}$. This also covers
$l=0$, including the identity.

At any fixed positive lower bound on the common mass,
(13) leaves only bounded lengths, uniformly on the
chosen compact set. Each pair determines a single
map. For the finitely many nonidentity maps left,
(2) gives continuous common masses strictly below one
by Section 4. This proves the uniform total variation
gap for rational maps. The
[remaining argument](power_slopes.md) excludes all
irrational coefficients and completes the proof.

## Directed visits of odd integers

To specialize the formula to signed odd integers $x,y$,
shift both laws by $x$. We must compare $\mu_p$
with its image under
$$
                     f(z)=x+3^k 2^d(z-y),
                    \qquad k\ge0,\quad d\in\mathbb Z.
$$
If $d>0$ then $t=0$ and $h=d$. A match would have
$k=J_u=0$ by the slopes. Then $f g_u$ is the identity
only if $x=2^d y$, impossible by oddness.

For $d\le0$ the lengths are $h=0,t=-d$. A match
requires $f=g_v$ for a unique length $t$ word with
$J_v=k$. This is exactly $g_v(y)=x$ and $J_v=k$
since the slopes agree. By (5) the integral value
forces the reversed word to be the actual parities
from $y$. Thus $T^t y=x$ after $k$ odd departures.
Since both sites are odd this is equivalent to
$S^k y=x$ and $t=A_k(y)$, with the notation on the
[card](_index.md). Conversely the actual forward
parity word gives a match in reverse order.

If there is such a match, the weight on its input
is one and that on its output is
$p^k(1-p)^{t-k}$. The unmatched output components
are singular to the image. Shifting back proves
the asserted formula for the absolutely continuous
part and the common measure. It includes the empty
word at $k=t=0$. This recovers the directed test
of [[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_index|L15495]] at $p=3/4$.

## Sharpness from a single visit

For $0<p<1$ let $\mu=\mu_p$ and
$\mu_e'=(g_e)_*\mu$, $e=0,1$. Write $M$ for
the mass of the largest common submeasure and put
$\gamma_p=M(\mu_0',\mu_1')$. The chain rule in
Section 1 and [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]] give, for all these biases,
$$
     H(B_1\mid Z)=(H_2(p)-p\log_2 3)_+.
$$
Thus $\gamma_p=0$ exactly when $p\ge p_*$. Indeed
the bit is determined by the code exactly when its
two conditional laws are singular.

On any actual visit with $k\ge1$ and the correct
duration $t=A_k(y)$, the reversed word ends in a
one since $y$ is odd. Write the word as $u1$ and
$w=p^k(1-p)^{t-k}$. After the translation by $x$
we are comparing $\mu$ with $(g_u)_*\mu_1'$.
The first measure contains $(w/p)(g_u)_*\mu$,
and $w/p\le1$. Therefore
$$
 \begin{aligned}
    M(\nu,\rho)
      &\ge (w/p)M(\mu,\mu_1')\\
      &=w\left(1+\frac{1-p}{p}\gamma_p\right).
 \end{aligned}
$$
The equality follows by taking pointwise minima
in $\mu=p\mu_1'+(1-p)\mu_0'$ against a common
dominating measure. The factor is attained at
$y=3$, $x=5$, $k=t=1$, when $u$ is empty. This
proves sharpness for each $p$ without a density input.

## The two kinds of scalar laws

For completeness every $\mu_p$ has support
$U=\mathbb Z_3^\times$. The first one makes the
code a unit. Given a desired unit $z$, choose a
positive first gap $g$ with $2^g z\equiv1\bmod3$
but $2^g z\not\equiv1\bmod9$, possible since two
generates the units modulo nine. Then
$(2^g z-1)/3$ is again a unit. Induction in the
required depth and positive gap probabilities
give every unit class positive mass.

For $0<p<p_*$, [[theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_index|L15033]] gives a density with
respect to Haar probability on $\mathbb Z_3$.
Indeed the derivative at one of
$(1-p)^q+3^{q-1}p^q$ is strictly negative, giving
the strict test for some $1<q\le2$. The density
$f$ satisfies $f(z)\ge(1-p)f(2z)$ almost everywhere
by the first bit. Its zero set on $U$ is therefore
invariant modulo null sets under multiplication by
two. That map permutes the units in a single orbit
at each depth. Its order at depth $n$ is
$2\cdot3^{n-1}$, since $v_3(4^{3^j}-1)=j+1$ by
induction using the binomial theorem.
A measurable invariant set occupies the same
fraction of every unit class, so approximation by
unions of classes gives measure zero or full on $U$.
Since $f$ integrates to one there, it is positive
almost everywhere on $U$.

For $p\ge p_*$ the law is singular. By Section 2
all distinct integer translates are pairwise singular.
Their supports lie in the compact ring. A nonzero
absolutely continuous part would have translates
with pairwise disjoint positivity sets up to null
sets, all of the same positive Haar measure. This
is impossible.

Consequently for $a\ne0$ one bias on each side
of the threshold always gives singularity, since
affine maps preserve the Haar null sets. For both
biases below the threshold compare the compact open
sets $aU+b$ and $U$. Two laws then share mass exactly
when these sets intersect, and are equivalent exactly
when the sets coincide. Equality forces $a$ a unit
by taking differences, since $U-U=\mathbb Z_3$.
Reducing modulo three then gives $b\in3\mathbb Z_3$,
which also suffices together with the unit slope.
A constant map always gives singularity.

For two fixed biases below the threshold and
$a\in U$, $b\in\mathbb Z_3$ the common mass even
has a uniform positive lower bound. For each density
take a common small positive level above which each
set has Haar measure greater than $1/2$, possible
since $U$ has volume $2/3$. Their intersection after
the affine change has a uniform positive lower bound
on its volume. This proves the assertion.

In the translated visit problem the sets in question
are $U$ and $x+3^k2^d(U-y)$. For $k=0$ the preceding
bound applies. For $k\ge1$ the latter set lies inside
$U$ precisely for $3\nmid x$, and is otherwise
disjoint from it.
