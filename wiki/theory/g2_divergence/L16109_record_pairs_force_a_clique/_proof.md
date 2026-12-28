---
name: theory/g2_divergence/L16109_record_pairs_force_a_clique/_proof
desc: |
  Splice padded runs through minimum-rank images. Build the
  required numeral extensions by repeating one parity word,
  controlling the leading digits, and preserving the low digits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16109_record_pairs_force_a_clique/_proof

***

This proves [[theory/g2_divergence/L16109_record_pairs_force_a_clique/_index|L16109]].
All words below are in time order or low digit first. A finite
automaton can read a reversed language by reversing arrows and
exchanging initial and final sets. Keeping the subset of possible
states, including the empty set, gives complete deterministic
machines. We may include a dummy binary machine.

## 1. From genuine pairs to a clique

For one machine let $D(v)$ be the transformation of its state set
$Q$ obtained by reading the second word $v$ against padding on the
first track. States act on the left, so $qD(uv)=qD(u)D(v)$.
Choose a nonempty word $d$ minimizing the image size of $D(d)$.
Any word containing $d$ has the same minimum image size.

Construct tested pairs $(x_i,y_i)$ in stages. In every base the
numerals at stage $i$ must extend the previous target numeral
$P_{i-1}$, initially empty, in the form
$$
 x_i=P_{i-1}\alpha_i,\qquad
 y_i=P_{i-1}\beta_i=P_i,\qquad 0<|\alpha_i|<|\beta_i|.
$$
Require for each machine that $D(\alpha_i)=D(\beta_i)$ and that
the part of $\beta_i$ after $|\alpha_i|$ digits contains its $d$.

Write $q_i$ for the final state on $(x_i,y_i)$. It lies in the
image of the last padded part, which has minimum image size.
The image of $D(P_i)$ is contained in this image and has at least
that size, so $q_i=r_iD(P_i)$ for some $r_i$. Choose infinitely
many indices with constant tuple of $r_i$ across the machines.
For two such indices $i<j$, the run on $(x_i,x_j)$ first reaches
$q_i$. Its final state is
$$
 q_iD(\beta_{i+1}\cdots\beta_{j-1}\alpha_j)
 =r_i D(P_j)=q_j.
$$
The product includes all intervening stages. Thus the Boolean
answer is true, as it is on $(x_j,y_j)$. The $x_i$ strictly increase.

If finitely many relations covered this clique, color each forward
pair by one covering it. Pick a first vertex and infinitely many
successors of one color from it. Iterate within the retained set.
Some chosen color recurs infinitely often and the corresponding
vertices give an infinite chain of that color.

## 2. Requirements for one stage

Write $P$ for the preceding target integer, initially $5$ or $11$
in the respective tests. Let $\ell_b$ be its numeral length in base
$b$, initially zero. Put
$$
 M=\operatorname{lcm}(12,b^{\ell_b}\text{ over the bases})
   =2^u3^K m,\qquad \gcd(m,6)=1,\qquad
 J=\prod_{\text{machines}} |Q|^{|Q|}.
$$
Take $J+1$ sites $z_i=T^{in}z_0$ for $0\le i\le J$.
We will make them all congruent to $P$ modulo $M$, longer than
the old prefixes, and such that every earlier and later site
form a tested pair.

Choose a small $\xi>0$ with $J\sum 10b\xi<1/2$, summing over
machines. For each machine fix $G$ large enough that at most
$\xi b^G$ words of length $G$ avoid its $d$. The fraction is at
most $(1-b^{-|d|})^{\lfloor G/|d|\rfloor}$ by testing disjoint
blocks. For every $i>0$ require the leading $G$ digits of $z_i$
in reading order to contain $d$. Choose a constant
$R_0>\max(A,b^{G+1}\text{ over the machines})$ and require
$z_i/z_{i-1}>R_0$. The leading blocks then all lie beyond the
preceding numeral. Two of the $J+1$ endings beyond the old
prefix have identical tuples of padded transformations, which
provides the pair needed in Section 1.

