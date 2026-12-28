---
name: theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/_proof
desc: |
  Split a trajectory at a maximum of its tilted count.
  Compare the strict arrival counts in odd residue classes
  and sum the resulting binomial convolution. Select many
  first entries by crossing successive half-integer levels.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/_proof

***

For [[theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/_index|L16060]]
use the notation of the statement. The residue comparison
uses L13897, the central lower bound uses L14147, and the
last step for neighbors uses the fair pair estimate of L15410.

## 1. Heights and heads

A path in $C$ escapes, hence has no repetitions. Two
meetings with the reference ray agree on both differences
by following the earlier encounter to the later one and
using distinctness on the ray. Thus $\ell(Ty)=\ell(y)+1$.
Iteration gives
$$
        2^t3^{-J_t(y)}T^t y
          =y\prod_{\substack{0\le i<t\\ T^iy\ \text{odd}}}
                        (1+1/(3T^iy)).
$$
The product is bounded absolutely, uniformly on escapes.
Indeed any $t$ departure bits give a single class modulo
$2^t$, since adding $2^i$ preserves the first $i$ bits
and changes the site at $i$ by the odd number $3^{J_i}$.
Also $T^t y\le 2^{-t}3^{J_t(y)}(y+2^t)$ by summing the
additive increments after dividing by the multiplier.

Take $t=\lfloor\log Y\rfloor$. On an escape the sites
$y\le Y$ with $J_t(y)\le3t/5$ have distinct images
$O(3^{3t/5})$. The others number $O(2^{t H_2(3/5)})$
by the parity classes, each used at most twice, and
the binomial bound with binary entropy $H_2$. For this
bound assign independent bias $3/5$ to the letters.
Each eligible word has probability at least
$2^{-t H_2(3/5)}$. Both exponents in $Y$ are less than
one. Summing reciprocals on dyadic intervals now bounds
the product, and its tail on the reference ray tends to
one. Every orbit here has odd departures, so $y<F(y)\ll y$
and $F(x_n)/x_n\to1$. Splitting the product or the limit
at any meeting proves (1). Unique factorization gives
the test for $B$. Also
$$
             \log x_n=\theta J_n(a)-n+O_a(1),
$$
giving the equivalence of growth conditions.

Set $\lambda=1/16$, $\alpha=(1-\lambda)/\theta>1/2$,
$\sigma=H_2(\alpha)<1$, and $\gamma=1-\theta/2$.
Write $S_i=i-\theta J_i$ computed on a path or word.
On a path from $y\in C$ we have $S_i\le\log F(y)$ since
the state at $i$ is positive. The maximum over $i\ge0$
of $S_i-\lambda i$ therefore exists, at a unique $h$ by
irrationality of $\theta$. Then $z=T^h y$ is a head and
the first $h$ letters are **strict**, meaning
$S_i>\lambda i$ on each nonempty suffix of length $i$.
Indeed these are precisely the comparisons with the dates
after and before $h$, respectively. Conversely a strict
path to a head gives this decomposition, even for $h=0$.
Counting heads through $Y$ by the parity classes at
$\lfloor\log Y\rfloor$, now at bias $\alpha$, gives
$$
 \#\{z\le Y:z\text{ a head}\}\ll Y^\sigma,\qquad
 \sum_{z>Y,\ z\text{ a head}}\frac1z\ll Y^{\sigma-1}.          \tag{5}
$$
In particular $\Psi$ is finite and tends to zero since
each head has finite lead.

## 2. Counting strict words by their source residue

For any positive integer $z$, let $N_z(h,j)$ count positive
starts with $T^h y=z$, $J_h(y)=j$, and strict word. Include
the empty word and set impossible counts to zero. Write
$R=2^h3^{-j}$. By composition of the branches,
$$
       y=R(z-U),\qquad
       U=\frac13\sum_{\text{ones at distance }i}
                       2^{-i}3^{j_i},                         \tag{6}
$$
where $i$ counts the steps remaining including that one
and $j_i$ counts the ones in those $i$ steps. Strictness
gives $U\le M=\frac13\sum_{i\ge1}2^{-\lambda i}$ and
$R>2^{\lambda h}$ for $h>0$.

Let $N_z(h,j;u,Q)$ add the test $y\equiv u\bmod Q$.
There is an absolute $\eta>0$ such that, for $h\ge1$,
$Q=3^k$, $0\le k\le\eta h$ integral, uniformly in $z,j,u$,
$$
 QN_z(h,j;u,Q)=N_z(h,j)+O(Rh^{-8}).                           \tag{7}
