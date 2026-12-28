---
name: theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_proof
desc: |
  Pad binary and ternary continuations to one length. A
  repeated pair of states forces short periods on a long
  word. The mark has positive variance there while all
  shifts through one period have small mismatch.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_proof

***

For [[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_index|L15550]]
use the unit suffixes of
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof|L15549, proof §4]],
the short-prefix variance estimate, and the fair pair bound.
Suppose along lengths $N\to\infty$ there are exact readers
with $\log_2 q=o(N)$ for their state counts $q$.
Take integers $k\to\infty$ with $\log_2 q=o(k)$ and
$k=o(N)$.

## 1. Choosing a binary and a ternary length

For each $n=\lfloor N/10\rfloor,\ldots,\lfloor N/10\rfloor+k$
put
$$
 j(n)=\lceil(n+1)\log_3 2\rceil,\qquad
 \alpha_n=2^n/3^{j(n)}\in(1/6,1/2].
$$
At some such $n$, for every integer $a$ and every integer
$1\le b\le2^{k/5}$,
$$
                      |\alpha_n-a/b|>2^{-3k/5}.             \tag{1}
$$
Otherwise choose an approximant of error at most $2^{-3k/5}$
at each $n$. Consecutive ratios of the true values are
$2$ or $2/3$. The next approximant differs from this ratio
times the preceding approximant by at most $3\cdot2^{-3k/5}$,
but if unequal they differ by at least $1/(3\cdot2^{2k/5})$.
For large $k$ the ratios must therefore be exact. The exponent
of two in the approximants rises by one at every step. It
cannot rise by $k$ since every approximant has positive
numerator no larger than its denominator and hence exponent
in $[-k/5,k/5]$.

Fix this $n$, $j=j(n)$, $M=3^j$, and $L=2^{n-1}$. Both
$n+k+1$ and $6j+k+1$ are at most $N$ for large $N$.
If two prefixes of the same length at most $k+1$ leave
the same state, any common continuation gives the same
answer. For prefixes $A,B$ tending to infinity this implies
$$
 \begin{aligned}
 f(2^n A+r)&=f(2^n B+r) &&(0\le r<2^n),\\
 f(M A+t)&=f(M B+t) &&(0<t<M,\ 3\nmid t).
 \end{aligned}                                               \tag{2}
$$
For the first line append the $n$ bits of $r$, and for the
second the $6j$ bits of the unit suffix for $t$. In both
cases append enough trailing zeros to reach $N$ bits.
These doublings preserve the mark and all sites in the
inverse construction are at least the prefix value. Thus
no path uses invariance at a defect.

## 2. Common words and periods

Take each $2^k\le A<2^{k+1}$ and choose $r_0=0$ or $L$
so that
$$
           2^n A+r_0=M C_A+d_A,\qquad 0\le d_A\le M-L .
$$
Such a half exists since the full binary row meets at most
one interior boundary of the ternary rows. We have
$2^k/6-1<C_A\le2^k+1$. Group the $A$ by the choice of
half, the reader states after $A$ and after $C_A$, the
binary length of $C_A$, the residue of $d_A$ modulo three,
and $\lfloor10d_A/L\rfloor$. Since $M<12L$ and the binary
lengths have bounded variation there are at most $Cq^2$
groups for an absolute $C$. Discard groups smaller than
$2^k/(Cq^2 k)$. The discarded fraction is at most $1/k$,
and every retained group has size $m\ge2^{k-o(k)}$.

In a retained group the word
$F(r)=f(2^n A+r_0+r)$ for $0\le r<L$ is common by (2).
So is $G(t)=f(M C_A+t)$ on unit offsets. Choose
$e\in\{0,1,2\}$ with $3\nmid d_A+e$ throughout the group.
Then
$$
            F(r)=G(d_A+r)\qquad (0\le r<L,\ r\equiv e\bmod3)
$$
for every $A$ in the group. The offsets $d_A$ are distinct,
since equality would imply $M\mid A-B$ and $|A-B|<2^k<M$.
Comparing at a common argument of $G$ makes every
$|d_A-d_B|/3$ for $A\ne B$ a period of the indicated
subsequence of $F$.

All these periods are at most $L/30$. On a word of length
at least $a+b$, two periods $a<b$ give period $b-a$.
Compare positions $i$ and $i+b-a$ using $i+b$ if $i<a$
and $i-a$ otherwise, indexing from zero. All the required
positions are in the word. The subsequence has length at
least $\lfloor L/3\rfloor$, so repeated subtraction gives
period $P=G_0/3$, where
$$
                G_0=\gcd_{A\ne B}|d_A-d_B|.
$$

## 3. One triangle bounds the period

The integer points $(A,C_A)$ lie between two parallel lines
of slope $\alpha_n$ at vertical separation one. If collinear,
their reduced slope $a/b$ has denominator dividing every
horizontal difference, so $b\le2^k/(m-1)=2^{o(k)}$.
The extreme horizontal difference is at least $m-1$, giving
$|\alpha_n-a/b|\le1/(m-1)=2^{-k+o(k)}$, contrary to (1).

Choose one noncollinear triple. For its two difference
vectors $(x,y),(x',y')$ from a vertex we have
$2^n x-M y\equiv2^n x'-M y'\equiv0\pmod{G_0}$.
Hence both $2^n$ and $M$ times $xy'-x'y$ vanish modulo
$G_0$. As $\gcd(2^n,M)=1$, the nonzero determinant is
divisible by $G_0$. Its magnitude is twice the triangle
area, at most $2^{k+1}$ by containment in the strip over
an interval of length $2^k$. Thus $\log_2(3P)\le k+1=o(n)$.

## 4. Testing the period

The lemma `tracks_short_prefixes` in
`paper/parts/p02_two_starts/several_tracks.tex` gives
variance $o(1)$ for the conditional means of the mark on
the first $k+2$ bits of the uniform binary cube of length
$n+k+1$, since $k+2=o(n+k+1)$. Give zero the value zero.
The overall mean is $p+o(1)$ by natural density. Each
chosen half above is a full cell of this partition.
The retained halves cover a fraction $1/4-o(1)$ of the
cube. Thus one retained half has mean $p+o(1)$.

For uniform $x$ in this half all $n-1$ low bits are fair.
For each integer $1\le h\le2^{k+1}$ apply
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
to $x,x+h$ through $\lfloor(n-1)/2\rfloor$ steps.
Failure of site and count agreement has probability
$O(\sqrt{(1+k)/n})=o(1)$ uniformly. All paths stay above
the defects that long. Thus the marks differ with probability
$o(1)$. Applying this to shifts one and two, with at most
two boundary terms, gives the same mean $p+o(1)$ on each
of the three residue classes.

Take $x$ uniform on the selected unit subsequence of this
half. The mismatch bound still holds, since we restrict to
a fraction $1/3+o(1)$. Average the shifts $3h$ for
$0\le h<P$. The initial index on this subsequence modulo
$P$ is within $O(P/L)$ of uniform. Adding $h$ makes the new
index modulo $P$ uniform independently of the initial one.
Extending the periodic word past the end costs $O(P/L)=o(1)$
in this test. Consequently the mismatch tends to
$2p(1-p)>0$, a contradiction. This rules out the supposed
sequence and proves the eventual exponential bound.
