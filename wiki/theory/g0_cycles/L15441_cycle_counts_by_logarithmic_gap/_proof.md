---
name: theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_proof
desc: |
  Integrate a truncated reciprocal over disjoint periodic sites.
  Class translation gives a uniform exponent. Parity words give
  explicit constants and a finite repetition bound. Lattice
  triangles and one direction estimate handle short intervals.
tags: []
sources: []
created: 2026-12-26T08:11:18Z
updated: 2026-12-26T08:11:18Z
---

# theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_proof

***

For [[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]].
All cycles here are nonzero and counted once at their least
period. We use L15440 for the translated estimate, L15326(c)
for the explicit bound and the logarithm inputs specified
in Section 5 only for the period counts there. All denominators
are positive and reduced. Use $\ln$ for natural logarithms
and $\log_2$ for binary logarithms.

## 1. Returns and the logarithmic gap

For a binary word $v$ of length $P$ and weight $K>0$ put
$$
 D=2^P-3^K,\qquad
 S(v)=\sum_{i:\ v_i=1}2^i3^{\sum_{j>i}v_j}
$$
with indices starting at zero. On rationals of odd denominator
use the parity of the numerator. Write $T$ for halving on
zero and taking $(3x+1)/2$ on one. Composing the prescribed
branches gives $(3^K x+S(v))/2^P$, whose unique fixed point
is $x=S(v)/D$. Also $S(v)\equiv v_0\bmod 2$ and $D$ is odd,
so the first branch is the actual one. Its image is the
fixed point for the left rotation of $v$, by composition.
Iterating proves admissibility at every phase. The all-zero
word gives only zero.

All sites have the sign of $D$ and denominator prime to six.
Indeed $D$ is prime to six and every branch preserves any
reduced denominator prime to six. For such denominator $q$
the numerators follow $T_q$, with odd branch $(3n+q)/2$.
Conversely every nonzero cycle produces a word of positive
weight, so the same restrictions hold. A negative cycle has
all sites $x\le-1$. Both branches increase any $x\in(-1,0)$
strictly, and no rotation has a nonnegative site.

For a cycle $C$ take $P,K$ from its least lap. Multiply the
step ratios along the lap to get
$$
 A(C)=P\ln2-K\ln3
     =\sum_{x\in C,\ x\ {\rm odd}}\ln(1+1/(3x)),\qquad
 |A(C)|\le\sum_{x\in C}\frac1{2|x|}.                              \tag{1}
$$
For negative sites use $-\ln(1-u)\le u/(1-u)$ with
$u=1/(3|x|)\le1/3$. For positive sites $1/(3x)$ suffices.

## 2. Count cycles by counting sites

In any collection of cycles of denominator $q$ let $F(Y)$
count their sites with $|x|\le Y$. Distinct cycles are
disjoint. Each cycle with $|A(C)|\ge d>0$ contributes at
least one to the sum of $\min(1,1/(2d|x|))$ over all sites
by (1). Indeed either a single term reaches one or nothing
is truncated. Thus the number of these cycles is at most
$$
                 \int_0^1 F(1/(2dt))\,dt .                        \tag{2}
$$
Integrate the indicator of $t\le1/(2d|x|)$ at each site.
All terms are nonnegative, so this holds also for infinite
collections.

Take all cycles of denominator $q$. For each possible
fractional part $r/q$ their sites with $|x|\le Y$ have
numerators among $r+qI$ for an interval $I$ of at most
$1+2Y$ integers. These are periodic under $T_q$ and each
iterate is injective on the entire periodic set. Hence by
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440(b)]]
there are $O(1+Y^s)$ such sites per class with one absolute
$s<0.905947$. There are $\varphi(q)$ possible classes, with
$\varphi(1)=1$. Thus (2) gives
$$
 N_q(d)=\#\{C:\ {\rm den}(C)=q,\ |A(C)|\ge d\}
         \ll\varphi(q)d^{-s}\qquad(0<d\le1).                       \tag{3}
$$
The integral is finite since $s<1$. This counts every cycle
even if several of them share $P,K$.

## 3. An explicit bound from parity words

Write $p=\log_3 2$ and $h=H_2(p)$, where $H_2$ is binary
entropy. We use
$$
                 3/4<h<19/20,\qquad 2^h>5/3 .
