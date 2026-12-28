---
name: theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/_proof
desc: |
  Take a signed binomial difference before a tilted minimum.
  At small minima the next sign telescopes a normal density.
  At large minima it alternates along a progression even
  with both input cutoffs.
tags: []
sources: []
created: 2026-12-26T23:15:19Z
updated: 2026-12-26T23:15:19Z
---

# theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/_proof

[[theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/_index|..]]

***

For [[theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/_index|L15658]]
use the positive shortcut $T$, and write $\log$ for the binary
logarithm. Let $J_n(x)$ count odd departures before date $n$,
$\theta=\log 3$, $\gamma=1-\theta/2$, $c=\gamma\ln 2$, and
$\phi$ be the standard normal density. Put $\sigma=1/128$.

We first obtain a strict arrival estimate which allows a
restriction on the initial gaps in inverse order. This keeps
track of the error in replacing the size of a start by its
affine main term. In the application, the sign of the start
will supply a first difference of a binomial mass.

## 1. Inverse gaps with a mark

For an odd positive target $z$, call an arrival from $x$ in
$n$ steps strict if
$$
     T^n x=z,\qquad T^i x>2^{\sigma(n-i)}z\quad(0\le i<n).
$$
For odd starts use the inverse gaps $g_i\ge1$, beginning at
$x_0=z$. Set
$$
 \begin{aligned}
 h_i&=\sum_{b=1}^i g_b,& w_i&=3^i2^{-h_i},\\
 Y_i&=\tfrac13\sum_{b=1}^i w_b,& D_i&=1-Y_i/z,\\
 x_i&=(2^{g_i}x_{i-1}-1)/3=zD_i/w_i .
 \end{aligned}
$$
Use $h_0=0$, $D_0=w_0=1$. Integrality through $j$ gaps
is equivalent to $Y_j=z\bmod 3^j$, by successively reducing
at three. Each integral inverse is positive and odd with
the indicated gap. Check strictness at the odd sites only,
since each halving decreases the tilted height. With
$\alpha=\theta/(1-\sigma)$ one has on a strict path
$$
  w_i<2^{-\sigma h_i},\qquad h_i>\alpha i\quad(i\ge1),
  \qquad 1\ge D_i\ge D_*>0,\qquad
  D_i-D_j\ll2^{-\sigma i}\quad(0\le i\le j).                    \tag{1}
$$
Indeed $w_i=D_i z/x_i$, and the product formula
$D_i=\prod_{b=1}^i(1+1/(3x_b))^{-1}$ gives the absolute
lower bound by a geometric sum.

Let $F$ depend on the first $k$ inverse gaps with $|F|\le1$.
For $j\ge k$ set
$$
 V_j^F(n)=\sum_{\substack{\text{strict }j\text{ gaps}\\ h_j=n}}
                   F\, w_j/D_j .
$$
Suppress $z$ and omit the superscript for $F=1$, $k=0$.
Include $V_0=\delta_0$. With $p(g)=2^{-g}$ for $g\ge1$
and zero otherwise, convolve on the duration. For $j>2k$ set
$E_j^F=V_j^F-V_{j-1}^F*p$. We need, for all fixed $A,B\ge0$,
$$
       \sum_n (1+n)^B |E_j^F(n)|\ll_{A,B}(1+j)^{-A}            \tag{2}
$$
uniformly in the mark, $k$, and $z$.

We give the argument since a bound against smooth size tests
alone would lose the exact duration. Use the packing bound
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814 (5)]]
for a nonnegative function $G$ of period $3^a$,
$$
       \sum_{\text{strict }b\text{ gaps}}w_b G(x_b)
                 \ll b\,\operatorname{av}G,\qquad a\le b/400, \tag{3}
$$
where the mean is over a period. For $q$ free independent
gaps with law $p$, write
$$
 R_q(v,u)=3^q\Pr(Y_q=v\bmod3^q,\ h_q=u).
