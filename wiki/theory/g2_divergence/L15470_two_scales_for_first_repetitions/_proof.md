---
name: theory/g2_divergence/L15470_two_scales_for_first_repetitions/_proof
desc: |
  Compare the profile at a shortest normalized repeat date
  with one of least covered fraction. Charge coverage to the
  end of the preceding mark. Two projections onto the same
  pair of lower limits cannot both hold.
tags: []
sources: []
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/L15470_two_scales_for_first_repetitions/_proof

***

We prove the finite assertion of
[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/_index|L15470]]
first. The compactness and interval argument adapts
[[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/_proof|the method of L15100, Sections 1–6 and 10]]
to signed numerators with a varying odd denominator. Its arithmetic
input is Proposition T3 on repeated summands in
`paper/parts/p07_machinery/separation_lemmas.tex`.
All logarithms are binary. Put
$$
 C=\frac{301}{50},\quad b=\frac{3419}{2000},\quad
 r=1+b,\quad \theta=r/b,\quad k=b/(2r),\quad K=b(b+2).
$$
Since $3^{3419}<2^{5419}$, we have $\log 3<\theta$.

## 1. Finite prefixes and limiting profiles

Write $x_0=m$, $x_{i+1}=x_i/2$ for even $x_i$ and
$x_{i+1}=(3x_i+Q)/2$ for odd $x_i$, with $Q$ a positive odd integer.
Let $B(n)$ be the first start of a length-$n$ parity word having an
earlier occurrence. It exists by finiteness of the alphabet. It is
nondecreasing since equality at length $n+1$ implies equality at
length $n$. For two starts, a match of length $n$ is equivalent
to congruence of their numerators modulo $2^n$. Indeed the difference
on matching branches is multiplied by $1/2$ or $3/2$ at each step,
and both numerators of these multipliers are odd.

Suppose the finite assertion fails. For $j=2,3,\ldots$ choose
$N=N_j\ge j$, $1\le Q=Q_j\le N$ odd, and an integer $m=m_j$
with $|m|\le Q2^N$ violating it for $M=2j$ and $\delta=1/j$.
Thus the first $\lfloor(1+C)2jN\rfloor$ inputs are distinct and
$B(n)\le C_j n$, $C_j=C+1/j$, for $N\le n\le 2jN$.
Mark just the intervals
$$
                    [B(n),B(n)+n),\qquad N\le n\le jN .
$$
Both copies fit inside the distinct prefix, since
$(1+C_j)jN\le (1+C)2jN$. Write $U(H)$ for the length of the union
of the marks in $[0,H)$.

Call integer scales $L=L_j$ interior when $N/L\to0$ and
$L/(jN)\to0$. We allow subsequences. Define $A,y$ to be the infima
of the limits along interior scales of $B(L)/L,U(L)/L$, respectively.
Such scales exist, for example $L=\lfloor\sqrt j\,N\rfloor$.
Both ratios are bounded and each infimum is attained on a
subsequence by diagonal selection. At stage $h$ take a larger index
with $N/L,L/(jN)<1/h$ and the value within $1/h$ of
its infimum. Multiplying an interior scale by factors bounded above
and bounded away from zero and rounding preserves interiority.

On any interior scales take limits $f,W$ of the linear interpolations
at $i/L$ of
$$
           \frac{\log(|x_i|+Q)}L,\qquad \frac{U(i)}L .
$$
Indeed, with $a_i\in\{0,1\}$ the parity,
$$
 |x_i|+Q \le 2(|x_{i+1}|+Q)\le 3(|x_i|+Q),\qquad
 \left|2(|x_{i+1}|+Q)-3^{a_i}(|x_i|+Q)\right|\le 2Q .
