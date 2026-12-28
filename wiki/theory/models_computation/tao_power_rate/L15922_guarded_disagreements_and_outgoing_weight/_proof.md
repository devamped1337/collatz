---
name: theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/_proof
desc: |
  Test the outgoing estimate on full visitor sets. Match
  two runs of rises by a power of three congruence. Strip
  the last letters of a guarded word using residues modulo
  three.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/_index|L15922]].

## 1. When outgoing weight controls peaks

Write $m=\min A$. Summing over all odd integers from $m$
and comparing with an integral gives
$$
 m^{-s}\le Z\le m^{-s}+\tfrac72 m^{-1/7}
 \le 5m^{-1/7}<1\qquad(m>10^6).
$$
If all odd starts reach one with peaks at most $Cx^a$, the
path from $m$ must leave $A$. The source of its first exit
is at most $Cm^a$. Therefore
$$
 L\ge C^{-s}m^{-sa}\ge C^{-s}(Z/5)^{8a}.
$$
This proves (1) even without the condition on $D$, and
also gives $D\le Z\ll L^{1/(8a)}$. Conversely
$D\le .0088Z+C'L^\alpha$ implies (1) with $p=1/\alpha$
since $D>.0159Z$ forces $C'L^\alpha>.0071 Z$.

Assume now just (1) on the restricted union. If the odd
starts missing one form a nonempty set, it is invariant,
excludes one and has $L=0$. By
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_index|L15300 (1)]]
it has $m>10^6$ and $D>.016 Z$, a contradiction.

Thus all odd starts reach one. For odd $y>1$ put $A=V_y$.
Then $m\to\infty$ as $y\to\infty$ since any bounded set
of starts has finite forward union. The target cannot recur.
Every visitor other than $y$ maps to a visitor, and a
nonvisitor cannot map to a visitor. Hence
$$
 \sum_{x\ {\rm odd}} x^{-s}|1_A(x)-1_A(Sx)|=L=y^{-s}.
$$
The equality with $L$ need not hold for arbitrary sets.
By [[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_index|L15300 (2)]]
and $Z\ge m^{-s}$,
$$
 D/Z\ge .01601063-16\left((m/y)^s+s/(3m)\right).
$$
For $m>10^6$ and $y/m\ge2^{18}$ this exceeds $.0159$,
even replacing $(m/y)^s$ by $2^{-18}$. Thus
$y^{-s}\ge cZ^p\ge c m^{-sp}$, or $y\le c^{-1/s}m^p$.
The remaining targets have $y<2^{18}m$ or belong to a
finite set. Each odd start $x$ visiting $y$ has $x\ge m$,
so the asserted bound on all peaks follows.

For (2) under convergence, only finitely many targets are
visited from starts at most $B$, each with positive outgoing
weight. If a cycle other than one exists, take $B$ at least
one of its sites $y$. Its visitor set has no exit. If an
odd start $u$ has all iterates distinct, take $B=u$. The
arbitrarily high targets $y$ on its path have $u\in V_y$
and $L(V_y)/W(V_y)\le(u/y)^s$. This exhausts the ways
convergence can fail.

## 2. The endpoint and a logarithmic factor

In case of a miss the same invariant set refutes all the
proposed bounds in (b). Otherwise use the visitor calculation
in Section 1. For each $k\ge3$ choose odd $h$ with
$$
 2^{k-1}\le h<2^k,\qquad 5\cdot3^h\equiv-1\pmod{2^{k+1}}.
$$
Indeed $v_2(9^{2^j}-1)=3+j$ by repeated squaring, since
each new factor $9^{2^j}+1$ has valuation one. Thus powers
of 9 fill the $2^{k-2}$ units congruent to one modulo eight.
Multiplying by three gives all units congruent to three
modulo eight, including $-1/5$. The indicated interval
contains a full period of odd exponents.

Start at $x=5\cdot2^h-1$. For $0\le i<h$ the odd sites are
$5\cdot3^i2^{h-i}-1$ by direct substitution. At $i=h-1$
the next numerator is $2(5\cdot3^h-1)$, of valuation two
because $h$ is odd. This gives $z=(5\cdot3^h-1)/2$.
Since $2^k\mid z+1$, the next $k-1$ gaps have valuation
one. The resulting site $y$ satisfies
$$
 y+1=(3/2)^{k-1}(5\cdot3^h+1)/2,\qquad
 y/x^b\gg (3/2)^k\gg(\ln x)^{b-1}.
