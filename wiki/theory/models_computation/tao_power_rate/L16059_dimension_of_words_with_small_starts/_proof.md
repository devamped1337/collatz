---
name: theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/_proof
desc: |
  Bias the free letters and weight their forced continuations.
  Reserve a long interval for averaging until the prefix is
  long enough to pay for the entire suffix. Test prediction
  on short blocks using partitions for the leading digits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/_proof

***

For [[theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/_index|L16059]]
use the notation of the statement. Only the exact linear
deficit result uses the continuation estimate in Section 1.

## 1. Forcing the last letters

Write $w_t(x)$ for the first $t$ parities from $x$.
Adding $2^t$ to $x$ preserves them and adds $3^{J_t}$
at time $t$, by induction on the affine steps. Thus the
next bit toggles. Starting with the single class modulo
one proves that parity words correspond bijectively to
classes modulo $2^t$. In particular $1\le a_t\le2^t$ and
$a_{t+1}-a_t\in\{0,2^t\}$. Also
$T^t x\ge3^{J_t}2^{-t}x>x$ at every positive ballot prefix.

Split a word of length $n=m+\ell$ after $m$ letters and
put $x=a_m$. The event $a_n\le2^m$ says exactly that the
remaining letters equal
$$
                         V=w_\ell(T^m x).
$$
Indeed $a_n$ must then equal $x$, and conversely the
concatenation is realized by $x$.

In the first $m$ positions, fix all bits outside one
interval of length at least $m/4$. Sample the letters
inside independently at a common
bias $q\in[1/4,3/4]$ for one. For some absolute $b>0$,
uniformly in these choices, every $\ell\le bm-1$,
every length-$\ell$ word $v$, and $I=[0,1)$ or $[1/2,1)$,
$$
 \Pr(V=v,\ (x-1)/2^m\in I)
             =|I|2^{-\ell}(1+O(m^{-2})).                       \tag{3}
$$
Use [[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|the profile bound of L14504 (1)]]
with $x_0=1$, $K=c=0$, $\kappa=\zeta=1/4$, $r=3$, and
$D=2$. Pair consecutive letters from the left of the interval
in disjoint pairs. Every three positions there contain a pair
start. Take all prefix counts allowed and sum over profiles.
The endpoint condition is one residue by the bijection,
and $|I|\ge2^{\ell-bm}$. This uses the rational Subspace
Theorem at infinity, two, and three through L14504 alone.
Choose $\beta_0<\min(1/10,1-p)$ positive with
$\beta_0<b(1-\beta_0)$. Thus $\ell=\lfloor\beta n\rfloor$
is in range for large $n$ and $0<\beta<\beta_0$.

## 2. Covers

Take $0<\beta'<\beta$, $\ell=\lfloor\beta'n\rfloor$,
and $m=n-\ell$. On every word in $G_\beta$, infinitely often
$a_n\le2^m$, and eventually $J_t\ge(p-\epsilon)t$ for
each fixed $0<\epsilon<p-1/2$. At such lengths the first
$m$ letters determine the full $n$, and the number of
possibilities is at most $2^{mH_2(p-\epsilon)}$. Indeed
at bias $p-\epsilon$ each eligible prefix has probability
at least the reciprocal of that bound.

When (3) applies, give all $n$ bits independent bias $p$.
Averaging (3) over the independent last $\ell$ letters
bounds the probability of their agreeing with $V$ by
$O(2^{-\ell})$. Every word with $J_n\ge(p-\epsilon)n$
has mass at least $2^{-n(h+C\epsilon)}$ for
$C=\log(p/(1-p))$. This gives at most
$O(2^{n(h+C\epsilon)-\ell})$ admissible words.

In each case cover at all eligible lengths beyond an
arbitrary cutoff. For any exponent above the upper
exponential rate in bits, the sum of the cylinder diameters
to that exponent tends to zero with the cutoff. Let
$\epsilon\downarrow0$ and $\beta'\uparrow\beta$ to obtain
the respective upper bounds. The ballot condition alone
gives the bound $h$ by the same count with $m=n$.

## 3. Tests on blocks

Begin with $s$ ones for a sufficiently large $s$. Given
a retained prefix of length $s$, take the next length
$n=s^2$. Use $m=n-\ell$, with $\ell=\lfloor\beta n\rfloor$
or $\lfloor n^{1/8}\rfloor$. The $m-s$ new free letters
determine the entire suffix $V$. Put
$$
 L=\lceil n^{1/4}\rceil,\qquad \delta=n^{-1/32},
 \qquad q=p_*+3\delta .
$$
For (2) and the sublinear construction set $p_*=p$.
For the elementary lower bound in (1) set $p_*=p/(1-\beta)$.
Thus $1/2<q<1$ eventually, and for (2) also $q\le3/4$.

