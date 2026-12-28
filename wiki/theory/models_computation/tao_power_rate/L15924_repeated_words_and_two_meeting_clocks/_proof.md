---
name: theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/_proof
desc: |
  Sample exit sites modulo powers of two and first
  landings modulo powers of three. Compare the constant
  terms of short meetings at a negative rational input.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/_proof

***

For [[theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/_index|L15924]]
a word is literal when each letter is the parity of the
site before the step. Work also with rationals of odd
denominator. If the prescribed endpoint has odd denominator
then the word is literal. The first wrong parity would
introduce a factor of two in the reduced denominator,
and every later step would double its binary part.
Consequently a length-$i$ word fixes one input class
modulo $2^i$, by its odd affine numerator slope. Each
class gives one word. We count odd departures by $J_i$.

## 1. Sampling after the repeated word

The denominator $D$ divides $2^\ell-3^j$ and is prime
to six. One integral member makes $b$ a unit modulo $D$.
Integrality thus picks one class modulo $P$, and positivity
only removes an initial segment. Iterating about the fixed
point gives the exit
$$
 z_r=F_{w^r}(x_r)=(A+b3^{jr})/D .
$$
This is integral by $3^j\equiv2^\ell\bmod D$, so the
repetitions are literal. With $p=gd$ compare
$$
 u=z_{r-Pd},\qquad v=z_r=3^p u+I,\qquad
 I=(1-3^p)A/D\in\mathbb Z .
$$
After $m$ steps require equal sites and
$J_m(u)=p+J_m(v)$. These are precisely the total count
and site tests. Within a class of $u$ modulo $2^m$ both
words are fixed, and when the count condition holds the
two final affine functions have equal slope in $u$.
Thus success depends only on the class.

Set $B=v_2(3^{2g}-1)$. A change of $2s$ in $t$, $s>0$,
changes $u$ by a number of valuation $B+v_2(s)$, since
$b,D$ are odd. Indeed $3^{2g}\equiv1\bmod8$, so each
squaring raises the valuation of the difference from one
by one, and odd powers preserve it. Within each parity
of $t$, every $2^{m-B}$ successive terms therefore give
the complete class of $u$ with $B$ low bits fixed, modulo
$2^m$ for $m>B$. In the whole block the cost of incomplete
periods is $O(2^m/X)=O((\log X)^{-2})$.

For fair $u$ modulo $2^m$ use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
The normalized size $|I|/(1+3^p)$ is bounded by $|A|/D$.
Its upper bound gives failure $O_w((1+p)/\sqrt m)$,
at cost at most $2^B$ upon restriction. This includes
the limit zero when $p=o(\sqrt m)$.

For $p/\sqrt m\to a>0$ strip off the first $B$ steps.
Write $i,i'$ for their odd counts and $C,C'$ for the
numerator constants on $u,v$. Within the class the
new sites satisfy
$$
 v_B=3^{p'}u_B+I',\quad p'=p+i'-i,\quad
 I'=(3^{i'}I+C'-3^{p'}C)/2^B .
$$
Eventually $p'>0$, so $I'$ is integral by evaluation at
one such $u$. Its normalized size stays bounded in terms
of $w$ alone. The new $u_B$ ranges uniformly modulo
$2^{m-B}$ by the odd slope on the free bits. For finite
$a$ the moving limit of L14135 now gives $\operatorname{erf}(a)$.
Its log-size hypothesis holds since $\ln(2+|I'|/(1+3^{p'}))$
is bounded. Positive lifts of the residues can always
be taken large enough for both sites.

