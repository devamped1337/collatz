---
name: theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/_proof
desc: |
  Remove one ternary digit by entropy and express the record array as a
  fair convolution with summable signed sources. The normal limit
  separates the clock from the record site. Use a predictor after the
  record to recover escape mass on two schedules.
tags: []
sources: []
created: 2026-12-27T10:45:13Z
updated: 2026-12-27T10:45:13Z
---

# theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/_proof

***

For [[theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/_index|L16181]]
we use (1) and (2) from the
[[theory/g2_divergence/L16179_poles_from_reflected_cycles/_proof|proof of L16179]]
and the predictor in Section 5 of the
[[theory/g2_divergence/L16180_escape_energy_on_thin_windows/_proof|proof of L16180]].
We retain their numbering. The record argument uses only parity coding,
entropy, elementary counting and normal approximation. The predictor is
needed for Section 8.

Write $T$ for the shortcut with even branch $x/2$ and odd branch $(3x+1)/2$,
$b_i=T^i x\bmod 2$, $J_t=\sum_{i<t} b_i$, $\log=\log_2$ and $\ln$ for natural
logarithms. Set

$$
\theta=\log 3,\quad \gamma=1-\theta/2,\quad \sigma=\theta/(2\gamma^{3/2}).
$$

Thus $W_t=t-\theta J_t$, $R_t=2^{W_t}$ and $T^t x=x/R_t+U_t$ with
$R_t U_t=\sum_{i<t} b_i R_i/3$ by (1).

## 6. Uniform counts for a record

Fix

$$
\beta=2^{-14},\quad D_t=W_t-\beta t,\quad C_0=2^{14},\quad T_0=2^{128}.
$$

A record to $y$ at date $t$ requires $T^t x=y,\ D_t>D_i$ for all $0\le i<t$,
allowing $t=0$. Use all integer starts for the counting lemmas. Every
nonempty suffix of length $l$ has displacement $W>\beta l$. By (1), on
records

$$
0\le U_t\le 1/(3(2^\beta-1))< C_0,\qquad
0\le U_t-U_{\rm last\ l}\le C_0 2^{-\beta l}.                  \tag{12}
$$

Use $2^\beta>1+2^{-15}$, or the verified power comparison. Write
$P_t(j)=2^{-t}\binom tj$, zero off the row. Under fair bits, with
$p_*=94/149,\ \lambda=94/55$,

$$
\Pr(W_l\le\beta l)\le2^{-l/20},\qquad
\Pr(W_l\le 1)\le 2\cdot2^{-l/20}.                            \tag{13}
$$

Indeed $3^{9400}<2^{14899}$ and $14900<16384$ give $\theta p_*<1-\beta$.
Weight the odd count by $\lambda^j$ and use
$(94^{94}55^{55})^{20}2^{19\cdot149}>149^{20\cdot149}$.
For the second inequality allow one fewer odd bit. Since $2^{-1/20}<63/64$,
the fair array has total mass below 256 in any unit strip of $W=t-\theta j$.
After first arrival, a return after $l$ steps requires a displacement at most
one and subsequent bits are fresh. More generally a fixed deviation of the
mean bit from $1/2$ has exponentially small probability by Markov applied to
an exponential with small signed parameter, since the derivative of the log
moment at zero is $1/2$.

### 6.1. Quantitative removal of one trit

We give constants to make the later floor inequality effective. For a fair
block of $d$ bits put $J=J_d$, $P=2^d U_d$. For a dyadic rational take trits
by reducing modulo $3^l$ with two inverted. Denote the low $l$ trits by
$[U]_l$, the trit numbered $h$ from one by $u_h$, and set

$$
I(d,a)=\mathbb E\big|\mathbb E(\omega^{u_{J+a}}\mid J,[U]_{J+a-1})\big|^2,\qquad
\omega=e^{2\pi i/3},\ a\ge1 .
$$

For a probability triple $p$, its squared character is
$(3/2)\sum(p_i-1/3)^2\le3(\theta-H(p))$, where $H=-\sum p_i\log p_i$. This
follows by Taylor's inequality for $v\ln v$ whose second derivative is at
least one on $(0,1]$, with continuity at zero.

