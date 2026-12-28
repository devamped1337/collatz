---
name: theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/_proof
desc: |
  Compare a ternary class with all inputs. Integrate the
  killed walk expansion at fixed starting allowance. Separate
  first returns by length to move the size cutoff from starts
  to parents.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:53:35Z
---

# theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/_proof

Use the [[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/_index|statement and input roles]].
The first two sections give the estimates for individual
classes and for all final allowances that we will need.

## 1. A growing power of three

We use the splitting and entropy inequalities in
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|L13856, Sections 1–3]].
Here are the parameters and the normalization. Under a fair
word of length $l$ with $J$ ones, number positions of ones
from the right, starting at one, as $s_1<\cdots<s_J$. Put
$$
 Y_J=\sum_{i=1}^J3^{i-1}2^{-s_i},\qquad
 R_J=\min_i(2i-s_i),\qquad \lambda=3^J2^{-l}
$$
with empty minimum infinite. The excess and maximum are
$2J-l$ and $\max(0,2J-l+1-R_J)$. On that word the images
of $0<x\le2^s$, $x\equiv a\bmod 3^B$, are exactly
$$
 Y_J<y\le Y_J+\lambda2^s,\qquad
 y\equiv Y_J+\lambda a\pmod{3^{J+B}} .
$$
Indeed each word is one class modulo $2^l$, since adding
$2^l$ preserves the word and shifts the endpoint by $3^J$,
flipping its parity. Lift from length zero and use the affine
formula. Replacing the interval by $(0,\lambda2^s]$ changes
at most two points as $Y_J<3^J$. Under the fair word average
the weight per point is $3^B2^{l-s}$, giving error
$O(3^B2^{l-s})$ and first norm at most $1+3^B2^{l-s}$ per
word. This bound already includes the class normalization.

For $J\ge1$ use independent gaps of law $\Pr(g=k)=2^{-k}$
for $k\ge1$, with $s_i$ their partial sums. The contribution
of all words of this odd count is the gap law times
$w_J=[s_J\le l]2^{s_J-l}$. Its mean multiplier is
$p_J=\Pr(\operatorname{Bin}(l,1/2)=J)$. For $j$ gaps let
$q_{a,j}$ be the conditional law of digit $a$ of $Y_j$,
units first, given $s_j,R_j$ and the lower $a-1$ digits.
Set $I(q)=(3/2)\sum_d(q_d-1/3)^2$,
$I_a(j)=\mathbb E I(q_{a,j})$, and $a_j(i)=I_{j+i}(j)$.
By L13856 (8) and (9),
$$
 \begin{aligned}
 I_a(j)&\le I_a(k) I_{a-k}(j-k) &&(0<k<\min(a,j)),\\
 \sum_{a\ge1}\mathbb E\big[\,[a\le\lceil s_j/\theta\rceil]
                 I(q_{a,j})\big]&\ll\ln(2j).
 \end{aligned}
$$
The first inequality at $k=1$ gives monotonicity of $a_j(i)$
in $j$. For $v=\lfloor j/6\rfloor$, $k=\lceil49v/10\rceil$,
and $1\le i\le v/10$, average over $k+v\le m<6v$ to get
$$
 a_j(i)\ll\frac{a_v(i)}v
         \sum_{k+v\le m<6v}I_{m+i}(k)
          \ll\frac{\ln(2v)}v a_v(i).                           \tag{6}
$$
Indeed $s_k$ has mean and variance $2k$. Since
$61\theta<98$, the chance that $\lceil s_k/\theta\rceil$
falls below a required digit is $O(1/v)$ by Chebyshev.
Thus removing the restriction in the entropy inequality
costs $O(1)$ in this sum.

For $l/3\le J\le2l/3$ apply (6) three times from $j=J$.
The last $v$ is $v_*=\lfloor J/216\rfloor$, with
$B\le s/20000\le v_*/10$ for large $s$. The entropy bound
at $v_*$ and $11\theta<20$ give
$\sum_{1\le i\le B}a_{v_*}(i)\ll\ln s$ by the same argument.
Consequently
$$
             \sum_{1\le i\le B}a_J(i)\ll s^{-3}(\ln s)^4 .
$$
Given $s_J,R_J$ and the first $J$ digits, let $Q$ be the
conditional law of the next $B$ digits and $U$ uniform.
Then
$$
 \mathbb E\|Q-U\|_1^2
   \le2\mathbb E\,{\rm KL}(Q\Vert U)
   \le4\sum_{i=1}^B a_J(i).
$$
For the first bound group into the sets where $Q$ exceeds
$U$ and its complement. Convexity decreases relative entropy
under grouping, and the binary relative entropy in natural
logs has second derivative at least four in its first argument.
For the second, use the chain rule and $\ln x\le x-1$, which
bounds each conditional digit cost by $2I(q)$.