If $a=\infty$, the change from $p'$ in the adjusted count
gap has mean square at most $m-B$. Each next bit in each
row is individually fair given the previous input bits,
by the odd slope on the remaining bits. Hence the gap
increments are orthogonal and have size at most one.
Success needs a change of magnitude $p'$, so has probability
at most $(m-B)/(p')^2$. This proves all pair limits.
For joint success use the union bound on $K$ adjacent pairs
for the upper bound on failure and use the extreme pair
for the limit one. This proves (a).

## 2. An inverse path to the first odd landing

For $r\ge1$ let $\tau$ be the position of the first one
in $w$, numbered from one. Its landing
$$
 y_t=(3x_r+2^{\tau-1})/2^\tau
$$
is a unit at three. Work within one parity of $t$.
For $s\ge1$ we have
$$
 v_3(y_{t+2s}-y_t)=H+v_3(s),\qquad
 H=1+v_3(b)+v_3(2^{2\ell P}-1).
$$
This follows by factoring the difference and cubing
successively. Cubing raises $v_3(a-1)$ by one when
$a\equiv1\bmod3$, and exponents prime to three preserve it.
The same fact for $4$ gives the order $2\cdot3^{H-1}$
of two modulo $3^H$. Choose $0\le e<2\cdot3^{H-1}$
so $2^e y_t\equiv-1\bmod3^H$ throughout the parity.

Take the given binary progression, splitting by parity
and keeping the larger part if needed. Its step is twice
a unit at three. For $X'$ terms left put
$h=H+\lfloor\log_3 X'\rfloor$. Every $3^{h-H}$ consecutive
terms give all lifts of $y_t\bmod3^H$ modulo $3^h$ once,
so one has $3^h\mid 2^e y_t+1$. The positive integer
$$
 z=2^h(2^e y_t+1)/3^h-1
$$
takes $h$ odd steps to $2^e y_t$ and $e$ halvings to $y_t$.
Now $y_t=O_w(x_r)$, $h=\log_3 X+O_{w,b}(1)$ and $e$
is bounded in terms of $w,b$. This proves (b)'s size
and time bounds. Replacing $h$ by each integer from
$H$ through $h$ gives distinct visitors since their
sizes plus one have ratio $2/3$. All but $O_{w,b}(1)$
are smaller than $x_r$. If the starts themselves are
units at three on this parity, the same construction
applies to $x_r$ at time zero with $H$ reduced by one.

For $x=8^r-5$ and the stated guard, $3^h\mid 8x+3$.
Now $2^h(8x+3)/3^h-1$ takes $h$ odd steps to $8x+2$
and then $0100$ to $Tx$. It is positive and smaller
than $x$ since $(2/3)^6\cdot8<1$ and $(2/3)^6\cdot3<1$.
The site $x$ itself is divisible by three for odd $r$.
Its only predecessors are obtained by repeated doubling.
Finally $64$ generates the units congruent to one modulo
nine at every precision $h\ge2$, since $v_3(64-1)=2$.
Thus $64^{(r-1)/2+1}\equiv37\bmod3^h$ picks exactly
one class as claimed.

## 3. Sampling a fixed run length

Now let $r\ge3$ be odd. The word $110$ has map
$F(x)+5=9(x+5)/8$. Thus $x=8^r-5$ and $y=2^{2r+1}-1<x$
reach $Q-5,3Q-1$ by $(110)^r,1^{2r+1}$ respectively.
Write $Y$ for site plus one. The actions of letters
$1,0$ are $3Y/2,(Y+1)/2$. From $Q-4,3Q$ the next
words $0010,0100$ give
$$
 V=(3Q+5)/16,\qquad 3V .
$$
Both are integral since $Q\equiv9\bmod16$. Put
$k=v_2(V)$ and $U=3^k V/2^k$. Both take $k$ ones
to $U,3U$ and then a zero to the **ordinary** sites
$$
 u=(U-1)/2,\qquad 3u+1.
$$
At this point the donor $y$ has one more odd departure
and the dates are $3r+5+k,2r+6+k$.

By squaring, $v_2(9^s-1)=3+v_2(s)$ for $s>0$.
Thus nine generates all units congruent to one modulo
eight at each binary precision. Exact $k$ requires
$3Q+5\equiv2^{k+4}\bmod2^{k+5}$, prescribing one such
unit $Q$ and one odd class of $r$ modulo $2^{k+2}$.
For $r$ increasing by $2^{k+2}s$ the change in $u$
has valuation $3+k+2+v_2(s)-(k+5)=v_2(s)$.
Any $2^n$ consecutive class members therefore give
all $u\bmod2^n$.

Success requires equal sites and $J_n(u)=1+J_n(3u+1)$.
As in Section 1 this depends only on the residue. Once
true it persists. Apply the fair assertion of
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
at $(1,1)$ to obtain the claimed asymptotic with the
same probability on every complete block. For the global
bound keep $k\le n$ and discard at most $(n+1)2^n$ terms
in incomplete blocks. Larger $k$ require $2^{n+5}\mid3Q+5$,
one class modulo $2^{n+2}$. With the stated $n$ both
losses together are $O(\sqrt X\log X)$. This proves (c).

The next source bit after the zero is one exactly when
$U\equiv3\bmod4$. The donor then takes a zero, giving
shifted endpoint $3(U+1)/4$ on both paths. This is
exactly the congruence of (d), one odd class modulo
$2^{k+3}$ for each $k$. The classes are disjoint and
their densities among odd exponents sum to
$\sum_{k\ge0}2^{-k-2}=1/2$. The tail $k\ge K$ is
contained in one class modulo $2^{K+1}$ by divisibility
of $3Q+5$. Hence summing the densities is valid, even
after imposing a lower bound on $r$ separately at each
$k$. The claimed meeting at $k+6$ follows. Every nonempty
prefix from $x$ up to it has multiplicative gain above
one for $r\ge36$, since the repeats gain $9/8$ each,
their proper internal prefixes increase, and the suffix
has only four zeros with $(9/8)^{36}>16$.

## 4. Reducing short numerical meetings to identities

Take $r\ge36$ and both suffix lengths at most
$M=\lfloor r/2\rfloor$. For $D<r$ the shifted donor
output is at most $(3/2)^M3^{3r/2-1}$, strictly less
than $(9^r-4)/2^M$, a lower bound on the source.
Indeed multiplication by $2^M$ gives at most $9^r/3$.
For $D\ge r$ use
[[theory/spine_potential/L1567_short_suffix_merger_rigidity/_index|L1567]].
A nonidentity needs length at least $\min(2r,D)-1>M$.
An identity forces $q=3^b$ for $b\ge0$, so we need only
consider affine identities in $Q$ against $3^dQ-1$,
$d=D+b-2r$.

For any integer $d$, equality of slopes forces equal
lengths by their binary valuations. The donor word
must be literal at the realizing $Q=9^r$, even for
$d<0$. Its input has odd denominator and the matching
endpoint is integral. Thus a nonempty donor word starts
in zero.

## 5. The first possible identity

Use shifted outputs multiplied by $2^t$. Their constants
in $Q$ start at $-4,0$. At date $t$ a one triples the
constant and a zero adds $2^t$. On $0010\,1^k$ the
source constant stays negative through date three and
equals $5\cdot3^{t-4}$ for $4\le t\le k+4$.
The donor constant is nonnegative. For a match in this
latter range, list the donor zeros at positions
$0=s_1<\cdots<s_z<t$. Divide the constants by $3^{t-z}$.
We need
$$
 \sum_{j=1}^z 3^{j-1}(2/3)^{s_j}=5\cdot3^{z-4}. \tag{1}
$$
The left side is at most $2^z-1$ by taking consecutive
positions from zero. This excludes $z\ge7$ by comparison
at seven and growth thereafter.

For completeness the following exact recursion tests all
remaining cases. For each $z$ call it with $j=2$, $i=1$
and $R=5\cdot3^{z-4}-1$. The arguments are the next
zero number, its first possible position and the residual.
At $j>z$ return $[R=0]$. Otherwise return false for
$R\le0$. Put $p=3^{j-1}(2/3)^i$. While
$(2^{z-j+1}-1)p\ge R$, try the recursive call
$(j+1,i+1,R-p)$ if $p\le R$, returning true on success.
Then increase $i$ by one and multiply $p$ by $2/3$.
Return false on leaving the loop. The stopping bound
packs the remaining zeros consecutively, so excludes
every later choice as well. Counting each initial call,
the calculation gives
$$
\begin{array}{c|rrrrrr}
 z&1&2&3&4&5&6\\
 \text{calls}&1&1&4&14&15&6\\
 \text{successes}&0&0&0&0&0&0
\end{array}
$$
with an integer implementation in the
[[theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/evidence/_index|finite checks]].

At $k+5$ the source constant is $5\cdot3^k+2^{k+4}$.
For $k\ge1$ this is a unit modulo three. A matching donor
also ends in zero, and canceling that step would give
equality one step earlier. For $k=0$ the constant is $21$.
The donor starts with zero, so its constant at date one
is one. At every date $t\ge1$ it is at least $2^t-1$.
Adding $2^t$ or tripling gives at least $2^{t+1}-1$,
so at date five the donor constant is at least $31$.
This proves (d) by Sections 3 and 4.

## 6. A window excluding every shift

Fix $k,n$ as in (e). After the initial thirteen bits
of the prescription we may freely choose at least
$\lfloor(n-13)/5\rfloor$ complete blocks. They are
distinguishable since neither block is a prefix of
the other. The first prescribed zero is automatic at
$U$, and the remaining $n-1$ bits prescribe one class
of $u\bmod2^{n-1}$. By Section 3 this is one binary
progression of odd $r$. It intersects the ternary guard
of Section 2 infinitely often.

For any word $w$ put $z(w)$ equal to its number of zeros,
$i(w)$ its number of ones, and define
$$
 D(w)=\sum_{j<|w|,\ w_j=0}2^j3^{-J_j(w)} ,
$$
where $J_j(w)$ counts the ones strictly before position
$j$ starting at position zero. Its shifted map is
$Y\mapsto3^{i(w)}(Y+D(w))/2^{|w|}$. As in (1),
$D(w)\le2^{z(w)}-1$. For every nonempty prefix $w$
of the prescribed continuation,
$$
 1\le D(w)\le 3+4(2/3)^8+
 \frac{2^{13}}{3^{10}}\frac8{11}<4 .
$$
Indeed each subsequent block contributes at most $8/27$
in its own coordinates and scales later terms by at
most $16/27$.

Section 5 excludes identities through date $k+4$.
Suppose there is an identity after a further $w$.
Let $v$ be the entire donor suffix from $3^dQ-1$.
By Section 4 the lengths agree and $v$ starts in zero.
Since $U=3^k(3Q+5)/2^{k+4}$, equality of slopes and
constants requires
$$
 z(v)=d+3+z(w),\qquad
 D(v)=3^d\left(\frac53+\frac{2^{k+4}}{3^{k+1}}D(w)\right).
$$
The bracket is between one and three by the bound on $k$.
Thus $D(v)\ge1$ forces $d\ge0$. Also
$(3/2)^d<2^{n+3}$, giving $d<2(n+3)$ and
$z(v)\le Z=3(n+3)$.

Evaluate at $Q=-5/3$, congruent to the realizing $Q$
modulo $2^{k+4}$. The first $k+4$ donor bits persist.
For $d=0$ the ordinary donor starts at $-8/3$, halves
three times and then hits zero, exceeding the zero
budget by date $k+4$. For $d\ge1$ its absolute value
starts at $a=5\cdot3^{d-1}+1$ and evolves by halving
or $(3a-1)/2$. It must reach one by that date.
Indeed, before reaching one, any run of ones from
$b>1$ has length at most $\log_2 b$ by divisibility
of $b-1$ by the corresponding power of two. Even a
partial run at most doubles the logarithm of the site.
There are at most $Z+1$ runs, with initial log below
$2(d+1)$. Summing the geometric bound gives duration
at most
$$
 Z+2^{Z+1}2(d+1)<2^{5(n+3)}\le k ,
$$
using $d<2(n+3)$ and $n\ge13$.

Let $z_0$ count the halvings through the hit of one.
All later anchor bits are ones. The shifted output at
$k+4$ vanishes at the anchor, so comparison of slopes
makes it $3^hU$ identically, $h=d+3-z_0$. For the
remaining donor word $v'$ we need $D(v')=3^hD(w)$.
Its first bit is zero since $3^h U$ is odd at the
realizing input. Hence $h\ge-1$ because $D(w)<4$.
The signed absolute odd steps never decrease the site.
It follows that
$$
 5\cdot3^{d-1}+1\le 2^{z_0}\le2^{d+4},
