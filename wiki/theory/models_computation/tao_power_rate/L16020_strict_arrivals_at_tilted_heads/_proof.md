---
name: theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_proof
desc: |
  Separate the starting residue on a short block. Prepending a step
  then gives a fair bit up to summable errors. Sum by odd count,
  average inverse words for positivity, and normalize the weights by
  a Dirichlet series.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]].
Write $S$ for either shortcut. We need the initial residue
estimate of L13897 only on blocks where $S$ agrees with $T$.
All constants below work for both maps and the full interval
of tilts. Put $\theta=\log_2 3$, $a_*=53/256$, and
$\alpha_0=(1-a_*)/\theta$. We have $\alpha_0>1/2$ since
$3^{128}<2^{203}$. In particular $(1-a)/\theta\ge\alpha_0$
even when $a$ varies.

## 1. The cut and the size of a strict start

The tilted values tend to infinity since the sites are positive
integers. The first minimum is attained by time $a^{-1}\log_2 x$,
and its site is a head. No earlier site is a head, since the
tilted value later drops strictly below that at the earlier
site. Even sites cannot be heads, by the first halving. In
particular, for a head $v$, the strict arrivals at $v$ are
exactly the starts cut there. Strictness rules out any earlier
visit, even if $v$ lies on a cycle.

On the ordinary map the parities of the first $d$ departures
run over all words once on any block of $2^d$ consecutive
starts. Indeed adding $2^j$ to a start preserves the first
$j$ parities and changes the site after them by the odd
number $3^{J_j}$. Induct on $j$. The same proof works for
a block in a progression of odd step. For any $d$ ordinary
steps from $y$ with $k$ odd departures, composition gives
$$
  T^d y\le 3^k2^{-d}(y+2^d).
  \tag{1}
$$
After factoring out $3^k2^{-d}$ the added term from a one
at position $j$ counting from zero is at most $2^j$.

In $2^b\le y<2^{b+1}$, for integral $b>12$, the first
$d=b-12$ steps agree with $T$ since even repeated halvings
stay above $1201$. If $y$ is a head, (1) forces
$k\ge\alpha_0 d-1/\theta$. The fraction of such starts is
exponentially small in $b$, by partitioning into full blocks.
Here and below a binomial count with parameters $d,1/2$
exceeds $\alpha_0d-O(1)$ with exponentially small probability.
Apply Markov's inequality to its exponential with small
positive parameter $\lambda$, using
$e^{-\lambda\alpha_0}(1+e^\lambda)/2<1$. Summing the octave
bounds gives the claimed power tail for $1/v$ on heads.

Consider a strict arrival from $y$ to any $v\ge1$ in $l$
steps at count $k$, and put $D=2^l3^{-k}$. Factoring the
odd steps into their slopes and correction factors gives
$$
 0\le\ln\frac{Dv}{y}
 \le \frac{C}{v},\qquad
 C=\frac{35}{3}\sum_{j\ge1}2^{-j/16}.
 \tag{2}
$$
Each odd site $j$ steps from the end exceeds $2^{aj}v$,
and its numerator has added term at most $35$. Thus
$D\ge 2^{al}$, including the empty path. For fixed $l,k,v$
all starts lie in the interval
$$
                 Dv e^{-C/v}\le y\le Dv .                    \tag{3}
$$
Its length is at most $CD$, and $v/y\ll D^{-1}$ there.
In particular $R_l(k;v)\ll1$ uniformly.

## 2. Starting classes on a strict row

The full-block input comes from
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)–(2)]].
For $B>0$ there is $\epsilon_B>0$ such that on every block
of $2^h$ consecutive positive integers $y$ with uniform
weight, for odd $q\le 2^{\epsilon_B h}$ and each $r\bmod q$,
$$
 \begin{aligned}
 \|\mathcal L(Z_h\mid y\equiv r\bmod q)-\mathcal L(Z_h)\|_1
     &\ll_B h^{-B},\\
 \|\mathcal L(y\bmod q,Z_h)-\mathcal U_q\otimes\mathcal L(Z_h)\|_1
     &\ll_B h^{-B}.
 \end{aligned}                                                \tag{4}
$$
Here $Z_h$ is the ordinary endpoint and odd count, $\mathcal U_q$
is uniform, and the norm sums absolute masses. Take step one,
shift zero, $D$ of that result equal to $2^h$, $c=1$, and
$t=h$. This includes $q=3^d$ for $d=o(h)$. Only the first
estimate is needed for a single class. In particular it
applies to the indicator of any event determined by $Z_h$.

