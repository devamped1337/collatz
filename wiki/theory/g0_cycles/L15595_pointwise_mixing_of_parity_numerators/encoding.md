---
name: theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/encoding
desc: |
  Recover a phase from a list of corrections. Control
  long pieces by congruences on the next bits or by
  the spacing of corrections within the block.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/encoding

***

We prove (5) of the [[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/_proof|frequency argument]]
on each fixed block of $L$ bits, using its notation.
All sites here are local to the block. Write $Y_i=d y_i$
for its centered integer numerator and
$e_l=(\lg l-155)_+$.

## 1. A list determining the phase

Start at $h=0$. While $h<b$, put
$$
 t=\nu_2(Y_h)\le b-2,\qquad T=h+t,\qquad T'=\min(T,C).
$$
Up to $T'$ compare the centered evolution with
$$
      w_i=2^{h-i}3^{\sum_{h\le a<i}B_a}y_h,\qquad z_i=y_i-w_i .
$$
Here $d w_i$ is integral, with the same residue modulo
$d$ as $Y_i$, so $z_i$ is integral. Take the last $j$
from $h$ to $T'$ with $z_j=0$.

If $j=C$, terminate without recording a new pair.
Otherwise record $(l,\kappa_j)$ with $l=j-h+1$, then
continue at $h=j+1$. There are two kinds of recorded ends.

* At a forced end $j=T<C$, $Y_j$ is odd, so $\kappa_j$
  is odd and nonzero.
* At an early end $j<T'$, $\kappa_j=2z_{j+1}$ is even
  and nonzero. Necessarily $B_j=1$ and
  $1/3<|w_j|<1/2$.

Thus the second entry is always among $\pm1,\pm2$.
For fixed bits, the recorded pairs determine the entering
phase. Across one piece,
$$
 2^lY_{j+1}=3^{\sum_{h\le i\le j}B_i}Y_h+2^{l-1}d\kappa_j .
$$
If the sum of recorded lengths is below $b$, termination
was at $C$. Include the remaining stretch to $C$ by
the same relation with zero correction, since $z_C=0$.
Equal lists thus force the difference of the entering
numerators to be divisible by $2^b$ and of absolute
value below $d$. They coincide.

Take $W=\sum (5+e_l)$ over recorded pieces. Their total
length is at least $\Delta+2$. Indeed a terminal omission
requires $h+t\ge C$ with $t\le b-2$. For $a$ recorded
pieces their total length is at most $a2^{155+\max e_l}$,
so $W\ge w_*$. For the upper sum, one symbol contributes
at most
$$
 4\sum_{l\ge1}2^{-32(5+e_l)}
       \le 4\cdot2^{155-160}\frac{32}{31}=\frac4{31},
$$
using a decreasing integral above $2^{155}$. Lists are
nonempty. Summing over all lengths of lists gives at
most $\sum_{i\ge1}(4/31)^i<1$, with no extra symbol
for termination.

## 2. A bound for disjoint successful trials

The past at $h$ includes the entering phase, preceding
bit if prescribed and bits before $h$. Call site zero
and each site immediately after a nonzero correction
eligible. For one list, at each eligible site choose
using only the past finitely many trials, each with
a fixed positive duration $a$ using the bits in $[h,h+a)$
inside the block, a reward $v\ge0$ and a success event measurable at its end.
Suppose
$$
 \sum_{\rm trials} 2^v\Pr(\text{success}\mid\text{past})
                 \le 2^\beta-1,\qquad \beta=q\mu/120.        \tag{8}
$$
For the maximum total reward $Z$ of disjoint successful
trials we have
$$
                   \mathbb E 2^{Z-\beta(K+1)}\le1 .          \tag{9}
$$
Indeed sum the exponentiated rewards over all disjoint
successful subcollections, discounting once by $2^{-\beta}$
per eligible site. The conditional expected sum on each
suffix is at most one by backward induction. At an
eligible start skipping costs at most one before its
discount. Selecting one trial and dropping discounts
strictly inside it costs at most its term in (8) by
conditioning at its end. This proves the induction,
and there are at most $K+1$ eligible sites. Equation (9)
allows pieces to be selected retrospectively.