Take $l=\lceil d/\theta\rceil$. The count, low $l$ trits and
$\lfloor P/3^l\rfloor$ recover $P$, hence the word by (1) modulo $2^d$. The
latter quotient has mean at most $d/4$, since appending a fair bit sends $U$
to $(3^b U+b)/2$ and increases its mean by $1/4$. A nonnegative integer of
mean $m_1$ has entropy at most $\log(e(1+m_1))$ by comparison with a
geometric distribution of that mean. Indeed $\ln x\le x-1$ applied to the
probability ratio proves nonnegative relative entropy, and
$m_1\ln(1+1/m_1)\le1$, with the zero case immediate. Factoring joint
probabilities gives the entropy chain rule, with conditioning decreasing
entropy by the same relative entropy inequality. Consequently the sum of
conditional trit deficits through $l$ given count and earlier digits is at
most

$$
2+\log(d+1)+\log(3(1+d/4)).
$$

For $d=64v,\ l\ge40v$, except with probability at most $1/v$ by variance
$16v$, $J\le36v$. Then all positions $J+1,\ldots,J+2v+1$ lie in the range
counted. Sum first at fixed count, allowing $2v+1$ on the exception, to
obtain

$$
\sum_{a=1}^{2v+1}I(64v,a)\le 128\log(2v).
$$

