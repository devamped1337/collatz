---
name: theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/_proof
desc: |
  A long common suffix permits separate changes of two
  counts. Averaging over separated scales contradicts
  accurate answers from too few messages. Tables indexed
  by counts and small corrections attain the costs.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/_index|L16133]].
Put $\theta=\log 3$. Lower bounds use the Subspace Theorem
through the stated inputs. We can fix all coins at a choice
with at most the average error. Any deterministic construction
on the full sample still has vanishing error on a subset of
proportion bounded below.

For the first $s$ shortcut steps write $j_s$ for the number
of odd departures and $e_i$ for the parity at date $i$.
Then
$$
 T^s x=2^{-s}(3^{j_s}x+C_s),\qquad
 C_s=\sum_{0\le i<s}e_i 2^i3^{j_s-j_{i+1}}.
$$
The first $s$ parities are in bijection with residues modulo
$2^s$. Indeed adding $2^i$ preserves the first $i$ letters
and changes the site at $i$ by the odd number $3^{j_i}$.
Thus on fair low bits of the start the parities are independent
fair bits. Up to any fixed multiple of $B$ steps, with
probability $1-o(1)$, all $|j_s-s/2|\le B^{2/3}$ by binomial
tails. On this event $C_s/2^s\le2^{4B^{2/3}}$ for large $B$
by the same bounds on the two counts in each summand.

We use the following consequence of
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]].
For two positive integer affine forms in an interval of $Y$
consecutive integers, with positive integral slopes $Y^{o(1)}$,
the expectation of their mark disagreement changes by $o(1)$
on prescribing one class modulo $Q\le Y^\beta$ supported
on fixed odd primes, $\beta<1$ fixed. Use the comparison at
time $\lceil(\log Q)/g+\log Y\rceil$ with first entries into
$[1,Y^{(1-\beta)/2}]$. This interval contains all defects.
For each input take the mark of that entry if already reached
by that time, and of the terminal site otherwise.

## 1. The low end

Write $N=b^n=2^B$, $m=b^k=2^d q$ with $q$ odd, and
$x=mv+u$ with $0\le u<m$. After reading $k$ low digits
keep $i=j_d(u)$ and $y=T^d u$. Then
$$
 T^d x=3^i q v+y .
$$
The next digit $w$ adds $3^i q w$ to $y$ before the next
$v_2(b)$ steps. Take those steps and add their count to $i$.
Use an absorbing default if $|i-d/2|>B^{2/3}$ or
$y>3^i q+2^{4B^{2/3}}$. The log number of states at this
cut is at most $\theta d/2+\log q+o(B)=a\log m+o(B)$,
uniformly in $k$. The low $v_2(N)$ bits are exactly fair.
The prefix estimates above ensure no default at any cut
except with probability $o(1)$. For $x\ge2^{9B/10}$ those
estimates give $T^s x\ge x2^{-gs-\theta B^{2/3}}$ for all
$s\le v_2(N)$, so no defect intervenes. The smaller inputs
have negligible mass. This gives both upper bounds by
sending the state at the chosen cut or using the final mark.

For the converse take $k=\lfloor tn\rfloor$ and keep
only columns $u$ satisfying the bounds on $i,y$ and with
conditional error $o(1)$ over $v$. This discards $o(m)$
columns by Markov's inequality, also on any allowed subset.
Two retained columns with the same message and count have
terminal marks disagreeing with probability $o(1)$ at a
common $v$. Indeed for every such column all but a bounded
number of $v$ avoid defects through date $d$ by halving.