$$
Indeed $306/485<p<12/19$ by integer powers. Entropy decreases
on $[1/2,1]$. Hence
$h>H_2(2/3)=\log_2 3-2/3>3/4$. The upper bound follows from
$$
            485^{20\cdot485}
              <2^{19\cdot485}306^{20\cdot306}179^{20\cdot179}.
$$
Finally $2^{3/4}>5/3$.

Suppose $q$ is prime to six and put $b=\lceil\log_2 q\rceil+2$.
Set aside the positive cycles with least numerator at most
$bq$. Their minima stay at or above themselves. By
[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326(c)]]
with $\eta=0.04$ there are at most
$$
 \frac{q}{3(1-h-0.04)}+2.1(bq)^{0.96}<70q                         \tag{4}
$$
such cycles. In fact $1-h-0.04>0.01$ and
$b^{0.96}q^{-0.04}\le3+25/(\mathrm e\ln2)<17$ by maximizing
$(\log_2 q)q^{-0.04}$, using $\mathrm e>2.7$, $\ln2>2/3$.

For each sign let $B(Y)$ count the remaining absolute
numerators $n=q|x|\le Y$ on that sign. The map on these
numerators is $T_q$ for the positive sign and $T_{-q}$
for the negative sign. We prove $B(Y)\le10Y^h$ for $Y>0$.

For $j\ge1$ the starts $1,\ldots,2^j$ have distinct $j$-step
parity words. Indeed an initial difference with exact power
$2^l$ dividing it has the same first $l$ parities, after
which the difference is odd. Among the words let $J$ count
ones. For $t=p/(1-p)>1$, the number with $3^J>2^{j-2}$ is
at most
$$
       (1+t)^j t^{-p(j-2)}=t^{2p}2^{hj}<2\cdot 2^{hj}
$$
by summing $t^J$. Here $t^{2p}<(12/7)^{24/19}<2$.

For all other words from the retained cycles the absolute
numerator after $j$ steps is at most $2^{j-1}$.

* On negative cycles the additive corrections only decrease
  the magnitude, giving an upper bound $3^J$.
* On positive cycles with $j\le2b$, each odd factor in the
  multiplicative correction is at most $1+1/(3b)$. Thus the
  bound is $3^J\exp(2/3)<2^{j-1}$.
* For positive cycles with $j>2b$, moving all odd steps to
  the end maximizes the additive term. Interchanging an odd
  then an even step for even then odd changes that term from
  $q/4$ to $q/2$ before the remaining branches. Thus the
  bound is $3^J+q(3/2)^J$. Both terms increase with $J$.
  At $u=(j-2)p\ge J$ we have $q\le2^u$ since
  $u>(j-2)/2>\log_2 q$. Hence the sum is at most
  $2\cdot3^u=2^{j-1}$.

Injectivity on the retained cycles gives
$$
               B(2^j)\le B(2^{j-1})+2\cdot 2^{hj}.
$$
Induct from $B(1)\le1$, using $5/2^h+2<5$, to obtain
$B(2^j)\le5\cdot2^{hj}$. Rounding $Y\ge1$ up to a power
of two gives the claim. Below one there are no numerators.

Consequently $F(Y)\le20(qY)^h$ on the retained cycles of
both signs. In (2) the result is at most
$20(q/(2d))^h/(1-h)\le400(q/d)^h$. Adding (4) gives
$$
                      N_q(d)\le70q+400(q/d)^h .                    \tag{5}
$$
This also holds when $q$ has a factor two or three, by the
denominator restriction.

## 4. Reduced rows and a finite search

A reduced row $(n,k)$ has coprime positive coordinates.
Say it occurs through denominator $Q$ if some word of length
$cn$ and weight $ck$, for some integer $c\ge1$, has
$$
                   |D|/\gcd(|D|,S(v))\le Q .
$$
By Section 1 the word gives a cycle. The least period divides
$cn$ and the word repeats its least lap, so its least pair
is $(an,ak)$ with $a\mid c$. Conversely a least lap realizes
its own reduced row. Each cycle therefore determines one row
and $|A(C)|=a|n\ln2-k\ln3|$. In particular a lower bound
$d$ on the reduced gap implies the same bound on the full
gap. The number of occurring rows with this restriction is
at most $\sum_{q\le Q}N_q(d)$. By (3) and (5) this sum is
$$
         \ll Q^2 d^{-s},\qquad
         \le 70Q^2+400Q^{1+h}d^{-h}\qquad(Q\ge1,\ 0<d\le1).
                                                                    \tag{6}
