---
name: theory/g0_cycles/L16161_periodic_excess_clock/_proof
desc: |
  Charge four sets of dates on each lap and bound their total
  using binary lifts, translated intervals modulo powers of three,
  and a geometric tail. Verify descent below the starting octave.
tags: []
sources: []
created: 2026-12-27T10:46:50Z
updated: 2026-12-27T10:46:50Z
---

# theory/g0_cycles/L16161_periodic_excess_clock/_proof

***

For [[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161]] use the
shortcut map $T(x)=x/2$ on even positive integers and $T(x)=(3x+1)/2$ on odd
ones. Write $\lg=\log_2$ and $\theta=\lg3$. Count each cycle $C$ once up to
rotation, using its least period $S$. Write $p$ for the number of odd sites,
$m$ for the minimum, and $\eta_C=S-p\theta$ for the excess. Except in the
comparisons we omit the lap $1,2$. Put $M=3\cdot2^{33}=25\,769\,803\,776$.

We first certify descent below $M$. We then charge reciprocal weights to dates
of each lap using four nondecreasing clocks. This reduces the sum of the
excesses to counts of finite words and a geometric tail.

## 1. Lap identities and comparisons

Every lap contains an odd site, and its smallest site is odd, since an even
departure decreases. All sites are units modulo three since an odd step
produces a unit and halving preserves units. The restriction of $T$ to
periodic sites is a permutation, as cycles of a function are disjoint or
identical. For an odd departure followed by the next odd site $y$ after $g$
steps,
$$
 2^g y=3x+1,\qquad
 \eta_C=\sum_{x\ {\rm odd\ on}\ C}c(x),\quad
 c(x)=\lg(1+1/(3x))\in(0,1/(3x\ln2)).
 \tag{1}
$$
Multiply the step ratios around a lap and use $\ln(1+t)<t$ for $t>0$, by
integration.

Let $J_t(x)$ count odd departures in the first $t$ steps. A binary parity word
of length $t$ specifies exactly one residue modulo $2^t$, and on $0\le r<2^t$,
$$
       T^t(r+2^t u)=T^t r+3^{J_t(r)}u.                 \tag{2}
$$
Allow zero in finite tables. The assertion holds at length zero. The two lifts
at the next bit differ at time $t$ by the odd slope, so they give opposite
next parities. Advancing both residue classes separately proves the new slope
and the bijection. Also $0\le T^t r<3^{J_t(r)}$. Indeed lifting a value $v<a$
by zero or $a$ gives $z<2a$. Halving an even $z$ gives less than $a$, and
$(3z+1)/2<3a$ for odd $z$.

### Seven controls and a rule with infinitely many edits

To test the scope of the argument, replace the odd branch by the indicated
rule, leaving halving unchanged unless specified. Gap strings give successive
odd-to-odd durations. The verifier checks the exact returns, distinct odd
labels, and the error $2y-3x-1$ for the proposed next shortcut site $y$ at odd
departures. For these controls the sign test uses $2^S-3^p$ even when the
multiplier changes. The ordinary lap starting at 1 has gap 2 and zero error.

| Control | Checked data | Scope of the distinction |
|---|---|---|
| $3x-1$ | $1,5,17$ with $1,12,1112114$ | Odd error $-2$, negative logarithmic correction. The positive excess and the one-sided phase estimate fail. |
| $3x+5$ | $19,1$ with $113,3$ | Odd error $4$. At 1 even the ceiling conclusion fails. The finite inverse sieve, residue tables, and drift use the exact adder. |
| $3x+7$ | $5,7$ with $13,2$ | Odd error $6$ despite agreement modulo six. The finite floor and the exact block translations change. |
| Odd-denominator rationals | $1/17,19/5$ with $25,113$ | Real errors vanish. On these fixed grids the numerator adder is respectively 17 or 5. The one-label count per binary residue in a real octave and the integer descent cannot cover all grids. |
| $5x+1$ | $1,13,17$ with $14,115,133$. The first 513 shortcut sites from 7 are distinct. | Odd error $2x$, changed tilt, changed slope, and an output divisible by three at 1. The trace proves no divergence. |
| 445 relation | $445\to668\to334\to167$ uses the ordinary map. Relaxing the next odd site by repeated rounded halving allows $83,41$. | Rounding and branching invalidate the exact affine rule or determinism. Even deterministic realizations below have a nonzero error. |
| One-site $T_N$ | $N=10^{12}+3$ becomes fixed, while under $T$ it reaches 1 in 162 steps. | Its error is $-N-1$. Agreement below $M$ does not force the excess formula or the binary lifts at the edited site. |

