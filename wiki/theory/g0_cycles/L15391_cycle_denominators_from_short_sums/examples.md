---
name: theory/g0_cycles/L15391_cycle_denominators_from_short_sums/examples
desc: |
  Primitive gap lists attain rank fractions three quarters and
  one half. Both families have bounded piece costs and occur
  on both sides of the critical slope.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15391_cycle_denominators_from_short_sums/examples

***

**Primitivity allows the smallest positive rank fraction $1/g$
at $g=2$, even within $O(p^{-2})$ of the critical slope.**
At $g=4$ a different family gives the intermediate fraction $3/4$.

Use the [[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_proof|notation and numbered equations of the proof of L15391]].
Write
$$
       d_-=2^{S'}-3^{p'},\qquad d_+=2^{S'}+3^{p'}.
$$
A layer means an interval $[jp',(j+1)p')$ in residue order.
For both families $m,R=O(1)$, and the odd sites are rational.
By the [[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof|closing formula of L15389, Section 1]],
positive integer gaps give a unique rational lap with precisely
those gaps. Its sites have the sign of $d_-$. A least gap period
dividing $p$ must be a multiple of $p'$ by the reduced slope.

## 1. Four layers

Let $p'>1$ be odd. Choose an odd $a$ with $0<a<p'$ and
$\gcd(a,p')=1$. Take $S'=p'+a$, $p=4p'$ and $S=4S'$.
Then $g=4$, and $a$ is a unit lift with $\lambda=-1$.
Give the four layers the constant depths $0,0,1,1$ in that
order. Set
$$
       u_i=(-ia\bmod p),\qquad A_i=\lceil is\rceil+c(u_i).
$$
The base increment of $\lceil is\rceil$ is one when
$u_i\bmod p'\ge a$. In that case the layer does not change.
Otherwise the base increment is two, so all gaps are positive.
The minimum displacement is zero at the chosen origin.
Translation by $2p'$ in time toggles the depth. This excludes
period $2p'$ and hence also $p'$. The list is primitive.
Here $m=R=4$ with the mandatory cuts alone.

### Denominator

Use $\tau$ from Section 1 of the proof and put $z=\tau^{p'}/2$
modulo $\Delta$. Then
$$
             z^4=1,\qquad z^a=3^{p'}2^{-S'}.
$$
The four values of $B$ on the layers are $1,1/2,1/2,1/4$.
Thus
$$
 3^{1-p}N_0\equiv
    \left(\sum_{v=0}^{p'-1}\tau^v\right)(1+z)(1+2z^2)
            \pmod{\Delta}.
$$
The last factor is a unit since its product with $1-2z^2$
is $-3$. The gcd of the sum with $\Delta$ divides $2^4-1$,
as multiplication by $\tau-1$ gives $2z-1$. The only possible
prime is five. Modulo five, $\tau^4=1$ and
$\tau^a=3/2=-1$, so $\tau=-1$. The sum is one there since
$p'$ is odd. Finally $1+z$ and $1+z^a$ generate the same
ideal because $a$ is invertible modulo four. The latter has
gcd $d_+$ with $\Delta$, since $d_+\mid\Delta$.
Consequently
$$
             Q=\Delta/d_+=|d_-|(2^{2S'}+3^{2p'}).
$$
Also $Q_*=Q$ by (3), since $\gcd(Q,\tau-1)$ divides $2^4-1$
and $\tau=-1$ modulo five.

### Exact rank

Take $4\mid N$ and choose each $r_v$ by nearest integer
rounding in (4). This works for either $\sigma$ with $A=4$.
For $\sigma=1$ the rounding is exact. We show $t=3N/4$.

Put $\epsilon=1-\sigma$. The only possible terms of (5)
have $v=hp'-\epsilon$ in $[0,p)$, one for each $h\bmod 4$.
The values of $2^h C(v)$ in classes $0,1,2,3$ are respectively
$-3,-1,0,-2$, using $B(v+p)=B(v)/16$ across the seam.
Write
$$
 j(v)=d+p'k_h,\qquad 0\le d<p',\qquad 0\le k_h<4 .
$$
Here $d$ is independent of $h$, and $k_h-k_0\equiv a^{-1}h$
modulo four, where $k_0$ denotes the class zero value.
Thus $r_v=k_hN/4+b$ with $b$ the nearest integer to
$dN/(4p')$. There is no tie since $p'$ is odd.

At a root $x$ of $3^p x^N-2^S$ put
$\zeta=3^{p'}2^{-S'}x^{N/4}$. Then $\zeta^4=1$ and
$$
       3^{j(v)}2^{-\nu(v)}x^{r_v}
          =3^d 2^{-sd-\epsilon/p'} x^b\,2^h\zeta^{k_h}.
$$
Removing a common nonzero factor, (5) evaluates to
$-3-y-2y^3$ with $y=\zeta^{a^{-1}}$, using the inverse
modulo four. Among fourth roots this vanishes only at $y=-1$.
Exactly $N/4$ roots are lost. In particular
$F_0(x)=3^{p'}x^{N/4}+2^{S'}$.

For either sign of $d_-$, take large odd primes $p'$ and the
adjacent odd integer $a$ on the desired side of
$p'(\alpha-1)$. This gives $s=\alpha+O(1/p')$.
As $E_p=o(p)$ by L15389, the denominator formula gives
$Y/\log U\to 3/4$.

## 2. Two layers

Take coprime positive integers $r,\ell$ with $\ell$ odd.
Put
$$
   n=r+\ell,\qquad p'=3r+4\ell,\qquad S'=4r+7\ell,
   \qquad p=2p',\quad S=2S'.
$$
Require $5\nmid p'$. Then $\gcd(p',S')=1$ since
$3S'-4p'=5\ell$ and $7p'-4S'=5r$. Thus $g=2$.
Since $S'$ is odd we can take $a=S'$.

Use two types of blocks. Each digit below is one gap.
Start in state zero. For $0\le j<2n$ set
$\theta_j=j\ell\bmod n$. At $\theta_j<r$ append the
first type and keep the state. Otherwise append the second
type and switch states. Read the state before the switch.

| State | First type | Second type |
|---|---|---|
| 0 | 121 | 1114 |
| 1 | 211 | 3112 |

Each half has $\ell$ switches, so the second half uses the
same types with opposite states. The two halves start with
different gaps, ruling out the only possible shorter period $p'$.

### Pieces in residue order

Write $b_j=\lfloor j\ell/n\rfloor$, $\eta_j=b_j\bmod 2$.
The first $j$ blocks have $b_j$ switches, $i_j=3j+b_j$
gaps and $4j+3b_j$ halvings. In particular
$$
        p'(4j+3b_j)-S'i_j=-5\theta_j.
$$
Fix a type, state and offset $h$ within its block, starting
at zero and excluding the terminal endpoint. Let $c_h^*$ be
the sum of the first $h$ gaps of that block. Before rotation
to a minimum the phase and displacement are
$$
 \begin{aligned}
 u_{i_j+h}&\equiv-5\theta_j-p'\eta_j-S'h\pmod{2p'},\\
 A_{i_j+h}-(i_j+h)s&=-5\theta_j/p'+c_h^*-hs .
 \end{aligned}
$$
For each of the $2(3+4)=14$ lists so obtained, $\theta_j$
runs once over an entire interval, either $[0,r)$ or $[r,n)$.
Indeed $\gcd(\ell,n)=1$, and the two occurrences of each
$\theta_j$ have opposite states.

A minimum rotation translates all phases by one common residue
and all displacements by one common amount. Cut before the
rotated phase of the largest $\theta_j$ in each list. A minimum
occurs at the end of a list since displacement decreases within
it. Its mate half a lap later ends the opposite-state list,
so the cuts include zero and $p'$. If $u$ and $u-5$ are in the
same piece, $u$ is not a cut. Increasing $\theta_j$ by one
in its list gives phase $u-5$. The displacement drops by $5/p'$,
and $u\bmod p'\ge5$, so the depth is unchanged. Thus $m\le14$
with period five on every piece, giving $R\le70$.

The only other possible lift modulo $p$ is $a=S'+p'$ when
$p'$ is even. Then $r$ is even, $n$ is odd and
$j\equiv\theta_j+b_j\bmod 2$. The phase formula becomes
$-5\theta_j-p'(\theta_j+\eta_j)-ah$ modulo $2p'$.
Split each list by the parity of $\theta_j$ and discard empty
lists. Increasing $\theta_j$ by two now gives a step of ten.
The same cuts at list ends give $m\le28$ and $R\le280$
with period ten.


### Closing values

At a block entrance subtract $z_0=-23/11$ or $z_1=-29/11$
from the actual site according to the state. Denote the
result by $y_j$. Put
$$
                    u=27/16,\qquad v=81/128 .
$$
The two first-type blocks have affine numerators $27x+23$
and $27x+29$ over 16. Each fixes the corresponding $z_i$,
so $y_{j+1}=u y_j$. The second-type numerators are $81x+65$
and $81x+179$ over 128. Subtracting the reference value of
the opposite state gives in both cases
$$
                    y_{j+1}=v y_j+641/352 .
$$
The map on these differences over one half is repeated exactly.
Its multiplier $u^r v^\ell=3^{p'}/2^{S'}$ is positive and
different from one. A fixed point of its square is therefore
fixed by the half map. In particular $x_0-x_{p'}=6/11$
at the specified entrances before any rotation.

The switch leaving $k$ switches in the half is completed at
block count $\lceil n(\ell-k)/\ell\rceil$. Its suffix has
$\lfloor nk/\ell\rfloor$ blocks, of which
$\lfloor rk/\ell\rfloor$ have the first type. Thus with
$$
              J=\sum_{k=0}^{\ell-1}u^{\lfloor rk/\ell\rfloor}v^k
$$
the closing value is
$$
              x_0=-\frac{23}{11}
                   +\frac{641}{352}\frac{2^{S'}}{d_-}J.
$$

### Exact denominator

Modulo $|d_-|$ we have $u^r v^\ell=1$. Choose integers
$i,j$ with $i\ell-jr=1$. Then $z=u^i v^j$ satisfies
$z^\ell=u$, $z^{-r}=v$. It follows that
$$
 J\equiv\sum_{k=0}^{\ell-1}z^{-(rk\bmod\ell)}
   =\sum_{k=0}^{\ell-1}z^{-k},\qquad
 (1-z^{-1})J\equiv1-u^{-1}=11/27 .
$$
Modulo 11, $u=1$ and $v=-1$, giving $d_-\equiv2\cdot2^{S'}$
and $J\equiv1$ since $\ell$ is odd. Hence $11\nmid d_-$,
and the congruence modulo $|d_-|$ makes $J$ a unit there.

Also $\gcd(641,d_-)=1$. Indeed modulo 641 we have
$2^{32}=-1$, $3^{128}=357$ and $357^5=1$.
Since $\gcd(356,641)=1$, the order of 357 modulo any
nontrivial divisor of 641 is five. A common divisor with
$d_-$ would force $5\mid p'$ by raising the power equality
to 128.

Every suffix in $J$ omits at least seven halvings. Thus
$$
             11d_-x_0=-23d_-+641\cdot2^{S'-5}J
$$
is integral. It is prime to $d_-$ and has residue
$-5\cdot2^{S'}$ modulo 11. Consequently
$$
                        Q=11|d_-| .
$$

### Rank

For the periods chosen above one even has $Q_*=|d_-|$.
For $a=S'$ the two identities $\tau^{S'}=3$ and
$\tau^{2p'}=4$ modulo 11 give $\tau^5=1$ there by coprimality.
For $a=S'+p'$ use $\tau^{10}=1$ modulo 11.
The divisor removed in (3) for period $q=5$ or $10$
divides $2^{2q}-1$. For $q=5$ this is $3\cdot11\cdot31$.
If $31\mid d_-$ then $3^6=2^4$ modulo 31 and the order
of two give $5\mid6S'-4p'=4p'+10\ell$, impossible.
For $q=10$ the extra factors are $5^2\cdot41$.
Here $p'$ is even, so $2^{S'}$ is a nonsquare and $3^{p'}$
a square modulo five. Modulo 41 the orders of two and three
are 20 and 8, so $41\mid d_-$ would imply $5\mid S'$ and
then $5\mid p'$. This proves the claimed loss of exactly 11.

We have $\Delta=|d_-|d_+$ and $\log d_+=(\log U)/2+O(1)$.
Thus $E_p=o(p)$ gives $Y/\log U\to1/2$.
In particular for the choices in Section 4 of the proof,
(9) forces $t=N/2$ for all sufficiently large lists.
The same holds for any choices in (4) with even $N$ and
$N B_*=o(p)$ by (7). The active factor is
$3^{p'}x^{N/2}-2^{S'}$. Indeed both sign factors are
irreducible by the degree divisibility in Section 3 of the
proof, and $Q_*\mid |F_1(1)|$ while $\gcd(d_-,d_+)=1$.

### Slopes on either side

Set $\gamma=(3\alpha-4)/(7-4\alpha)>0$. Then
$$
               S'-\alpha p'=(7-4\alpha)(\ell-\gamma r).
$$
For either desired sign choose consecutive continued-fraction
convergents $u/v,u'/v'$ of $\gamma$ with $v'>v$ and with
$u-\gamma v$ of that sign. Put
$$
                  (\ell,r)=a_1(u,v)+a_2(u',v').
$$
If $u$ is odd take $a_2=2$ and $a_1=3$ or 5.
Otherwise $u'$ is odd, so take $a_2=1$ and $a_1=2$ or 3.
In either case $\ell$ is odd and the two coefficients are
coprime. The determinant of the convergents is a unit, so
$\gcd(\ell,r)=1$. At least one choice gives $5\nmid p'$.
Indeed if $3v+4u$ is nonzero modulo five, the two choices
of $a_1$ give different residues. Otherwise $3v'+4u'$ is
nonzero modulo five by the same determinant.

The two convergent errors have opposite signs with decreasing
absolute values. Since $a_1>a_2$, the desired sign persists.
Also $|u-\gamma v|<1/v'$ and $p'\asymp v'$. This gives
infinitely many primitive laps on each side with
$|s-\alpha|=O(p^{-2})$. They have $Q>1$.