Partition the free letters and, only for (2), the suffix
separately into consecutive blocks of length $L$ and a
possible shorter end piece. On each complete block require
all words of lengths $1$ through
$k=\lfloor\log\log n\rfloor$ to have frequency within
$\delta$ of their Bernoulli $q$ probability, using all
windows contained in the block. In particular the number of
ones is at least $(p_*+2\delta)L$.

For the constructions with $p_*=p$, impose one more test.
For any machine of the statement and all auxiliary data
described below require at most $(q+\delta)L$ correct
predictions on the block. These tests can be made on the
bits alone. In particular they do not require reading the
integer $a_n$ before its suffix has been determined.

To see this, suppose a block starts at the positive integer
$y$. Using counts $J_i$ local to the block, write
$$
 \log_b T^i y=\log_b y +J_i\log_b 3-i\log_b2+c_i
       \quad(b=2,3).
$$
The correction $c_i$ starts at zero and adds
$\log_b(1+1/(3T^i y))$ at each odd departure. For $i<L$
it is between zero and $O(L2^L/y)$ by $T^i y\ge2^{-i}y$.
The $K_b$ leading digits are constant on the half-open
cells bounded on the log circle by
$\log_b(j/b^{K_b-1})$ for $b^{K_b-1}\le j<b^{K_b}$.
Pull all boundaries back by all possible shifts
$J_i\log_b3-i\log_b2$. Modulo one only $J_i$ matters
for base two and only $i$ for base three. This gives
$O(L b^{K_b})$ cuts including zero. Distinct cuts have
circular spacing at least $2^{-O(L+K_b)}$. Indeed after
exponentiating into $[1,b)$ the values are rational with
numerators and denominators bounded by $2^{O(L+K_b)}$,
since normalization uses powers of $b$ with exponents
$O(L+K_b)$. Include $b$ itself for the last interval.
Subtract the fractions and use the bounded derivative of
the exponential on this range.

For a retained trajectory $y>2^{m-1}$ by the ballot and
size tests proved below. Hence $\log_b y+c_i$ crosses
at most one cut for large $n$. The initial cell and date
of crossing into the next cell, including a no-crossing
option, give the digit response to every realized shift.
Equality enters the cell on the right. In the test, allow
arbitrary such data for each base. Also allow arbitrary
initial state and residue. The residue updates using the
true bit since two is invertible modulo $d$. Given these
data each guess depends only on earlier letters in the
block. Allowing data inconsistent with any start only
adds tests.

Under independent Bernoulli $q$ letters the probability of
a failed block is at most $\exp(-n^{1/8})$ for large $n$.
Here are the details. For binary variables with conditional
means at most $v$, the upper deviation of the sum by $aN$
above $vN$ costs at most $\exp(-2Na^2)$. Indeed the
conditional exponential moment at $t>0$ is at most
$1-v+ve^t$, whose natural logarithm has second derivative at most $1/4$.
Iterate and use $t=4a$. Apply also to complements for
lower tails when the means are fixed. For a pattern of
length $j$ split the windows by position modulo $j$.
Each class has independent indicators and size at least
$L/(2j)$ eventually. The union over lengths, patterns,
and classes costs at most $2k^2 2^k\exp(-L\delta^2/k)$.
For a fixed prediction rule and auxiliary choices each
success has conditional mean at most $q$. The logarithm
of the number of table choices is $O(n^{4/64}\log n)$,
since a table is indexed by state, residue, and two digit
strings. The sizes, widths, and auxiliary data multiply
the number by at most a polynomial in $n$. This cost in
the exponent is smaller than $L\delta^2\ge n^{3/16}$.
The stated bound follows by summing.

## 4. A law of compatible extensions

Give the free letters independent bias $q$. For (2)
multiply the probability at each outcome by
$$
 W=2^\ell Q(V),\qquad Q(v)=q^{|v|_1}(1-q)^{\ell-|v|_1},
$$
where $|v|_1$ counts ones. The suffix itself is forced.
By (3), the weighted mass at each $v$ is
$Q(v)(1+O(m^{-2}))$. The total mass with $x>2^{m-1}$
is $1/2+O(m^{-2})$ by the upper half in (3).
For each tested free block there is a disjoint free
interval of length at least $m/4$, since $s+L=o(m)$.
Freeze all letters of the first $m$ outside that interval.
Summing (3) against $2^\ell Q(v)$ gives conditional
expected weight $1+O(m^{-2})$, uniformly in the frozen
letters. A failure on that block therefore has weighted
mass at most twice its independent probability. For a
suffix block the bound follows directly from the law of
$V$. The sum of all failure masses is $o(1)$.

In either elementary construction set $W=1$. There are
no suffix tests. Conditional on the free letters except
the last, the two choices of the last bit give least
starts differing by $2^{m-1}$. Hence $x>2^{m-1}$ has
probability at least $1-q$, bounded away from zero for
the given parameters. Again the failures cost $o(1)$.