From 167 and then 83 the operation $v\mapsto(v+1)/2-1$ gives 83 and 41. For
the three 445 realizations take first images $668,664,656$ and use 250 at 167
if encountered. Otherwise follow $T$. Each returns in 27 steps with 17 odd
departures and a single respective error $-2,-8,-24$. The extra rules specify
how to realize the relaxed odd data.

For the infinite edited chain take $Q=-1,m_0=2$, or $Q=2^s w$ for an integer
$s\ge0$ and positive odd $w$ divisible by three and $m_0=2^{s+1}$. On the
chain starting at any odd unit $x\ge5$ with $x+1=m_0u$ use
$F(x)=T(x)+Q\,1_{u\ {\rm odd}}$. The identity $T(x)+1=3m_0u/2$ explains why
$m_0$ divides $F(x)+1$. For even $u$ the displayed half multiple is a multiple
of $m_0$, and for odd $u$ the edit adds a half multiple modulo $m_0$. Thus the
next site is again odd. Outputs remain units (in the signed case the two
possible residues are 2 and 1), and $F(x)\ge(3x-1)/2\ge4x/3$. Edits occur
infinitely often, since otherwise $x+1$ would remain integral under repeated
multiplication by $3/2$. An edit has odd error $2Q$, even when the output is
preserved modulo positive $Q$. Such a chain can start above any finite cutoff.
For positive $Q$ the links $T(x)+kQ$, $0\le k<m_0$, have identical first $s$
parities, and by (2) their endpoints vary with odd slope $3^{J_s}w$. Exactly
one endpoint plus one is divisible by $m_0$, since the endpoints permute all
residues modulo $m_0$. The verifier checks 216 link tests and 37 finite chain
segments. Escape on the infinite chains follows from growth. There is no
return identity on them.

In particular some of the counting arguments using binary lifting can extend
to other fixed adders. Likewise a planted finite cycle need not affect a
growth exponent. The excess estimate uses the integer floor, the exact rule at
every height, the positive correction at odd sites, and the permutation of
periodic sites. No general conclusion about divergence follows from a test on
cycles.

## 2. Finite descent and periods

To certify the floor, use strong induction on the initial label. The even case
decreases and 1 is known. For each odd $3\le x<2^{16}$ the program checks a
strict drop by single steps. At larger starts below $M$, first omit those
having a smaller positive odd precursor $(2x-1)/3$ or $(8x-5)/9$ when
integral. The first is available for $x\equiv2\bmod 3$ and maps directly to
$x$. The second is available for $x\equiv4\bmod 9$ and maps successively to
$(4x-1)/3,2x,x$ with the first image odd. The convergent orbit of a smaller
precursor suffices. The remaining classes modulo 9 are $0,1,3,6,7$.

At $1\le t\le37$ any prefix with $3^{J_t}<2^t$ guarantees a strict drop
through time $t$. Otherwise all labels so far would be at least $2^{16}$, and
the product of the ratios would be at most $(3+2^{-16})^{J_t}2^{-t}<1$. The
program tests this last inequality for every eligible pair $(t,J_t)$. Equal
powers are impossible. For surviving words evaluate the exact endpoint after
37 steps and then 14-step blocks until a strict drop. The fuel limits in the
code raise exceptions if insufficient.