Write $R_l(k;v;r,q)$ for the part with $y\equiv r\bmod q$.
For some $\delta_B>0$ we claim
$$
   |qR_l(k;v;r,q)-R_l(k;v)|\ll_B(1+l)^{-B}
   \qquad (q\text{ odd},\ 1\le q\le 2^{\delta_B l}).             \tag{5}
$$
Take $l$ sufficiently large and $D\ge2^{al}$, since otherwise
bounded lengths use (3) and smaller $D$ gives empty rows.
Set $h=\lfloor al/4\rfloor$. Shrink $\delta_B$ so that
$q\le 2^{\epsilon_B h}$ and $q\le 2^{h/2}$. Throughout (3)
the first $2h$ departures are ordinary. Indeed
$2^{-2h}y\ge e^{-C}2^{al-2h}$ tends to infinity uniformly.

Relax the strict tests at dates $t<h$, retaining (3).
The remaining event, including the terminal site and count,
is a function of $Z_h$, since from that date we continue
by $S$. If an omitted test fails at $t$, then for
$d=2h-t$ and $u=S^t y$,
$$
  u\le2^{a(l-t)}v,\qquad T^d u>2^{a(l-2h)}v\ge2^{-ad}u .
$$
Since $u\ge2^d$, (1) forces at least $\alpha_0d-1/\theta$
ones in these $d$ steps. Over whole blocks of $2^{2h}$
consecutive members of the class, this costs an exponentially
small fraction even after summing over $t<h$. Each weight
$qv/y$ is $O(q/D)$ and the interval has $O(D/q+1)$ class
members. The remainder costs $O(q2^{2h}/D)$, exponentially
small as well. The same argument at $q=1$ treats the
unrestricted row.

On consecutive blocks of $2^h$ integers, freeze $v/y$ at
the first value. Its variation on a block is $O(2^h/D^2)$
by (3). Thus the total error on the full blocks in both
sums is $O(2^h/D)$. The remainder costs $O(q2^h/D)$.
The class has $2^h/q+O(1)$ members on a full block, so
(4) costs $O_B(h^{-B}+q2^{-h})$ times $2^h/D$ there.
Summing proves (5). No estimate conditional on a rare
arrival event was used.

## 3. Prepending a step and passing between heads

A second consequence of the parity count is
$$
 \sum_{\substack{y\ \mathrm{strict\ to}\ v\ \mathrm{in}\ l\\
                 y\le 3\cdot 2^{al}v}}\frac{v}{y}
                  \ll e^{-c_0l}                                \tag{6}
$$
for some $c_0>0$. For large $l$ the strict test at $h$
gives $T^h y>2^{-ah}y/3$, so (1) forces
$\alpha_0h-O(1)$ ones or more. At each possible total count
$k$, use (3) and the parity estimate on blocks of $2^h$
with remainder $O(2^h/D)$. Sum over $l+1$ counts, reducing
the exponent. Bounded lengths follow from (3).

Prepending $2y$ to a strict arrival always passes the new
test and multiplies the weight by $1/2$. At large $l$ the
start $y>2^{al}v$ exceeds both $1802=T(1201)$ and
$1819=F(1201)$. For either map it has an odd parent exactly
when $y\equiv2\bmod3$, then $x=(2y-1)/3$. If $x$ fails
the new strict test, then
$$
 y\le(3\cdot 2^{a(l+1)}v+1)/2\le3\cdot2^{al}v .
$$
The cost of this failure is exponentially small by (6),
since $v/x\le 2v/y$. Replacing $3v/(2y-1)$ by $3v/(2y)$
costs $O(2^{-al})$ in the whole row by summing $O(v/y^2)$
above $2^{al}v$. By (5) at $q=3$, the odd contribution
at count $k+1$ is therefore half the old mass at $k$ up
to an error of every inverse power. Sum over $k$, taking
$B$ larger by two. This proves the bound on $E_{l+1}$.
At the bounded exceptional lengths (3) bounds both rows
directly.

For a head $v$, cut the path from $y=Sv$ at $z=z(v)$
after $l=\ell(v)-1$ further steps. Every odd departure
has image prime to three under both rules, so $3\nmid z$.
The head inequality at $v$ gives
$$
 y\le2v\le2\cdot2^{a(l+1)}z<3\cdot2^{al}z .
$$
The map $v\mapsto y$ is injective on odds, since the added
image $1819$ is $1\bmod3$ while all ordinary odd images
are $2\bmod3$. Hence at each $l$ the sum of $1/v$ into a
given $z$ is bounded by twice (6) divided by $z$, with
$z$ in place of its target $v$. Multiplying by
$e^{c(l+1)}$ and summing for $0<c<c_0$ proves the bound
on gaps, including a return to the same head.