$$
It suffices to treat $0\le j<\alpha h$ and large $h$.
Put $d=\lfloor\lambda h/8\rfloor$. Temporarily test
strictness only on the last $h-d$ steps. All these
starts are in the interval of positive integers
$$
                 R(z-M-1)\le y\le Rz.
$$
Indeed the first $d$ letters have additive offset at
most $(3/2)^d-1$, multiplied by at most
$2^{-\lambda(h-d)}$ by the final strict word. Here $z\ge1$
so the interval size $D$ is comparable to $R$ uniformly,
with $\log D$ comparable to $h$.

Within the interval the temporary test, including the
endpoint and total count, depends only on $(T^d y,J_d(y))$.
Apply [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
to these $D$ consecutive integers with step one, exponent
$8$, and time coefficient $\lambda/16$. We have
$d\ge(\lambda/16)\log D$ eventually. Choose $\eta$ so
small that $Q\le D^{\delta_0/2}$ for its exponent
$\delta_0\in(0,1)$. The conditional fraction in any
class differs from the unrestricted fraction by
$O(h^{-8})$. There are $D/Q+O(1)$ integers in the class,
and $Q=O(Rh^{-8})$. This proves (7) for the temporary test.

A failed longer suffix of length $i>h-d$ has at least
$\alpha i$ ones. Its final $h-2d$ steps have fewer than
$\alpha(h-2d)$ ones. Hence the intervening
$i-h+2d>d$ bits within the first $2d$ letters have
fraction of ones above $\alpha$. Among the $2^{2d}$
parity words the fraction permitting any such event is
$O(\exp(-c_1 h))$ for some $c_1>0$, by the binomial
bound and a sum over lengths. As $2^{2d}\le R$, the
number of these starts in the interval is
$O(R\exp(-c_1 h))$ by the parity bijection. Decrease
$\eta$ so that even after multiplication by $Q$ this is
$O(Rh^{-8})$. This restores all the tests.

The same count gives
$$
               N_z(h,j)\ll R\exp(-c_2 h)
                     \qquad(j\ge\alpha h-1)                  \tag{8}
$$
for some $c_2>0$. Indeed for an eligible count the first
$2d$ bits must now have at least $2d\alpha-1$ ones,
still a fixed fraction above one half eventually.

## 3. Three uniform bounds

We need
$$
 \begin{aligned}
 N_z(h,j)&\ll R/\sqrt{1+h},\\
 \sum_{h-\theta j\le W}N_z(h,j)&\ll 2^W,\\
 N_z(h,j)&\gg_K R/\sqrt h
 \quad(3\nmid z,\ |2j-h|\le K\sqrt h,\ h\text{ large}).
 \end{aligned}                                                \tag{9}
$$
The sum uses all nonnegative lengths and counts, including
the empty word, for any real $W$. The last line follows
from [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]].
Here $j\sim h/2$, so its central window applies
with a fixed constant depending on $K$. The site $i$ steps
before arrival exceeds $2^{i/16}z$ on its paths. The suffix
multiplier is at most $z$ divided by that site because the
offset is nonnegative. Hence these paths are strict.

For the other two bounds put $P_h(j)=N_z(h,j)/R$ and
$b_t(j)=2^{-t}\binom tj$, zero outside $0\le j\le t$.
For $j<\alpha h$ prepend a zero or a one to a strict
word of length $h-1$. A zero doubles its source and a
one takes the inverse $(2u-1)/3$ of the source $u$,
requiring $u\equiv2\bmod3$. These are positive with the
required parities, and the full suffix test holds by
the condition on $j$. Thus
$$
 N_z(h,j)=N_z(h-1,j)+N_z(h-1,j-1;2,3).
$$
After division by $R$, (7) makes this
$P_h(j)=(P_{h-1}(j)+P_{h-1}(j-1))/2+O(h^{-8})$.
For $j\ge\alpha h$ the left side vanishes and (8)
bounds both terms on the right, giving the same estimate.
Bounded lengths are covered by changing the absolute
constant since a word and target determine at most one
start. Consequently with convolution in the count variable,
$$
 E_0=P_0=b_0,\qquad E_h=P_h-b_1*P_{h-1}\quad(h>0),\qquad
 \sum_j|E_h(j)|\ll(1+h)^{-7},\qquad
 P_h=\sum_{i=0}^h E_i*b_{h-i}.