Put $Q=3^i q$, $Y=QN/m$. For distinct endpoints $y<y'$
write $h=y'-y$. We have $y',Q\le Y^\beta$ for some fixed
$\beta<1$ since $\log(N/m)\sim(1-t)B$. The sites $Qv+y$
differ from the class $y\bmod Q$ through $Y$ in negligible
relative mass. Erasing that class as above gives
$\Pr_{1\le z\le Y}(f(z+h)\ne f(z))=o(1)$ uniformly.
By [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]],
the number of such $h$ is $Y^{o(1)}$. Indeed for each fixed
$0<\epsilon<1$ the number through $Y$ with disagreement at
most $2p(1-p)\epsilon$ is $Y^{\sin^2(\pi\epsilon/2)+o(1)}$.
Send $\epsilon$ to zero. Taking differences from the least
endpoint gives $2^{o(B)}$ endpoints per count and message.
At fixed $i,y$ the formula for $T^d u$ and the bound on
$C_d/2^d$ allow at most $2^{d-\theta i+o(B)}=2^{gd+o(B)}$
retained columns, where we also impose the prefix estimates
on retained columns at the same negligible cost. There are
$O(B)$ counts. Covering a positive fraction of the $m$
columns therefore requires at least $a\log m-o(B)$ bits.

## 2. Changing the length of a common suffix

Consider two rows $A_i+v$, $i=1,2$, $A_i\ge0$ integral,
with the same integer $v$ uniform in $0\le v<M$.
Assume $\log M=O(B)$ and let $s=O(B)$ be a date with
$\log M-gs\ge\lambda B$ for fixed $\lambda>0$.
In place of $v$ use a common sequence of fair low bits to
draw both parity words to date $s$, giving counts $j_i(s)$.
The actual probability of mark disagreement equals, up to
$o(1)$ uniformly in the rows, the disagreement probability at
$$
 \left\lfloor 2^{-s}3^{j_i(s)}(A_i+Mz)\right\rfloor,\qquad i=1,2,
                                                                    \tag{3}
$$
where $z$ is an independent uniform real in $[0,1)$.

To see this first add the real offsets $C_{i,u}/2^u$ at
every cut $u$ to the real expressions before flooring,
using the parity words through that cut. Call the resulting
coordinates $X_i(z)$. Write $m_0$ for the lesser count,
breaking ties in favor of row one. Taking the corresponding
coordinate as $y$, the other is $3^h y+I$ with $h$ the
absolute count gap and $I$ integral. The intercept is
integral by evaluation at an integer representative of the
common bits, even outside the original interval. Use as test
at the cut the mean disagreement on this line with $y$
uniform on the integers in its image interval. The initial
test gives the actual probability.

Partition the steps into a bounded number of blocks of
length $l\le\lambda B/100$. For the fair prefixes obeying
the count estimates both image intervals have log length at
least $\lambda B-O(B^{2/3})$ and $h=O(B^{2/3})$. Lost fair
probability is $o(1)$. In a block the first $l$ bits of the
uniform $y$ are fair up to exponentially small error. They
give exactly the fair continuation rule since, in the unread
integer after the common prefix, $y$ has odd slope $3^{m_0}$.
Following the block does not change either mark except on
a negligible fraction of the interval. Either site small
enough to reach a fixed defect must start at most a constant
times $2^l$, and both slopes in $y$ are at least one.

Conditioning on the $l$ bits, the new smaller coordinate is
uniform in its new image interval in a class of step
$3^{m_1-m_0}$, where $m_1$ is the new lesser count.
Indeed changing $y$ by $2^l$ changes each new coordinate by
$3^{j_i(u+l)-m_0}$. The affine maps carry the half-open
interval to precisely the new interval. Here
$0\le m_1-m_0\le l$, and the modulus has log less than
one twentieth of the new log length. Drop a possible zero
argument at negligible cost. The progression comparison
erases this class for the new test since the log slopes are
$O(B^{2/3})$ on good prefixes. Thus successive tests have
the same expectation up to $o(1)$ under fair histories.
We charge atypical prefixes by their unconditional fair
probability at each cut. This induction only compares
expectations and imposes no conditioning on future bits.

