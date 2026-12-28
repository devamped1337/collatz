---
name: theory/g0_cycles/L15584_rise_groups_in_positive_cycles/counts
desc: |
  Count exceptional powers from the separation estimate.
  Sum over group thresholds and check the constants at every
  size, using finite intervals and an algebraic tail.
tags: []
sources: []
created: 2026-12-26T20:35:17Z
updated: 2026-12-26T20:35:17Z
---

# theory/g0_cycles/L15584_rise_groups_in_positive_cycles/counts

***

Use the notation of the
[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_proof|scale argument]],
in particular its (8). All logs are binary. We give the
rounding details so that only small finite comparisons
remain for the [[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence/_index|exact checks]].

## 1. Sparse selections

For [[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_index|part (b)]]
all constants here may depend on $\rho,\theta$. Among
powers $J\ge2^{t/100}$ those below the required window
minimum in §2 of the proof cost $O(1+\log K)$ powers,
since $(t+3)2^{-t/100}$ is bounded. Now $m_0,s=O(K^2)$,
$N_0=O(K^3)$, $v=O(1)$, $b=O(K^3 L(K))$, and both $A$
and $1/\tau$ are polynomially bounded in $K$. Thus
$\log C_0,\log D_0=O(K^3L(K))$ and $G=O(K L(K))$.

The initial cutoff in (8) costs $O(K^3 L(K))$ powers.
From the remaining exceptional powers select the least,
removing it and all later ones with log ratio less than
$G$ to it. Repeat. There are fewer than $s$ selections,
each removing at most $\lceil G/\log\rho\rceil$ powers.
This proves (b) for all group counts.

For (c), $\rho=4,\theta=3/4$ satisfy the strict margin.
There are at least $t/3$ windows for all large $t$ by
counting powers up to $2^{t-4}$. Choose
$K=\lfloor c(\eta t/L(t))^{1/3}\rfloor$ with $c>0$
small enough to exempt at most $\eta t/6$ windows in (b).
In each of at least $\eta t/6$ remaining concentrated
windows we have $C n^\gamma>K-2$. Each such window
contains $n-1$ boundaries between groups strictly inside
the range of its rise numbers. These are disjoint counts
over windows, with total at most $m$. Summation proves
(c), reducing the implied constant for bounded $t$ since
$m\ge1$.

## 2. An integer charge for the triple ratio

For (a) let $N_K$ count powers of three $J$ with
$3J\le p/4$ whose window has more than $K$ groups.
For any positive integer $n$,
$$
                         m\ge\sum_{K=1}^n N_K .                  \tag{C1}
$$
A window with $j$ groups contributes at most its $j-1$
internal boundaries. A group crossing between windows
does not introduce another boundary within either window.

Write $l(x)=\lceil\log x\rceil$. For $K\ge2$ take $m_0,s,N_0$,
$v,b,A,M_0,\tau$ from case (a) of the proof, and use integers
$$
 \begin{aligned}
 d&=N_0(l(N_0+1)+l(1/\tau)),\\
 c&=1+d+N_0l(\lceil3A/2\rceil),\\
 e&=l(1+\lfloor4s A/M_0\rfloor),\qquad
 h=\lceil2d/(s-m_0)\rceil,\\
 B_K&=c+e+(s-1)h+2s+20 .
 \end{aligned}
$$
Then $d\ge\log D_0$, $c\ge\log C_0$, $h\ge G$ and
$c+e$ covers the initial log threshold in (8).
Already $c\ge N_0\ge42K>\log(10000K)$.
For $K=1$ put $B_1=20$.

For $t\ge65536$ we have
$$
            N_K\ge \frac{0.999t-B_K}{1.585}.                     \tag{C2}
$$
Indeed the available log interval ends at $\log(p/12)>t-4$
and starts at most at $\log(3900(t+3))+c+e$ for $K\ge2$.
There are at least its length divided by $\alpha$ minus one
powers. Among them at most $(s-1)\lceil h/\alpha\rceil$
can be exceptional by the same greedy argument. The loss in
log length from rounding the latter is at most $2(s-1)$.
Also $\log(3900(t+3))+8<0.001t$ at the starting value and
then by $(65540/65539)^{1000}<2$. These give (C2) when its
numerator is positive, and otherwise it is immediate.
For $K=1$ use just the lower cutoff $3900(t+3)$. One group
cannot cover $2J$ rises from log height below $0.589J$.