We reindex the sieve to handle many high coordinates at once. Put $k=22$,
$h=15$, $H_0=2^h$, $U=M/2^k=6144$. Generate the triples
$(a,b,v)=(3^{J_k(b)},b,T^k b)$ surviving each prefix comparison by the two
lifts in (2). Write
$$
 f=va^{-1}\bmod H_0,\quad y=(v-af)/H_0,\quad
 l=b-2^k f,\quad x=l+2^k j,\quad f\le j<f+U.
$$
Then $T^k x=H_0y+aj$. For $aj=H_0q+z$, a length-$h$ table at $z$ gives
$r=3^{J_h(z)},s=T^h z$ and the flag $a3^{J_i(z)}>2^{k+i}$ for all
$1\le i\le h$. Thus $T^{37}x=s+r(q+y)$. For each $a$ precompute rows for
$0\le j<H_0+U$ with the flag, indexed by every $l\bmod9$ passing the class
condition for $x$. Binary search in the sorted bucket selects the stated
half-open range. It corresponds bijectively to the high coordinate
$0\le j-f<U$. The final block table uses (2) again. The census is 93,222
triples, 100,770,807 selected rows and 100,770,563 at or above the base. This
proves the induction. Since $M$ is even, $m>M$.

By (1) and the rational log checks,
$$
 \frac{176251}{111202}<\theta<\frac Sp
 <\frac{\ln3+1/(3M)}{\ln2}<\frac{125743}{79335}.
$$
The outer cross determinant has absolute value one. Inverting the matrix with
these two numerator-denominator columns expresses $(S,p)$ as a combination
with integer coefficients, both positive by the strict inequalities. The
coefficients are $125743p-79335S$ and $111202S-176251p$. Thus
$p\ge111202+79335=190537$ and $S\ge176251+125743=301994$ without assuming
coprimality.

All logarithm certificates use, for odd $b\ge3$ and $0<z<1$,
$$
 0<\ln\frac{1+z}{1-z}-2\sum_{j=1,3,\ldots,b-2}\frac{z^j}{j}
 \le\frac{2z^b}{b(1-z^2)}.
$$
Integrate the finite geometric expansion of $2/(1-z^2)$. Use $z=1/3$ for
$\ln2$ and $z=1/2$ for $\ln3$, with $b=81$ sufficient here. In particular
$0.693147<\ln2<0.694$ and $1.584<\theta<1.585$.

## 3. Four clocks on the same lap

Work with any finite family of nontrivial cycles. Extend a lap periodically on
integer dates $i$, with label $x_i$, and put
$$
 n_i=\lfloor\lg(x_i/3)\rfloor,\qquad
 (b_d,D_d)=(3,1),(4,2)\quad(d=0,1),
 \qquad b_d2^{n_i}\le x_i<(b_d+D_d)2^{n_i}.
$$
Here $n_i\ge33$. At an even step $n$ decreases by one. At an odd step $n$
increases by $d$, since $(3x+1)/2$ reaches $6\cdot2^n$ exactly for integers
$x\ge4\cdot2^n$ within the octave. For any integer function $f$ with
successive increments 0 or 1 the clock $i+f(n_i)$ is nondecreasing and
advances by exactly $S$ in a lap. Its half-open intervals between successive
readings partition all dates modulo $S$. Hence for any nonnegative periodic
weights the sum over intervals starting at odd sites is at most the sum on all
dates, even when an interval has two dates.

Take the four functions
$$
 20,\quad n-9,\quad n,\quad f_*(n)=\max(n,\min(n+9,155))
$$
with respective weights $w=(3000,3000,6100,14500)$. For the last clock an odd
site gets both dates when $d=1$ except for $146\le n\le154$, where it gets
only date $i+155$. In particular $n=145,d=1$ gives offsets 154 and 155 for the
last clock, while $n=154,d=1$ gives only 155. The first clock always gives
just one. The other clocks give $1+d$ dates.

Index the four coefficients from zero. Put $[y]_+=\max(y,0)$ and
$Z=\sum_{\rm odd}1/x_i$ over the family. Telescoping differences of
reciprocals gives
$$
 \sum_{\rm all}1/x_i\le(2-2/(3+1/M))Z< (400001/300000)Z