$$
For a trit $e$ the estimate
$$
 \operatorname{av}_{v\bmod 3^{q+1}}\sum_u
 \left|3^{q+1}\Pr(Y_q+3^q2^{-u}e=v\bmod3^{q+1},\ h_q=u)
                   -R_q(v,u)\right|\ll_A q^{-A}              \tag{4}
$$
uses the case of one extra trit in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814 (6)]].
To see the arbitrary power here, condition the extra digit
on the lower $q$ digits and $h_q$. Translation by $3^q2^{-u}e$
just permutes its values. The left side is the mean absolute
distance in sum norm from the uniform trit. By Cauchy–Schwarz
its square is at most $J_{q+1}(q)$ in the digit notation of
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, Step 1]].
There $F_h^{(1)}=J_h(h-1)$ is bounded by two, nonincreasing
for $h\ge2$, and $F_{12v}^{(1)}\ll(\ln(2v)/v)F_v^{(1)}$.
For fixed $a>2A+1$ integral iterate $a$ times from
$\lfloor(q+1)/12^a\rfloor$ for large $q$. This proves (4).

Follow the split in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, Section 3]]
with $q=\lfloor(j-1)/10000\rfloor$, $b=j-1-q$, and $j$
large. Fix a strict prefix of $b$ gaps, so $F$ is known.
Ignore the remaining strict inequalities for now. The free
$q$ gaps have total $u$, and the last gap is $g$. Its
legality prescribes the trit $e=2^{-g}\bmod3$ at the end
of the free gaps. Thus after removing the factor $w_b$ and
temporarily omitting the reciprocal $D$ corrections, the
extension weights on the two sides of the difference are
$$
 \begin{aligned}
 &p(g)3^{q+1}\Pr(Y_q+3^q2^{-u}e=x_b\bmod3^{q+1},\ h_q=u),\\
 &p(g)R_q(x_b,u).
 \end{aligned}
$$
Use fresh gaps for these probabilities. By (3)–(4) their
absolute difference summed over $g,u$ and the prefixes
with weights $w_b$ is $O_A(bq^{-A})$. This compares even
the exact totals $h_b+u+g$ with any bounded prefix mark.

The bad prefixes $h_b<(\alpha+10^{-4})b$ contribute
exponentially little on the comparison side. To see this
cut back $l=\lfloor b/1000\rfloor$ gaps. Strictness forces
$h_b-h_{b-l}<\alpha l+10^{-4}b<9l/5$ for large $b$.
Drop strictness after $b-l$ and use (3) for the next $l+q$
gaps, since $l+q\le(b-l)/400$. Averaging over the residue
at this cut pays exactly the geometric probability of the
constraint on the first $l$ of those gaps. Each extension
has one admissible residue modulo $3^{l+q}$. The probability
is exponentially small by the exponential moment bound for
a sum of geometric variables of mean two. By the comparison
above the other side costs every inverse power, also after
restoring strictness and the bounded reciprocal corrections.

On the good prefixes,
$$
 h_{b+i}-\alpha(b+i)\ge 10^{-4}b-(\alpha-1)i\gg b
                     \qquad(0\le i\le q+1).
$$
All integral extensions thus have $D_{b+i}=D_b+O(2^{-c_1 b})$
for some absolute $c_1>0$, and $2^{\sigma h_{b+i}}w_{b+i}$
is exponentially small. By (1) the remaining strict tests
hold. Replacing each reciprocal correction by $1/D_b$
costs exponentially little, since (3) bounds the mass of
all untested integral extensions on either side by $O(b)$.
This proves (2) for $B=0$. For $n>10j$ both absolute
masses are at most $D_*^{-1}3^j p^{*j}(n)$. The geometric
exponential moment $\mathbb E(4/3)^g=2$ pays for every
fixed power of $n$ on this tail, with exponential decay
in $j$. This gives (2), covering bounded $j$ as well.

## 2. The signed kernel and its mass