Split a block of length $d\ge66v$ into lengths $v,i,64v,d-65v-i$, averaging
uniformly over $0\le i\le v$. For each part with count $j$, preceding count
$p$ and following length $l'$, the offset contributes
$3^{J-p-j}2^{-l'}U_{\rm part}$. Reveal all counts and the first $p+j$ trits
of each part. This reveals the low $J$ trits of the total. The next trit is a
known carry plus a sum of the next component trits multiplied by units modulo
three. Given counts the revelations are separate, so the refined squared
conditional character factors. Forgetting information can only decrease its
mean by convexity. Keep only the first and third factors. The second count
$h$ averaged over $i$ has each atom at most $2/(v+1)$ by
$\sum_{i\ge h}2^{-i}\binom ih=2$ (differentiate the geometric series). Given
the first part, the third factor therefore averages at most $256\log(2v)/v$,
as the indices are $1+j_{\rm first}+h$. This proves

$$
I(d,1)\le 256\log(2v)v^{-1} I(v,1).
$$

For $d\ge2^{112}$ repeat twelve times taking $v=\lfloor d/66\rfloor$ at each
stage. The $i$-th new length is at least $d2^{-7i}$, since the entering
length is always above 256. At $d=2^{112}$ the product bound is at most
$2^{\sum_{i=1}^{12}(16+7i-112)}=2^{-606}$. For general $d$, use
$256\log(2d)\le 2^{16}(d/2^{112})^{1/2}$ by differentiation. Thus

$$
I(d,1)^{1/2}\le 2^{-303}(2^{112}/d)^3 .                       \tag{14}
$$

Indeed each of the twelve factors costs at most
$2^{16+7i-112}(2^{112}/d)^{1/2}$ with the original $d$.

On any block of $2^d$ integers starting at $a$, predict $T^d x$ by the unique
integer congruent to $U_d\bmod3^J$ in $a/R_d+[0,3^J)$. The prediction fails
only in the rightmost $(5/6)^d$ fraction or if $U_d/3^J>(5/6)^d$. By (1) the
expectation of $U_d/3^J$ is
$\frac16\sum_{i<d}2^{i-d}(2/3)^i=\frac12((2/3)^d-2^{-d})$. Thus the total
failure fraction is at most $3(5/6)^d$, including rounding. Given the
prediction and the lower trits, $(2^d T^d x-P)/3^J$ with the predicted
endpoint substituted has residue modulo three an affine permutation of the
next trit. Since $3\,1_{x=c\bmod3}-1$ is the sum of two conjugate characters,
for every event determined by $(T^d x,J_d)$ the absolute discrepancy sum of
this expression on an interval of length $L$ is at most

$$
L\big(2\sqrt{I(d,1)}+12(5/6)^d\big)+2^{d+1}.                 \tag{15}
$$

Indeed the predicted event depends only on the count and the known low trits.
For each of the two conjugate characters its predicted contribution on a full
block is at most $\sqrt{I(d,1)}$ in normalized modulus by Cauchy-Schwarz. On
a failed prediction swapping back to the true indicator and residue costs at
most four. Each point of the incomplete block costs at most two.

### 6.2. The record array and its signed sources

Let $L_y(t,j)$ be the number of integer starts giving a record to $y$ with
$J_t=j$, divided by $R=2^{t-\theta j}$. For fixed $y$ one may impose a
condition on a fixed number of final bits, setting shorter rows to zero.
Unless noted, the explicit constants below are for unrestricted records. For
a nonempty cell $R\ge 2^{\beta t}$, and the starts lie in $R[y-C_0,y]$. Thus
$L_y(t,j)\le2^{15}$.

For $t\ge T_0$, the normalized absolute discrepancy modulo three in a cell is
at most

$$
2^{-280}(T_0/t)^3.                       \tag{16}
$$

Here discrepancy means the absolute sum of $3\,1_{x=c\bmod3}-1$ on that cell
divided by $R$, for any class $c$. Empty cells cost zero. Take
$d=\lfloor t/2^{16}\rfloor$. In the containing interval keep only comparisons
$D_t>D_i$ for $d\le i<t$, together with endpoint and count. The relaxed event
is determined by $(T^d x,J_d)$. A false inclusion requires
$D_i\ge D_t>D_{2d}$ for some $i<d$. Counting on full parity blocks of
$2^{2d}$ by (13) costs a fraction at most $d2^{-d/20}$, with one incomplete
block. Hence by (15) and $R\ge2^{4d}$ the discrepancy is at most

$$
2^{15}\big(2\sqrt{I(d,1)}+12(5/6)^d+2d2^{-d/20}\big)+4\cdot2^{-d}.
$$

Use $d\ge2^{112},\ 2^{112}/d\le2T_0/t$ and (14). For example
$12(5/6)^d+2d2^{-d/20}+4\cdot2^{-d}\le 2^{-303}(2^{112}/d)^3$ since
$d/20>400+5\log d$ throughout. This gives (16), also for fixed final
conditions once $t-d$ is long enough.

The normalized reverse recursion prepends an even letter of weight $1/2$, or
an odd one of weight $3/2$ on suffix starts congruent to 2 modulo three.
Indeed the two predecessors of $z$ are $2z$ and, if integral, $(2z-1)/3$.
Removing the first letter deletes just the comparison to date zero. Thus
beyond row $T_0$ the next row is fair convolution of the preceding row plus
an error bounded per cell by half (16) at the preceding date, killed where
$W_t\le\beta t$. The total absolute errors after $T_0$ are below $2^{-20}$
since
$\sum_{t\ge T_0}(t+2)t^{-3}<4/T_0$.
The same estimate for errors after $H\ge T_0$ is $2^{-20}T_0/H$.

Ignoring killing gives an envelope from the row at $T_0$ and absolute errors
propagated by the fair array. Those initial and injected masses total at most
$2^{145}$. Including earlier rows separately, we have the uniform strip bound

$$
\sup_a\sum_{a\le t-\theta j<a+1} L_y(t,j)<2^{154}.             \tag{17}
$$

Indeed the early contribution is at most $2^{15}T_0$ since $\theta>1$, and
the envelope costs $256\cdot2^{145}$. In particular for $y>2C_0$ the number
of records to $y$ with $1\le x\le X$, counting multiplicity, is at most
$2^{157}X/y$. Use $R\le X/(y-C_0)$, split into descending unit strips and sum
a geometric series.

Define the signed array $D_y(t,j)=L_y(t,j)-(L_y(t-1,j)+L_y(t-1,j-1))/2$ with
zero outside the triangle. Then

$$
L_y=P*D_y,\qquad \sum_{t,j}|D_y(t,j)|<\infty,\qquad
h_y=\sum D_y=\lim_{t\to\infty}\sum_j L_y(t,j)\ge0 .           \tag{18}
$$

Here convolution includes both coordinates. For summability it remains to
bound fair mass killed at $W_t\le\beta t$. Sources in the envelope at dates
$s\le t/2$ have $W_s\ge\beta s$ if restricted to surviving cells, which we
may do for the injected errors. Their descendants then require fair
displacement at most $\beta(t-s)$, with probability at most $2^{-(t-s)/20}$.
For a source at $s>t/2$ the same argument applies with its actual remaining
length, summable over all later dates. This proves the assertion by summing
over sources. More explicitly the tail of $\sum |D_y|$ at $t>H\ge2T_0$ is at
most

$$
2^{145}\cdot 128\,2^{-H/40}+2^8\,2^{-20}T_0/H .              \tag{19}
$$

For early sources sum the geometric tail after $H/2$, for later ones use the
error tail after $H/2$ including their initial error. The convolution and
limit follow by telescoping and the unit row mass of $P$. With any fixed
suffix test the same proof starts at a sufficiently late finite row, since
removal of a first letter then preserves the test. This yields (18) for that
test too.

## 7. The Gaussian clock and escape mass

### 7.1. A cutoff with a date mark

Write $\Phi$ for the standard normal distribution function, including
$\Phi(+\infty)=1$. For any fixed $c\in\mathbb R\cup\{+\infty\}$,

$$
\lim_{H\to\infty}
\sum_{\substack{W=t-\theta j\le H\\t\le H/\gamma+c\sigma\sqrt H}}
2^{W-H}P_t(j)=\frac{\Phi(c)}{\gamma\ln2}.                     \tag{20}
$$

The same limit for $L_y$ has the extra factor $h_y$, also for each suffix
test, using its own $h_y$.

Here are details of the joint limit. First use a test $\phi(H-W)$ with
compact support, piecewise continuous with finitely many jumps. In its
support $t=H+\theta j+O(1)$. Set $s=(j-H/(2\gamma))/\sqrt H$. On bounded $s$
intervals, uniformly,

$$
P_t(j)=H^{-1/2}\left(\sqrt{2\gamma/\pi}\exp(-2\gamma^3s^2)+o(1)\right),
\qquad (t-H/\gamma)/\sqrt H=\theta s+o(1).
$$

For the local estimate the central atom at $t=2l$ is
$\pi^{-1}\int_{-\pi/2}^{\pi/2}\cos^{2l}v\,dv$ by expansion. Rescale by
$\sqrt l$ and use $\cos v\le e^{-v^2/2}$ by differentiating $\ln\cos v$. The
limit gives $1/\sqrt{\pi l}$ asymptotically, using the Gaussian integral
obtained by squaring and polar coordinates. The odd central value follows by
the adjacent factorial ratio. Moving $k=O(\sqrt t)$ places from the center,
summing logs of the ratios $(t-j)/(j+1)$ gives
$-2k^2/t+O((k+1)/t+(k+1)^3/t^2)$ by $\ln(1+v)=v+O(v^2)$. The same ratios
bounded by $1-u\le e^{-u}$ give $C(1+t)^{-1/2}\exp(-c_0(j-t/2)^2/(1+t))$
everywhere by summing distances and reflecting. Substitution proves the
estimate and uniform tail control as the bounded $s$-range grows, with
Gaussian tails for $j=O(H)$ and exponential ones beyond a large multiple of
$H$.

For each nearby $j$ the sum in $t$ of the test is its periodization at
$H+\theta j$, except for the time cutoff. The latter restricts
$s\le c/(2\gamma^{3/2})$ up to a vanishing boundary strip. The periodization
averages to $\int\phi$ on any growing consecutive block of $j$, uniformly in
the initial phase. Indeed $\theta$ is irrational by prime factorization, so
geometric summation handles nonconstant integer characters. The kernels in
Section 5 then handle continuous functions, and continuous upper and lower
approximations handle the jumps. Partition a bounded $s$-range into small
fixed intervals and use continuity of the Gaussian factor, then let their
widths tend to zero. Its integral to the indicated cutoff is
$\Phi(c)/\gamma$. Finally use $\phi(v)=2^{-v}1_{v\ge0}$ by truncation and the
fair strip bound. This proves (20). For a fixed translated source in (18) the
shift of $H$ and the date are bounded, so continuity in $c$ gives the same
limit. The uniform geometric strip bound for the fair array dominates each
translated sum. Absolute summability proves the second assertion.

For fixed $y>2C_0$, count the records with $1\le x\le X$ and

$$
t\le (\log X)/\gamma+c\sigma\sqrt{\log X}.
$$

Dividing by $X$, this tends to $\Phi(c)$ times a mass $p_y$ satisfying

$$
\frac{h_y}{y\gamma\ln2}\le p_y\le
\frac{h_y}{(y-C_0)\gamma\ln2}.                               \tag{21}
$$

This applies to fixed suffix tests too. Indeed the two bounds follow from
(20) with $H=\log(X/y)$ or $\log(X/(y-C_0))$, since $x=2^W(y-U_t)$. For
existence, partition by the last $l$ bits refining any test, omitting
finitely many shorter rows. In each part bound $U_t$ between the suffix
offset and that plus $C_0 2^{-\beta l}$, capped at $C_0$. The resulting
limiting bounds differ by at most
$h_y C_0 2^{-\beta l}/((y-C_0)^2\gamma\ln2)$ because the refined $h_y$'s sum
to the original one. This proves the claim including the factorization.

### 7.2. A partition of starts

Put $A=2^{24}$. For $x>A$ stop comparisons at first entrance into $[1,A]$,
possibly never. Let $t_x$ be the date maximizing $D_t$ through that entrance
inclusive, and $y_x=T^{t_x}x$. There are no ties by irrationality and
$1-\beta>0$. A maximum exists even without entrance because while above the
floor

$$
W_s\le\log x+s/(3A\ln2),\qquad 1/(3A\ln2)<\beta/2,          \tag{22}
$$

by multiplying the shortcut slopes with the odd corrections and using final
height at least one. The record ends at $y_x>A/2$. Conversely at fixed
$y>A/2$ count records to $y$ with $x>A$ even at date zero and with all
earlier sites above $A$, and retain them exactly when the future from $y$
until entrance has no positive $D_s$ for $s>0$ (empty requirement for
$y\le A$). For earlier sites it suffices to impose a fixed suffix condition,
because $l$ dates before the end the height is at least
$2^{\beta l}(y-C_0)>A$ for all large $l$. The future condition is even
decidable by (22) after $2\log y/\beta+1$ steps. The final bits and endpoint
determine those finitely many preimages. Count shorter rows separately, since
they contain only finitely many starts for fixed $y$. These tests select
exactly the partition.

For $Y=2^j$ large enough, $Y/2^l>A$ for $l=j-25$. Thus if $y_x\in[Y,2Y)$,
$D_l(y_x)\le0$. By parity coding and (13) there are at most $Y2^{-l/20}$
possible sites in this octave. Each receives at most $2^{157}X/Y$ records by
(17). This is summable over octaves after division by $X$. Consequently the
$y_x$ are uniformly tight, that is, the portion above a fixed large bound can
be made uniformly small. Equations (20) and (21) and the partition now give a
probability $\pi$ on these sites, and for **every** set $B$ of sites,

$$
\lim_{X\to\infty}X^{-1}\#\{A<x\le X:\ y_x\in B,\quad
t_x\le (\log X)/\gamma+c\sigma\sqrt{\log X}\}
=\pi(B)\Phi(c).                              \tag{23}
$$