$$

There is a finite bound on the necessary $a$ even without
the exclusions in (4). Count all absolute numerators of one
sign in $B(Y)$, and put $R=2^{2b}$. For $Y\le R$ use
$B(Y)\le Y$. The recursion of Section 3 for $j>2b$ holds for
all cycles and gives $B(Y)\le R+10Y^h$ for $Y>R$ by the
same geometric sum. Thus (1) gives for every cycle of that
sign and denominator
$$
 \begin{aligned}
 |A(C)|&\le\frac q2\int_1^\infty B(Y)Y^{-2}\,dY\\
       &\le\frac q2\left(\ln R+1+\frac{10 R^{h-1}}{1-h}\right)
        \le q(b+101).
 \end{aligned}
$$
It suffices to search
$$
        1\le a\le Q(\lceil\log_2 Q\rceil+103)/d                    \tag{7}
$$
and the words of length $an$ and weight $ak$ for a row with
reduced gap at least $d$. This bound applies to the least lap.
Repetitions of an admitted word can have arbitrary length.

### A cutoff on the ratio

At the parameters of
[[research/kills_and_linear_floor/open_leads|open lead 6]]
put $m\ge100000$ integral, $Q=2^{\lfloor m/100\rfloor}$,
and require $w=2^n/3^k-1\ge2^{-\lfloor m/2\rfloor}$.
Then $n\ln2-k\ln3=\ln(1+w)\ge d=2^{-\lfloor m/2\rfloor-1}$
by $\ln(1+w)\ge w/(1+w)$. The first bound of (6) gives
$o(2^{0.4729735m})$ since $0.02+s/2<0.4729735$.
The second gives
$$
        70\cdot2^{0.02m}+800\cdot2^{0.4945m}<2^{0.4946m}
$$
since $2^{0.0001m}\ge1024$. This bounds even the number
of rows, hence also the number of exceptional lengths.
In the stated range $2^m\le n<512m\,2^m$ there are finitely
many candidate rows since $3^k<2^n$. Formula (7) makes the
exceptional set computable, without a practical runtime bound.

### No cutoff on the ratio

Suppose instead that $n\le H$, or take $k\le H$.
The rows with reduced gap less than $d$ lie in the strip
$|n\ln2-k\ln3|\le d$ cut by $0\le n\le H$ or $0\le k\le H$.
The parallelogram has area $O(Hd)$ and contains the origin.
Distinct reduced rows have distinct slopes. Ordered by slope,
consecutive rows give triangles with the origin of disjoint
interiors, each of area at least $1/2$ by the integer
determinant. Thus these rows number $O(1+Hd)$.
For $H\ge Q^2$ take $d=(Q^2/H)^{1/(1+s)}\le1$. By (6)
the total is
$$
                 \ll Q^{2/(1+s)} H^{s/(1+s)} .                    \tag{8}
$$
At $Q=1$ this is $o(H^{905947/1905947})$. For $Q\le H^{1/100}$
it is $o(H^{925947/1905947})$, since $(s+0.02)/(1+s)$
increases strictly with $s$. At $H=512m\,2^m$ the fixed
strict exponent margin absorbs the polynomial factor in $m$.
This gives $o(2^{(925947/1905947)m})$ even without any gap
cutoff in that range.

## 5. Multiplicities and moving intervals

Assume, only for the next two estimates, that for some $w\ge2$
and $c>0$
$$
       |j-p\log_3 2|\ge c|p|^{-w}\qquad
                   (j,p\in\mathbb Z,\ p\ne0).                     \tag{9}
$$
For cycles of denominator $q$ with $K\le H$, if $|A(C)|\le1$
then $P\ll H$ for $H\ge1$. Hence (9) gives
$|A(C)|\gg H^{-w}$, also true when $|A(C)|>1$. By (3) the
number of cycles, including multiplicities at a single pair,
is $O(\varphi(q)H^{sw})$, uniformly in $q$.