$$
for a nonempty family, since even steps double the weight and odd steps retain
at least $2/(3+1/M)$ of it. For $r_t=x_i/x_{i+t}$ let $F_i$ be the positive
part of 100000 minus the sum over the four odd-site intervals of $w_j r_t$ at
their offsets $t$. Put
$$
 q=300000-\lfloor400001\sum_j w_j/100000\rfloor-1=193599.
$$
Dividing the charge for date $i+t$ by $x_i$ gives its coefficient times
$1/x_{i+t}$. Thus the clock partitions give
$$
 \sum_{\rm odd} F_i/x_i
 \ge\left(100000-\frac{400001}{300000}\sum_jw_j\right)Z
 \ge qZ/3.
$$
Here we sum on the whole family before discarding negative terms. Applying (1)
with $3\ln2>2079441/10^6$ gives
$$
 \sum_C\eta_C\le\frac{3\cdot10^6}{2079441q}\sum_{\rm odd}\frac{F_i}{x_i}.
 \tag{3}
$$
The family restriction applies on both sides. No separate subtraction on an
octave is needed.

For $0\le t\le501$, multiplication of the step ratios gives
$$
 \frac{10^6}{1000001}\frac{2^t}{3^{J_t}}\le r_t\le\frac{x_i}{M},
 \qquad (1+1/(3M))^{501}<1000001/10^6.                     \tag{4}
$$
Thus any prefix at time $t$ must pass
$$
 3\cdot10^6\,2^t\le1000001(b_d+D_d)3^{J_t}2^{n-33}.        \tag{5}
$$
For one or two dates $t,\ldots,t+d$ use the integer lower debit
$$
 L(t,j,d,v,w)=
 \left\lfloor\frac{10^6 w\,2^t(3^v+2d)}{1000001\cdot3^j}\right\rfloor,
 \qquad j=J_{t+d},\quad v=J_{t+d}-J_t.
 \tag{6}
$$
At $t=20$ use $d=v=0$ regardless of the interval label. This debit alone
exceeds 100000 at nine ones and increases as the count falls.

### 3.1. The extra nine bits, $33\le n\le145$

Fix $n,d$, abbreviate $b=b_d,D=D_d$, and put $s=n+d-20$, $R=512$. Split the
word into lengths $20,s,9$. The first block has $a\ge10$ ones, $A=3^a$, and
starting residue $u$ odd in $[0,2^{20})$. Write $v=T^{20}u<A$. Keep exactly
those $u$ passing (5) throughout the first block. The routine computing
prefixes records the maximum $2^t/3^{J_t}$ including time zero. For $n\ge53$
all pass this filter since the maximum is at most $2^{20}$. This explains the
caching by $(n+d,a,\min(0,n-53))$.

Fix the middle word and its residue $z\bmod2^s$, $0\le z<2^s$. Put $b'=b/D$,
equal to 3 or 2. A start and its first endpoint must have the form
$$
 x=b2^n+u+2^{20}l,\quad 0\le l<2^s,\qquad
 T^{20}x=v+A(b'2^s+l)=z+2^s(b'A+m'),\quad 0\le m'<A.
$$
The last range follows from $0\le v<A$. Conversely, the congruence
$z+2^s m'\equiv v\bmod A$ on this interval yields $l=(z+2^s m'-v)/A$ in the
required range. The numerator is greater than $-A$ and less than $2^s A$. The
unit test modulo three excludes $b'2^s+l\equiv-u\bmod3$ because
$2^{20}\equiv1\bmod3$. Thus the allowed $m'$ are precisely the representatives
in $[0,A)$ of the following two residues modulo $3A$ per prefix, after a
common translation. Indeed, if $x\equiv k\bmod3$ then
$$
 2^s m'\equiv v+A(k-u)-z-Ab'2^s\pmod{3A}.
