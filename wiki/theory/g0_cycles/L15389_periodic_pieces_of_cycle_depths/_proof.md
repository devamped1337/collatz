---
name: theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof
desc: |
  A short return of the phase allows periodic extensions of the
  depth rows. A common recurrence extends their numerator data.
  The resulting path must follow the original lap, but the two
  paths would accumulate different numbers of halvings.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof

***

We prove [[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_index|L15389]].
Use binary $\log$ and natural $\ln$. Sections 1 to 4 prove
$p\le 4mLW$ using the actual size of the numerators. Section 5
bounds that size in terms of the denominator. The
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/short_polynomial|proof of (d)]]
uses Sections 1 to 5 and supplies the stronger denominator
estimate for the construction in Section 6.

## 1. Rows in residue order

Write $s=S/p$, $d=2^S-3^p$, and $A_{i+p}=A_i+S$. The positive
gaps satisfy $g_i=A_{i+1}-A_i$. Iterating the return equation
for $p$ steps gives the unique closing values
$$
 x_i=N_i/d,\qquad
 N_i=\sum_{j=0}^{p-1}3^{p-1-j}2^{A_{i+j}-A_i}.
$$
Here $d\ne0$ is prime to six. Each $N_i$ is positive and odd.
Since $2^{g_i}N_{i+1}=3N_i+d$, the gcd with $d$ is constant.
Write $x_i=X_i/Q$ in lowest terms with $Q>0$. The $X_i$ are
nonzero odd integers of either common sign, and
$$
 2^{g_i}X_{i+1}=3X_i+Q,\qquad g_i=v_2(3X_i+Q).
 \tag{1}
$$