Let $U_z^F(n,j)$ sum $F(-1)^x z/x$ over all strict starts
with $j$ odd departures. The mark ignores initial halvings.
Each strict odd start admits any number of initial halvings,
and removing them preserves strictness. The sequence for
these halvings is $g(i)=2^{-i}(1-2[i=0])$ for $i\ge0$.
Set
$$
 B_n(j)=2^{-n}\binom nj,\qquad K(n,j)=B_{n-1}(j)-B_n(j),
 \qquad K(n,j)=\frac{n-2j}{n}B_n(j)\quad(n\ge1),
$$
with $B$ zero off its support, including negative duration.
Thus $K(0,0)=-1$. Summing geometric durations gives
$(g*p^{*j})(n)=K(n,j)$, for example by multiplying the
power series $(2s-2)/(2-s)$ and $(s/(2-s))^j$.
For $j\ge 2k$ set $E_{2k}^F=V_{2k}^F$. Iteration gives
$$
 U_z^F(n,j)=\sum_{a=2k}^j\sum_{h\ge0}
                     E_a^F(h)K(n-h,j-a).                     \tag{5}
$$
For $k=0$, (2) gives all absolute moments of $E_a(h)$,
uniformly in $z$. In particular $\sum_n V_j(n)$ is
uniformly bounded by telescoping. Hence the initial
marked row $V_{2k}^F$ also has bounded absolute mass.
Its tail past $20k$ satisfies the geometric estimate
used for (2).

Write $c_z=\sum_{a,h}E_a(h)$. Uniformly in $j,z$,
$$
             U_z(n,j)=c_z K(n,j)+O(n^{-3/2}),\qquad n\ge1.   \tag{6}
$$
For this calculation sum (5) over all $a$, using the zero
extension of the kernel. A unit change of either index of
$K$ costs $O(n^{-3/2})$ for $n\ge3$. Indeed in the Fourier
integral on $[-\pi,\pi]$ for $B_n$, each of the two differences
adds a factor $O(|t|)$, with the remaining power bounded by
$\exp(-c_2(n-2)t^2)$. Use this bound for $h\le n/2$, then
the moments of (2) for the tail. Here $a\le h$ on the
support of each error.

A head means a positive $z$ with $2^{\sigma i}T^i z\ge z$
for all $i\ge0$. These are odd. Let $P(x)$ be the site of
the first global minimum of the tilted height, and $\pi$ its
limiting law on uniform starts from
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
At every head,
$$
                          c_z/z=c\pi(z).                      \tag{7}
$$
Indeed $P(x)=z$ exactly for the starts of strict arrivals
to this head. A second strict visit would fail the strict
test at the first visit. By partial summation the limit of
$s\sum_{P(x)=z} x^{-1}(x/z)^{-s}$ as $s\downarrow0$ is
$\pi(z)$. Summing the initial halvings and using the odd
start formula of Section 1 gives this expression as
$$
 \frac{s(1+O(s))}{z(1-2^{-1-s})}
                 \sum_{j,n}V_j(n)2^{-s(n-\theta j)}.
$$
The factor $1+O(s)$ removes $D_j^{-s}$ by (1) in a
nonnegative sum. The last sum equals
$$
   \frac{\sum_{a,h}E_a(h)2^{-s(h-\theta a)}}
        {1-2^{\theta s}/(2^{1+s}-1)} .
$$
This follows by iterating the definition of $E$. On its
support $h-\theta a\ge1-\theta$ by strictness and the
possible single unconstrained gap. The numerator therefore
converges absolutely and tends to $c_z$. The geometric
ratio is below one for small positive $s$ and the denominator
is $2cs+O(s^2)$. This proves (7), including heads divisible
by three.

## 3. Cut at the last odd departure or earlier

Let $H>0$ be even, $B=2^{\gamma H}$, and $U=B2^{v_H}$
with $v_H/\sqrt H\to+\infty$. We will evaluate
$$
    \sqrt H\sum_{\substack{x\le U,\ J_H(x)=H/2\\
                              \text{lower test}}}
                         \frac{(-1)^{x+T^H x+1}}x .            \tag{8}