The same result holds replacing $\log X$ by $\log x$, since
$x\ge X2^{-(\log X)^{1/4}}$ outside a vanishing fraction. Bounded date shifts
and $o(\sqrt{\log X})$ changes also leave the limit invariant by squeezing.
Even starts $2x$ with $x>A$ have the same target and date shifted by one,
since $D_1>0$. Subtraction therefore gives the relative odd version. For the
version with $\log x$, partial summation gives the logarithmic versions too.
Explicitly a counting error $o(X)$ contributes $o(\ln X)$ by integrating it
against $dX/X^2$ and adding its endpoint divided by $X$.

Every set invariant in both directions has natural and logarithmic density
equal to its $\pi$-mass, including the escape set with density $\rho$. We
next check that a single escaping component cannot have zero mass.

### 7.3. Positivity, a strict bound and a floor estimate

For unrestricted records the finite row mass at date $t$ is periodic in
$y\bmod3^t$. By (1) a word with count $j$ permits one terminal class modulo
$3^j$, since canonicity of the start modulo $2^t$ then gives the required
word. Its mean normalized weight over $y$ is $2^{-t}$. Except for the
all-even word the terminal is a unit modulo three by the last odd step. The
mean row mass including the unit indicator is thus at least the probability
of strictly positive reversed partial sums of $D$ minus $2^{-t}$.