$$
Division by $2^s$ permutes $A,2A$ modulo $3A$, giving the point list
$$
 \underbrace{2^{-s}(v-A(u\bmod3))+A,\quad
             2^{-s}(v-A(u\bmod3))+2A}_{\text{points modulo }3A},
 \qquad \text{translation }-2^{-s}z-b'A.                     \tag{7}
$$
Inverses in (7) are modular. Keep multiplicities. By (2), if the middle block
has $j-a$ ones, the next endpoint is $T^s z+3^{j-a}(b'A+m')$. As $m'$ varies
modulo $R$ this is a permutation, and so are the nine subsequent parity bits.
This makes a bound on the distribution of $m'$ useful even without finding the
permutation.

For each group of points before translation, extend them periodically to the
integer line with period $3A$. For $W=A,A/9$ examine windows $(t-W,t]$ ending
at a point $t$ in $[0,3A)$. Count the points in the window by their residue
modulo $R$ in a histogram $h$, with $H_0=\sum h_r$. Record
$$
 M_W=\max H_0,\qquad E_W=\max(R\sum h_r^2-H_0^2).
$$
The sweep inserts at the right and removes points at or below $t-W$, updating
the sum of squares using $(h\pm1)^2-h^2$. The preceding period supplies any
needed points left of zero. Include partial insertions at a tied right
endpoint among the candidates for the two maxima. The final insertion gives
the complete window, so the extra intermediate candidates are harmless. Any
nonempty translated interval of $W$ consecutive integers is contained **on the
point set** in such a window by moving its right edge to the rightmost
included point. Translating by whole periods or by an integer just permutes
the residue bins. Containment is used for nonnegative rewards before
centering. We never assume that centered variance increases with inclusion.

Let $f_r\ge0$ be the rewards for the $R$ continuations in any order,
$T_0=\sum f_r$, $V_0=R\sum f_r^2-T_0^2$, $f_*=\max f_r$. We use Cauchy-Schwarz
in its finite form, obtained by expanding $\sum_i(a_i-tb_i)^2\ge0$ and
minimizing over real $t$ when $\sum_i b_i^2>0$ (the zero case is immediate).
By subtracting the means and applying this inequality, the window reward times
$R$ is at most
$$
 \min(RM_W f_*,\ M_W T_0+\lceil\sqrt{E_W}\rceil\lceil\sqrt{V_0}\rceil).