## 3. Bounds uniform in K

Write $L=L(K)=l(2K)$. We use
$$
 B_K\le(544L+1519)K^3,\qquad
 B_K\le(544L+1360)K^3\quad(K\ge49).                              \tag{C3}
$$
For $1\le K<49$ the displayed integer definition gives
the first bound by substitution. For larger $K$, $L\ge7$,
$v=2$ and
$$
 m_0\le5.81 K^2,\quad N_0+1\le10.46K^3,\quad
 2s^2/(s-m_0)\le47.2K^2.
$$
Use $m_0\le5.8K^2+1$, $s\le1.8m_0+1$ and
$s-m_0\ge4.64K^2$. Since $K\le2^{L-1}$,
$$
 l(N_0+1)\le3L+1,\quad
 l(\lceil3A/2\rceil)\le2L+14,\quad e\le3L+19 .
$$
For the last two use
$$
 A/K^2\le 4500\cdot5.81+(9016\cdot7+27018)/49^2=:a_0,
 \quad 1.5a_0+1/49^2<2^{16},\quad 4\cdot10.46a_0/0.432<2^{22}.
$$
Here $L/K^2\le7/49^2$, since for $L\ge8$ use
$K>2^{L-2}$ and $L/2^{2L-4}$ decreases.

Also $l(8m_0)\le2L+4$ and
$b\le8Km_0(2L+4)$ since $m_0 l(8m_0)\ge12$. Thus
$$
 1/\tau\le30387(2L+4)2^{6L}
          \le2^{6L+20+\lfloor L/16\rfloor}.
$$
The first coefficient suffices since
$2000\cdot10.46\cdot8\cdot5.81/64<30387$.
Check the second inequality for $1\le L\le47$ and then
increase $L$ by 16, doubling the right-hand coefficient
when $2L+4$ at most doubles.

Substitute in $B_K$. Bounding $(s-1)h$ by
$2sd/(s-m_0)+s-1$ gives, after division by $K^3$,
a coefficient of $L$ at most
$$
             10.46(11+1/16)+47.2(9+1/16)<544
$$
and a remainder at most
$$
 10.46\cdot35+47.2\cdot21+
      3\cdot10.46/49+60/49^3<1360 .
$$
The three copies of $s$ account for both ceiling operations.
We used $(3L+39)/K^3\le60/49^3$. This proves (C3).

## 4. Summation

The elementary comparison (1) in the proof gives
$m>1.35t$ for $t\ge200$ and $m>1.503t$ for $t\ge65536$.
For the first compare at 200 and check the successive
ratio using $(204/203)^{100}1.585^{135}<2^{100}$.
For the second use $2\cdot1.585^{1503}<2^{1000}$ and
$\log(56(t+3))<0.001t$ by §2.

Suppose $t\ge512 K^3 L(K)$. For $2\le K\le4$ the first
linear bound suffices. For $5\le K\le48$ evaluate
$$
 \frac1{1.585}\sum_{j=1}^K \max(0,0.999t-B_j)
$$
at the threshold. Each value exceeds $Kt/3$ by the
integer comparisons. Dividing the expression by $t$ gives
a nondecreasing function, proving the claim throughout.
For $K\ge49$, (C1) to (C3) and the sum of cubes give
$$
 \frac{m}{Kt}\ge
 \frac1{1.585}\left(0.999-\frac{544+1519/7}{512}
                   \frac{50^2}{4\cdot49^2}\right)>\frac13 .
$$

For the all-period bound write $D=14$ up to $t=2^{19}$
and $D=13$ above. For $t<200$ take the smallest positive
integer $m$ allowed by $2^t<56(t+3)1.585^m$ and check
$(14m)^3 L(t)>t^4$. In $2^{r-1}<t\le2^r$ we have
$L(t)=r+1$. For $200\le t\le2^{16}$ use
$(14\cdot1.35)^3(r+1)>2^r$ for $8\le r\le16$.