$$
These follow from the two branches and the triangle inequalities
for $|3x_i+Q|$. Thus the profiles are equicontinuous, and
$\log(|m|+Q)=o(L)$. We can take a subsequence converging
uniformly on compact intervals. Then $f(0)=0$, $f\ge0$ and
all its secant slopes lie in $[-1,1/b]$. Both $W(v)$ and
$v-W(v)$ are nondecreasing, with $W(0)=0$, $W(v)\ge yv$.

On every fixed scaled time interval the inputs are eventually
distinct. The log increment differs from $a_i\log 3-1$ by
$O(Q/(|x_i|+Q))$. The total absolute error is
$O(Q\log(1+L/Q))=o(L)$, by summing from magnitude zero and
using at most two inputs at each magnitude. For matching words
with scaled starts tending to $i\le s$ and width tending to $d>0$,
we therefore have
$$
 \max(f(i),f(s))\ge d,\qquad
 f(i+d)-f(i)=f(s+d)-f(s).                                    \tag{1}
$$
The first inequality holds since the initial difference is
nonzero and divisible by the power of two with exponent the
match length $dL+o(L)$. Call a start of height at
least $d$ high. This applies to overlapping copies and even to
$i=s$ in the limit. In particular $A\ge b$ by the upward slope.

## 2. Coverage charged to one positive interval

For $f(u)=0$ and $f>0$ on $(u,v)$,
$$
                  v-u\le\theta(v-W(v)).                       \tag{2}
$$
The coverage here includes the marks before $u$.

Use the prefix of length $H=\lfloor vL\rfloor$. Drop all marks of
width below $\epsilon L$, confined to the first
$(1+C_j)\epsilon L$ dates. Of those remaining that cross $H$,
retain the earliest one, truncated at $H$. Among those contained
in the prefix take a minimal subcover of their union. No point lies
in three of these last intervals since two with extreme endpoints
would cover the third. Thus at most $1+2v/\epsilon$ marks remain.

Take integer endpoints $l,h$ obtained by rounding two fixed scaled
dates strictly inside $(u,v)$, with $l<h$. Split $[l,h)$ into a
bounded number of pieces of length at most $\eta L$ for fixed
$\eta>0$. Represent each by its earliest occurrence in the prefix.
A representative entirely inside a retained mark could be translated
into the earlier copy, contradicting earliest occurrence. So every
intersection with a retained mark lies within $\eta L$ of an end
of the mark. The representatives' union has length at most
$$
 H-U(H)+(1+C_j)\epsilon L+2(1+2v/\epsilon)\eta L .             \tag{3}
$$
Cut this union at every representative endpoint and pull these cuts
back to the actual pieces. Each resulting cell of the union may
supply the word for several pieces.

Write $J_i=\sum_{0\le j<i}a_j$, $D_i=2^{i-l}3^{J_l-J_i}$.
For a cell of width $g$ with word $V$, set
$$
 w_p=\sum_{0\le j<p}V_j,\qquad
 z(V)=\sum_{\substack{0\le p<g\\V_p=1}}2^p3^{-1-w_p}.
$$
Then $3^{w_g}z(V)$ is a nonnegative integer at most
$\sum_{p<g}2^p3^{g-1-p}<3^g$. On $[l,h]$ we have
$|x_i|\ge2^{cL}$ for some $c>0$, since $Q\le N=o(L)$.
Hence the sign $\sigma$ of $x_i$ is constant there, since a change
of sign would require a magnitude at most $Q$. Telescoping
the branch equations gives, with $i$ running over starts of the
subdivided actual pieces using cells $V_i$,
$$
 D_h|x_h|=|x_l|+\sigma\sum_i D_iQz(V_i),\qquad
 \frac{D_h|x_h|}{|x_l|}
   =\prod_{\substack{l\le j<h\\a_j=1}}
                    \left(1+\frac{Q}{3x_j}\right).
$$
The product differs from one by $O(LQ2^{-cL})$. Thus each
$D_iQz(V_i)$ is exponentially small in $L$ relative to $|x_l|$,
since these terms are all nonnegative.