The multiplier $w_J$ is determined by the conditioning and
lies in $[0,1]$. Replacing these digits by uniform ones thus
costs $O(\sqrt{p_J}s^{-3/2}(\ln s)^2)$ in first norm by
Cauchy–Schwarz and the progression bound. The new expression
is independent of the input class, which translates only
the extra digits. The binomial bound
$p_J\ll l^{-1/2}\exp(-c_0(J-l/2)^2/l)$ with $c_0>0$ gives
$\sum_J\sqrt{p_J}\ll s^{1/4}$, and the discarded range
costs exponentially little, including $J=0$. Averaging the
original normalized counts over classes gives the full
count. This proves (1).

## 2. A single signed measure for first visits

Fix odd $y$. For a visitor $u$ put $t=t_y(u)$, $q=D_t(u)$,
and $b=M_t(u)-q$. Let $\sigma(u)$ put a unit mass at
$(t+1,q+1,b)$, and use zero on a miss. For $X=2^s$ and
$Z=3X/2$ write
$$
 \begin{aligned}
 \Sigma_y(s)
  ={}&X^{-1}[y\le X](\delta_{(0,0,0)}-\sigma(Ty))\\
    &+X^{-1}\sum_{u\ge1}
     \big([u\equiv2\bmod3,\,u\le Z+1/2]-[u\le Z]/3\big)
                   \sigma(u).                                 \tag{7}
 \end{aligned}
$$
This has a common integrable first norm bound. It vanishes
for $s<1-\theta$ and is bounded for bounded $s$. For large
$s$ remove the extra endpoint at cost $O(2^{-s})$. In the
remaining sum ignore visits before $l=\lfloor(\log Z)/2\rfloor$,
retaining the entire maximum. At most $\sum_{i<l}2^i<2^l$
inputs change since $T$ has at most two parents at a site.
The modified label is determined by $(D_l,M_l,T^l)$, since
the first visit from that date and both the total excess
and the maximum are recovered by continuation. Thus L13856
(1) gives $\|\Sigma_y(s)\|_1\ll_A(1+s)^{-A}$ for every $A>0$
at positive infinity.

For fixed final allowance $a\ge0$ let $F_{r,t}(s)$ count
$x\le2^s$ with first visit time $t$, $M_t\le r$, and
$r-D_t=a$, divided by $2^s$. Set it to zero at negative
indices. Write
$$
 E_{r,t}(s)=F_{r,t}(s)-\tfrac12 F_{r+1,t-1}(s-1)
                        -\tfrac12 F_{r-1,t-1}(s+\theta-1).
$$
Its array is the projection of (7) sending $(l,q,b)$ to
$(a+q,l)$ when $a\ge b$, discarding it otherwise. Indeed
the even first steps cancel exactly. A first odd step to
$u$ uses one unit of allowance and needs $a+D_t(u)\ge M_t(u)$
where $t=t_y(u)$. The exact odd image cutoff is $Z+1/2$.
At $x=y$ one must remove this continued test and add the
visit at date zero. This gives the first line of (7).

Let $K_i(h,r)$ be the probability of reaching $r$ in $i$
fair steps from $h$ without going negative, zero for $i<0$.
Iterate the recursion from initial allowance $h$. At date
$i$ and height $r$ the log argument has decreased by
$\gamma i+\theta(r-h)/2$. Integrate over all log cutoffs
and multiply by $\ln2$. For a fixed date $m$ the expansion
is finite, giving
$$
 \begin{aligned}
 A^a_{h,m}(y)&=\sum_{\substack{t_y(x)=m,\, M_m\le h\\h-D_m=a}}
                       \frac1x\\
 &= (\ln2)\int_{\mathbb R}\sum_{l,q,b}\Sigma_y(s;l,q,b)
                 [a\ge b]K_{m-l}(h,a+q)\,ds.                  \tag{8}
 \end{aligned}
$$
For the total signed mass in (7) the target correction
includes any miss from $Ty$. Summing directly gives
$A(s)-A(s-1)/2-A(s+\theta-1)/2$, where $A(s)$ is the
normalized count of all visitors. Integrating through $V$
leaves
$$
 \tfrac12\int_{V-1}^V A-\tfrac12\int_V^{V+\theta-1}A
                   \longrightarrow\gamma d(y)                 \tag{9}
$$
by L14132.

## 3. Truncating the integral

