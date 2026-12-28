---
name: theory/g2_divergence/L15558_meetings_across_one_even_step/_proof
desc: |
  Compare all predecessors in an ordered group of affine forms.
  A congruence lifts an ordinary meeting to the group. A bound on
  the reduced denominator of a ratio rules out the whole family
  of starts one below a doubling.
tags: []
sources: []
created: 2026-12-26T11:53:25Z
updated: 2026-12-26T11:55:17Z
---

# theory/g2_divergence/L15558_meetings_across_one_even_step/_proof

***

For [[theory/g2_divergence/L15558_meetings_across_one_even_step/_index|L15558]]
we use only the two shortcut branches. We first compare all formal
visitors. We then lift any ordinary visit within the odd-count bound
and use the size of the ordinary start.

## 1. The ordered group

Fix $r\ge2$. Put $\delta=(2/3)^r$ and $u=-1-\delta$. Use formal
expressions
$$
 X=a(M-1)+b,\qquad a\in\mathbb Q,\quad b\in\mathbb Z[1/2],
 \qquad X(u)=a(u-1)+b\in\mathbb Z_2 .
$$
For a rational, membership in $\mathbb Z_2$ means that its reduced
denominator is odd. Order the pairs $(a,b)$ lexicographically.
They form an additive group. Its constants are exactly the integers,
since their denominators must be both odd and powers of two. Thus
$1$ is the least positive element.

Read parity from $X(u)$ modulo two. On the positive cone take $X/2$
for an even site and $(3X+1)/2$ for an odd site. Either selected
branch preserves integrality at two and keeps the constant dyadic.
A positive leading coefficient stays positive, and positive constants
follow the usual shortcut map. Write $c(X)=1$ if $T^\ell X=T^j M$
for some $\ell,j\ge0$, and $c(X)=0$ otherwise. Advancing a meeting
one step gives $c(TX)=1$ whenever $c(X)=1$. A meeting from $TX$
is already one from $X$, proving invariance.

At two, $M$ starts at $u$. Its first $r$ departures are odd, since
the values through date $r$ are $-1-(2/3)^{r-i}$ at dates $i$.
It reaches $-2$ there, then $-1$, fixed by the odd branch. Thus
the first even departure has date $r$ and is the only one.

## 2. Formal visitors

For a word $w$ of length $\ell$ with $q$ odd departures at positions
$d_1<\cdots<d_q$ numbered from zero, the composition on any argument
$z$ is
$$
 F_w(z)=\frac{3^q}{2^\ell}(z+\sigma(w)),\qquad
 \sigma(w)=\sum_{i=1}^q\frac{2^{d_i}}{3^i}
        \ge 1-(2/3)^q .
$$
Each odd step contributes its additive half times the remaining
multipliers, and $d_i\ge i-1$. Let $\sigma_j$ be this sum for the
first $j$ steps of $M$, with $p$ odd departures. Write $Y_j$ for
the constant term of $T^j M$, obtained by applying those branches
to $1$. We get
$$
 \begin{array}{c|c|c|c}
 &p&\sigma_j&(Y_j+1)(2/3)^j\\ \hline
 j\le r & j &1-(2/3)^j &2\\
 j>r & j-1 &1+\delta-2(2/3)^{j-1} &(2+\delta)/3
 \end{array}                                                     \tag{1}
$$
Indeed the zero delays every later odd departure by one position.
In particular $(2+\delta)/3$ lies strictly between $2/3$ and $1$.

Take a visit $T^\ell X=T^j M$ with word $w$ from $X$. Comparing
coefficients gives
$$
 a=2^{\ell-j}3^{p-q},\qquad
 b=a(1+\sigma_j)-\sigma(w).                                      \tag{2}
$$
For any stretch of branches on constants $z_t$, start the clock at
the beginning of the stretch and put $V_t=(z_t+1)(2/3)^t$.
An odd branch preserves $V_t$. An even branch gives
$$
                 V_{t+1}=\frac{V_t+(2/3)^t}{3}.                 \tag{3}
$$

**Every visitor has $b>0$.** If $\ell<j$ and $b\le0$, the stretch
from $b$ gives $V_\ell\le1$. Multiplying by $(2/3)^{j-\ell}$ then
gives at most $2/3$, below both targets in (1).

Suppose $s=\ell-j\ge0$. Now $b$ is an integer, since $a(u-1)$
is integral at two and $b$ is dyadic. In fact
$X(u)\equiv b\bmod 2^{s+1}$ by (2) and the oddness of $u$.
The first $s$ steps are therefore the actual integer steps on $b$.
The next bit also agrees if there is one. Each matching step divides
the difference by two and possibly multiplies it by three.

A negative integer stays negative. Starting (3) afresh at $T^s b$
in that case, $V$ starts nonpositive, the first even branch gives at
most $1/3$, and later even branches preserve this bound since then
$(2/3)^t\le2/3$. If $b=0$, the final stretch starts at zero. It gives
$1$ with all odd branches and at most $2/3$ with an even branch.
Neither case can attain (1).

**If $a\le1$ then $X=M$.** Suppose first $\ell<j$. Write
$$
 a=2^{\ell-q}(3/2)^{j-q}/3^{j-p}.
$$
We need $j>r$ and $\ell=q$. Indeed $p=j$ would give $a>1$, and
$\ell>q$ would give $a\ge 2(3/2)^2/3>1$. Thus all incoming bits
are odd and $h=j-\ell$ is $1$ or $2$, since $(3/2)^3>3$. By (1),
$$
                 b+1=(3/2)^h(2+\delta)/3 .