Omit zero terms. Use one generator $Qz(V)$ per remaining cell
with multiplier $D_i$ on every use. For fixed meshes, extract a
subsequence with fixed sign, numbers of cells and pieces, and
incidences. All logarithmic heights are $O(L)$, and denominators
have only primes 2 and 3. The repeated summands estimate T3
applies to positive endpoints $|x_l|,|x_h|$, exponents
$h-l,J_h-J_l$, and fixed coefficients $\sigma$. It gives
$$
 h-l\le\log|x_l|+
 \sum_V \log^+\bigl(|Qz(V)|\,|Qz(V)|_2\,|Qz(V)|_3\bigr)+o(L).
$$
The sum counts each generator once. Here $|p|_p=1/p$.
Clearing the power of three bounds a summand by
$\log Q+g\log 3$. Thus (3) bounds the sum by $\theta$ times
its right side plus $o(L)$. Divide by $L$ and move the two
fixed dates to $u,v$ respectively. The initial height vanishes.
Send $\eta$ to zero at fixed $\epsilon$ and then $\epsilon$
to zero, proving (2).

## 3. Two choices of width

Put $Z=1-y$. We first have
$$
                         y\le 1-b/(C-b)<0.61 .
$$
If every profile is positive at 1, every profile is positive at
all positive dates by changing scale. Then (2) on $(0,1)$ gives
$y\le1/r\le1-b/(C-b)$. Otherwise take a profile with $f(1)=0$.
For any $d>\max_{[0,1]}f$, take the mark of width
$\lfloor dL\rfloor$ and pass to limiting starts. The high
start is after 1, so $Cd\ge1+bd$. Thus the maximum is at least
$1/(C-b)$. Its positive component lies in $[0,1]$, has length
at least $r/(C-b)$ by the two slopes, and has length at most
$\theta Z$ by (2). This proves the bound.

Merge touching or overlapping marks into components before
taking limits. At interior integer dates $H$ attaining the
limiting fraction $y$, move back to the start of the component
if covered, or forward to the next component start if in a gap.
Either move can only decrease the fraction. The backward move
stays at or above $H-U(H)$, comparable to $H$ since $y<1$.
The forward move stays below or at $C_j H$ since the mark of
width $H$ starts at $B(H)>H$ eventually by $A\ge b>1$.
The new starts $s$ are interior, so $U(s)/s\to y$.

The first component starts by $C_jN$. At any interior component
start $s$ take the last preceding width $n$ with $B(n)<s$.
The starts are nondecreasing and the ends strictly increasing,
so $B(n+1)=s$ and
$$
                        U(s)=U(B(n))+n.
$$
Indeed the mark of width $n$ covers everything from $B(n)$ to
the last end before $s$. Also $s/C_j-1\le n\le s$, so $n$
and $B(n)$ are interior. At the selected starts it follows that
$Cy\ge1+Ay$. In particular $y>0$.

Now use two choices of interior widths $n$ as scales $L$.
Take limits $R=\lim B(n)/n$ and $P=W(R)$ by further extraction.
$$
\begin{array}{ll}
 \mathrm{I} & \text{Take widths attaining } A,\quad R=A.\\
 \mathrm{II} & \text{Take the last preceding widths at starts attaining }
                  y,\quad P+1\le Cy .
\end{array}
$$
In II the bound follows by dividing the coverage identity by $n$.
In either case
$$
          A\le R\le C-1/y,\qquad P\ge yR .
$$
The two profiles may differ. Both have a limiting mark $[R,R+1]$
and its match. Only the lower limits $A,y$ are shared in the argument.

## 4. The high copy at each scale

Put $H=b-ry>0$. Given a zero $u$ of $f$ and a match at $s\ge u$
of width $d>0$, a high start at or after $u$ gives $s\ge u+bd$.
Otherwise the high earlier copy starts at $i$ in a positive
component $(w,z)$ ending by $u$. It has $i\ge w+bd$ and
$i+d\le z$ by the slopes. Descending to zero after $i+d$ and
using (1) gives
$$
 \theta Zu\ge z-w\ge(b+2)d+f(s+d)-f(s).