We use two lists, each with reward $e_l/11$ and
$l\ge2^{155}$. At every eligible $h<b$ compute $t,T,T'$
as in §1, whether or not a recorded piece starts there.
The following estimates concern $U$, the sum of the
next $l-1$ bits under the original sampling law given
the past.

In I these bits are independent with variance at least
$3/16$. In II condition on the endpoints and a set of
alternate bits, leaving at least $\lfloor(l-3)/2\rfloor
\ge49l/100$ nonadjacent interior bits independent. Ratios
of their two possible weights are at most nine in either
direction by the two incident transitions. Thus their
conditional variances are at least $9/100$.
For an independent bit of variance $V$ the modulus
of its characteristic function at frequency $x$ in
turns is at most $\exp(-8Vx^2)$ for $|x|\le1/2$, by
squaring and using $\sin(\pi |x|)\ge2|x|$.
In either case the product is bounded by
$\exp(-882l x^2/2500)$. Fourier inversion gives
$$
 \max_u\Pr(U=u)\le 3/\sqrt l,\qquad
 \max_u\Pr(U\equiv u\bmod M)\le 4/\sqrt l
                     \quad(M\ge\sqrt l).
$$
Indeed the Gaussian integral is $\sqrt{2500\pi/(882l)}$.
The discrete average is bounded by this plus $1/M$ by
monotonicity on each half, and the same bounds hold
after removing the conditioning.

### Forced ends

When $T<C$ try $l=t+1$ if long enough. Read through
the $r_0=\lceil(\lg l)/2\rceil+2$ bits beginning at $T$.
The trial covers the piece and this tail. The bit at $T$
belongs to both and is read once. These bits fit since
$l<b$ and $T<C$. Require $y_T=w_T$ and
fewer than $2r_0/15$ corrections in this tail.

For fixed tail bits and proposed corrections, iterating
$2Y_{i+1}=3^{B_i}Y_i+d\kappa_i$ determines $Y_T$ modulo
$2^{r_0}$. On success $Y_T=(Y_h/2^t)3^U$ with an odd
prefactor. The order of three modulo $2^{r_0}$ equals
$2^{r_0-2}$, since $3^2-1$ has valuation three and each
further squaring raises it by one. Thus at most one
residue class of $U$ modulo $2^{r_0-2}\ge\sqrt l$ works.

Dominate the conditional tail distribution by unit mass
on either first bit followed by its usual transitions,
independently of the preceding string. This permits
the preceding residue estimate for each tail separately.
For $z=1/20$ the number of vectors under consideration
is at most
$$
 z^{-2r_0/15}\prod_{i=T}^{T+r_0-1}(1+(2+2B_i)z).
$$
There are at most two nonzero corrections on zero and
four on one. The probability of one at each subsequent
bit is at most $3/4$ given the past. The integral of
this bound under the dominating law is therefore at most
$2[z^{-2/15}(1+7z/2)]^{r_0}\le 2\cdot2^{.81r_0}$,
as $20^{200}(47/40)^{1500}<2^{1215}$.
Including the reward, $r_0\le(\lg l)/2+3$ and
$1/11<.095$ give the bound
$$
    8\cdot 2^{2.43-.095\cdot155}<.69\beta\le2^\beta-1 .
$$

### Early ends close to the cap or to the forced date

Put $H_l=\lfloor l^{2/5}\rfloor$ and $D_0=T'-h+1$.
For each long $l$ with $j=h+l-1<T'$ and $T'-j<H_l$,
read the piece through $j$ and test $1/3<|w_j|<1/2$.
This selects at most one value of $U$ since successive
magnitudes differ by a factor three. There are at most
$D_0^{2/5}$ lengths and each exceeds $D_0/2$. The sum
in (8) is bounded, when nonempty, by
$$
 D_0^{2/5}\,3\sqrt{2/D_0}\,(D_0/2^{155})^{1/11}
 \le 6\cdot 2^{-155/10}<.69\beta .