We give the leading-digit argument once. Suppose the $z_i$ are
positive increasing affine functions of a parameter $v$ in
$[Z,2Z)$ sampled on a progression of step $o(Z)$. Suppose the
constant terms are negligible compared with the respective
values $Y_i$ at $Z$, which tend to infinity. The image interval
has length $(1+o(1))Y_i$ and meets at most three numeral lengths.
At length $\ell$ a prescribed leading block costs an interval
of length $b^{\ell-G}$, with $b^\ell\le3bY_i$. Thus a forbidden
set costs at most $9b\xi+o(1)$ of the progression. Rounding
costs at most one sample per interval, of which there are boundedly
many for the fixed tests. Summing gives a simultaneous choice.

## 3. The repeated word

Let $F_V$ compose $f_0(x)=x/2$ and $f_1(x)=(3x+1)/2$ along a
word $V$, with slope $\sigma(V)=3^{\#1(V)}2^{-|V|}$. It has
nonnegative constant term at most $(3/2)^{|V|}$, since either
branch satisfies $f_i(x)+1\le(3/2)(x+1)$ for $x\ge0$.
A parity word of length $j$ specifies one residue modulo $2^j$.
Induct on $j$, since adding $2^j$ preserves the first $j$ steps'
parities and changes the resulting site by an odd number.
The same maps on odd moduli can be used formally without regard
to parity.

Write $C$ for the first $u$ parities of $P$ and $\lambda=1/\theta$.
Modulo $m$ we can send any residue to any other by a word $V$
of bounded length $v_*$ depending only on $m$. Both maps are
permutations with inverses given by nonnegative powers. In
opposite orders the two compositions have the same slope and
constants differing by $1/4$. Composing one with the inverse
of the other therefore gives a generating translation.
Use the empty word for $m=1$.

Build a word $U$ of variable length $N$ by requiring
$\lceil \lambda j\rceil$ ones in its last $j$ letters.
Differences give bits, since $0<\lambda<1$. Irrationality of
$\theta$ follows from unique factorization. Every nonempty suffix
has slope strictly between $1$ and $3$. Every subword has odd
count differing from $\lambda$ times its length by at most one,
so its slope is at least $1/3$.

**Arbitrary bases.** Maintain a word $E$ with at least $K$ ones,
all nonempty suffix slopes above one, and $F_E$ constantly $P$
modulo $3^K$. Initially $K=1$ and $E=1$ works, since $P=5$.
Use
$$
 W=C V U 1^a E,\qquad
 (3/2)^a>3 R_0\,2^{u+v_*}.
$$
Choose $a$ before $N$ and choose $V$ to send $F_C(P)$ to
the inverse image of $P$ under $F_{U1^a E}$ modulo $m$.
Then $W$ returns $P$ modulo $3^K m$, its slope exceeds $R_0$,
and every nonempty suffix expands. Indeed the final $1^a$
before $E$ compensates even for all possible halvings in $CV$.

**Bases prime to three.** Now $K=1$ and $P\equiv11\bmod12$.
Use the same bound on $a$ and take
$$
 W=C1^a V U 1^a.
$$
Choose $V$ between the corresponding residues modulo $m$.
The last bit returns $P$ modulo three. The suffix and whole-word
bounds still hold. For the extra delay maintain the condition
that every nonempty prefix of $C$ expands. This holds initially
since $C=11$. It then holds for $W$ as well, by the first $1^a$
and the lower bound $1/3$ on prefix slopes in $U$.

In all cases $n=|W|=N+O(1)$ at the fixed stage. The slopes
$\sigma(W)$ have a fixed upper bound, and subwords of $W^J$
have bounded odd-count discrepancy by splitting at the copies
of $U$. Realize $W^J C$ at $z_0$. All $z_i$ return to the
same class modulo $2^u$ since each starts with $C$. Every
$z_j$ exceeds all sites since each earlier $z_i$, by the suffix
property and the nonnegative constants. When $z_0\ge2^{2Jn}$,
the ratios of successive sites are $\sigma(W)+o(1)$ and all
intermediate sites exceed $B$ for large $N$, even allowing $Jn$
halvings. If $z_0$ is prime to three every site stays so.
Thus the discrepancy and upper ratio tests follow from
$g(t)\to\infty$ for $n\le t\le Jn$. When $\log z_0=O(n)$,
the delay $h(z_i)$ is $o(n)$.

## 4. Continuing the induction

**Arbitrary bases.** Set
$$
 F=|E|+Jn+u,\quad Z=2^{3F},\quad H=10F+10+\max_b v_3(b),
 \quad L=20H,\quad z_0=F_E(3^L v-1).
$$
Impose parities $E W^J C$ on $3^L v-1$, determining $v$
modulo $2^F$. Independently require $v\equiv0\bmod3$ and
$z_0\equiv P\bmod m$, the latter possible by invertibility
of the slope in $v$ modulo $m$. The progression has step
$3m2^F=o(Z)$. The $z_i$ have leading terms
$\sigma(W)^i\sigma(E)3^L v$, with remainders at most
$2(3/2)^F$ in absolute value. Section 2 applies, the size
requirements in Section 3 hold, and $E$ supplies the initial
residue modulo $3^K$.

For the selected target $y=z_j$, the next exponent $K'$ of
three in the modulus is at most $L+H$. Indeed
$v_3(b)\ell_b(y)\le \log_3 y+v_3(b)$ and
$y+1\le(3/2)^F3^L\,2Z$. To produce the next $E$, start
at $r=2^L v-1$, a positive unit modulo three. For any positive
unit $r$, choose $1\le e\le6$ with $2^e r\equiv4\bmod9$,
using the six residues of powers of two. The odd positive unit
$(2^e r-1)/3$ reaches $r$ along $10^{e-1}$.
Take $H$ such steps backwards to get a word $D_0$ of length
at most $6H$ ending at $2^L v-1$. Then
$$
 E'=D_0\,1^L E W^j
$$
ends at $y$ on this trajectory since $1^L$ takes $2^L v-1$
to $3^L v-1$. It has at least $K'$ ones, so is constant modulo
$3^{K'}$. Suffixes beginning in $D_0$ have slope at least
$2^{-6H}(3/2)^L>1$. All other nonempty suffixes expand by
the choice of the words. This supplies the invariant even
when a base is a power of three.

**Extra delay.** Set $F=Jn+u$, $Z=2^F$. Choose an integer
$a_0$ with $(\theta-c)a_0>4(c+1)$ and put $L=a_0 F$.
Take the residue $r$ of $W^J C1^L$ in $[0,2^{F+L})$ and use
$z_0=2^{F+L}v+r$, choosing $v$ modulo $3m$ to give
$z_0\equiv P\bmod 3m$. The constant terms in the $z_i$
are negligible compared with $\sigma(W)^i2^{F+L}Z$,
by the affine bound and the size of $r$. Sections 2 and 3 apply.

From $z_i$ all nonempty prefixes of $W^{J-i}C1^L$ expand.
After this word every prefix of total length $j<\theta L$
still expands since it contains at least $L$ ones. Moreover
$\log_2 z_i\le L+3F+2$, so for large $N$
$$
 c\log_2 z_i+\max_b v_2(b)+3<\theta L.
$$
This gives the extra delay and the next invariant on $C$ since
$v_2(b)\ell_b(y)\le\log_2 y+v_2(b)$. Prefix expansion from
$z_i$ also holds up to the selected target by the copies of $W$.

## 5. A prescribed later visit

Use the second word of Section 3 with no prefix requirement.
Choose $N$ sufficiently large for the bounds involving $g$
with room for a vanishing ratio error, and now hold $W$ fixed.
Let $d_*$ be a common multiple of the order of two modulo $m$
(use one for $m=1$) and of all $e$ for bases $2^e$.
Choose $K_*>v_3(d_*)$. As in Section 4 construct a word $A_*$
with $K_*$ ones from a unit $w_*$ to $w$.

Take a word $V_*$ sending $F_C(P)$ to $w_*$ modulo $m$.
Let $l$ run through positive multiples of the order of the
permutation $f_1$ modulo $m$. Put
$$
 D=W^{J+1} C1^l V_* A_*,\qquad r=\#1(D).
$$
Then $F_D(P)\equiv w\bmod m$, and $F_D(0)\equiv w\bmod3^{K_*}$
by the last word. Choose $a$ in an unbounded progression satisfying
$$
 a\equiv0\bmod d_*,\qquad 2^a w\equiv F_D(0)\bmod3^r.
$$
Indeed two has order $2\cdot3^{r-1}$ modulo $3^r$, by
$v_3(4^{3^j}-1)=j+1$ from successive cubing. This order is the
number of units. The second congruence therefore prescribes one
class modulo that order, divisible by $2\cdot3^{K_*-1}$.
The common divisor of the two moduli divides this last number.

Now $z_{-1}=F_D^{-1}(2^a w)$ is integral by the second
congruence and is $P$ modulo $m$ by the first. Integrality of
$F_D$ at an integer specifies exactly one input residue modulo
$2^{|D|}$, since its numerator has odd slope after clearing
$2^{|D|}$. The parity cylinder fills this residue, so these are
actual steps. Put $z_0=F_W(z_{-1})$. The preceding copy of $W$
gives the trit and the following $C$ gives the low binary bits
at each $z_i$. Thus $z_i\equiv P\bmod M$. As $a$ increases at
fixed $l$, every site through $2^a w$ tends to infinity.
Halving $a$ times now visits $w$.

To meet all the leading tests, invert the remaining suffix
from $z_i$ to $2^a w$. Its slope is a fixed factor times
$(3/2)^l$. Consequently for constants $c_i$ independent of
$l,a$,
$$
 \log_2 z_i=a+l(1-\theta)+c_i+o(1)
$$
as $a\to\infty$ for each fixed $l$. In fractional base-$b$
logarithms the forbidden leading blocks have total length
at most $b\xi/\ln b$, by taking logarithms of intervals
of length $b^{-G}$ in $[1/b,1]$. Include all endpoints and
enlarge the finitely many arcs slightly, retaining a total
length less than one over all tests and sites.

For $b=2^e$ the term $a/e$ is integral. Choose $l$ along
its progression first, avoiding those enlarged arcs in the
main terms, since $(1-\theta)/e$ is irrational. For every
other base, $1/\log_2 b$ is irrational by prime factorization.
Now choose $a$ along its progression avoiding the remaining
arcs, large enough to absorb the errors. Each choice uses
only the sum of the forbidden frequencies. Indeed for any
irrational step $\alpha$ there are reduced $p/q$ with
unbounded $q$ and $|\alpha-p/q|<1/q^2$, by pigeonholing
$0,\alpha,\ldots,H\alpha$ modulo one into $H$ equal intervals
and reducing. Each block of $q$ points is within $1/q$ of a
rotated grid, so the frequency in a fixed arc tends to its
length by first taking long samples and then $q$ large.
A nonzero integral multiple of the step is also irrational.
This proves the simultaneous choices and hence the target case.

## 6. Countably many comparisons

At stage $i$ include the machines of the first $i$ relations.
For a newly introduced base take the old prefix length zero.
The invariants concern only bases already present. Choose all
sites larger than the previous target. For each machine start
the image argument when it enters, using the prefix already
present in its base. Thin to nested infinite subsequences
with the preimage states constant for the first relation,
then the first two, and so on. Choose one index from each
successive subsequence larger than the previous choice.
Section 1 applies on a tail for each fixed relation.