$$
Use either the endpoint test $T^H x\ge Y_H$ or the input test
$x\ge A_H B$. In the first case $Y_H=3$ or $Y_H\to\infty$
with $Y_H^{1-\eta}=o(\sqrt H)$. In the second case $A_H>0$,
$A_H^{1-\eta}=o(\sqrt H)$ and
$\log^+(1/A_H)=o(\sqrt H)$, where $\log^+ u=\max(0,\log u)$.
Here $\eta=1-h_2(1/\theta)>0$, using binary entropy $h_2$.

Every such path has an odd departure before date $H$.
Minimize $2^{\sigma i}T^i x$ up to and including its last
odd departure at an index **strictly below** $H$. Take the
first minimum. Its site $z$ is odd since a halving decreases
the tilted height. Write $r\ge1$ for the duration from $z$
to the terminal site. For this suffix put
$$
   y=T^r z,\quad l=J_r(z),\quad W_i=2J_i(z)-i,\quad
   t=\max\{i<r:T^i z\text{ odd}\}.
$$
Thus $t\ge0$. The prefix of duration $n=H-r$ with $j=H/2-l$
odd steps is strict, and the suffix satisfies
$$
                     2^{\sigma i}T^i z\ge z\quad(0\le i\le t).
                                                                  \tag{9}
$$
Conversely these two tests give precisely the chosen cut,
including ties. Keep $0\le j\le n$ and any required endpoint
test. Notice
$$
         n-2j=W_r,\qquad W_{r+1}-W_r=(-1)^{y+1}.
$$
By the inverse formula, including initial halvings,
$$
          x/B=D_j Z_r,\qquad Z_r=z\,3^l 2^{-r}.                \tag{10}
$$

Set $k=\lceil(\log(H+1))^2\rceil$. In the upper test and
any input lower test replace $D_j$ by $D_{\min(j,k)}$.
Each affected start lies within relative distance
$O(2^{-\sigma k})$ of the corresponding boundary $b$ by
(1). The total reciprocal mass of this interval is
$O(2^{-\sigma k}+1/b)$, since the partition counts each
start once. Both boundaries used are exponentially large.
The cost in (8) tends to zero. Every retained term now has
$x\ll U$, so the sum remains finite. For each pair $(z,r)$
retain the new size tests as the mark $F$, with the endpoint
test separate. Before the factor $\sqrt H$, its term is
$$
               \frac{W_{r+1}-W_r}{z}\, U_z^F(n,j).            \tag{11}
$$
For $j<k$ use just $j$ gaps in the mark. A pair contributing
zero may always be discarded.

All the marked sums are bounded absolutely by a constant,
since the total $V_j$ masses and the sum of initial halving
weights are bounded. When $n\ge c_3H$ with fixed $c_3>0$,
uniformly in these tests and for each fixed $M>0$,
$$
 |U_z^F(n,j)|\ll H^{-1}\exp(-c_4 W_r^2/H)+O_M(H^{-M})         \tag{12}
$$
for some $c_4>0$. For $j\le2k$ the absolute sum is at most
$D_*^{-1}3^j 2^{-n}\binom nj$ by counting parity words.
This is exponentially small. For $j>2k$ use (5) and discard
$h>\sqrt H$ by (2) and the initial row tail. On the other
terms $|2a-h|\le\sqrt H$. Apply
$B_m(i)\ll m^{-1/2}\exp(-c_5(m-2i)^2/m)$ for $m\ge1$,
from Stirling in the central half and the binomial
exponential bound elsewhere. The extra factor in $K$ gives
(12) after decreasing the exponent constant.

## 4. Summation outside long suffixes of heads

We show that after scaling, (11) contributes $o(1)$ except
from heads with $r>d/4$, where $d=\lfloor\log z\rfloor$.
In this step all sums over $z$ use positive odd integers.