For $B=\log X$ sum the recursion over visit dates and
integrate only through $B$. The left side now sums
$1/x-1/X$ over the starts through $X$ meeting the same
allowance conditions with any finite visit time. On the
right of (8), replace $K_{m-l}(h,r)$ by
$$
 H(h,r,B-s)=
   \sum_{\gamma i+\theta(r-h)/2\le B-s,\ i\ge0}K_i(h,r).
$$
For finite $B$ all sufficiently late recursion terms vanish,
as the shifted argument is negative even at height zero.
For infinite cutoff use the following bound and absolute
integrability of (7).

The full occupation sum is $2(\min(h,r)+1)$. In fact when
$h\le r$ the probability of hitting $r$ is $(h+1)/(r+1)$
by the fair exit probabilities on $[-1,r]$. From above it
is one by sending an upper boundary to infinity. Starting
at $r$, the chance of killing before a return is
$1/(2(r+1))$. Thus the truncated multiplier is at most
$2(h+1)$. For $r\ge h$, reflection gives, with $p_i$ the
unrestricted walk mass from zero,
$$
 K_i(h,r)=\sum_{b=0}^h\big(p_i(r-h+2b)-p_i(r-h+2b+2)\big).
$$
Each difference counts in probability a nonnegative path
from zero to $w=r-h+2b$. Reversing its increments in order
gives a path ending at its maximum $w$. Append a positive
step. Hence the sum through date $I$ is twice the chance
of first hitting $w+1$ by $I+1$. Reflection at $w+1$ and
the normal limit give, for fixed $h$, $r=j+O(1)$, and
fixed $s$,
$$
 H(h,r,B-s)\longrightarrow 2(h+1)F(v)
       \qquad (B/j^2\to v).
$$
For positive finite $v$, the last date divided by $j^2$
tends to $v/\gamma$. The two ends follow by monotonicity
and the occupation bound.

## 4. Sources seen from a record

At allowance $r$ and shortcut site $w$ represent $2^r w$.
An even step increases $r$ by one with no change to that
integer. An odd step uses one allowance and applies $P$ to
the integer, stopping at $w$ if the allowance was zero.
Substitution proves the rules. The map $P$ decreases strictly
except at its fixed points, the odds and powers of two.
In escape $D_i(x)\to\infty$ because $T^i x\le2^{D_i(x)}x$
and no site repeats. Thus $y_j$ is the odd site just before
the first step from excess $j$ to $j+1$ along the chosen
ray. In particular $y_j\le2^j o_E$.

Take $y=y_j$ and $a=0$ in the truncated formula. For fixed
$s$ every relevant input of (7) is bounded. Those in $E$
eventually follow the chosen ray with a fixed shift in date
and excess. At $y_j$ the excess is $j+O_s(1)$ and equals
its maximum since it eventually exceeds the entire earlier
segment. The constants may depend on $E,o_E$. Other inputs
miss. The correction at $y$ vanishes eventually. Thus all
surviving coordinates have $r=j+O_s(1)$, and their sum tends
to the difference in (9) with $A(s)$ the normalized count
of $E$. This follows also by taking the total in (7), since
no visiting label then has positive $b$. Its limiting
integral is $\gamma d_E$ by L14133 and (9). Dominated
convergence gives (3) with the subtracted weight, since
$2\gamma\ln2=c$. For finite $X$, the original sum is between
the subtracted sum through $X$ and that through $2^jX$
divided by $1-2^{-j}$. This proves (3).

Two consequences at infinite cutoff will be needed. At
$h=0$ the occupation factor is exactly two. For fixed odd
$y$ and $a\to\infty$ all labels at fixed $s$ eventually
survive. Thus $C_a(y,\infty)\to c d(y)$ by (9). At $y=y_i$
as $i\to\infty$ the same argument as for (3) gives
$C_a(y_i,\infty)=c d_E+o(1)$ uniformly for $a\ge0$, since
all visiting labels eventually have $b=0$.

For nonperiodic odd $y$, $U(y)=C_0(y,\infty)$ by the
allowance rules, as the terminal visit is necessarily the
first. As $y\to\infty$ away from escaping records this
tends to zero. To see this, pass to a subsequence in
distinct components or in one component. In distinct
components each fixed input eventually misses. In one
component the same holds off the chosen ray, taking that
ray empty on periodic basins, since each fixed path has
only finitely many sites off it. On the ray, a nonrecord
odd site is below the current maximum, since otherwise
the next step would be a strict record. On the shared
tail the same holds for each fixed visitor eventually.
Then $b>0$ and its label is discarded. Dominated convergence
applies in all cases. Distinct components also give zero
along their records.

## 5. A fixed parity prefix