## 4. Summing at fixed odd count

Upon summing over counts, the errors telescope. Thus
$$
 r(v)=\lim_{l\to\infty}\sum_k R_l(k;v)
     =\sum_{l,k}E_l(k;v)
$$
exists uniformly in $v$, is nonnegative, and is bounded
absolutely. The distance to the limit is bounded by every
inverse power of $1+l$, using the corresponding stronger
exponent for the error rows. At $3\mid v$ only halvings
can reach $v$, so the row has mass $2^{-l}$ and $r(v)=0$.

For $P$ the fair bit, $\sum_{j\ge0}P^{*j}(n)=2$ for every
$n\ge0$, by taking coefficients in
$\sum_{j\ge0}((1+t)/2)^j=2/(1-t)$. At negative $n$ the
sum is zero. Expand $R_l=\sum_{m\le l}P^{*(l-m)}*E_m$,
starting at $m=0$. The column sum is
$$
 \frac12\sum_{l\ge0}R_l(i;v)
       =\sum_{m\ge0}\sum_{k\le i}E_m(k;v)
       =r(v)+O_B((1+i)^{-B}).                                   \tag{7}
$$
The sum with absolute errors after expansion is bounded
by $\sum_m\|E_m\|_1$, and the omitted counts $k>i$ require
$m>i$.

For odd $v$, the left side of (7) equals $v A_i(v)$.
Indeed every strict arrival from an even start first takes
a halving. Every strict start $y$ admits the strict extension
from $2y$. Hence the even part of the unhalved column is
half the full column. With $q$ odd, this also gives
$$
 v A_i(v;r,q)=
  \sum_{l\ge i}
    \left(R_l(i;v;r,q)-\tfrac12R_l(i;v;2^{-1}r,q)\right).       \tag{8}
$$
Here the second term counts the even extensions one step
longer than their suffixes, and $2^{-1}$ is taken modulo
$q$. Apply (5) with exponent $B+2$ at each $l\ge i$ and
then (7). This proves the claimed uniform class estimate,
with $\delta_{B+2}$ for its exponent.

To bound the duration tail let $\rho=\eta/(2+\eta)>0$.
If $|l-2i|>\eta i$ then $|l-2i|\ge\rho l$. In the
convolution for $R_l(i;v)$, terms with $m>\rho l/2$
cost $O_{B,\eta}((1+l)^{-B-2})$ by the row errors.
For $m\le\rho l/2$ each source count $k\le m$ needs
$$
         |2(i-k)-(l-m)|\ge \rho l/2 .
$$
The binomial probability is exponentially small in $l$,
by the tail bound of Section 1 with a fixed positive
margin depending on $\rho$ and by symmetry. Multiply by
the summable source norms. Summing the bounds over $l\ge i$
and dividing by $v$ bounds the stated part of $A_i(v)$,
even if we include all starts.

## 5. A positive mass on every unit

Choose $1/2<\alpha<\alpha_0$. For some $p>0$, at least
a fraction $p$ of the length-$l$ words have at most
$\alpha j$ ones in each suffix of length $j$. Indeed,
require the last $d$ bits to vanish. Conditional on these
zeros the upper tail for any $j>d$ is at most the ordinary
binomial upper tail. Take $d$ large enough that the sum
of these tails is below $1/2$. For $l<d$ use the word of
all zeros.

For a qualifying word with $k$ ones, ordinary inverse
steps are integral with the prescribed parities precisely
on one terminal class modulo $3^k$. Before imposing
positivity, the starts $x_0+2^l n$ of that word give the
endpoints $Y_0+3^k n$ for all integers $n$, by parity
coding and the affine formula. At a target $Y$ in the
class the site $j$ steps from the end is
$$
  2^j3^{-k_j}(Y-C_j),\qquad
  0\le C_j\le \sum_{r\ge1}2^{-(1-\theta\alpha)r},
$$
where $k_j$ counts the ones in that suffix. In fact a
one at distance $r$ contributes $3^{k_r-1}2^{-r}$ to
the offset $C_j$. Since $1-\theta\alpha>a$, for all
$Y$ above a fixed threshold exceeding $1201$ these sites
exceed $2^{aj}Y$ simultaneously for $1\le j\le l$.
It suffices that $1-C_j/Y>2^{a_*-(1-\theta\alpha)}$.
In particular the ordinary inverse words work for $F$
as well.