For integer cycles consider distinct pairs $(K,P)$ with one
specified coordinate in an arbitrary interval of length
$H\ge1$. Here we use the geometry of
[[theory/g0_cycles/L15015_periods_in_short_intervals/_proof|L15015]]
on a two-sided strip. Take any finite selection of $M$ such
pairs with $M$ sufficiently large. With
$d=C M^{-1/s}$ and $C$ a sufficiently large fixed constant,
(3) leaves at least $M/2$ points in the strip
$|P\ln2-K\ln3|<d$. With the interval restriction, its area
is $O(Hd)$ and both coordinate spans are $O(H)$.

* If the selected points in the strip are noncollinear,
  triangulate their convex hull using them all as vertices.
  Take a triangulation at the extreme points and insert the
  remaining ones, splitting edges or triangles. There are
  at least $M/2-2$ triangles, each of area at least $1/2$.
  Thus $M\ll Hd$, giving $M\ll H^{s/(1+s)}$.
* Otherwise take the primitive lattice direction $(j,p)$
  of the line. We have $p\ne0$ since $2d<\ln3$ for large $M$.
  The extreme points are at least $M/2-1$ steps apart.
  Thus $|p|\ll H/M$ and
  $(M/H)^w\ll |p|^{-w}\ll |j-p\log_3 2|\ll d/M$.
  It follows that $M\ll H^{w/(w+1+1/s)}$.

Since $w>1+s$, the latter bound covers both cases. It is
uniform in the location of the interval. This argument counts
distinct pairs with repeated slopes allowed. It does not
bound the number of cycles at each such pair by a constant.