First, for every fixed $M\ge0$,
$$
 \sum_{z\ \text{head}}\frac{(1+d)^M}z+
 \sum_{\substack{(z,r)\ \text{satisfying (9)}\\
                 z\ \text{not a head},\ r>d/4}}
                 \frac{(1+d+r)^M}z<\infty.                   \tag{13}
$$
For a site which is not a head, (9) forces
$t<\sigma^{-1}\log z$ since later weak inequalities are
automatic by positivity. Also $2^{r-t}y=3T^t z+1\le4\cdot2^t z$.
Thus $r\ll1+d$ in the second sum. For a head or for $t\ge d$
the condition at $d$ and
$$
                 T^i z\le 3^{J_i(z)}2^{-i}(z+2^i)
$$
give $J_d(z)\ge((1-\sigma)d-1)/\theta$. The displayed
upper bound follows by summing the positive affine offsets.
Since $(1-\sigma)/\theta>1/2$, the fraction of the shell
$[2^d,2^{d+1})$ with this property decays exponentially in
$d$. Indeed the first $d$ parities give a bijection on
residues modulo $2^d$. Adding $2^i$ preserves earlier
parities and flips the parity at $i$ by the odd numerator
of the slope.

If $t<d$, use the same bound at $t$, gaining a factor
$O(e^{-c_6 t})$. Positions $t+1$ through $\min(r,d)-1$
must all be even, giving an independent factor
$2^{1+t-\min(r,d)}$ by the same bijection. Their product
saves an exponential in $d$ for $r>d/4$. Polynomially many
choices of $t,r$ per shell in the second sum suffice. This
proves (13), with exponential decay in the shell index.

Nonheads with $r>d/4$ and $r\le H/2$ cost $O(H^{-1})$
before scaling, by (12)–(13). Those with $r>H/2$ cost
$O(H^{-2})$ by (13) and the absolute bound.

We next take **all** $z$ with $r\le d/4$ together. For
$d\le100k$ use (12) and the bounded reciprocal mass of
each shell. The cost before scaling is $O((1+k)^2/H)$.
For $d>100k$, $j>2k$, expand by (5) and discard
$h>d/4$. Its cost per pair before dividing by $z$
is $O_M((1+d)^{-M})$ for every $M$, by (2) and the
initial row tail. To sum this error at the required scale,
use the bound
$$
 |K(n-h,j-a)|\ll H^{-3/2}(1+r+h)^{3/2}.                        \tag{14}
$$
Indeed for $r+h\le H/2$ the imbalance is $W_r+2a-h$,
of absolute value at most $r+h$, and the binomial maximum
is $O(H^{-1/2})$. Otherwise (14) follows from $|K|\le1$.
Thus the discarded contribution is
$O_M(H^{-3/2}(1+d)^{-M})$ per pair before division by $z$.
The extra moments on the initial row tail are harmless
because $h>d/4>25k$.

For the other terms in (5), expand each $E_a^F(h)$
as the difference of its two defining measures, or keep
just $V_{2k}^F$ for the initial row. Fix a forward parity
word from $z$ of length $r$, and a strict inverse word of
length $h'\le h$ with $a'$ odd steps. In a convolution
term also fix the extra geometric duration $h-h'$.
For this pair of words the summation in $z$ consists of
one progression intersected with an interval, possibly
empty. In fact the forward word prescribes $z\bmod 2^r$,
and the inverse word prescribes $z\bmod 3^{a'}$ by
$$
                       x'=(2^{h'}z-b')/3^{a'}
$$
for its initial site. Here $b'$ is its fixed affine
numerator. Full divisibility implies integrality at
each inverse step by successive reduction modulo three.
The parity of the formula for an odd predecessor is odd,
and each halving in forward order uses an even predecessor.
Every inverse remains positive. The case of an empty
word just gives $x'=z$. The inequalities for strictness,
(9), the shell, and the endpoint are linear in $z$.
The mark has this property because $zD_k$ is $z$ minus
a constant determined by the inverse word. This reasoning
applies to both parts of every error row since each includes
at least $k$ inverse gaps.

