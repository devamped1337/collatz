---
name: theory/g0_cycles/L16053_regular_lags_at_a_minimum/_proof
desc: |
  Use a visit to the minimum to rule out equal lift sums.
  Encode the lifts in monotone blocks and count their ordered
  differences by intersecting Hamming spheres. Apply the
  resulting estimate on each short interval of phases.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16053_regular_lags_at_a_minimum/_proof

***

For [L16053](_index.md), all logarithms are binary except $\ln$.
We use no estimate for linear forms in logarithms.

## 1. Lifts at a single minimum

Suppose that $0\in R\subseteq\{0,\ldots,T\}$ and $p_0=0$,
with integral $p_r$ such that at every $-T\le i<L$ the integers
$E_{i+r}-p_r$ for $r\in R$ have range at most one. Set
$$
 d_i=\min_{r\in R}(E_{i+r}-p_r),\quad
 H_{i,r}=2^{E_{i+r}-p_r-d_i},\quad Y_{i,r}=H_{i,r}x_{i+r}.
$$
Use these definitions also at $L$, where no range bound is
required. Since $e_i\ge1$, we have $f_i=d_{i+1}-d_i\ge1$, and
$$
 2^{f_i}Y_{i+1,r}=3Y_{i,r}+H_{i,r},\quad H_{i,r}\in\{1,2\}
 \qquad(-T\le i<L). \tag{1}
$$

At dates $i\le0$ the labels $Y_{i,r}$ are distinct. Equality
of two would give equal odd parts and hence, by forward
iteration, equal odd parts at date zero. A strict inequality
of labels persists forward by (1), since three times a positive
integer exceeds the possible difference of the marks $H$.
Thus the order is the same on all dates.

At $i=-r$ for $r>0$ we have $Y_{-r,r}\le2m<2Y_{-r,0}$.
Indeed $x_{-r}=m$ would imply $x_r=m$. The comparison with
twice the label at offset zero persists by (1) since
$2H_{i,0}-H_{i,r}\ge0$. All labels at date zero therefore
lie in $[m,4m)$.

These labels have distinct unordered pair sums, repetitions
allowed. If two different pairs had equal sum, they could
share no term. At the preceding date the corresponding signed
sum of marks would be divisible by three and lie in $[-2,2]$,
so it would vanish and the label equality would hold there.
Iterate back to $-T$. Let $r$ give the greatest of the labels
in the equality. At date $-r$ its odd part is $m$ and every
other odd part in the relation is at least $m$, since all
these indices are in $[-T,T]$. Its mark must be two, and
every smaller label must have mark one. For $r>0$ this
contradicts vanishing of the signed mark sum. For $r=0$
there is no such vanishing requirement at zero. But then
the largest label $2m$ occurring once violates parity of
the equality, and occurring twice violates size.

In particular every nonzero ordered difference of labels at
zero determines its ordered pair.

## 2. Encoding by variable alphabets

Suppose an integer $1\le l\le L$ satisfies $2^l>2\Delta$,
where $\Delta$ is the diameter of the labels at zero.
Read the first $u$ departure dates from zero, stopping when
$\sum_{i=0}^{u-1} f_i$ first reaches or exceeds $l$. We have
$u\le l$. For two offsets, the signed differences of their
$u$ marks determine their initial label difference modulo
$2^{\sum f_i}$ by subtracting and iterating (1), since $3^u$
is odd. This recovers it exactly in $[-\Delta,\Delta]$.
In particular distinct offsets have distinct mark words.

End a block after every $f_i\ge2$ and at the final departure.
On a block of $a$ dates each mark word is nondecreasing.
Indeed a drop when $f_i=1$ would give
$e_{i+r}=f_i+\log H_{i+1,r}-\log H_{i,r}=0$.
So each block gives one letter of alphabet size $q=a+1$.
If we replace the last $f_i$ by two, the cost of each
block is at least $q$, while all preceding clocks together
sum to at most $l-1$. Thus
$$
 \sum_{\rm blocks}q\le l+1. \tag{2}