$$
Here the upper bound uses (2). Since $f(s)\le(s-u)/b$,
$$
                            s\ge Kd-Hu.                        \tag{4}
$$

Take $u$ to be the last zero at or before $R$. The second
case at $(s,d)=(R,1)$ would force $rZR\ge K$ and hence
$$
 C\ge 1/y+K/(rZ)\ge (1+\sqrt{K/r})^2>C.
$$
The middle step is Cauchy–Schwarz with $y+Z=1$, and the strict
comparison follows from $(C-1-K/r)^2<4K/r$.
Thus a high start $h$ lies in $[u+b,R]$ and $f(R)>0$.

Write $D=R-b$. We claim
$$
      0\le u\le D,\qquad yR\le P\le(1-k)D+ku\le D.           \tag{5}
$$
Take $v$ to be the first zero after $R$ or $R+1$, whichever comes
first, with $R+1$ used if no zero follows. Since $[R,v]$ is
marked, (2) gives $P\le R-(v-u)/\theta$. When $v<R+1$,
$f(R)\le v-R<1$, so $h$ is the earlier start. Then $h+1\le v$
and $f(h+1)\ge1-(v-R)$ by (1). Descent requires
$v\ge h+2-(v-R)$. Thus $v-u\ge r+(D-u)/2$, also true at
$v=R+1$. This proves (5).

Using I gives $A\ge b/Z$. Therefore
$$
           1/y+b/Z\le C,\qquad 0.26<y<0.61,\qquad 2.2<A<4.5.
$$
Indeed $1/y+b/(1-y)$ decreases up to $0.26$ and exceeds $C$
there. Now use $b/Z\le A\le C-1/y$.

## 5. Two preceding components

Let $\lambda$ be the limiting start of the component containing
the mark at $R$. Then $P=R-\lambda+W(\lambda)$, and (5) gives
$Z\lambda\ge b$. Every positive limiting component start is
interior in the unscaled variables, so its last preceding mark
has positive limiting width as in Section 3. For the mark
preceding $\lambda$ write $q,t$ for limiting width and start.
As before,
$$
 \lambda\le Cq,\quad t\ge Aq,\quad t+q\le\lambda\le R,\quad
 q\le1,\qquad P=R-\lambda+q+W(t).                              \tag{6}
$$
A positive discrete gap is allowed to shrink to zero here.

For a general mark $(s,d)$ with a high start in $[u+bd,s]$,
let $\mu>0$ be its limiting component start and $e,l$ the
preceding width and date. Thus $0<e\le d$, $l\ge Ae$ and
$\mu\le Ce$. When $l<u$,
$$
       \mu\le J_0(bu+s-bd)/r,\qquad J_0=\frac C{r+Ay}.          \tag{7}
$$
If $l+e\le u$, then $\mu\le Cu/(1+A)\le J_0u$ by $AZ\ge b$.
Otherwise $l<u<l+e<u+d<u+bd$. Since $f(l)\le u-l<e$,
the earlier copy is high in a positive component $(w,z)$
ending by $u$. Also $z-W(z)\le l-W(l)\le Zl$ by monotonicity
up to $l$ and full coverage between $l$ and $u$. Use the
growth bound from $l+e$ to the high start at or before $s$.
As in Section 4 we get
$$
 \theta Zl\ge z-w\ge(b+2)e+f(l+e)-f(l)
                \ge(b+2)e+d-(s-l-e)/b-u+l .
$$
Rearranging gives $bu+s-bd\ge r(re+yl)\ge r(r+Ay)e$,
proving (7).

Use these scalar bounds for $0.26\le y\le0.61$,
with $D_*=C-1/y-b$,
$$
 \frac{ZC D_*}{r+by/Z}< b,\qquad CZ^2D_*<br,\qquad
 \max(1,rZ/b)D_*<1+\frac{br}{CZ}.                             \tag{8}