Increasing $z$ by $2^r3^{a'}$ increases $y$ by $3^{l+a'}$.
Thus the terminal sign alternates. There is no condition on
its parity in (9) because the last departure was selected
before the endpoint. The strict weight after division by $z$
is $1/x'$, decreasing and at most $2^{-d}$. The alternating
sum therefore costs at most $2^{-d}$ before multiplying by
the kernel and any extra geometric probability. For fixed
$r,h$ there are $O(2^{r+h})$ pairs of words including the
weighted extra durations. Here $r+h\le d/2$. By (14) the
shell total is $O(H^{-3/2}(1+d)^4 2^{-d/2})$, apart from
the discarded tails.

For $j\le2k$ return to the strict words of length $n$,
including initial halvings. If $n>d/4$ the absolute bound
$D_*^{-1}3^j2^{-n}\binom nj$ is exponentially small in $n$.
Indeed $j/n<2/25$ and $h_2(2/25)+(2/25)\theta<1$, or
one can use $\binom nj\le(1+1/8)^n8^j$. Here $n>d/4$
and $r\le d/4$ also give $n>H/2$. Otherwise the same
progression argument with the full inverse word applies,
as the initial parity is fixed by the word and the marked
gaps are known. There are at most $2^{r+n}\le2^{d/2}$
word pairs. In this case $H\le d/2$, so summing the
shell bounds still costs exponentially little in $H$.
This proves the assertion of this section.

## 5. The sign at the endpoint

It remains to sum over heads $z$ with $r>d/4$. By (13)
the heads with $d>\epsilon H$ cost exponentially little
even counting $H$ dates with the absolute bound, for
every fixed $\epsilon>0$. For the others a contributing
pair has
$$
              W_r\ge c_7 r-C(1+d)-b_H,\qquad c_7>0,\qquad
              b_H=o(\sqrt H),                                 \tag{15}
$$
with absolute constants. In the endpoint test $y\ge3$
for large $H$. The path stays outside $\{1,2\}$, and
$y\le z2^{-r}(10/3)^l$ since each odd site is at least
three. Thus one may use $c_7=2/\log(10/3)-1$ and $b_H=0$.
In the input test the marked cutoff implies $Z_r\ge A_H$,
giving
$$
 W_r\ge(2/\theta-1)r-(2/\theta)(\log z+\log^+(1/A_H)).
$$
Take $\epsilon$ small. Since $|W_r|\le H-r$ on valid
indices, (15) gives $n\gg H$. By (12) the sum over $r$
in absolute value, after multiplying by $\sqrt H$ and
before division by $z$, is $O(1+d)$. Indeed up to
$2(C(1+d)+b_H)/c_7$ bound the exponential by one, then
use a Gaussian in $r/\sqrt H$. This is summable after
division by $z$ by (13). At each fixed $z$ the contribution
of $r>K\sqrt H$ tends to zero as $K\to\infty$ after taking
the upper limit in $H$.

Now fix $z$ and $K>0$. For $1\le r\le K\sqrt H$ all prefix
indices are valid eventually. The upper test is automatic
since $D_i\le1$ and $Z_r\le z(3/2)^r$. Omitting the
bounded number of $r\le d/4$ has no effect on the limit.
For the remaining lower test we use
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
in its elementary range. A path with no repeat spends at
most $10X^{1-\eta}$ dates at or below $X\ge1$ and has
bounded sum of reciprocal sites.

For $Y_H=3$ a head reaching one has just finitely many
retained dates. On every other head all dates are kept.

For $Y_H\to\infty$ every fixed eventually periodic head
has no retained dates eventually. On a path with no
repeat only $o(\sqrt H)$ dates can be lost.