$$
Record each ordered pair of words by leaving a blank on
equal letters and recording both letters elsewhere. This
determines the signed differences at every date. Each
nonblank record occurs at most once, by Section 1.

## 3. The cost of distinct records

We show that $N$ words satisfying (2) and this uniqueness
property have $N\ll 2^{\rho l}$ for $\rho=.31968$.
Let $n_q$ count the coordinates of size $q$. On those with
$2\le q\le10$ require a center to differ from a given word
in exactly $\lfloor x_q n_q\rfloor$ letters, where
$$
 x_2=.086,\quad x_3=.115,\quad x_4=.130,\quad
 x_q=.140\quad(5\le q\le10).
$$
Require equality elsewhere. The ambient space has size
$M=\prod_q q^{n_q}$ and each word has
$V=\prod_{q\le10}\binom{n_q}{\lfloor x_q n_q\rfloor}
(q-1)^{\lfloor x_q n_q\rfloor}$ centers.

Write $H(x)=-x\log x-(1-x)\log(1-x)$ and put
$$
 D_q=\log q-H(x_q)-x_q\log(q-1),\quad
 b_q=2x_q-qx_q^2/(q-1),\quad B_q=(1+b_q)(\log q)/2.
$$
For $2\le q\le10$ both $D_q/q$ and $B_q/q$ are below $.319679$.
For $q\ge11$, $(\log q)/q$ decreases and is below $.315$.
For exact comparisons use
$\ln y=2\sum_{j\ge1,\ j\ {\rm odd}} z^j/j$ for
$z=(y-1)/(y+1)$ and $y\ge1$, applied to $q,q-1,2,1/x_q$,
and $1/(1-x_q)$. The tail starting at $j=161$ is at most
$2z^{161}/(161(1-z^2))$. The [finite checks](evidence/_index.md)
carry out the substitutions.

The binomial estimate gives
$$
 \log(M/V)=\sum_{q\le10}n_qD_q+\sum_{q>10}n_q\log q
                +O(\log(l+2)).
$$
Indeed for $0\le j\le n$, $n>0$, the mass at $j$ under the
binomial law of parameter $j/n$ is maximal, hence between
$1/(n+1)$ and one. This gives the entropy estimate and
rounding costs $O(1)$ per size since each $x_q$ is fixed
in the interior.

Suppose $\log N\ge\rho l$ along a sequence $l\to\infty$.
Give each ordered pair weight equal to the number of common
centers divided by $V$. By Cauchy–Schwarz on the number of
selected words per center, total weight is at least $N^2V/M$.
The diagonal has weight $N$, negligible by the strict bounds
on $D_q$, (2), and the large-alphabet bound. The remaining
weight $Z$ therefore satisfies $Z\ge(1-o(1))N^2V/M$.

Before deleting the diagonal this weighted sampling chooses
a center proportionally to the square of its count, then two
independent uniform selected words at that center. At one
coordinate where a word misses the center with probability $p$,
the disagreement probability is at most
$1-(1-p)^2-p^2/(q-1)$ by Cauchy–Schwarz. This is concave and
increasing up to $(q-1)/q$. The mean miss probability in
size $q$ is at most $x_q$. Thus the expected number $I_q$
of disagreements after deleting the diagonal is at most
$n_q b_q+o(l)$.

For the vector $i=(i_q)$ of disagreement counts, the weight
$w_i$ depends only on $i$ by coordinate and alphabet symmetry.
For positive weight, $i_q=0$ when $q>10$. In the whole space
each word has $V_i=\prod_q\binom{n_q}{i_q}(q-1)^{i_q}$
partners of that type. The full row sum of weights is $V$ by
counting centers first, so $w_i V_i\le V$. At most
$V_i\prod_q q^{i_q}$ records have this type. By uniqueness,
its off-diagonal probability $p_i$ satisfies
$$
 p_i\le V\prod_q q^{i_q}/Z .