This survival probability is at least $2^{-33}$. Force 32 initial even bits
in reverse, leaving reserve $32(1-\beta)>31$. Put $Z=1-\beta-\theta b$ for a
fair bit. Then $\mathbb E e^{-Z/4}<1$. Indeed $\cosh v\le e^{v^2/2}$ by
comparing series, and $-(\gamma-\beta)/4+\theta^2/128<0$ by $\theta<8/5$.
Starting at reserve $u$, the exponential of minus one quarter the current
position, frozen on first reaching a nonpositive value, has expectation at
most $e^{-u/4}$ at every finite time by conditioning one step at a time.
Hence the chance of ever reaching that boundary is at most $e^{-u/4}<1/2$.
Dates shorter than 32 admit the all-even lower bound.

Take $H_0=2^{160}$. By (19) the tail there is below $2^{-36}$. Thus in some
unit class modulo $3^{H_0}$ the finite row mass at date $H_0$ is at
least $2^{-33}-2^{-H_0}$. The uniform tail then gives $h_y\ge2^{-35}$
throughout the class. For every positive
unit $z$, arbitrarily large $y=2^g z$ lie in this class. The order of two
modulo $3^a$ is $2\cdot3^{a-1}$, as cubing increases $v_3(4^{3^i}-1)$ by one
from its initial value one, and raising to an exponent prime to three leaves
that valuation unchanged by binomial expansion. This exhausts the units. For
$g\ge32$ one has $2^\beta(y-C_0)>y$, since $2^\beta>1+2^{-15}$. Every earlier
site on a record to $y$ is therefore strictly higher by (12) on suffixes. The
records count distinct starts. They all reach $z$, so (21) gives positive
lower density of its basin of visitors. Each nonempty invariant set contains
a unit by stripping initial halvings and taking an odd shortcut. In
particular