$$
Here $2^b=3$ and $\ln x\ll 2^k$. For $V_y$ we have
$m\le x$, so both $m$ and $y/m$ tend to infinity, the
first by convergence. Thus $D>.0159Z$ eventually and
$Z\to0$. Since $Z\ge x^{-s}$,
$$
 L/Z^b\le(x^b/y)^s\ll(\ln x)^{-s(b-1)}
 \ll(\ln(1/Z))^{-s(b-1)}.
$$
This proves (b) for the combined class. The finite rises
alone give no conclusion about convergence of their starts.

## 3. A merger that copies the sign

The congruence in (3) fixes one class modulo $2^{k+4}$,
with $x\equiv3\bmod4$. The condition modulo three then
fixes one class modulo $3\cdot2^{k+4}$. Its relative
density in $5\bmod6$ is $2^{-k-3}$. Different $k$ have
different $v_2(3x-1)=k+2$. The tail $k\ge K$ lies in
$2^{K+2}\mid 3x-1$, of vanishing relative density as
$K\to\infty$. The sum of the densities is $1/4$.

Both $x$ and $O(x)$ are $5\bmod6$. The first moves differ
by three. At date two the two values are $3z+2,z$ with
$z=(3x-5)/4$. Put $z_i+1=3^i(z+1)/2^i$. Since
$z+1\equiv2^k3^{k+1}\bmod 2^{k+2}$, the $z_i$ are odd
for $0\le i<k$ and $z_k+1\equiv3^{2k+1}\equiv3\bmod4$.
The $k$ odd moves preserve the pair form $3z_i+2,z_i$.
Both sites then halve and remain distinct. The resulting
left value is even and the right value odd. They meet at
$(3z_k+2)/4$ on the last move. The identity holds on
infinitely many inputs, hence as affine maps.

After its mark each path uses only shortcut moves. For
$f=f\circ T$ the common endpoint therefore has labels
$f(Tx-2)$ and $f(x-2)$. These are equal, giving (4).

## 4. Why the entire first word is needed

An affine slope $3^j/2^n$ determines the length $n$ and
number $j$ of odd letters ($O$ or $P$), even for an empty
word. Work modulo three on dyadic rationals and call the
residue the trit. Both odd letters output trit two and
$E$ exchanges one and two. After an odd letter the trit
cannot become zero. For an all-odd word of length at least
two, the inverse candidates at its end differ by two,
so at most one is the required previous odd output of
trit two. Strip the last letter and repeat. A single
letter is determined by its intercept.

The prefix of $U$ omitting its last letter has terminal
trit one. Its only even letter must be last, so uniqueness
follows from the all-odd case. The suffix omitting its
first letter is $PO^kEE$, with terminal trit two. A
competitor ending even must have both evens last, again
giving uniqueness. For $k=0$ the two competitors ending
odd, $EEO$ and $EEP$, have constant numerators $4,-20$
over eight, against $-5$ for $PEE$.

Suppose $k\ge1$. Write $u_i=O^i(P(t))$ for suffix input
$t$. Inverting an odd ending at $(3u_{k-1}+1)/8$ gives
$(u_{k-1}-1)/4$ for $O$ or that value plus two for $P$.
Their trits are one and zero. A previous odd letter
rules out zero. Trit one forces the preceding letter
to be $E$, leaving target $(u_{k-1}-1)/2$ and one
even letter.

For target $(u_i-1)/2$ with $i\ge1$, the trit is two.
The sole remaining even letter cannot be last since it
would follow an odd output. The inverse odd candidates
are $(u_{i-1}-1)/2$ and that plus two. The latter has
trit one, illegal as input to $P$. Thus stripping odd
letters leads to $(u_0-1)/2=(3t-7)/4$ with one even
and one odd letter. The possible constant numerators
are $1,-5,2,-10$, a contradiction. The guard matters.
$POOEE$ and $OEPEO$ give the same affine map, but $OE$
leaves trit one.

Every proper contiguous factor is contained in the prefix
or suffix just checked. A different legal affine replacement
would contradict that uniqueness in context. Hence a
bounded length cannot suffice to generate all these
equalities. Even if a fixed finite list of concrete rules
tests equality only at the actual factor input, take
$k+4$ larger than all rule lengths. At each position the
factor input increases without bound with $x$ in its
class. Distinct affine maps can agree at only one input.
Avoiding finitely many such coincidences leaves no first
nontrivial replacement.