At the last cut the real $z$ samples the lesser floor
uniformly up to two end cells. On full cells the greater
floor is $3^h y+I+R$ with $R$ independent uniform integral
in $[0,3^h)$. For fixed $R$ the shift changes the mark
with probability $o(1)$. In fact the low
$u=\lfloor\lambda B/4\rfloor$ bits of $3^h y+I$ are fair
up to exponentially small error by oddness of the step.
By [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
the failure probability of coalescence through $u$ for
$x,3^d x+b'$ on fair bits is bounded by
$$
 O\left((1+d+\sqrt{\ln(2+|b'|/(1+3^d))})/\sqrt u\right).
$$
Equality of site and adjusted count is determined by those
bits, since with equal adjusted counts the unread terms
cancel. Here $d=0$ and $\log(2+R)=O(B^{2/3})$. As before,
early defects cost negligible mass. Removing each offset
$C_{i,s}/2^s$ works identically by fixing the fractional part
on full cells without the offset. This proves (3).
The same bound compares two floors in one row of (3)
with counts differing by $d\le\eta\sqrt B+2$, provided
both log lengths exceed $\lambda B/2$. The larger floor
equals $3^d$ times the smaller plus an independent remainder
below $3^d$ up to end cells. The mismatch costs
$O_\lambda(\eta)+o(1)$, uniformly for fixed $0<\eta<1$.

## 3. Messages about high digits and overlapping blocks

Use either of these two models for $R$ rows numbered
$0\le u<R$, with uniform $0\le v<M$.

* For high digits take $R=b^{\lfloor tn\rfloor}$,
  $M=N/R$, $A_u=Mu$, and $d=v_2(M)$.
* For overlapping blocks take $B=\log X$, $R=X$, $M=m$,
  $A_u=1+u$, and $d=0$.

An index giving a word of length $M$ predicts the mark
at $A_u+v$ by its letter at $v$. Put
$$
 L_*=\min(\log R,(\log M)/g-d).
$$
Both terms are of order $B$. Suppose along a subsequence
that on a set of at least $\tau R$ rows, $\tau>0$ fixed,
we have vanishing error using at most $2^{L_*-\delta B}$
messages for sufficiently small fixed $\delta>0$.
Draw a uniform retained row $u$ and independently redraw
$u'$ from its message class. At a common $v$ the disagreement
is $o(1)$. Use (3) with
$$
 L=\lfloor L_*-\delta B/2\rfloor,\qquad s=d+L .
$$
We have $s\le B$, $\log M-gs\ge g\delta B/2$.

With probability $1-o(1)$ the message class has size
at least $R2^{-L_*+3\delta B/4}$ by counting smaller
classes. Fix $u$ in such a class and the common fair input.
The first $d$ parities coincide. The site at $d$ changes
by an odd multiple of $u'-u$ with fixed multiplier. Thus
the next $L$ parities determine $u'$ modulo $2^L$.
At most
$$
         2^{1+L h_2(cB/L)}\lceil R/2^L\rceil
$$
choices agree or disagree on fewer than $cB$ dates,
using Hamming balls about the first word and its complement,
with $h_2$ binary entropy. For small fixed $c>0$ this is
negligible compared with the class size. Hence there are
at least $cB$ dates of each kind with probability $1-o(1)$.

Realize the two centered counts using two independent
sequences of fair signs of magnitude $1/2$. On agreement
use the next sign $w$ from the first sequence as $(w,w)$.
On disagreement use the next from the second as $(w,-w)$.
The kind of date is predictable from the previous bits
because both rows have odd unread slope. This generates
the joint fair law.

Fix $a_0\ge0$ and a small tolerance $\eta>0$. With probability
bounded below independently of the rows, both sequences
have every partial sum from $\lceil cB\rceil$ through
$\lceil B\rceil$ within $\eta\sqrt B/2$ of $a_0\sqrt B/2$.
Indeed at the first index require distance at most
$\eta\sqrt B/8$, of positive limiting probability by the
binomial central limit theorem. Divide the rest into a
sufficiently large fixed number of nearly equal segments.
Require each displacement to point toward the target with
size at most $\eta\sqrt B/8$ and its maximum excursion from
the segment start to be at most $\eta\sqrt B/4$. The first
event has conditional probability at least $1/3$ by the
normal limit, and the second fails with probability below
$1/6$ by the maximal second moment inequality. This keeps
the endpoint within the initial tolerance at each stage.

Given this event there are still enough dates of both kinds
except with probability $o(1)$. The counts in (3) therefore
differ from $k_{a_0}=\lfloor s/2\rfloor+\lfloor a_0\sqrt B\rfloor$
and $k_0$ by at most $\eta\sqrt B+2$ except on $o(1)$ mass.
Disagreement in (3) still costs $o(1)$ conditionally, by
nonnegativity. Replace the counts using Section 2. The rows
and $z$ keep their original law since the event concerned
only the independent sequences. Writing
$$
 F_{a_0}(u,z)=f(\lfloor 2^{-s}3^{k_{a_0}}(A_u+Mz)\rfloor),
$$
we get $\Pr(F_{a_0}(u,z)\ne F_0(u',z))\ll_\lambda\eta+o(1)$.
Let $\eta$ decrease to zero. Taking also $a_0=0$ shows that
for any fixed $D>0$ and integer $J\ge2$ the $J$ bits
$F_{iD}(u,z)$, $0\le i<J$, agree with probability $1-o(1)$.

Now restore all rows. The agreement has probability at
least $\tau-o(1)$. The variable $A_u+Mz$ is uniform on
$[0,2^B)$ in the high case and within $O(m/X)$ in total
variation of that law in the overlapping case by counting
the intervals containing each point. Each scaled variable
has log length $B-gs+O_{D,J}(\sqrt B)\asymp B$, so its bit
has mean tending to $p$. For two different scales, up to
end cells the floors have the form $y,3^h y+I$ with
$h\ge D\sqrt B-1$, $h=O_{D,J}(\sqrt B)$, and independent
$0\le I<3^h$. Apply
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
with all defects as the finite label set. A first visit
determines the mark, and on nonvisitors it is fixed on
each meeting component. The disagreement equals
$2p(1-p)\operatorname{erf}(L'\sqrt{g/\log Y})+o(1)$
uniformly in $I$, where $Y$ is the smaller length and
$L'\ge h$ is the fair constant. Thus the limiting upper
bound on the absolute covariance is at most
$p(1-p)(1-\operatorname{erf}(D\sqrt g))$.
The variance of the average of the bits is bounded in the
limit by this quantity plus $1/J$. Taking $D,J$ large
contradicts the positive mass of agreement since $0<p<1$.
This proves both message lower bounds.

For assigned-index entropy below $(r-\delta)\log m$,
Markov's inequality for the negative log of the assigned
probability puts positive mass on at most $m^{r-\delta/2}$
indices. The mean distortion there is still $o(m)$, a
contradiction. A radius $o(m)$ covering positive mass also
gives such a mean on the covered rows.

## 4. A table of small corrections

If $L_*=\log R$ send the row. In the block case also do
this whenever $C\le1/g$, which costs the desired leading
order. Otherwise use
$$
 s=\lceil (\log M)/g+B^{7/10}\rceil .
$$
When the limiting second term divided by $B$ is strictly
smaller, $s\le B-cB$ for some $c>0$, since $d+\log R\le B$.
At equality of limiting terms use the row. Send $P=A_u$
modulo $2^s$, costing $s-d$ bits, and the table
$$
 f(\lfloor3^jP/2^s\rfloor+w),\qquad
 |j-s/2|\le B^{3/5},\quad 0\le j\le s,\quad
 0\le w\le\lceil B^{1/10}\rceil+2.
$$
Its size is $O(B^{7/10})$. The receiver knows the parities
through $s$ and hence $j=j_s(P+v)$ and $C_s$. Use
$$
 w=\lfloor \{3^jP/2^s\}+(3^j v+C_s)/2^s\rfloor
$$
with a fixed default outside the table. In range,
$3^j M/2^s=o(1)$. Low bits through $s$ are fair up to
$O(2^{s-B})$ by counting, also at each fixed shift $v$
in the overlapping model. Early defects cost $O_f(2^{s-B})$.
On fair bits the offset $U_s=C_s/2^s$ has uniformly bounded
mean square root. Its recurrence $U_{i+1}=(3^{e_i}U_i+e_i)/2$
gives contraction factor $(1+\sqrt3)/(2\sqrt2)<1$ for
that mean, with bounded additive cost. Thus by Markov and
binomial tails the total failure probability is
$O_f(B^{-1/20}+2^{s-B})$. The proof only needs $B-s$
larger than a fixed positive power of $B$.
Each message gives one word by reading all its answers.
This attains (2) for size and entropy. Markov's inequality
also gives the stated covering radius.

## 5. Successive high cuts

A state at a cut is a message. Taking the supremum in (1)
over $t$ proves the peak lower bounds. Section 1 gave the
low upper bound. Put $e=a/(a+g)$. For the high order store
digits exactly through $k=\lceil en+n^{24/25}\rceil$ digits,
then use the table of Section 4 at this cut and after each
further $\lceil n^{99/100}\rceil$ digits, shortening the
last step to end exactly at $n$. Store each intervening
group verbatim until the next cut. Since
$(1-e)/g=1/(a+g)\le1$, at every cut
$s\le B-cB^{24/25}$ for some $c>0$ and large $B$.
The residue costs $s-d\le eB+o(B)$ bits and all extra
storage is $o(B)$.

Write $P=Mu$ at one cut, $P'=P+D$ at the next, the increment
$D$ known. The next residue is available since $s'\le s$.
For a new table argument $y=\lfloor3^{j'}P'/2^{s'}\rfloor+w'$
take $s-s'$ steps and let $i$ be their odd count. Copy
the old bit at
$$
   j=j'+i,\qquad w=T^{s-s'}y-\lfloor 3^jP/2^s\rfloor,
$$
using a default when missing. These indices depend only
on the residue and $D$. Adding $2^s h$ to $P$ adds
$3^{j'}2^{s-s'}h$ to $y$, preserving the parities and
adding $3^j h$ to both terms of the difference. On the
actual input the required entry follows the true orbit to
the preceding required entry. Thus all required bits are
correct if no table misses or early defects occur, regardless
of the unused bits. At the final cut $v=0$, so the residue
determines the lookup. The union bound over $O(B^{1/100})$
tables tends to zero.

## 6. From blocks to a prefix

Use $m=\lfloor X^g\rfloor$ and all starts through $X-m+1$.
Each substituted symbol affects at most $m$ windows, so the
approximant's factors form a dictionary of mean distortion
$o(m)$. By (2) there are at least $X^{1-o(1)}$ distinct
factors of length $m$. Any of the three sizes $s$ bounds
this number by $sm$. For a grammar a smallest parse node
containing an occurrence specifies a rule and a crossing
offset at its concatenation. For a parsing a leftmost
occurrence must cross a phrase boundary, since one lying
within a copy also occurs earlier, even for overlap.
For an attractor count offsets from a touched position.

Conversely use the high-first binary reader on the smallest
full range containing $0,\ldots,X$. In lexicographic order
each state at each level expands into the two successor
states in digit order, or its output letter at the last
level. This gives an acyclic grammar of size at most
$X^{1-g+o(1)}$. Keeping positions $1$ through $X$ costs
only $O(\log X)$ extra rules by splitting along the two
boundary paths. There are $o(X)$ errors. Traverse the
resulting parse tree left to right, expanding each rule only
on its first use and copying its completed earlier occurrence
thereafter. Acyclicity guarantees completion. The number
of leaves in this pruned tree is one more than the number
of expanded concatenations, so the phrase bound follows.
All phrase ends form an attractor by the same leftmost
occurrence argument, since a literal is itself a phrase end.
This proves simultaneous attainment.