For $17\le r\le45$ divide each dyadic interval into
16 equal parts $(a,b]$. Use $1.503t$ where
$(1.503D)^3(r+1)>b$. Otherwise take $B'_j=B_j$ below
49 and $B'_j=(544L(j)+1360)j^3$ thereafter.
Take the longest initial list $1\le j\le n$ with
$B'_j<0.999a$ throughout. At both $v=a,b$ check
$$
          (r+1)\left(\frac{D}{1.585}
                  \left(0.999nv-\sum_{j\le n} B'_j\right)
                 \right)^3>v^4 .
$$
This suffices on the interval by (C1), (C2) and convexity
of $v^{4/3}$ against the affine expression after taking
cube roots. The left endpoint uses the same fixed $r+1$
as the open interval to its right.

Finally put $L=L(t)\ge47$ for $t>2^{45}$ and
$$
       C=544+3\cdot1519/47,\qquad
       u=(3\cdot0.999t/(CL))^{1/3}.
$$
We have $u\ge400$ by checking $t=2^{45},L=47$ and
doubling the lower endpoint in each subsequent band.
For $j\le u$, $L(j)\le L/3$ since $64u^3<2^L$.
Thus $B_j\le CLj^3/3$. With $n=\lfloor u\rfloor$,
$$
 \frac{1.585m}{t}\ge
 0.999\left(n-\frac{n^2(n+1)^2}{4u^3}\right)
 \ge0.999\left(\frac34u-\frac12-\frac1{4u}\right)>0.747u .
$$
The middle inequality follows by concavity in $n$ between
$u-1$ and $u$, with equal endpoint values. Since
$3\cdot0.999(13\cdot0.747/1.585)^3>C$, this gives
the claimed bound with 13 and finishes (a).

## 5. Long groups on a path

Use part (e) of the statement. In this section $v$ denotes
the path parameter, independent of the order grid in the proof.
Take powers of three $J$ with $J\ge300H$, $J\ge500R_k$,
$3J\le P$. Let $N'_j$ count those with at least $j$ long
group starts among rises $J+2$ through $3J$. These ranges
are disjoint, hence $b_k\ge\sum_{j\ge1} N'_j$. Every window
has at least one such start. A long group at its left edge
has fewer than $H+gJ$ remaining rises since it starts
or continues at log height at most $H+gJ<0.589J$. All short groups
together supply at most $J/500$.

For $j\ge2$ put $K=j$ if $k=1$ and $K=j+1$ otherwise.
If there are fewer than $j$ internal long starts, select
all clipped long groups. If one meets the first rise, there
are at most $j$ selected groups and no left complementary
piece. Otherwise there are at most $j-1$ groups. Thus at
most $j+1$ coordinates are needed including the initial one.
For $k=1$ neither boundary piece occurs and at most $j$
coordinates suffice. Hence (8) applies with the constants
of (a) once $J\ge10000K$.

Set $B'_1=20$ and $B'_j=B_K$ for the indicated $K$ when
$j\ge2$ (local notation). Then
$$
                    N'_j>(v-B'_j)/1.585.                       \tag{C4}
$$
Only $v\ge B'_j$ needs proof. Write $F=H+1+R_k$. The
log interval from $\log F+9$ through $\log F+v-2$ is
available. This proves the first case by counting powers.
For $j\ge2$ increase the lower endpoint by $c+e$ from §2.
This meets the initial requirement in (8). Remove at most
$(s-1)\lceil h/\alpha\rceil$ exceptional powers by §1.
The loss from endpoints and rounding beyond
$c+e+(s-1)h$ is at most $11+s\alpha<20+2s$. This gives
(C4), using $\alpha<1.585$.

For $k=1$ repeat §4 with $t=v$, $m=b_1$. Indeed (C4)
implies (C2) for these counts. The elementary path estimate
$\alpha^{b_k}>2^{v-1}$ gives the early comparison
$2^v<56(v+3)1.585^{b_k}$ for every $k$. Also
$1.504(v-1)$ exceeds $1.35v$ from 200 and $1.503v$
from 65536. This gives the same small and intermediate
bounds for all $k$ and handles $K\le4$ in the threshold
test.