$$
which fails at six and thereafter.

For $d=1,2$ the starts $6,16$ hit one with three and
four halvings respectively, both giving $h=1$. For
$d=3,4$ the starts $46,136$ enter the cycle
$34,17,25,37,55,82,41,61,91,136,68$.
For $d=5$ the path from $406$ passes through
$203,304,152,76,38,19,28,14,7$ and cycles through
$7,10,5$.

This leaves $3U$. The value $U=-3-4(2/3)^8$ gives the
prescribed first thirteen bits $0011111111011$ and
therefore fixes the class of $U$ modulo $2^{13}$.
At $3U$ the bits are $0110110110000$. For length one
the donor sum is one versus three required. At lengths
two through twelve it is at most $5537/729<9$ versus
at least nine. From thirteen onward it is at least
$9633/729>12$ versus less than twelve. This excludes
the last identity. Section 4 gives the numerical
conclusion of (e).

## 7. Fixed zero budgets

There is also a finite test of affine equality when the
source begins in zero and has at most a fixed $E$ zeros.
For equal lengths $t$ divide the two constants of
Section 5 by $3^t$. They become
$3^{-z(w)}(-4+D(w))$ and $3^{-z(v)}D(v)$.
The first has modulus effectively bounded away from zero.
Indeed allow trailing zero positions to go to infinity,
contributing zero. The possible lists, padded to $E$
positions with infinity, form a compact set and the sums
are continuous. Each retained list starts at position zero,
so clearing powers of three in $D(w)-4$ gives an odd
numerator. For an effective bound truncate at position
$M$ and bound the omitted sum by
$E3^{E-1}(2/3)^M$. Increasing $M$ eventually separates
all truncated values from four by more than this error.

As the second modulus is at most $(2/3)^{z(v)}$, this
bounds the donor zeros effectively too. Guess both final
zero counts, which also fix the required shift by slopes.
After clearing fixed powers of three the constant test
has form $\sum_{i<t}c_i(2/3)^i=0$ with bounded integer
coefficients determined by the bits and zero counts
so far, including the constant at zero. On success
$$
 R_h=(3/2)^h\sum_{i<h}c_i(2/3)^i
$$
is integral, since the prefix expression has only binary
denominators and the negative remaining sum only ternary
ones. Also $|R_h|\le3\max_i|c_i|$. Start at zero, update
by $3(R_h+c_h)/2$, reject violations and require zero
at the end with the guessed counts. This finite automaton
tests only formal identities, without deciding which
starts realize the paired words.
