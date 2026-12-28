---
name: theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset
desc: |
  At q = 2^n - 3^j every parity word with j odd letters is the
  word of an integer cycle of the odd rule (3x+q)/2. At
  j = floor(n/2) almost all such cycles have every site between
  q/(2 n log n) and 2 q n^2 log n. This limits uniform savings
  for the counts of high orbits and of cycles.
tags: []
sources: []
id: L15325
statement: |
  Let n>=1, 1<=j<=n and q=2^n-3^j, an odd integer prime to 3 of
  either sign, with T_q(x)=x/2 for even x and (3x+q)/2 for odd
  x on the integers. For a word w in {0,1}^n with j ones put
  c_w=sum over i with w_i=1 of 3^(number of l>i with w_l=1) 2^i.
  (a) c_w is a positive integer of the parity of w_0 and
  T_q c_w=c_(rho w), rho the cyclic shift. So the cycle of c_w
  is {c_v: v a rotation of w}, w->c_w is one-to-one, and T_q
  has one such cycle for each rotation class, at least C(n,j)/n
  in all. (b) If 2j<=n then q>0, each of these cycles has an odd
  member <=q, and #{1<=y<=q: T_q^i y>=y for all i>=0}>=C(n,j)/n.
  (c) Let n>=5 and j=floor(n/2), so 2^(n-1)<=q<2^n. The count
  in (b) is >=2^n/(2 n^(3/2)). For real 1<=w<=n at least
  (1-3/w) C(n,j) words have every member of their cycle in
  [2^n/(2nw), w n^2 2^n], and at least
  (1-3/w-n(n+1) 2^(-n/2)) C(n,j)/n cycles of length exactly n
  lie in that range. For n>=6, X=6 n^2 2^n and m=2^n/(12n), at
  least X/(24 n^(5/2)) integers in [m,X] have their whole orbit
  in [m,X]. (d) Let C,A,g'>0, with g'<1 for the second
  assertion. A bound C X (|q|^A/m)^g' on the x with
  1<=|x|<=X and |T_q^i x|>=m for all i, uniform in q, forces
  A>=1; a bound C M^(1-g') for all M>=|q|^A on the count in (b)
  with M in place of q, or on the cycles with a member in
  [1,M], forces A>=1/(1-g'); and a bound C M (|q|^A/M)^g' for
  all M forces A>=1. The construction of the cycles is
  classical. [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T00:16:00Z
updated: 2026-12-26T03:51:07Z
---

# theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_proof|_proof]]: One step of T_q sends the numerator of a word to the numerator
of its shift. A product over the cycle bounds the least odd
member by q. For j = floor(n/2), a first moment and a count
of zero runs place almost all cycles between 2^n/(2 n log n)
and n^2 2^n log n.

[[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/evidence/_index|evidence/]]: Exact tests of the cycle of every word for all types with
n at most 13, of both signs of q, of the bound on the least
odd member, of the counting lemmas, and of the counts of
cycles by height for n from 6 to 20 at j = floor(n/2).

***

**For $q=2^n-3^{\lfloor n/2\rfloor}$ the odd rule $(3x+q)/2$ has
more than $q/(2n^{3/2})$ cycles that come from parity words, and
almost all of them lie between $q/n$ and $n^2q$ up to slowly
growing factors. No count of cycles or of orbits that stay large
can be uniform in the offset below the height $|q|$.**

## Statement

On the integers put $T_q(x)=x/2$ for even $x$ and
$T_q(x)=(3x+q)/2$ for odd $x$. Let $n\ge1$, $1\le j\le n$ and
$$
 q=2^n-3^j ,
$$
an odd integer prime to $3$, positive or negative. For a word
$w=(w_0,\dots,w_{n-1})$ in $\{0,1\}^n$ with exactly $j$ letters
$1$ put
$$
 c_w=\sum_{i:\,w_i=1}3^{\#\{l>i:\,w_l=1\}}\,2^i ,
$$
and let $\rho w=(w_1,\dots,w_{n-1},w_0)$.

**(a) The cycle of a word.** $c_w$ is a positive integer,
$c_w\equiv w_0\pmod 2$ and $T_qc_w=c_{\rho w}$. Hence
$T_q^nc_w=c_w$, the first $n$ sites of the orbit of $c_w$ have
the parities $w_0,\dots,w_{n-1}$, and the map $w\mapsto c_w$ is
one-to-one. The cycle of $c_w$ consists of the $c_v$ for the
rotations $v$ of $w$, and its length is the number of distinct
rotations. So $T_q$ has exactly one cycle of this kind for each
rotation class of words, at least $\binom nj/n$ in all. The sets
$\{-c_v\}$ are cycles of $T_{-q}$.

**(b) Least members.** Let $2j\le n$. Then $q>0$, each of these
cycles has an odd member that is at most $q$, and
$$
 \#\{1\le y\le q:\ T_q^iy\ge y\text{ for all }i\ge0\}
 \ge\frac1n\binom nj .
$$

**(c) Heights at $j=\lfloor n/2\rfloor$.** Let $n\ge5$ and
$j=\lfloor n/2\rfloor$. Then $2^{n-1}\le q<2^n$, and the count
in (b) is at least $2^n/(2n^{3/2})>q/(2n^{3/2})$. For every real
$\omega$ with $1\le\omega\le n$, at least
$(1-3/\omega)\binom nj$ words $w$ have every member of the
cycle of $c_w$ in
$$
 \Bigl[\frac{2^n}{2n\omega},\ \omega n^22^n\Bigr],
$$
and at least $(1-3/\omega-n(n+1)2^{-n/2})\binom nj/n$ cycles of
$T_q$ of length exactly $n$ lie in that range. For $n\ge6$,
$X=6n^22^n$ and $m=2^n/(12n)$, at least $X/(24n^{5/2})$ integers
$x\in[m,X]$ have $T_q^ix\in[m,X]$ for all $i\ge0$.

**(d) Limits on bounds that are uniform in the offset.** Let
$C,A,g'>0$, with $g'<1$ in the second statement, and let the
bounds be assumed for every odd $q$ prime to $3$.

1. If the number of $x$ with $1\le|x|\le X$ and $|T_q^ix|\ge m$
   for all $i\ge0$ is at most $CX(|q|^A/m)^{g'}$ for all
   $X,m\ge1$, then $A\ge1$.
2. If $\#\{1\le y\le M:T_q^iy\ge y\text{ for all }i\ge0\}\le
   CM^{1-g'}$ for all $M\ge|q|^A$, then $A\ge1/(1-g')$. At
   $g'=0.093689$ this is $A\ge1/0.906311$, about $1.1034$.
3. If that count is at most $CM(|q|^A/M)^{g'}$ for all $M\ge1$,
   then $A\ge1$.

Statements 2 and 3 also hold for the number of cycles of $T_q$
with a member in $[1,M]$. Statement 1 also holds when the bound
is assumed only for the negative offsets $-q$ with
$q=2^n-3^{\lfloor n/2\rfloor}$.

## What it says

The integer $c_w$ is $q$ times the rational periodic point of
$T$ with parity word $w$; at the offset $q=2^n-3^j$ the
denominator cancels for every word at once. For $n=5$ and $j=2$,
$q=23$, and the two rotation classes give the cycles
$\{5,19,40,20,10\}$ and $\{7,22,11,28,14\}$ of $T_{23}$. For
$n=5$ and $j=3$, $q=5$, and the classes give the cycles through
$19$ and $23$ of $T_5$. For $n=3$ and $j=2$, $q=-1$ and the word
$110$ gives the cycle $\{5,7,10\}$ of $T_{-1}$.

At $j=\lfloor n/2\rfloor$ the offset is about $2^n$ and there
are at least $2^n/(2n^{3/2})$ cycles. Clause (c) locates them:
with $\omega=\log n$, all but a fraction $3/\log n$ of the words
have their whole cycle between $2^n/(2n\log n)$ and
$n^2\log n\cdot2^n$. In terms of $q$ and $n\le1+\log_2q$, almost
all of these cycles lie between $q/(\log q)^{1+o(1)}$ and
$q(\log q)^{2+o(1)}$. So the starts up to $X=6n^22^n$ whose
orbit never comes below $2^n/(12n)$ have density at least
$1/(24n^{5/2})$, and the starts up to $q$ that never fall below
themselves have density at least $1/(2n^{3/2})$. Both densities
decay only like a power of $\log q$.

Clause (d) states what this forces. Any bound of the form
$X(|q|^A/m)^{g'}$ for the orbits that stay above $m$, or
$M(|q|^A/M)^{g'}$ for the starts that never fall below
themselves or for the cycles, with constants that do not depend
on $q$, needs $A\ge1$: the unit of height is at least $|q|$. A
bound $M^{1-g'}$ with no factor of $q$ can hold only from
$M\ge|q|^{1/(1-g')}$ on. This bears on every bound of these
forms for the rules $T_q$, whatever its proof.
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324]]
proves the two forms that carry $|q|^A$ at $A=1$, with
$g'=0.093689$, so there the exponent $1$ of $|q|$ is the least
possible.
[[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326]]
uses clauses (c) and (d) for its thresholds. At
$j=\lfloor n/\log_2 3\rfloor$ its clause (e) gives the lower
bounds $3^{j-1}$ and $3^j$ on sites for weights $j$ and $j+1$,
respectively. Along the subsequence in Lemma 8.4 of its proof,
the first bound exceeds any fixed multiple of the positive offset.

## What it does not give

The lower exponent $1$ in the range of (c) is what the proof
gives for the longest run of zeros. The upper exponent $2$ comes
from a first moment and is not claimed to be sharp. Clause (c)
is proved only at $j=\lfloor n/2\rfloor$. For $2j\le n$ the
count $\binom nj$ is largest there, and the count in (b) is
then within the factor $2n^{3/2}$ of its trivial bound $q$, so no
other ratio $j/n$ gives a stronger statement of this kind. For
$3^j>2^n$ the offset is negative; clause (a) holds, but (b) and
(c) are not proved, and nothing is stated about the positive
starts of a negative offset beyond the count of cycles in (a).
The cycles need not be primitive: a common factor of $q$ and
$c_w$ is allowed. The claim gives no upper bound of any kind,
says nothing about offsets that are not of the form $2^n-3^j$,
and nothing about $q=1$.

## What was on file and what is new

The construction is classical.
[[../library/lagarias_1990_rational_cycles/theorem_2_1|Theorem 2.1 of Lagarias (1990)]]
gives the rational periodic point $c_w/(2^n-3^j)$ of $T$ for
every word, and
[[../library/lagarias_1990_rational_cycles/_index|the transcription of that paper]]
holds its Theorem 3.3, whose proof starts from the
$n^{-1}\binom{2n}n$ cycles of the words of length $2n$ with $n$
ones and finds divisors $k$ of $2^{2n}-3^n$ with at least
$k^{1-c_0/\log\log k}$ primitive cycles of period at most
$(1+\varepsilon)\log k$. The library card records that the
counting results of the paper are not imported and that an
erratum reports a count in that proof as about twice too large.
[[../library/belaga_mignotte_1998_embedding_3x1_in_3xd/_index|Belaga and Mignotte (1998)]],
Proposition 3.11 with Remark 3.13, realize every valuation word
with distinct rotations and $2^{p_k}>3^k$ as a cycle of the odd
map at $d=2^{p_k}-3^k$.
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268 (a)]]
proves, for the odd map with offset $c$, that a word is realized
by a positive cycle exactly when the sign condition holds and
$|2^E-3^r|$ divides $|c|R(W)$; at $c=2^E-3^r$ this holds for
every word, and `docs/approach_vetting.md`, under "Candidate
scaling", records that fixture. The
[[theory/g0_cycles/L895_minimum_parity_decoder/_proof|proof of L895]]
contains the product argument of clause (b) in the form
$x\le1/(2^{n/j}-3)$ for the minimum $x$ of the rational cycle,
and
[[theory/models_computation/L12780_balanced_word_height_stability/_index|L12780]]
bounds the minimum of every such cycle by that of the balanced
word.
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives, uniformly in a positive odd denominator $q$, a limit law
with masses $2f(y/q)/q$ for numerators at denominator $q$, so the
scale $q$ appears there for distributions.

So clauses (a) and (b) are on file or classical and are proved
again here in the notation of $T_q$. New here are clause (c),
which places almost all of these cycles in an explicit range of
heights around $q$ with explicit counts, and clause (d), which
turns them into limits on bounds that are uniform in the offset.

**The search behind "new".** On 2026-12-26 the ledger, the
research and theory pages, the library Markdown, the paper
sources under `paper/parts` and `docs` were searched for
2^n-3^j, 2^n - 3^j, rational cycle, every word, Lagarias, 3x+q,
3x+k, $T_q$, necklace, Candidate scaling, saturation fixture,
uniform in q and uniformly in q, and for the claim numbers L268,
L895, L12780, L13786 and L14213. The ledger rows that match
3x+q, 3x+k, necklace and uniformly in q were read, together with
the library cards named above. The hits for rational cycle,
every word and Lagarias number in the hundreds of pages and were
not read one by one; the area `theory/g0_cycles` holds many
claims on the numerators $c_w$ of single cycles, and a statement
there that overlaps clause (c) may have been missed. No search
of the external literature was made, and the count of cycles by
height may well be known.

## Standing

Proved at tier 0. The card and the proof were written by Claude
Fable. No independent review is filed, and no Lean declaration
covers the claim. The proof is elementary and uses no other
claim.

**Dependency roles.** None. The pages named above are cited for
what was on file, not used.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_proof|proof]].
Check the two cases of Lemma 1.1, the product over a cycle in
Lemma 2.1, the first moment in Lemma 3.1, and the three
exceptional sets of Lemma 4.2. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/evidence/_index|finite tests]]
check clause (a) for every word of every type with $n\le13$,
clause (b) for $n\le14$, and the counts of clause (c) for
$6\le n\le20$. They do not test any statement for all $n$.

## Roadmap

Proved; nothing further is open here. The upper exponent in the
range of clause (c) could be lowered by a fractional moment in
place of the first moment.