$$
Taking logs and averaging, the entropy of $i$ costs only
$O(\log(l+2))$, since there are at most $(l+2)^9$ types of
positive weight. Consequently
$$
 2\log N\le\log M+\sum_{q\le10}I_q\log q+o(l)
 \le 2\sum_{q\le10}n_q B_q+\sum_{q>10}n_q\log q+o(l).
$$
This contradicts (2) and the strict bounds above. The finitely
many smaller costs admit a uniform constant by (2).

## 4. Regular lags

For each lag $r$ regular on the local dates take $p_r$ to
be the smallest corresponding $E_{i+r}-E_i$. Including
zero gives the hypothesis of Section 1. Take $l=L$ in
Section 2, since $2^L\ge16m$, to get $O(m^\rho)$ lags.
On a cycle centered at the minimum we can take $T=K-1$
and apply this to all globally regular lags.

Suppose all pairwise differences in a set of residues
modulo $K$ are regular. Translate to contain zero and
take representatives $0\le r<K$. For the full lap write
$A=\sum_{i=0}^{K-1}e_i$. The lag sum has mean $rA/K$,
so with $p_r=\lfloor rA/K\rfloor$ we have
$b_{i,r}=E_{i+r}-E_i-p_r\in\{0,1\}$.
Sort representatives by increasing fractional part of
$rA/K$. For successive $r,s$ in this order, $b_{i,s}-b_{i,r}$
has range at most one by regularity at $s-r$, and mean in
$[0,1)$. Thus it is nonnegative everywhere. Here a shift
by a lap adds only a constant to a lag sum. In each of the
first $L$ columns the bit changes at most once. Since
$H_{i,r}=2^{b_{i,r}}$ and the mark words are distinct, at
most $L+1$ representatives occur.

## 5. Pairs near powers of two

Assume now $x_i\ge m$ throughout. Let $\theta=\log3$,
$p_r=\lfloor r\theta\rfloor$, and take offsets divisible by
$q$ in $[0,T]$. Partition the unit interval into
$\lceil1/w\rceil$ equal parts. In one part at least $Tw/(2q)$
of the phases $r\theta-p_r$ occur. Join two corresponding
offsets $r>s$ if for some $-T\le i<L$,
$$
 |(E_{i+r}-p_r)-(E_{i+s}-p_s)|\ge2. \tag{3}
$$
Each edge provides the required pair, at dates $i+s,i+r$,
since
$$
 \log(x_{i+r}/x_{i+s}) =
 (E_{i+s}-p_s)-(E_{i+r}-p_r)
 +(r\theta-p_r)-(s\theta-p_s)
 +\sum_{j=i+s}^{i+r-1}\log(1+1/(3x_j)).
$$
The sum is at most $T/(3m\ln2)$.

Each independent set has size $O(B^\rho)$ with $B=mw+T$.
To see this, subtract its least offset $s_0$ from all
offsets and $p_{s_0}$ from their respective $p_r$.
For $T'=T-s_0$ the comparisons on $[-T',L)$ follow
from the original ones at $i-s_0$. The path remains
centered at zero, and the phase diameter is unchanged.
The singleton case needs no argument. Otherwise Sections
1–2 apply. At date zero the preceding log identity, after
including the marks, gives
$$
 |\log(Y_{0,r}/Y_{0,s})|\le w+T/(3m\ln2)
$$
for the shifted indices. By $Y_{0,r}<4m$ the diameter is
at most $4m\ln(2)(w+T/(3m\ln2))<4B$. Thus we can take
$l=\min(L,\lceil\log(16B)\rceil)$ in Section 2 and apply
Section 3.

If $D$ distinct positive differences occur on edges, the
maximum degree is at most $2D$. Greedy selection therefore
gives an independent set of size at least $Tw/(2q(1+2D))$.
It follows that $D\gg Tw/(qB^\rho)$ once $Tw/q>C B^\rho$
for a sufficiently large absolute $C$.