In the input test use
$$
     Z_r=T^r z\prod_{\substack{0\le i<r\\ T^i z\ {\rm odd}}}
                       \frac{3T^i z}{3T^i z+1}.              \tag{16}
$$
On an eventually periodic path $Z_r$ decays exponentially,
since there is at least one odd site on every lap. At most
$O_z(1+\log^+(1/A_H))=o(\sqrt H)$ dates can contribute.
On a path with no repeat the product has a positive lower
bound by the reciprocal sum. Every date with $D_* Z_r\ge A_H$
retains the entire strict sum. The other dates have
$T^r z\ll A_H$ and number $O((1+A_H)^{1-\eta})=o(\sqrt H)$.

By (12) any $o(\sqrt H)$ omitted or partially retained
dates in this range cost $o(1)$ in (8), including when
comparing to the full unmarked sum. Thus a fixed head
either contributes zero in the limit or can be evaluated
on the whole window without a mark.

For that window, (6) and the local binomial estimate give
$$
  \sqrt H\, U_z(H-r,H/2-l)
           =\frac{2c_z}H W_r\phi(W_r/\sqrt H)+O_K(H^{-1}).
                                                                  \tag{17}
$$
Indeed $|W_r|\le K\sqrt H$. Stirling gives
$B_n(j)=2n^{-1/2}\phi(W_r/\sqrt n)+O_K(n^{-3/2})$,
and $n/H=1+O_K(H^{-1/2})$. With $M=\lfloor K\sqrt H\rfloor$,
Taylor's formula and the step $W_{r+1}-W_r=\pm1$ give
$$
 \frac1H\sum_{r=1}^M(W_{r+1}-W_r)W_r\phi(W_r/\sqrt H)
   =\phi(W_1/\sqrt H)-\phi(W_{M+1}/\sqrt H)+O(K/\sqrt H).
                                                                  \tag{18}
$$
Every contributing head here misses one, so the first
bound of (15) holds at $M+1$ independently of the cutoff.
The second density on the right tends to zero in the
iterated limit. Hence the contribution of this head to
(8) is $2\phi(0)c_z/z$.

Summing by (7), (13), and dominated convergence proves that
(8) tends to $2\phi(0)c(1-d_1)$ for $Y_H=3$, and to
$2\phi(0)c d_E$ for both other tests. Here we used
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
to sum the head masses on invariant sets. Every positive
orbit reaches a head prime to three. Take an odd step,
after which all sites are prime to three, and then the
first global minimum from that point. The support in
L13778 (a) gives positive density to every nonempty
invariant set. This proves the stated zero tests.

## 6. Truncation and the residue formula

For each fixed even $H$ one may sum in order of increasing
$x$. On adding $2^H$ the first $H$ parities stay fixed
and the endpoint increases by $3^{J_H(x)}$, an odd number.
Thus the sign alternates in each progression. All lower
tests eventually hold there. For large $H$ the tail past
$2^{2H}$ is bounded by $2^{-H}$ before scaling, by summing
the alternating bound in each progression. This proves the
same limits without an upper cutoff. Subtraction gives the
localized tail assertion.

Take $H=2m$ and the upper cutoff $P=4^m$. This is allowed
in (8). Each list of odd positions $0\le i_1<\cdots<i_m<2m$
gives exactly one $1\le u\le P$ by the parity bijection.
Its endpoint satisfies
$$
        Pv=3^m u+\sum_{a=1}^m2^{i_a}3^{m-a}.
$$
The sum on the right after $3^m u$ has binary valuation
$i_1$, so the required residue is nonzero. This is the
formula for $u,v$ on the card. Passing from (8) to the
uniform expectation with weight $(-1)^{u+v+1}P/u$ divides
by $\sqrt{2m}\binom{2m}m/P\to2\phi(0)$. The same holds
with an additional upper cutoff $B2^{v_H}$ by taking
the smaller of that cutoff and $P$. In particular
$A_{2m}=\sqrt m$ is allowed since $\eta>0$.