$$
This proves (8) for each list.

## 3. Charging the recorded lengths

Let $Z_1,Z_2$ be the respective maxima in (9). The
early pieces just tested are disjoint, so their excess
$\sum e_l$ is at most $11Z_2$.

Among long forced ends retain the first, omitting every
subsequent long forced end inside its tail, and repeat.
Retained tails are disjoint. The pieces of omitted ends
lie wholly in the retaining tail after its first site.
Their combined excess is at most $155r_0/2^{155}$ by
monotonicity of $(\lg x)/x$. If any were omitted then
$r_0\ge2^{155}$ and $e_l\ge2r_0-6-155\ge r_0$.
Thus each group's excess is at most $(2001/2000)e_l$.
A tail with at least $2r_0/15$ corrections pays for
this at most $6003/400$ per correction, since $e_l<2r_0$.
The other retained ends are successful trials. Alternating
these trials gives two disjoint subcollections, since the
second subsequent piece starts after the first tail.
Their groups cost at most $(22011/1000)Z_1$.

For each remaining long early end $j$, use the positions
$j+v$ for $1\le v\le H_l$. They are at most $T'$.
Their discrepancies are nonzero integers, with
$$
            1\le |z_{j+v}|<(1+(3/2)^v)/2 .
$$
A run of $a$ zero corrections from that site and ending
within these positions forces $2^a\mid z_{j+v}$.
At $v=1$ this gives $a=0$. For $v\ge2$ it gives
$(v+a+1)/v\le5/3$. For $2\le v\le14$ the respective
upper bounds for $a$ obtained from the displayed
inequality are
$$
    0,1,1,2,2,3,3,4,4,5,6,6,7 .
$$
For $v\ge15$ use $(3/2)^5<2^3$.

Split the log distance $\lg H_l$ into increments, starting
at $v=1$. Each run of $a$ zeros followed by one correction
advances $v$ to $v+a+1$. Any terminal run advances only
by $a$. The first step costs at most one, the terminal
part at most one, and each other complete increment
at most $\lg(5/3)<.737$. Since
$(2/5)e_l\le\lg H_l-2$, only the latter increments
need be charged.

For each such increment the previous and next correction
sites $u,q'$ are consecutive on the actual block. Charge
the increment $\lg(1+(q'-u)/(u+1-j))$ to $q'$.
If multiple ends use this pair, order them by their
endpoints. The last costs at most $.737$. For consecutive
ends $j<j'$ in this list, of lengths $l,l'$, we have
$u+1-j\ge l'$, $q'-u\le H_{l'}$, and $l'\le H_l$ by
disjointness of the pieces and containment of the pair.
Thus the earlier cost is at most $(l')^{-3/5}/\ln2$.
Going backwards these bounds decrease at least geometrically
by a factor two since $l\ge(l')^{5/2}$. Their sum is
below $.001$. Each $q'$ therefore pays at most $.738$,
so the total excess of these pieces is at most
$(5/2)\cdot .738K=(369/200)K$.

## 4. The exponential moment

Each symbol ends at a correction and $K\ge1$ by $L>b$.
With $A_1=22011/1000$ and $A_2=11$ we have proved
$$
 W\le(5+6003/400+369/200)K+A_1Z_1+A_2Z_2 .
$$
In both laws
$$
 5+6003/400+369/200+2(A_1+A_2)\beta<22.12,
 \qquad q\delta(A_1+A_2)<1 .
$$
As $K+1\le2K$ and $22.12\delta=\mu$, it follows that
$$
 q\delta W-q\mu K
 \le\sum_{j=1}^2 q\delta A_j(Z_j-\beta(K+1)).
$$
Apply Hölder with weights $q\delta A_j$ and the remaining
weight on one, using (9) for both lists. This proves (5).