$$
\rho=0\quad\Longleftrightarrow\quad\text{no positive orbit escapes}.
$$

For $z=1$ choose $32\le g<32+2\cdot3^{H_0-1}$. With $\gamma\ln2<1$ this gives
the explicit, very weak bound

$$
\rho\le1-2^{-(67+2\cdot3^{H_0-1})}.        \tag{24}
$$

This supplies strictness by elementary means. It is not a numerical
percentage estimate or a claim to improve other first-visit constants.

A different estimate uses any floor $F\ge A$ through which all positive
starts are certified bounded. On an escape $y=y_x>F$ and $D_i(y)\le0$
forever, as there is no entrance. For $j\ge J=\lfloor\log F\rfloor$ let
$N_j(F)$ count integers $F<y\in[2^j,2^{j+1})$ with $D_i(y)\le0$ for
$1\le i\le j$. One can remove any further certified bounded sites. By (17),
parity coding on a full $j$-bit block and (13), for every $K\ge J$

$$
\rho\le 2^{157}\left(\sum_{j=J}^{K-1}2^{-j}N_j(F)+64\,2^{-K/20}\right)
\le 2^{164}F^{-1/20}.                                       \tag{25}
$$

For the second bound use the geometric series with ratio $2^{-1/20}<63/64$ on
the entire range including the replaced tail, and
$2^{-J/20}\le2^{1/20}F^{-1/20}$. In fact the count bound also controls the
fraction of escaping starts up to any $X$, since (17) was uniform. The plain
power bound beats one only for $F>2^{3280}$. The full floor certificate in
Section 3 of the proof of L16179 may use $F=2^{30}-1$ and offers no such
saving. Formula (25) specifies what stronger finite floors or counts certify.
It does not assume a floor can be advanced indefinitely.

### 7.4. An extra logarithmic factor from the full prefix test

There is a sharper version of (25). Put

$$
B(j)=\min(1,4096\,j^{-3/2}).
$$

For $j\ge24$, $2^{-j}N_j(F)\le B(j)2^{-j/20}$. Consequently the tail term in
parentheses in (25) can be multiplied by $B(K)$, and the final upper bound by
$B(J)$.

To prove it, relax the survival requirement to $J_i\ge p_*i$ for every
$1\le i\le j$, with $p_*=94/149$. Give the bits independent success
probability $p_*$. Then $S_i=J_i-p_*i$ has centered increments bounded by one
in modulus and variance $v=p_*(1-p_*)>1/5$. On a word with $S_j=u\ge0$, the
ratio of fair probability to this tilted probability is

$$
\left( \frac{1+\lambda}{2}\lambda^{-p_*}\right)^j\lambda^{-u}
\le 2^{-j/20}\lambda^{-u},\qquad \lambda=94/55.
$$

We use two elementary bounds for $m$ such steps. First, for either sign of
the centered increments, the probability of staying at least $-a$ through $m$
steps, $a\ge0$, is at most $6(a+1)/\sqrt m$. This is trivial for $m\le16$.
Otherwise stop the walk upon first going below $-a$ or reaching
$L=\sqrt m/2$, and cap the stopping time at $m$. Its final position $X$ has
mean zero and second moment $v$ times the expected capped time by expanding
one increment at a time, since the decision to take it uses the past only. As
$-a-1\le X\le L+1$, averaging $(X+a+1)(L+1-X)\ge0$ gives
$\mathbb E X^2\le(a+1)(L+1)$. The probability of an upper exit is at most
$(a+1)/L$ by the mean. The probability of no exit is at most
$(a+1)(L+1)/(vm)$. Adding gives the bound.