For $k>1$, check
$$
        \sum_{j=1}^K\max(0,v-B'_j)>1.585Kv/3
$$
at $v=1024 K^3 L(K)$ for $5\le K\le48$. As in §4 this
persists above the threshold. From $K=49$, use (C3),
$L(K+1)\le L(K)+1$ and sum cubes through $K+1$ to get
$$
 \frac{1.585 b_k}{Kv}>
 1-\frac{8\cdot544+1519}{7\cdot1024}
       \frac{50^2\,51^2}{4\cdot49^4}>\frac{1.585}3 .
$$

For $2^{16}<v\le2^{45}$ use the same 16 slices per
dyadic interval as in §4. Take $D=19,14,13$ for
$r\le23$, $24\le r\le25$, $r\ge26$ respectively.
Skip a slice $(a,b]$ when $(1.503D)^3(r+1)>b$.
Otherwise use the charges $B'_j$, replacing any $B_K$
for $K\ge49$ by its smaller-coefficient envelope in (C3).
Use the longest initial list through $n$ with each such
charge $\widehat B_j<a$. The exact checks give at $w=a,b$
$$
       (r+1)\left(\frac{D}{1.585}
        \left(nw-\sum_{j\le n}\widehat B_j\right)\right)^3>w^4 .
$$
Convexity gives the whole slice as before.

For $v>2^{45}$ let $L=L(v)$, $C=544+3\cdot1519/47$,
$u^3=3v/(CL)$. Then $u>400$ as in §4 and
$4(u+1)<v^{1/3}$ since $192(401/400)^3<47C$.
Thus $L(j+1)<L/3$ for $j\le u$, so
$B'_j\le CL(j+1)^3/3$. Summing through $\lfloor u\rfloor$
and bounding the cube sum by $(u+2)^4/4$ gives
$$
 \frac{1.585b_k}{vu}>
 1-\frac1{400}-\frac14(402/400)^4>0.742 .
$$
Now $3(13\cdot0.742/1.585)^3>C$, proving (e).

## 6. Powers of four on a path

In (f) the chosen groups give at most $K-1$ pieces
and at most $3J/4$ omitted rises. Use the fourfold data
of proof §2 for $J\ge10000K$. For proof §§4 to 6 take
$$
 m_0=15K^2,\qquad s=27K^2,\qquad D_f=14.4,\qquad M_0=1.102K.
$$
Take standardized thresholds $-3.8,x,-x-c_*$ with
$c_*=0.55$ and $-21\le x\le21$. The same tail integral
as in proof §4 gives
$$
 \frac{c_*-T(21)-T(21-c_*)}{42}
      -\exp(-2\cdot3.8^2/2.36^2)>1/200.
$$
The threshold sum is at least
$(1.20\sqrt{15}-3.8-c_*)\sqrt{m_0}>0.29\sqrt{m_0}>M_0$.
Thus use $199/200$ in place of $249/250$. The retained
fraction in the order grid exceeds $199/200+1/600$.
The ratio for the coefficient bound is then at most
$3\cdot600=1800$, so $3600$ replaces $4500$ in $A$.
With these substitutions (8) follows unchanged.

Use §2's $c,d,e,h,B_K$ with the same substitutions.
The powers below log threshold $c+e$ cost at most
$\lceil(c+e)/2\rceil$ and include any with $J<10000K$.
Each of fewer than $s$ selections removes at most
$\lceil h/2\rceil$ powers. The count is at most
$\lfloor B_K/2\rfloor$. Direct substitution gives
$B_K\le(1400L+4231)K^3$ for $2\le K\le26$, $L=L(K)$.

For $K\ge27$ the order grid has $v=2$ and $6\le L\le K$.
Use $N_0+1\le28K^3$, $A<2^{16}K^2$ and $K\le2^{L-1}$
to obtain
$$
 l(N_0+1)\le3L+2,\qquad l(\lceil3A/2\rceil)\le2L+15,
 \qquad e\le3L+26 .
$$
Also $l(8m_0)\le2L+6$, so as in §3
$$
 1/\tau\le105000(2L+6)2^{6L}
       \le2^{6L+22+\lfloor L/16\rfloor}.
$$
Check the last inequality through $L=47$ then increase
by 16. In $B_K/K^3$ the coefficient of $L$ is at most
$27(11+1/16)+(243/2)(9+1/16)<1400$ and the remainder
is at most $27\cdot39+(243/2)\cdot24+20<4000$.
Here $2s^2/(s-m_0)=(243/2)K^2$ and
$(3s+47+3L)/K^3<20$. This proves the count in (f).

For the consequence, there are at least $v_0/3$ admissible
windows for large $v_0$ by counting powers of four up to
$P/4$ from $300H$. Choose
$K=\lfloor(\eta v_0/(72000L(v_0)))^{1/3}\rfloor$.
Since $L(K)\le L(v_0)$ the bound just proved removes
fewer than $\eta v_0/6$ windows. In each of at least
$\eta v_0/6$ remaining concentrated windows,
$C n^\gamma>K-2$. Summing their disjoint starts gives (f).