$$
The [rational check](evidence/main.py) bisects the closed
$y$ interval until all three comparisons hold on each part.
Use $Z$ and $y/Z$ at the left endpoint and $D_*$ at the right
endpoint. These maximize $Z,D_*$ and minimize $y/Z$, so the
tests suffice. All 93 resulting intervals pass.

If $t<u$, (7) at $(R,1)$ gives $\lambda\le J_0D$ since
$u\le D$. This contradicts $Z\lambda\ge b$ by the first
bound in (8), using $A\ge b/Z$ and $D\le D_*$. Thus $t\ge u$.

Suppose no high start of the mark at $t$ lies at or after $u$.
As in Section 4,
$$
             \theta Zu\ge(b+2)q+f(t+q)-f(t).
$$
If $t+q\le h$, use $f(t+q)\ge1-(R-t-q)/b$ and
$f(t)\le(t-u)/b$ to get $(rZ-1)u+D\ge r^2q$.
Since $rZ>1$, $u\le D$, and $q\ge b/(CZ)$, this contradicts
the second bound in (8). If $t+q>h$, descent from $h$ gives
$f(t+q)\ge1-D+u$, while $f(t)<q$. Hence
$D+(\theta Z-1)u\ge1+rq$, contradicting the third bound.

Thus a high start lies in $[u+bq,t]$. In particular $u<t+q\le R$,
so we can apply (2) at $t+q$, where $W(t+q)=W(t)+q$. This gives
$$
                  t\ge u+bq,\qquad rW(t)\le t-bq+bu .         \tag{9}
$$
Keeping $W(t)$ in this last bound uses coverage at the actual
end of the preceding mark.

## 6. Three cases for earlier coverage

Let $\tau$ be the limiting start of the component of the mark
at $t$. At least one of the following holds.
$$
 \begin{aligned}
 W(t)&\ge (1+by)t/C+yu,\\
 W(t)&\ge (1+Ky)t/C-yHu,\\
 W(t)&\ge t-ZJ_0(bu+t-bq)/r.
 \end{aligned}                                                \tag{10}
$$
Indeed $W(t)=t-\tau+W(\tau)\ge t-Z\tau$. If $\tau=0$ this
proves the third inequality by (9). Otherwise take preceding
width $e$ and date $l$. If $l<u$, (7) at $(t,q)$ gives the
third inequality. For $l\ge u$, either $l\ge u+be$ or
$l\ge Ke-Hu$ by Section 4. Substitute in
$W(t)\ge t-\tau+e+yl$, using $e\ge\tau/C$. Since
$1+by\le1+Ky<C$, setting $\tau=t$ only lowers each
resulting bound. This gives the first or second inequality.

## 7. Elimination on a shared box

Consider a closed box $[a,A_+]\times[y_-,Y]$ for $(A,y)$.
Discard it if $a>C-1/Y$ or $A_+<b/(1-y_-)$. On either scale put
$$
       v=R/q,\quad x=u/q,\quad z=t/q,\quad
       w=W(t)/q,\quad p=P/q.
$$
Here $q\ge b/(CZ)>0$. Equations (5), (6), and (9) imply
$$
 \begin{gathered}
 z\ge a,\quad z\ge x+b,\quad x\ge0,\quad rw\le z-b+bx,\\
 p\ge y_-v,\qquad p\ge1+w+\max(0,v-C).
 \end{gathered}                                                \tag{11}
$$
In particular the last bound uses $\lambda\le\min(R,Cq)$.