Second, a specified endpoint has probability at most $2/\sqrt m$. Fourier
inversion of the binomial polynomial bounds an atom by the integral over
$[-1/2,1/2]$ of
$(1-4v\sin^2(\pi t))^{m/2}\le\exp(-8vmt^2)$, giving the assertion by Gaussian
integration.

Take the first and last $m=\lfloor j/3\rfloor$ steps separately. The first
must stay nonnegative. For a given endpoint $u$, the reversed last increments
must have all partial sums at most $u$, since all earlier positions were
nonnegative. Given both end blocks the middle must hit an exact endpoint.
Independence and the two bounds show that the tilted probability of survival
with this endpoint is at most
$72(u+1)m^{-3/2}\le576(u+1)j^{-3/2}$.
Possible nonnegative $u$ are spaced by one. If the first fractional part is
$\xi\in[0,1)$, then

$$
\sum_{i\ge0}(i+1+\xi)\lambda^{-i-\xi}
=\frac{\lambda^{-\xi}(1+(1-\lambda^{-1})\xi)}{(1-\lambda^{-1})^2}
\le (94/39)^2<6
$$

by $\ln\lambda\ge 1-\lambda^{-1}$. This proves the claimed improvement, also
using (13) when it is stronger.

For a complete octave without deletions the exact count is particularly
simple. Start with mass one at count zero, replace each entry at index $k$ by
the sum of old entries at $k,k-1$, then zero it when
$2^{16383 i}>3^{16384 k}$ at the new date $i$. This is the exact prefix test
before relaxation, using parity coding. The row sums at $j=30,35,40$ are
$12771274,263841377,6402835000$. These count possible targets passing a
finite test only.

## 8. Short fading tests

Use $c_i=w_i b_i$ from Section 5, without truncation. Thus $w_i$ is the
product of $3v/(3v+1)$ over odd departures $v$ before date $i$. This
definition works also for even starts. Put $\eta=e^{-169}$ and write
$J_E(F)=\int_E |F|^2\,dm$ for normalized circle length $m$. Fix an open
nonempty arc $I$. For integer anchor $a$ and positive integer scale $h$ put

$$
H_{a,h}(z)=\sum_{i\ge0}\psi((i-a)/h)c_i z^i,\qquad
Z_{a,h}=\min(1,U_I J_I(H_{a,h})),
$$

where $\psi$ vanishes outside $[1,8]$, equals one on $[2,7]$, and interpolates linearly
on $[1,2]$ and $[7,8]$ with $\psi(1)=\psi(8)=0$. The scalar $U_I$ is fixed as follows. Choose a closed subarc
$K\subset I$ of positive length and use Section 5.1 with $U_N=K$ to obtain
once and for all $P,f$ with $\|P-f\|_A\le\eta/8,\ P(0)=1$, $f$ supported
inside $I$. Put $U_I=64\|f\|_\infty^2/\eta^2$. The notation $a,h,Z$ in this
section is local to the observation.

**Separation.** As $h\to\infty$, if $|a-t_x|\le h/4$ and $y_x$ belongs to any
fixed finite set, then uniformly there

$$
Z_{a,h}\longrightarrow 1_{\{x\ {\rm escapes}\}}.                 \tag{26}
$$

Indeed the bounded continuations from those sites have square summable loss
coefficients by eventual periodicity and strict lap loss. The start of the
taper is at least $3h/4$ dates beyond the record. Hence their full squared
norm vanishes. For the escaping continuations, on $[a+3h,a+7h)$ the last
$m_*=\max(1,\deg P)$ dates are on the plateau and the variation over them tends
uniformly to zero, since each of finitely many escapes eventually leaves
every finite set. There must be an error there. Otherwise two memory states
coincide within the first $2^{m_*}+1$ dates of that interval. The two sites
agree modulo $2^{4h-2^{m_*}}$ yet both are at most $y_x 2^{13h/4+2^{m_*}}$,
impossible for large $h$. At the error the coefficient argument of Section
5.2 gives modulus at least $\eta/8$ for that coefficient of $f H_{a,h}$. The
tails outside the plateau only need the global coefficient bound one. This
proves (26).

**Fixed schedule.** For uniform averaging on starts through $X$, including
relative odd averaging, take $n=\log X,\ a=\lfloor n/\gamma\rfloor$ and any
integer scales with $\sqrt n=o(h),\ h=o(n)$. Then

$$
\mathbb E_X Z_{a,h}\longrightarrow\rho,\qquad
\mathbb E_X (Z_{a,h}-1_{\{x\ {\rm escapes}\}})^2\longrightarrow0.          \tag{27}
$$