For each such word count $3^k2^{-l}$ on its terminal
class, a lower bound for $Y/x$. Different words give
different starts. Averaging the sum over classes modulo
$3^l$ gives at least $p$, since each class condition costs
$3^{-k}$. On multiples of three only the all-zero word
contributes, with weight $2^{-l}$. Fix $l$ large enough
that $2^{-l}<p$ and the uniform convergence of the total
rows has error below $p/2$. Some unit class thus gives
$r(Y)\ge p/2$ for all sufficiently large $Y$ in it,
uniformly above the same threshold.

Given any $3\nmid v$, choose a bounded nonnegative integer
$e$ with $Y=2^e v$ in this class above the threshold.
Indeed $2$ generates the units modulo $3^l$, since
$\nu_3(4^{3^j}-1)=j+1$ by cubing, and one can add a
fixed multiple of the order. Append the $e$ halvings to
every strict arrival at $Y$. These are strict at $v$
because $a<1$, and the weight is multiplied by $2^{-e}$.
Letting the arrival length tend to infinity gives
$r(v)\ge2^{-e}r(Y)\gg1$.

## 6. Normalization at zero

Sum over all positive strict starts for one target $v$,
including the empty arrival. For small real $s>0$ set
$$
 \begin{aligned}
  G_{lk}&=3^k2^{-l},&
  \lambda(s)&=(1+3^s)2^{-1-s},\\
  M_v(s)&=\sum_{x\ \mathrm{strict\ to}\ v}x^{-1-s},&
  Q_v(s)&=\sum_{l,k}R_l(k;v)G_{lk}^{\,s}.
 \end{aligned}
$$
The second sum converges since $G_{lk}\le 2^{-al}$
on the strict row and row masses are bounded. By (2),
$$
 M_v(s)=(1+O(s))v^{-1-s}Q_v(s).
$$
Indeed $x^{-s}$ is between $v^{-s}G_{lk}^{\,s}$ and
$e^{Cs/v}$ times that quantity. Summing the defining
recurrence of the rows gives
$$
 (1-\lambda(s))Q_v(s)
    =\sum_{l,k}E_l(k;v)G_{lk}^{\,s}=r(v)+O(s).
$$
For the last estimate $G_{lk}\le3/2$ on the support of
$E_l$, since one added step changes $G$ by $1/2$ or
$3/2$. Also $|\ln G_{lk}|\ll l$. The error follows from
$\sum_l(1+l)\|E_l\|_1\ll1$. Now
$1-\lambda(s)=\kappa s+O(s^2)$, proving uniformly that
$$
      s M_v(s)=v^{-1-s}\big(r(v)/\kappa+O(s)\big).              \tag{9}
$$
For $V\subseteq\mathcal H$ these strict starts are
disjoint. Sum (9) over $V$ and let $s$ decrease to zero,
using $\sum_{\mathcal H}1/v<\infty$. For all heads together
the left side tends to one by the integral comparison
for $\sum_{x\ge1}x^{-1-s}$. This proves the normalization.
For an invariant set $E$, the starts with cuts in
$E\cap\mathcal H$ are precisely $E$ itself, so (2) on
the card gives tilt independence. The use of all starts
here accounts for the absence of an extra factor of two.

## 7. First visits

For any head $u$, a visit to $u$ has the first head
at or before that visit. For an odd start cut at $v$
after $i$ odd departures, this gives
$\tau_u(x)=i+\tau_u(v)$, including infinite delays. The
partition by the strict prefix therefore gives exactly
the stated sum for $B_j(u)$. Its error after replacing
$A_i(v)$ by $w_v$ is absolutely summable over $j$, since
(7) gives
$$
 \sum_{v\in\mathcal H}\sum_{i\ge0}|A_i(v)-w_v|
        \ll\sum_{v\in\mathcal H}1/v<\infty .
$$
The same argument restricted to a fixed residue uses (8)
for all sufficiently large $i$ and $A_i(v)\ll1/v$ for
the finitely many earlier indices. Thus the asserted
limits follow by increasing the allowed delay to infinity.
Summing the approximating masses through $n$ gives
$$
 \sum_{j=0}^n W_j(u)
       =(n+1)\kappa-\sum_{v\in\mathcal H}w_v\min(n+1,\tau_u(v)).
$$
The signed error tends to the sum of the absolutely convergent
series of differences.

Finally $1$ is a unit head, so $b\ge w_1>0$. If any
positive start misses one, the least such $m$ is odd.
The path from $Sm\le2m$ has only unit sites, and its
first head $v\le Sm$ also misses one. Therefore
$\kappa-b\ge w_v\gg 1/m$. If every start hits one, the
sum defining $b$ contains every head.