Keep the upper half and all successful blocks in each
case, then normalize. This costs a bounded factor uniform
over old prefixes and stages. Repeat with $n$ in place
of $s$. The resulting probabilities define a probability
measure on infinite words, by successive finite choices.

## 5. Properties of the retained words

The old surplus $J_s-ps$ is at least $s^{31/32}$, starting
with the all-ones seed. Each tested complete block adds at
least $2\delta L$, so the initial surplus covers any loss
from incomplete blocks and a current partial block, at most
$3L$. For $p_*=p$ this includes the whole untested sublinear
suffix when present. The end surplus is at least
$2\delta(n-s-3L)-3L\ge n^{31/32}$ eventually. For
$p_*=p/(1-\beta)$ even a suffix of all zeros leaves
$$
 (p_*+2\delta)(m-s-L)-pn\ge n^{31/32}
$$
eventually, since $2(1-\beta)>1$ and $s+L=o(n^{31/32})$.
This lower estimate holds throughout the suffix. Induction
proves the ballot test and justifies the site bound used
for prediction. The length and size tests give the required
lower limit for a linear deficit.

For $p_*=p$, on any prefix ending during a stage, complete
blocks have frequencies approaching the Bernoulli $p$
values for every fixed pattern. The losses at block joins
are bounded by the pattern length per join. Fragments of
total length $O(L)$ are negligible even near the beginning
of the stage since $L=o(s)$. For example the error through
an intermediate length $s+u$ for a fixed pattern is at
most the error in its count through $s$, plus
$O((\delta+1/L)u+L)$ with a constant depending on the
pattern. At full lengths the old part is negligible,
giving convergence there and hence at every length.
On any interval of length at least $n^{2/3}$ the old
prefix and all fragments cost $O(s+L)=o(n^{2/3})$.
Consequently the proportion of ones is $p+o(1)$ there.
The prediction test applies block by block with the true
auxiliary data, proving the error bound.

If two sites on a tested trajectory were equal at distance
$r>0$ with $j$ odd steps in between, then
$$
 0<\log(2^r/3^j)\ll n2^{-m}
$$
by the product of the odd correction factors. There must
be at least one odd step since halvings alone decrease a
positive integer. For $r<m/2$ the integer gap gives a lower
bound at least $2^{-r}$, impossible for large $n$. For
$r\ge m/2$ the complete blocks yield
$j-pr\ge2\delta(r-O(s+L))-O(s+L)>0$, also impossible.
This distinctness assertion is used only for $p_*=p$.

## 6. Intermediate cylinders

Consider any retained old prefix. Write $M=m-s$ and
let $D(u)$ be minus the binary log of the conditional
mass of the cylinder extending it by $u$ specified
letters, $0\le u\le n-s$. Empty cylinders need no bound.
Put $h_*=H_2(p_*)$. By the count test on complete blocks,
the first $u\le M$ free letters have product probability
at most
$$
              2^{-h_*u+O(\delta u+L)} .
$$
Indeed their count differs from $p_*u$ by $O(\delta u+L)$
and both log probabilities vary by $O(\delta)$ near the
fixed bias. In the elementary cases this yields
$D(u)\ge h_*\min(u,M)-O(\delta u+L+1)$ at all lengths,
since the suffix is determined. For $u>M$ the ratio $M/u$
is at least $1-\beta-o(1)$ in (1), or $1-o(1)$ in the
sublinear case.

For (2) one has $h_*=h$. Up to $u=M/2$, (3) applied
to the remaining free interval gives expected weight
$1+O(m^{-2})$ before pruning, conditional on the specified
letters. Thus
$$
               D(u)\ge hu-O(\delta u+L+1).
$$
For $M/2<u\le M$ bound the weight on retained outcomes
by $2^{(1-h)\ell+O(\delta\ell+L)}$ using the suffix
count test. Here $(1-h)\ell\le\beta u$ eventually.
Indeed $1-h<1/4$, since
$1/2<p<2/3$ and $H_2(2/3)>3/4$, while $M/2>n/4$.
This gives $D(u)\ge(h-\beta)u-o(n)$ in this range.
Beyond $M$ use the sharper endpoint value
$$
 D(u)=D(M)\ge hM-(1-h)\ell-o(n)
              =(h-\beta)(n-s)-o(n).
$$

Let $d$ be the claimed lower dimension in each case.
The full-stage cost is at least $d(n-s)-o(n)$.
As the stage lengths square, the accumulated errors up
to the old length $s$ sum to $o(s)$. For a partial stage
the errors $O(\delta u+L+1)$ are $o(s+u)$, and the
$o(n)$ errors only occur for $u$ comparable to $n$.
Every cylinder of depth $t$ therefore has mass at most
$2^{-dt+o(t)}$ uniformly. For any $d'<d$, a sufficiently
small set has mass at most its diameter to the power
$d'$ since it lies in a cylinder of that diameter,
with singletons of mass zero. Summing over covers gives
dimension at least $d'$. Letting $d'$ increase to $d$
proves all the lower bounds.