$$
The right side has ternary valuation $h-1-r<0$, impossible for
a dyadic number.

For $s=\ell-j\ge0$ we have $q\ge p$. Hence
$b\le\sigma_j+(2/3)^q<2$ by (1) and (2). Being a positive integer,
$b$ equals $1$. Its first $s$ steps follow the cycle $1,2$.
It uses $\lceil s/2\rceil$ odds in those steps. If $s>0$, then
$3^{q-p}\ge2^s$ gives $q-p>s/2$.

- For positive even $s$ the last $j$ steps must contain at least
  $p+1$ odds. This requires $j>r$ and all $j$ odd. Starting at $1$
  gives normalized value $2$, too large.
- For odd $s$ the last $j$ steps start at $2$ and have at least
  $p$ odds. At $j=0$ the constant $2$ already differs from $Y_0=1$.
  Otherwise their first branch must be even by the extra bit above.
  This leaves only odd branches, since $p\ge j-1$. The normalized
  value is $4/3$, neither target.

At $s=0$, $q>p$ would again require $j>r$ and all odd branches
from $1$. Thus $q=p$, giving $a=1$ and $X=M$. This proves that
$M$ is the least site with $c=1$.

## 3. The adjacent pairs

We have $c(2^kM)=1$ for $k\ge0$ by halving $k$ times. Suppose
$X=2^k M-1$ meets $T^jM$. Equation (2) forces $\ell=j+k$ and
$q=p$. The first $k$ departures of $X$ are odd, since after $i$
of them the site is $3^i2^{k-i}M-1$. Thus $k\le p$ and the
constant after $k$ steps is $3^k-1$.

In the last $j$ steps there are $e=j-p+k$ even departures. Let
$o_i$ count the odds before the $i$th even departure within this
stretch. Iterating (3) gives
$$
 (Y_j+1)(2/3)^j=3^{-e}(3^k+P),\qquad
 P=\sum_{i=1}^e 2^{i-1}(2/3)^{o_i}\le 2^e-1 .
$$
Indeed the $i$th even step has local date $i-1+o_i$ and its
contribution after clearing $3^e$ is $3^{i-1}(2/3)^{i-1+o_i}$.
For $j\le r$, (1) requires $P=3^k>2^k-1$. For $j>r$ it requires
$P=3^k(1+\delta)>2^{k+1}-1$, since $3^k\ge2^{k+1}-1$ by induction
from $k=0$. Both violate the bound. This proves $c(2^kM-1)=0$.

For any finite selection of sites one may specialize $M$ to
arbitrarily large integers $n$ preserving their order, parities,
and the shortcut edges between them. Choose $n\equiv u$ to enough
binary places that every $a(n-u)$ is even at two, and $n\equiv1$
modulo every odd part of a slope denominator. The Chinese remainder
theorem gives unbounded choices. All values are then integers, and
all fixed comparisons hold for large $n$. The assigned colors agree
on the selected edges. This gives no extension of the colors to the
entire ordinary graph.

## 4. All ordinary meetings within the count bound

Suppose $n,x,j,\ell,J,D$ satisfy the hypotheses on the card and
$q-p\le D$. Define $a$ as in (2) and $b=x-a(n-1)$. Since
$3^D\mid n-1$, $b$ is dyadic. Also $n\equiv u\bmod 2^J$.
Indeed the first $J$ bits agree, so subtracting the outputs gives
$3^{J-1}(n-u)/2^J$, integral at two. It follows that
$$
                 v_2(a(n-u))\ge\ell-j+J\ge\ell .
$$
Thus $X=a(M-1)+b$ belongs to the group and has the first $\ell$
bits of $x$, since $X(u)=x-a(n-u)$. It is positive since $a>0$.
The two formal outputs at $\ell,j$ have equal slopes by construction
and agree at $M=n$. Hence $T^\ell X=T^j M$ as affine forms.

We have proved $a\ge1$ and $b>0$. Thus $x=a(n-1)+b>n-1$,
so $x\ge n$. This proves the first bound and covers $k=0$ of the
second.

## 5. A ratio for the whole family

Let $x=2^k n-1$, $k\ge1$, and suppose $|q-p|\le D$. Put
$$
             R=\frac{2^k}{a}=2^{k+j-\ell}3^{q-p}.
$$
From the two expressions for $x$ and (2),
$$
 -1 < (n-2^{-k})(R-1)=\frac ba-1+2^{-k}
       \le \sigma_j+2^{-k}\le 1+\frac49+\frac12<2.              \tag{4}
$$
The strict lower bound uses $b>0$. Since $n$ is odd and
$3^D\mid n-1$, we have $n\ge 2\cdot3^D+1$. Thus $R>1/2$.

If $k+j-\ell\ge0$, the reduced denominator of $R$ is at most
$3^D$. Otherwise $q-p>0$, and the denominator is $3^{q-p}/R$.
In either case the denominator is at most $2\cdot3^D$, and at most
$3^D$ when $R>1$. If $R<1$ then $1-R\ge1/(2\cdot3^D)$,
contradicting the lower bound in (4). If $R>1$ then
$R-1\ge1/3^D$, contradicting its upper bound. Finally $R=1$ gives
$a=2^k$, $b=2^k-1$. This is exactly the formal visitor excluded
in Section 3.

For $D\ge J-1$, $p\le J-1$ rules out $q-p<-D$. The congruence
$n\equiv u\bmod 2^J$ also suffices for the $J$ bits, by successive
division of differences. Together with $n\equiv1\bmod 3^D$ it
defines one class modulo $2^J3^D$ for each fixed $r,J,D$.