Indeed (23) puts $|a-t_x|\le h/4$ outside a vanishing fraction. Restrict to a
large finite target set and apply (26), then use tightness. This gives
variance tending to $\rho(1-\rho)$. The largest date is $a+8h$, eventually
below $5\lceil\log X\rceil$ since $\theta<8/5$. To obtain the logarithmic
averages use $n=\log x$ in each reading, with $h=h(n)$ satisfying the same
growth conditions. This also works for uniform averages by (23). Values at
finitely many small starts may be set to zero. A polynomial height cut
$R\ge X^6$ suffices for large $X$ since the actual maximum date is
$(1/\gamma+o(1))\log X<5\log X$ and each step grows by at most two. A zero
limiting mean is equivalent to absence of escape by Section 7.

**At the Gaussian scale.** Fix any real $c$, take $n=\log X$ for uniform or
$n=\log x$ for either average, and use the deadline

$$
H=\lfloor n/\gamma+c\sigma\sqrt n\rfloor .
$$

Use any integer $h\to\infty,\ h=o(\sqrt n)$. For large $n$ inspect the first date
$s\le H$ with $T^s x\le n$. If none occurs output zero. Otherwise if an
entrance into $[1,A]$ has occurred the record date is known. If it has not,
continue comparisons to entrance or $s+\lceil2\log n/\beta\rceil+1$,
whichever comes first. Beyond that many steps from a site at most $n$, (22)
shows all later scores through entrance are below $D_s$. If there is
insufficient time for this certification or for $t_x+8h\le H$, output zero.
Otherwise output $Z_{t_x,h}$. Call this bounded output $V_c$. All decisions
use only the observed prefix.

For a fixed finite set of targets $y_x$, the event
$t_x\le H-8h-\lceil2\log n/\beta\rceil-2$ ensures success of the observation
procedure, since then $s\le t_x$ for large $n$. Any successful certification
and reading has $t_x\le H$. The difference of these time cutoffs is
$o(\sqrt n)$. By (23), (26) and tightness,

$$
\mathbb E_X V_c\longrightarrow\rho\Phi(c),\qquad
\mathbb E_X V_c^2\longrightarrow\rho\Phi(c).                  \tag{28}
$$

Thus division of the mean by $\Phi(c)$ recovers the full density even for
fixed $c<0$. The individual normalized readings then have limiting variance
$\rho/\Phi(c)-\rho^2$. This is an average result with an explicit selection
rule. It does not provide a classification of each unobserved start.

**Frequency sets with holes in the adaptive test.** If $E$ contains up to
null sets a positive-measure compact $K$ with the all-length approximation
hypothesis of (6), the same two limits (28) hold with the following
replacement after the certification of $t_x$. Put $k=\lceil\sqrt h\rceil$.
Starting at $t_x$, use a window zero through relative date $k$, rising
linearly to one at $2k$, constant through $h-k$, falling linearly to zero at
$h$. Call the result $H'$ and read $\min(1,J_E(H'))$, retaining the same
deadline and availability rule. On bounded futures the full norm again
vanishes. On escaping futures from a fixed finite range of $y_x$, apply (7)
with $N=h$. At relative dates between $3k$ and $h-k$ total variation over
memory is small except potentially around sites of height below $(\log h)^4$.
To see that many errors still contribute, split the whole relative segment
$[0,h-k)$ at every such small site, then choose a longest piece as in Section
5.2. Its start has bounded height or height at most $(\log h)^4$. In this
piece use successive intervals $[r,4r)$ **relative to its start** beginning
at $r=4k$. There are $\gg\log h$ such intervals, and the preceding memories
all lie on the plateau. The identical variation and repeated-state estimates
apply. The initial loss factor is included in (2), and the mask leakage is at
most one since $\|H'\|_\infty\le h$. Thus the capped reading saturates. This
use of (7) is separate from the guarded pattern criterion (11).

For the edited tails of Section 2 of the proof of L16179, the periodic
part is a linear combination of characters $\zeta^i,\ \zeta^3=1$ by finite Fourier inversion. The second
differences of the first taper have absolute sum $4/h$, and of the second
$4/k$, by the four slope changes. Multiplying the sum by $(1-z\zeta)^2$
therefore shows uniform decay on closed arcs avoiding these roots. The
exponentially small coefficient errors vanish in absolute sum when the window
moves past the finite prefix. This concerns the frequency measurement on such
tails. The native law and clock argument are unavailable for those edits.