Set $g=\gcd(p,S)$, $p'=p/g$ and $S'=S/g$. Rotate the lap so
$A_i-is$ is minimal at $i=0$, taking $A_0=0$. Choose any
unit $a$ modulo $p$ with $a\equiv S'\bmod p'$. Such a lift
exists by the Chinese remainder theorem. We can impose
$a\equiv1$ modulo each prime dividing $p$ but not $p'$, and
the other primes dividing $p$ are already excluded by
$\gcd(S',p')=1$. Put
$$
 \lambda=(a-S')/p',\quad u_i=(-ia\bmod p),\quad
 h_i=A_i-is=c(u_i)+(u_i\bmod p')/p',
$$
where residues are taken from zero and $c(u_i)=\lfloor h_i\rfloor$.
Indeed $u_i\equiv-iS'\bmod p'$ gives the fractional part,
and the $u_i$ run through all $p$ positions once.

For each integer $u\equiv u_i\bmod p$ put
$$
 B(u)=2^{c(u_i)-\lfloor u/p'\rfloor},\qquad V(u)=B(u)X_i.
$$
Both functions are nonzero dyadic rationals and translation
by $p$ multiplies both by $2^{-g}$. Write
$r_i=u_i\bmod p'$. Then $f_i=(S'+r_{i+1}-r_i)/p'$ is an
integer and $c(u_{i+1})-c(u_i)=g_i-f_i$. Since
$\lfloor u/p'\rfloor-\lfloor(u-a)/p'\rfloor=f_i+\lambda$,
equation (1) gives
$$
 B(u-a)=2^{g_i+\lambda}B(u),\qquad
 V(u-a)=2^\lambda(3V(u)+QB(u)).
 \tag{2}
$$

## 2. Choosing a common interval

Let the $m$ consecutive pieces have periods $q_1,\ldots,q_m$
with sum $R$. Cut at every multiple of $p'$ as required, so
$m\ge g$. Repeat the partition every $p$ positions. On each
translated piece the floor in $B$ is constant, so $B$ is
still the restriction of a periodic sequence of the indicated
period. Put
$$
 \begin{aligned}
 D&=\{q_1,\ldots,q_m\},\quad k=\#D,\quad w=\sum_{q\in D}q,\\
 W&=\sum_{j=1}^m\max(w,q_j\max D),\\
 H&=\max c,\quad M=\max_i|X_i|,\quad
 L=\lceil\log M\rceil+H+k+5 .
 \end{aligned}
$$
Here $\max D\le w\le R$, so $W\le wR$.

Suppose $p>4mLW$. Set $N=2mL-1<p$. On the circle of length
$p$ the $N+1$ distinct residues $ia\bmod p$, $0\le i\le N$,
have a neighboring pair at distance at most $p/(N+1)$.
Subtracting in increasing order of the time indices gives
$$
 na=bp+r,\qquad 1\le n\le N,\qquad 0<|r|\le p/(2mL).
 \tag{3}
$$
We have $|r|<p'$ since $m\ge g$. Thus the integer
$b'=bg-n\lambda=ns-r/p'$ satisfies $b'>n-1$, hence $b'\ge n$.

For an integer phase $u$ put
$$
 B_i(t)=2^{-i\lambda}B(u-ia+t),\qquad
 V_i(t)=2^{-i\lambda}V(u-ia+t).
$$
In particular $B_{i+1}(t)>B_i(t)$ and
$V_{i+1}(t)=3V_i(t)+QB_i(t)$ by (2).
Let $I=[0,w-1]$ and let $J$ be the smallest interval containing
$I$ and $I-r$, using integer points throughout. We choose $u$
modulo $p$ subject to two conditions.

* For $0\le i\le N$, if the piece at $u-ia$ has period $a_i$,
  all positions $u-ia+t$ for $0\le t<\max(w,a_i\max D)$
  stay in that piece. Each piece of period $q_j$ excludes at
  most $\max(w,q_j\max D)-1$ choices near its right end.
  This costs at most $W-m$ choices per row.
* For $0\le i<L$, all positions $u-ia+t$ for $t\in J$ stay
  in one piece. Since $N\ge L-1$, the first condition already
  covers $I$. Extending it by $|r|$ positions on one side costs
  at most $|r|$ more choices at each of the $m$ cuts.

The number excluded is at most
$$
 (N+1)(W-m)+mL|r|\le2mL(W-m)+p/2<p
$$
by (3) and $4mLW<p$. Fix a remaining $u$. In particular
$|J|=w+|r|\le p'$ by the mandatory cuts.

## 3. Extending the rows

For $0\le i\le n$ extend $B_i$ from the piece through $t=0$
with period $a_i$, writing $\widehat B_i$ for this extension.
Let $E$ shift $t$ forward by one and set
$$
 P(E)=\prod_{q\in D}(E^q-1).
$$
The recurrence $P(E)F=0$ has order $w$, integral coefficients
and extreme coefficients $\pm1$. Any $w$ consecutive terms
determine a solution in both directions. Every $\widehat B_i$
satisfies the recurrence. We claim that for all integer $t$,
$$
 \begin{aligned}
 \widehat B_i(t)&<\widehat B_{i+1}(t) &&(0\le i<n),\\
 \widehat B_n(t)&=2^{b'}\widehat B_0(t-r).
 \end{aligned}
 \tag{4}
$$
For each adjacent pair the first condition of Section 2 gives
at least $(\max D)\min(a_i,a_{i+1})\ge a_i a_{i+1}$ consecutive
terms where both extensions agree with the original rows.
This proves the inequality over a whole common period. By (3),
$$
 B_n(t)=2^{-n\lambda}B(u-bp+t-r)=2^{b'}B_0(t-r).
$$
The extensions agree with the two sides on $I$ by the first
condition at $i=n$ and the second at $i=0$. Since both satisfy
the recurrence, equality follows everywhere.

We next show that $V_0$ satisfies the recurrence on $J$.
Whenever $[t,t+w]\subseteq J$, the rows $B_i$, $0\le i<L$,
each satisfy it there by the second condition. Iterating
$V_{i+1}=3V_i+QB_i$ therefore gives
$$
 (P(E)V_L)(t)=3^L (P(E)V_0)(t).
$$
Write $v=u+\min J$. For each $t'\in J$, using $|J|\le p'$,
$$
 v_2(V_L(t'))\ge-L\lambda-\lfloor(u-La+t')/p'\rfloor
 >Ls-v/p'-1
$$
since $a/p'-\lambda=s$. Thus any nonzero value on the right
of the recurrence identity forces
$v_2((P(E)V_0)(t))>Ls-v/p'-1$, since $3^L$ is odd.
On the other hand the sum of absolute coefficients of $P$
is at most $2^k$. For $t'\in J$ we have
$|V_0(t')|\le 2^{H+1-v/p'}M$, so
$$
 |(P(E)V_0)(t)|\le 2^{k+H+1-v/p'} M.
$$
A nonzero dyadic rational $y$ satisfies $|y|\ge2^{v_2(y)}$.
Here $Ls-1>k+H+1+\log M$ by $s>1$ and the choice of $L$.
This proves vanishing at every such $t$.

Extend $V_0$ from $J$ to a solution $\widehat V_0$ on the
integers. Its valuations are bounded below by the minimum on
$I$, by integrality of the recurrence in both directions,
with $v_2(0)=+\infty$. Define
$$
 \widehat V_{i+1}=3\widehat V_i+Q\widehat B_i
 \qquad(0\le i<n).
$$
All these rows satisfy the recurrence and agree with $V_i$
on $I$. Since $\widehat V_0$ agrees with $V_0$ on $I-r$ too,
(3) and the same translation as in (4) give
$$
 \widehat V_n(t)=2^{b'}\widehat V_0(t-r).
 \tag{5}
$$
This holds first on $I$, hence everywhere by the recurrence.

## 4. Two counts of the halvings

For $j\ge0$ and $0\le i\le n$ put
$$
 B'_{jn+i}=2^{jb'}\widehat B_i(-jr),\qquad
 V'_{jn+i}=2^{jb'}\widehat V_i(-jr).
$$
Equations (4) and (5) give agreement at the shared endpoints.
The $B'_\tau$ are strictly increasing powers of two, and
$$
 V'_{\tau+1}=3V'_\tau+Q B'_\tau .
$$
At dates $jn$ the valuations of $V'$ tend to infinity by
$b'\ge1$ and the uniform lower bound for $\widehat V_0$.
Fix $\tau$ and choose $\ell=jn>\tau$ with
$v_2(V'_\ell)>\log B'_\tau$. Then
$$
 3^{\ell-\tau}V'_\tau=V'_\ell
     -Q\sum_{i=\tau}^{\ell-1}3^{\ell-1-i}B'_i.
$$
The first summand of the sum has uniquely smallest valuation
on the right because $Q$ is odd. Hence $V'_\tau\ne0$ and
$v_2(V'_\tau)=\log B'_\tau$. In particular the dyadic rational
$X'_\tau=V'_\tau/B'_\tau$ is an odd integer. It satisfies
$$
 3X'_\tau+Q=(B'_{\tau+1}/B'_\tau)X'_{\tau+1}\ne0 .
$$
The ratio of the powers of two is determined by the valuation
of the left side. Starting at $X'_0=V(u)/B(u)$, this is exactly
the deterministic path (1), including all its gaps.

After $p a_0$ blocks of $n$ steps, the path has made $n a_0$
whole laps. Thus $B'$ has grown by $2^{n a_0 S}$. Yet
$\widehat B_0$ has period $a_0$, so the definition gives growth
by $2^{b' p a_0}$. This contradicts $nS-pb'=gr\ne0$.
We have proved
$$
 p\le 4mLW .
 \tag{6}
$$

### One interval and reduction modulo the denominator

Write $\log^+ x=\max(0,\log x)$ and put
$$
 L_0=\lceil\log^+(M/Q)\rceil+H+k+5.
$$
We claim that
$$
 p\le mLw\qquad\text{or}\qquad p\le4mL_0W .
 \tag{7}
$$
Suppose $p>mLw$. For $0\le i<L$ require all $w+1$ positions
$u-ia+t$, $0\le t\le w$, to stay inside one piece in row $i$.
Each cut excludes at most $w$ starting phases per row, so
some $u$ works. The interval $[0,w]$ then has length at most
$p'$ in integer points. The vanishing argument of Section 3
on this interval gives $(P(E)V_0)(0)=0$, or
$(P(E)V)(u)=0$.

Put $F(z)=(P(E)V)(z)$. By (2),
$$
 F(z-a)=2^\lambda\big(3F(z)+Q(P(E)B)(z)\big).
$$
Hence $F(z)/Q$ is dyadic at every integer $z$. Indeed it is
zero at $u$, and the displayed identity propagates the property
under subtraction of $a$. This reaches every residue modulo $p$.
Translating by $p$ just multiplies $F$ by $2^{-g}$.

If $p>4mL_0W$, repeat Section 2 with $L_0$ in place of $L$.
For each $[t,t+w]\subseteq J$ the quantity
$(P(E)V_0)(t)/Q=F(u+t)/Q$ is dyadic. If this quantity is nonzero,
its valuation is unchanged by division by the odd integer $Q$,
so it is still greater than
$L_0s-v/p'-1$ by the argument of Section 3. Its absolute
value is at most $2^{k+H+1-v/p'}M/Q$. These bounds contradict
$L_0s-1>k+H+1+\log(M/Q)$ for a nonzero dyadic rational.
Thus $V_0$ again satisfies the recurrence on $J$. The same
extensions and the two counts in Section 4 give a contradiction,
proving (7).

## 5. Replacing numerator size by denominator size

Since $1<s<2$, each $f_i$ from Section 1 is 1 or 2.
Thus the integer depth in time order falls by at most one
per step. Every depth from $H$ down to zero occurs, and the
pieces together take at most $R$ distinct values. So $H+1\le R$.
Writing $U=\max(2^S,3^p)$ and using
$A_{i+j}-A_i=js+h_{i+j}-h_i$ in $N_i$ gives
$$
 M\le Qp\,2^{H+1}U/|d| .
$$

For large $p$ set $T=\lceil p^{1/100}\rceil$ and
$z=3^p2^{-S}$. If $|\ln z|>1/T$, then
$|d|/U=1-\exp(-|\ln z|)\ge 1/(2T)$.
Otherwise apply the elementary estimate in
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_proof|L15373, Section 2, (4)]]
with its $R=T$, $C=101$, $m=p$, $a=S$ and polynomial $z-1$.
Indeed $T^4\le p$ for large $p$, $p<S<2p\le T^{101}$,
and the polynomial has degree and height one. This gives
$|z-1|>\exp(-T^{65/4})$. Here $\max(1,z)\le e$, so
$$
 \log(U/|d|)=O(p^{13/80})=o(p^{1/4})
$$
in both cases.

Put $Y=\log Q$, $Z=p/(mW)$ and $E_p=\log(2p)+p^{13/80}$.
Since $k\le m\le R$, the numerator bound gives
$$
 L_0\ll R+E_p,\qquad L\ll Y+R+E_p.
$$
We always have $Z\ge p/R^3$ since $W\le wR\le R^2$. Thus
$E_p=o(R+Z)$ uniformly, by considering $R\ge p^{1/4}$ and
$R<p^{1/4}$ separately.

If $p\le4mL_0W$, then $Z\ll R+E_p$, hence $Z\ll R$ by
absorption. Otherwise (7) gives
$$
 p/(mw)\le L\ll Y+R+E_p.
$$
Here $p/(mw)\ge Z$, so absorbing the error gives
$p/(mw)\ll Y+R$. If $Y<R$ this again yields $Z\ll R$.
We conclude that
$$
 mWR\gg p\qquad\text{or}\qquad Y\gg\frac{p}{mw}.
 \tag{8}
$$
Bounded $p$ can be covered by the first alternative.
In either case $R+Y\gg p/(mW)$ and $R+Y\gg p^{1/4}$.
In particular on an integer lap $Y=0$, so $mWR\gg p$ and
$R\gg p^{1/4}$. No condition on the sign of $d$ was used.

## 6. Depth one with many disagreements at every lag

Let $p$ be a sufficiently large prime and take either rounding
$S=\lfloor p\log 3\rfloor$ or $S=\lceil p\log 3\rceil$.
Then $p<S<2p$ and $\gcd(S,p)=1$. Put
$$
 K=\left\lceil\frac{8\log p}{\log\log p}\right\rceil,
 \qquad n=\lceil16\log p\rceil.
$$
Choose $K$ distinct odd primes $q_j$ between $\sqrt{\log p}$
and $2n$. Indeed in $\binom{2n}{n}$ each prime $q$ occurs to
exponent at most $\lfloor\log_q(2n)\rfloor$, since each
$\lfloor2n/q^i\rfloor-2\lfloor n/q^i\rfloor$ is zero or one.
The largest binomial coefficient in the row is at least
$4^n/(2n+1)$. Hence there are at least
$(2n-\log(2n+1))/\log(2n)$ primes up to $2n$, enough even
after removing the first $\lceil\sqrt{\log p}\rceil$ integers.

Put $t_j=\lceil p(K+j)/(8K)\rceil$ for $0\le j\le K$.
On each $[t_{j-1},t_j)$, $1\le j\le K$, put $u$ in a set
$C$ exactly when $u$ is a nonzero square modulo $q_j$.
Take no other points in $C$. Set
$$
 u_i=(-iS\bmod p),\qquad A_i=\lceil is\rceil+\mathbf1_C(u_i).
$$
The base gaps of $\lceil is\rceil$ are 1 or 2. Each downward
change of the indicator starts at $u_i<p/4<S-p$, where the
base gap is 2. Each upward change ends at $u_{i+1}<p/4$.
Since $S-p<3p/4$, we have $u_i=u_{i+1}+S-p\ge S-p$,
where the base gap is 1. Thus all gaps lie in $\{1,2\}$. Their least
period is $p$, since a repeated shorter word would contradict
coprimality. We have $A_0=0$ and $A_i-is=u_i/p+\mathbf1_C(u_i)$
with minimum zero. In particular $c=\mathbf1_C$. The two outer
zero pieces have period one, so we can use
$$
 m=K+2,\qquad R=2+\sum_{j=1}^K q_j
       \ll (\log p)^2/\log\log p .
$$
Here $g=1$, so the only mandatory cut is at zero.
Since $\max D\le 2n$ and $w\le R$, we obtain
$$
 W\le mw+R\max D\ll(\log p)^3/\log\log p.
$$
Thus $mWR=o(p)$, so the second alternative in (8) gives
$$
 \log Q\gg \frac{p}{mw}\gg\frac{p(\log\log p)^2}{(\log p)^3}.
$$
For the claimed bound apply
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/short_polynomial|part (d)]]
with $\beta=3$ and $\eta=1$. Indeed $R\le(\log p)^3$ for
large $p$ and either rounding gives $|s-\log3|\le1/p$.
Thus
$$
 \log Q\ge(1-o(1))sp/m\gg p\log\log p/\log p .
$$

To count disagreements put
$$
 \mathcal E=\{p h_i:0\le i<p\}
   =([0,p)\setminus C)\cup(C+p)
$$
using integer points. For any $0<\ell<p$ and integer $b$, set
$r=\ell S-pb\ne0$. Since $p h_i-p h_{i+\ell}=r$ exactly at
agreements and the residues uniquely determine the indices,
$$
 \#\{i\bmod p:A_{i+\ell}-A_i\ne b\}
     =p-\#(\mathcal E\cap(\mathcal E+r)).
 \tag{9}
$$
The right side is unchanged under $r\mapsto-r$, so take $r>0$.
Every integer in $[0,\min(r,p/8))$ contributes to the
difference. It remains to handle $0<r<p/64$. In that range
each $u\in C\setminus(C+r)$ gives a missing point $p+u$,
since $p+u-r>p$.

Compare the two indicators at $u$ and $u-r$ inside
$[t_0,t_K)$. Their common range has length at least
$7p/64-O(1)$. Cutting at both sets of endpoints gives at
most $2K$ intervals. At most $K/4$ of the chosen primes
divide $r$, since each has logarithm at least
$(\log\log p)/2$ and their product over the divisors is
at most $r<p$. Intervals where both indicators use the same
prime dividing $r$ therefore cost at most
$(K/4)(p/(8K)+1)=p/32+O(K)$ positions.

For a common prime $q\nmid r$ let $\chi$ be its quadratic
character, zero at zero. Then
$$
 \sum_{x\bmod q}\chi(x)\chi(x+r)
 =\sum_{x\ne-r}\chi\big(x/(x+r)\big)
 =\sum_{y\ne1}\chi(y)=-1
$$
because the substitution is bijective onto the stated range.
Among the $q-2$ pairs with both signs nonzero, $(q-1)/2$
have opposite signs. Thus at least a third of a full period
disagree. For distinct primes $q,q'$ the Chinese remainder
theorem gives every ordered residue pair exactly once per
period $qq'$, even with the shift on one coordinate. Writing
$\delta_q=(q-1)/(2q)$, the disagreement fraction is
$$
 \delta_q(1-\delta_{q'})+\delta_{q'}(1-\delta_q)
 =\tfrac12(1-1/(qq'))\ge\tfrac13 .
$$
Losing at most $(2n)^2$ positions per interval costs $o(p)$
in total. Thus $\#(C\triangle(C+r))\ge5p/192-o(p)$.
Half of this count lies in $C\setminus(C+r)$. Together with
the initial interval bound this gives at least $p/100$
disagreements in (9), uniformly in the lag and the integer.

Finally each nonzero square mask has density at least a third
over its period, so $\#C\gg p$ after a total end loss $O(Kn)$.
Every point of $C+p$ differs by more than $p$ from every
point of $[0,p/8)$. The pair formula in
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_proof|L15373, (2)]]
therefore gives lag excess $D_{\rm ex}\asymp p^2$.