For each of the three alternatives we have two simultaneous
bounds $w\ge Lz+Gx+E$. Use $(L,G,E)=(y_-,0,0)$ and one
of the following rows from (10),
$$
 \left(\frac{1+b y_-}{C},y_-,0\right),\qquad
 \left(\frac{1+K y_-}{C},-Y(b-r y_-),0\right),\qquad
 \left(1-\frac{J}{r},-\frac{bJ}{r},\frac{bJ}{r}\right),
 \qquad J=\frac{(1-y_-)C}{r+a y_-}.
$$
The second row uses $0\le yH\le Y(b-r y_-)$, and in the third
$J\ge ZJ_0$ multiplies a nonnegative $bx+z-b$.
All three $L$ are positive, since $J/r\le C/r^2<1$.

On each scale obtain $p\le mv+dx$ as follows.

**I.** Here $R=A$. Put $D_0=1-b/A_+$. Then (5) gives
$$
       x\le D_0 v,\qquad m=(1-k)D_0,\qquad d=k.
$$

**II.** Put $F=CY-1>0$. Then $P\le F$, so $1/q\ge p/F$.
Substitute in $p\le(1-k)(v-b/q)+kx$ to get
$$
          m=\frac{(1-k)F}{F+b(1-k)},\qquad
          d=\frac{kF}{F+b(1-k)} .
$$
Since $R\ge a$ and $R-u\ge b$, we also have
$p\le Fv/a$ and $p\le(F/b)(v-x)$.

**Both scales.** Each of these bounds $p\le m'v+d'x$
with $0\le m'\le1$ gives
$$
                         1+w\le Cm'+d'x
$$
by (11), since $m'v-\max(0,v-C)\le Cm'$. Use the main
bound and whichever of the additional bounds on II satisfy
this slope condition. On I use also
$1+w\le p-v+C\le C+(1-1/D_0)x$, since
$p\le D_0v$ and $v\ge x/D_0$. On either scale if $y_->m$,
then $v\le dx/(y_--m)$ by the main bound and $p\ge y_-v$.
Substitute into the main bound to get
$1+w\le y_-dx/(y_--m)$.

For each row $(L,G,E)$ insert $w\ge Lz+Gx+E$ into the
bounds on $1+w$. This gives affine upper bounds on $z$.
Also by (11) require
$$
                  (1-rL)z\ge(rG-b)x+b+rE .
$$
Use this as a lower or upper bound on $z$ according to the
sign of $1-rL$, or directly as a constraint on $x$ when it
vanishes. Include $z\ge a$ and $z\ge x+b$. Compare every
lower bound with every upper bound, leaving only inequalities
$c x\le f$ with $x\ge0$. Test them at the largest lower
bound for $x$, including zero. A violation there excludes
this alternative on this scale.

**Exact check.** Start with $[2.2,4.5]\times[0.26,0.61]$.
Apply the range test at the beginning of this section, then
test II and I in that order. If one scale has all three
alternatives excluded, discard the box. The variables
$v,x,z,w,p$ need not agree between scales. If the box
remains, bisect the $A$ interval when its width exceeds
seven times the $y$ width, and otherwise bisect the $y$
interval. The [exact calculation](evidence/main.py) covers
the starting rectangle with 374 closed boxes, excluding
13 by range, 260 on II, and 101 on I. Since both scales must
occur for the same $(A,y)$, this is a contradiction.

## 8. Density on one orbit

Fix an infinite orbit of distinct numerators. For a fixed
$0<c<C+\delta$ take
$$
                 N=\left\lfloor\frac{cX}{(C+\delta)M}\right\rfloor .
$$
Eventually $Q\le N$ and $|m|\le Q2^N$. Apply the finite
assertion and take $n\in[N,MN]$ with $B(n)>(C+\delta)n$.
Every integer $h$ in $[n,(C+\delta)n/c]$ lies in $[1,X]$
and has $B(h)\ge B(n)>ch$. There are at least
$(C+\delta-c)N/c$ such integers. Divide by $X$ and take the
lower limit. Applying the finite assertion also at arbitrarily
large $N$ gives the claimed lower bound on the upper limit
of $B(n)/n$.