$$
For the reciprocal price substitute $l=(z+2^s m'-v)/A$ to obtain
$$
 x/2^n=b+D m'/A+2^{-n}\big(u+2^{20}(z-v)/A\big).
$$
Since $v<A$ and $n\ge33$, the last error is greater than $-2^{-13}$. On the
ninth $iA/9\le m'<(i+1)A/9$ use
$$
 U=10^8,\qquad P_i=\left\lceil\frac{U}{b+Di/9-2^{-13}}\right\rceil\ge U2^n/x.
$$
Charge $P_8$ on the full window plus $P_i-P_8$ on each of the first eight
ninths. With $P'=\sum_{i=0}^7(P_i-P_8)$ set
$$
 M'=P_8 M_A+P'M_{A/9},\qquad
 E'=P_8\lceil\sqrt{E_A}\rceil+P'\lceil\sqrt{E_{A/9}}\rceil.
$$
Applying the two estimates separately gives the bound
$$
 \min(RM'f_*,\, M'T_0+E'\lceil\sqrt{V_0}\rceil)             \tag{7a}
$$
on $RU2^n$ times the sum of reward divided by $x$ for this middle word and
first-block group. The error allowance in $P_i$ matters because the exact
affine correction need not have positive sign in the expression for $x$ above.

### 3.2. Computing the rewards

Start the middle count with multiplicity one, odd count $a$ and debit
$L(20,a,0,0,w_0)$. Branch on each successive bit, updating the count and
applying (5). Add (6) at the completions $n-9+d,n+d$ with weights $w_1,w_2$,
using the final bit when $d=1$. Combine equal count and debit states by
addition. Discard debits at least 100000. At the end, for count $j$ and debit
$v$, the last block with $i$ ones and last bit times $d$ equal to $u'$ has
reward
$$
 f=[100000-v-L(n+9,j+i,d,u',w_3)]_+
$$
with multiplicity $\binom{9-d}{i-u'}$, for $0\le u'\le d$ and $0\le i\le9$
(invalid entries are zero). These $R$ rewards dominate all actual remainders.
The middle multiplicity counts different $z$, and the point lists count the
first blocks once for each $z$. The two possible residues in (7) do not double
the count of any actual label, since its unit class is fixed.

Sum (7a) with the middle multiplicities over $a$, states, and $d$ to obtain
$D_n$. By (3), the contribution assigned to this octave on the right, rounded
up in units of $10^{-12}$, is
$$
          \left\lceil\frac{3\cdot10^{18}D_n}{2079441qRU2^n}\right\rceil.
$$
Every actual starting label with positive remainder occurs once before taking
upper bounds. Dropping periodicity from the list of candidate labels only
increases the bound.

### 3.3. Final octaves

For $146\le n\le500$ omit the debit at 20 and test only the word of length
$n+d$. Its first $t=n+d-9$ bits have $j$ ones, first bit one, last bit times
$d$ equal to $u$, hence multiplicity $\binom{t-1-d}{j-1-u}$. Append nine bits
with multiplicities as above and $k=j+i$ total ones. Use debits
$$
 L(n-9,j,d,u,w_1),\quad L(n,k,d,u',w_2),
$$
and $L(n,k,d,u',w_3)$ for $n\ge155$. For $146\le n\le154$ the last debit is
$L(155,k+155-n-d,0,0,w_3)$, allowing every missing bit to be a one. Sum the
positive remainders times multiplicities to give $G_{nd}$. The interval has
exactly one representative per word by (2). The upper units are
$$
 \left\lceil\frac{3\cdot10^{18}(4G_{n0}+3G_{n1})}{12\cdot2079441q\,2^n}\right\rceil.
$$

For $n\ge501$ positivity requires $r_n<100000/6100<25$. Since
$r_n\ge 2^n/(3+1/M)^{J_n}$, bound the indicator by
$5((3+1/M)^{J_n}/2^n)^{1/2}$. The sum over all words is at most
$5\cdot2^n\rho^n$ with $\rho=966/1000$ by the binomial theorem and
$(1+\sqrt{3+1/M})/(2\sqrt2)<\rho$. The program checks $\sqrt{3+1/M}<1.732052$
and $\sqrt2>1.414213$. There are two unit representatives per word in the full
octave. Each has $F_i/x_i\le100000/(3\cdot2^n)$. The infinite tail in upper
units is therefore
$$
 \left\lceil\frac{10^{18}\cdot10^6\rho^{501}}{2079441q(1-\rho)}\right\rceil .
$$

The computation uses 1,460 pairs of window estimates. For instance at key
$(50,12,-3)$ the two pairs $(M_W,E_W)$ in decreasing order of width are
$(50608,18444736)$ and $(5701,2941271)$. Here are the recorded upper units.

| Range of $n$ | Units of $10^{-12}$ |
|---|---:|
| 33 through 52 | 146244425910 |
| 53 through 145 | 119266018684 |
| 146 through 154 | 3474250145 |
| 155 through 500 | 6051951361 |
| 501 and above | 2173761 |
| Total | **275038819861** |

These bounds are common to every finite family. Strictness survives the
supremum since even the factor 5 in the last estimate can be uniformly reduced
to $\sqrt{100000/6100}$. For example $41/10$ still exceeds that square root,
so multiplying the last unrounded estimate by $41/50$ gives a uniform strict
saving. Taking the supremum over finite families proves
$$
 \sum_C\eta_C < 0.275038819861 .
$$
Every summand is positive and less than one, hence $S=\lceil p\theta\rceil$.
This also holds for $p=1,S=2$ on the omitted lap.

The finite estimate allows any permutation of the continuation bins for each
middle word. It does not give a uniform positive lower bound on the excess of
an extra cycle. It leaves open whether any such cycle exists.