$$
For $i\le h/2$ use $\sup_j b_{h-i}(j)\ll (1+h)^{-1/2}$
by Stirling's formula. The remaining terms cost
$O((1+h)^{-6})$, giving the first line of (9).

For a sequence of independent fair bits let $V_t=t-\theta J_t$.
The expected number of visits to any interval of length
one is bounded absolutely. Given the first visit, another
visit $k$ steps later requires displacement at most one.
This has exponentially small probability for large $k$
by the binomial bound since the mean increment is
$\gamma>0$. The unused letters after any first visit
are independent and fair, by conditioning on the finite
prefix of that visit. Summing on unit intervals below $W$
therefore gives
$$
          \sum_{t\ge0}\mathbb E\left(2^{V_t}
                   {\bf1}_{V_t\le W}\right)\ll 2^W .
$$
Insert the convolution for $P_h$ in the sum of (9).
At $E_i(k)$ use this estimate with $W-i+\theta k$,
canceling the factor $2^{i-\theta k}$. The sum of absolute
errors is finite uniformly in $z$. This proves (9).

## 4. Summing over heads

For starts $y$ with duration $h$ to the head $z$ and
odd count $j$, (1) gives $F(y)=R F(z)$. Hence
$$
              Rz/C_0\le y\le Rz,\qquad
              \ell(z)=\ell(y)+h                               \tag{10}
$$
with an absolute $C_0$ by (1) and (6). In particular
$h\le16\log(C_0 X)$ for $y\le X$.

For (2), take heads $z\le\sqrt X$ prime to three with
$\ell(z)\ge s+bL$. Write $W=\log(X/z)$ and use each
integer $h$ with $|h-W/\gamma|\le\sqrt W$, putting
$j=\lceil(h-W)/\theta\rceil$. Then $X/(3z)<R\le X/z$,
$|2j-h|=O(\sqrt h)$, and $h\le bL$ with an absolute
choice of $b$. The last line of (9) gives in total
$\gg X/z$ starts per head since there are $\gg\sqrt W$
choices of $h$, each comparable to $W$. They qualify by
(10). The decomposition is unique, so all these counts
add. The discarded tail of $\Psi$ is $O(X^{(\sigma-1)/2})$
by (5), proving (2).

For (3), discard $y\le\sqrt X$. By (10) and the sum in
(9), a head $z>X^{1/4}$ contributes $O(X/z)$ starts.
The total here is $O(X^{1-(1-\sigma)/4})$. For smaller
heads $h\ge\log(y/z)\ge L/4$. A multiple of three
admits only inverse doublings, hence at most one start
per duration. All these heads together contribute
$O(X^{1/4}(1+L))$. These three losses, even multiplied by
$\sqrt L$ and divided by $X$, are $O(X^{-\delta})$ for
some absolute $\delta>0$.

For each remaining head $\ell(z)\ge s+L/4$. Fix one
class modulo $2^p$, where $0\le p\le cL$. Fixing the
class fixes the first $p$ parities, their odd count $k$,
and $T^p y$ modulo $3^k$, by the affine formula. In
that class $y$ is determined by $T^p y$. Discard the
strictness tests before this cut. The suffix is strict,
of length $m=h-p$ and count $j'=j-k$. Choose $c$ so
small that $m\ge L/8$ and $k\le\eta m$. Also, by (10),
$$
         R'=2^m3^{-j'}\le C_0(X/z)\,3^k2^{-p}=:Y .
$$
For each such pair $m,j'$ the possible starts number
at most
$$
          3^{-k}\big(N_z(m,j')+O(R'm^{-8})\big)
$$
by (7). Summing the main term by (9) with $W=\log Y$
costs $O(3^{-k}Y)$. The errors cost
$O(3^{-k}YL^{-6})$ since there are $O(L^2)$ pairs.
For $\ell(y)=s$ the length $m=\ell(z)-s-p$ is fixed.
By the first bound of (9) and a geometric sum of $R'$
over $j'$ with $R'\le Y$, the main term now costs
$O(3^{-k}Y/\sqrt L)$. In both cases
$3^{-k}Y=C_0(X/z)2^{-p}$. Sum over the $v2^p$ classes
and these heads. This proves (3), decreasing $c,\delta$
if necessary so the same constants serve (2).