The substitution $w=731707/177750$ uses the exponent
$7.275656/1.422-1$ before rounding in the last estimate of
the proof of `lem_irrationality_log3_2` in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`.
We state it as the precise hypothesis (9). Both powers are
strictly increasing in $s$, and at $s=0.905947$ they are
$$
 \frac{662887761529}{177750000000}<3.729327,\qquad
 \frac{662887761529}{1001669840779}<0.661783
$$
respectively.

### Explicit counts of positive integer cycles

A separate route uses two existing bounds on $|P\ln2-K\ln3|$.
At $q=1$ on the positive sign we need no exclusion in (4).
Indeed the estimate $q\le2^{(j-2)p}$ works already for
$j\ge2$ and at $j=1$ both words satisfy $3^J>2^{j-2}$.
Thus $F(Y)\le10Y^h$ for this sign. Use $1/(3x)$ in (1),
hence $F(1/(3dt))$ in (2). Since $3^h>3^{3/4}>2$,
$$
             N_1^+(d)\le\frac{10}{3^h(1-h)}d^{-h}
                         <100d^{-h}.                               \tag{10}
$$
Write $C^+(H)$ for the number of positive integer cycles
with $K\le H$, including $\{1,2\}$. The following estimates
are relative to the respective logarithm bounds and their
certificate inputs.

* By [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]],
  $|A(C)|>2^{-53}K^{-79/19}$. For $H>1$ this yields
  $C^+(H)<2^{57}H^{79h/19}<2^{57}H^{3.95}$ by (10),
  since $100\cdot2^{53\cdot19/20}<2^{57}$.
* By [[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|L13505, Corollary 6.2]],
  $|A(C)|>(\ln2)/(8230 K)$ through $K\le2^{8192}$.
  For $1\le H\le2^{8192}$ this yields $C^+(H)<2^{20}H^h$
  since $100(8230\cdot3/2)^{19/20}<2^{20}$.

## 6. A crossing that passes the four-bit test

The proposed conclusion in
[[research/kills_and_linear_floor/open_leads|open lead 6]]
fails if applied to all coprime ceiling rows. Take
$(P,K)=(67,42)$. They are coprime and
$3^{42}<2^{67}<2\cdot3^{42}$. Put
$$
            X=\frac1{2^{67/42}-3},\qquad
            f=\frac1{3(2^{67}/3^{42}-1)} .
$$
We have $46<X<47$ by comparing $(3n+1)^{42}$ with
$2^{67}n^{42}$ at $n=46,47$. Also $f<1$.

The crossing $31\to47$ passes with $G=4$. The first
$P-G=63$ steps from $y=47$ have 38 odd departures and
end at $z=8$. Thus $a=42-38=4$ and
$$
            \left\lfloor\frac{4\cdot47}{3^4}\right\rfloor
                 =\left\lfloor\frac8{2^{4-2}}\right\rfloor=2 .
$$
Through $\lceil4\log_2 67\rceil=25$ steps the states are
$$
 \begin{aligned}
 &47,71,107,161,242,121,182,91,137,206,103,155,233,\\
 &350,175,263,395,593,890,445,668,334,167,251,377,566 .
 \end{aligned}
$$
All exceed $X$ and $f$. Thus there is no later crossing in
this window and no fall below $f$, although $T^{67}(47)=2$.
Also $41\to62$ passes, with 38 odd departures to $z=10$,
giving floors 3 and 2. Its only later crossing in the window
is $31\to47$, which passes.

This does not address the restriction to upper records.
Indeed $65/41<67/42$ and $2^{65}>3^{41}$.

### Finite scope of the crossing check

For all ceiling rows $P=\lceil K\log_2 3\rceil$ with
$2\le K<1636$ and $3^K<2^P<4^K$, including noncoprime rows,
the complete list of survivors $(P,K,y)$ is
$$
       (10,6,8),\ (12,7,5),\ (64,40,47),\
       (67,42,47),\ (67,42,62).                                   \tag{11}
$$
Here a survivor passes the floor and odd count tests and
has no fall below $f$ or later failed crossing through
$\lceil4\log_2 P\rceil$ steps. The
[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence/_index|evidence]]
enumerates the odd $x<X$ through $K=105$, testing $y=T(x)>X$
and each subsequent crossing directly. Use $P$ equal to
the bit length of $3^K$ and compare $(3x+1)^K$ with $2^Px^K$
for the cutoff. The strict row restriction excludes $(4,2)$.

For $K\ge106$, $A=P\ln2-K\ln3$ satisfies $0<A<\ln2<0.7$.
From $\exp(t)>1+t$ at $t=\pm A/K$,
$$
               50<\frac K{3A}-\frac13<X<\frac K{3A} .
$$
A passing crossing has $y>X$ and $0\le a\le4$, so
$\lfloor4y/3^a\rfloor\ge2$. Hence $z=T^{P-4}y$ is at
least 4. The orbit of the crossing start $x$ cannot reach
1 through $P-3$ steps and these steps include
$1+K-a\ge K-3$ odd departures.

Use the table below. The last two rows are conditional
extensions, each from the same lower endpoint. In every row
$u/v<\log_2 3<l/n$, $lv-un=1$ and $v+n$ is the exclusive
upper endpoint on $K$. Thus a fraction with denominator
$K<v+n$ cannot lie strictly between these neighbors. Indeed
the positive integers $Pv-Ku$ and $Kl-Pn$ would give
$K=n(Pv-Ku)+v(Kl-Pn)\ge v+n$. Consequently $P/K\ge l/n$
and $X<n/(3(l\ln2-n\ln3))$, which gives the listed bounds.

| Range of $K$ | $u/v$ | $l/n$ | $X$ less than | Delay or odd term bound |
| --- | ---: | ---: | ---: | ---: |
| $[106,147)$ | $84/53$ | $149/94$ | $2^{12}$ | $150$ steps |
| $[147,306)$ | $84/53$ | $401/253$ | $2^{15}$ | $194$ steps |
| $[306,1636)$ | $1054/665$ | $1539/971$ | $2^{19}$ | $295$ steps |
| $[1636,10781274)$ | $16785921/10590737$ | $301994/190537$ | $2^{40}$ | $507$ odd terms |
| $[1636,6586818670)$ | $9809721694/6189245291$ | $630138897/397573379$ | $46645791847966786687$ | $2480$ ordinary steps |

The first three delay maxima follow by ascending induction
on starts below the indicated powers of two. Follow each
start to its first smaller integer and add its known delay
to 1. The maxima are below the respective minimum $P-3$,
namely $166,230,482$. This proves (11).

For the fourth row assume every positive odd start below
$2^{40}$ reaches 1 with at most 507 odd terms including 1.
This is the bound in the
[[research/g1_tower/power_saving_count_l13523/evidence/_index|retained census]].
It rules out $K-3$ odd departures before a first 1.
For the last row assume every positive start below the
displayed integer reaches 1 in at most 2480 ordinary steps,
counting $3x+1$ and its following halving separately.
That assumption would follow from the reported delay record
in the same source. The ordinary delay at the displayed
integer itself is 2480. Its record status is a separate
input. The shortcut delay is no larger than the ordinary
one, and $P-3\ge2590$ here. Each of the two hypotheses thus
extends (11) separately through its indicated range.