For a prescribed word of length $l$ as in the statement let
$p_0$ be its odd count and $\lambda=3^{p_0}2^{-l}$. The
endpoint $w=\lambda x+Y$ has one specified class modulo
$3^{p_0}$. Earlier visits to $y_j$ cost $O_l(1/y_j)$ by
the two-parent bound and $T^i x\le2^i x$. Otherwise the test
at $w$ is precisely that of (3) with allowance $u$. Success
forces $w\ge2^{-u}y_j$. Thus the lower affine endpoint
exclusion disappears and replacing $1/x$ by $\lambda/w$
costs $O_l(1/y_j)$ by summing $O_l(1/w^2)$.

For the test at $w$ through $2^s$ use (1) with $B=p_0$.
Ignoring visits before $\lfloor s/2\rfloor$ as in Section 2
changes $O(2^{s/2})$ terms. Hence the normalized discrepancy
after class multiplication is $O_l(s^{-5/4}(\ln s)^2)$.
Partial summation above $2^{-u}y_j$ costs $o(1)$ uniformly
in the upper limit, since this bound is integrable at
positive infinity. Apply (3) at cutoff $\lambda X+Y$,
whose logarithm differs by $O_l(1)$ for large $X$.
Bounded cutoffs give zero eventually. The factor
$\lambda3^{-p_0}=2^{-l}$ gives the stated prefix limit.

## 6. From starts to parents

For even $x$, $P(2x)=2P(x)$, so $p(2x)=R(p(x))$ for every
$x$ by iterating to fixation. Powers of two doubled stay
powers of two. Therefore at nonperiodic odd $y$,
$$
 U(y,X)=\frac{[y\le X]}y+
     \frac12\sum_{z\ {\rm odd},\,R(z)=y}U(z,X/2).              \tag{10}
$$
A parent has $z\ge y/2$ and reaches $y$ by the shortcut,
hence is nonperiodic. We have $R(y_{j-1})=y_j$, so (3)
and (10) at infinity give $\sum_{z\in\mathcal S_j}U(z)\to c d_E$.

For an even $x$ with $p(x)=y_j$, the first return of its
excess to zero occurs at some $2k\ge2$ by the terminal
visit. The odd site just before this return equals $z=p(x/2)$,
since deleting the first halving makes the departure at
$z$ forbidden. In particular $|\log x-\log z|\le2k$ since
each step changes the size by a factor between $1/2$ and
two. The possible first excursions of length $2k$ are
$\binom{2k-2}{k-1}/k$ by reflection after deleting the
first and last letters. By Section 5 their combined limiting
weight through $X$ is
$$
          4^{-k}\frac1k\binom{2k-2}{k-1} c\,d_E F(v).
$$
For fixed $k$ this holds with the cutoff on $z$ by the
bounded log change and continuity at $v$, including zero.
The preceding record cannot contribute in the limit at
fixed $k$, by $\log y_{j-1}=O_E(j)$ and (3) at $v=0$.
The numerical coefficients over $k\ge1$ sum to $1/2$,
the probability of a first negative step and eventual
return of a fair walk. Thus the fixed lengths exhaust the
other parent mass in (10) at infinite cutoff. Positivity
bounds the remaining tail for any cutoff by this same tail.
Removing the truncation in $k$ and multiplying by two
gives the first coordinate of (2). At $k=1$ the starts
are exactly $2z$ for odd parents $z$. Multiplying that
contribution by two gives the second coordinate.

For (5), $y_j^A$ has logarithm $O_E(j)$ and hence the
other parents contribute $o(1)$. The preceding parent
has mass tending to $c d_E$ and qualifies along infinitely
many numerical records of $y_j$, even at $A=1$. In all
other subsequences from Section 4, (10) bounds the total
by $2U(y)\to0$. This proves (5) and its unrestricted form
since positive component densities are summable and attain
their maximum when the family is nonempty. There are
arbitrarily large nonperiodic odd targets, for instance
odd multiples of three, which no odd step can enter even
after halvings.

## 7. Earlier visits

The segment from $y_i$ to $y_j$ has excess and maximum
$r=j-i$. Thus $C_r(y_i,X)$ counts exactly the starts
through $X$ terminating at $y_j$ and visiting $y_i$ on
the way. Every such start is even. The ones with no
return to excess zero by $y_i$ are exactly doubles of
the starts counted in $C_{r-1}(y_i,X/2)$, since deleting
the first halving raises all subsequent excesses by one.
Their parent is $y_{j-1}$, the site just before the first
rise of $r$ from $y_i$. In every other case the parent
occurs strictly before $y_i$, so visits $y_i$ and differs
from $y_{j-1}$ by nonrepetition. Conversely such a parent
forces this visit before termination for all its doubled
starts. Multiply the remaining reciprocal weight by two
as in (10). This proves (4). The two infinite-cutoff
conclusions follow from Section 4 applied to its two terms.