Taking all classes and $s=0,1$ gives the two little-oh
bounds since $B\le A_1$. For the neighbor assertion take
$p=\lfloor c' L\rfloor$ with $0<c'<\min(c,1/8)$.
Disagreement at $r$ implies disagreement at $p$.
The latter event is a union of classes modulo $2^p$.
Indeed if the two counts agree, changing both starts by $2^p$
adds the same amount to the two sites. For fair low bits
this event has probability $O(p^{-1/2})$ by
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410, fair survival with shifts zero and one]]
at time $p$ and scale $p$. Thus the classes have fraction
$O(L^{-1/2})$. Use them, then their translates by one,
in (3) for $D_0$ with cutoff $3X$. Both counts are
$o(X/\sqrt L)$ by the decay of $\Psi$.

## 5. The power saving

If $\ell(y)\le K\log(2y)$ with $K>0$, then (5) gives
$\Psi(r)\ll_K 2^{-(1-\sigma)r/K}$ for $r\ge0$.
By (3) this saves a power in $D_0$, hence also in $B$.

Otherwise there are targets $z\in C$ with $m=\ell(z)$
tending to infinity and $\log z=o(m)$. We may take
$3\nmid z$. If necessary follow the path by halving to
its odd part and taking one odd step. This increases the
lead, costs at most a factor two in size, and gives a
target prime to three. At such $z$ take $h=m-1$ and
$j=\lceil h/2\rceil$. By (9) at least
$\gg2^{\gamma h}/\sqrt h$ starts reach $z$ with these
parameters, all with lead one and at most
$X=2^{\gamma h}z$ by (6). If $q(y)<0$ then $y<F(a)$
by (1), so only finitely many starts are lost.
Since $\log X=\gamma h+o(h)$, the upper counting exponent
of $B$ is one. This proves the converse and applies in
particular to $z=x_n$ on a subsequence with $\log x_n=o(n)$.

## 6. Every large odd count difference

Assume now $\log x_n=o(n)$. Write
$w_n=J_n(a)-n/2=dn+o(n)$, where $d=1/\theta-1/2>0$.
For integer $q$ large, select the first date $n$ attaining
each of the levels $q+r/2$, $0\le r\le\lfloor\sqrt q\rfloor$
integral. Each is attained since the steps are $\pm1/2$.
The dates are distinct, $n=(1+o(1))q/d$ uniformly, and
$x_{n-1}$ is odd, so $3\nmid x_n$. Put
$$
       h=n-1,\qquad j=J_n(a)-q,\qquad
       2j-h=r+1,\qquad R=Z_q/F(x_n).
$$
The last identity follows from (1). Apply the lower
bound of (9) at $z=x_n$. Every resulting start has
$\ell(y)=1$ and $q(y)=q$. The last departure is even
by strictness on the final letter. An earlier ray entry
would force that last departure to be $x_{n-1}$, since
the ray is simple. Thus the first entries are exactly
at time $h$ and their sets of starts are disjoint across
the selected dates.

By (6) and (1) each such start satisfies
$$
            \frac{x_n-M}{F(x_n)}\le\frac y{Z_q}<1 .
$$
The lower endpoint tends to one. Since $F(x_n)\ll x_n$,
the total number is
$$
          \gg_a \frac{3^q}{\sqrt q}
                       \sum_{n\ \text{selected}}\frac1{x_n}. \tag{11}
$$
Here $x_n=2^{o(q)}$ uniformly, proving (4). Taking the
largest $q$ with $Z_q\le X$ gives the every-scale bound.

If $x_n=O_a(n^A)$ then (11) is $\gg_a 3^q/q^A$.
For $D_0$ use all $n$ in $[bL,2bL]$ with $x_{n-1}$
odd, increasing the constant $b$ of (2) if necessary.
There are $\gg L$ such dates by $J_n(a)/n\to1/\theta$.
Use at $z=x_n$ the same choices of $h,j$ as in the
lower bound of Section 4. Here $z=O_a(L^A)$ so
$z\le\sqrt X$ for large $X$, and
$h<n$ by taking $b>2/\gamma$. Again strictness at
the final departure forces first entry there. Starts
from different $(n,h)$ are disjoint by their first
ray site and time. Each $n$ gives $\gg X/x_n$ starts
with positive lead, proving $D_0(X)\gg_a X/L^{A-1}$.
