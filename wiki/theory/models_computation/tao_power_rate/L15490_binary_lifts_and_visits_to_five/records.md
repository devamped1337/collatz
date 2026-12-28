---
name: theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/records
desc: |
  Trim the deterministic parities of each affine row.
  Read the whole first short run and a few digit blocks
  of later runs. The resulting tests fit the progression
  estimate even at slopes containing a growing power of three.
tags: []
sources: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/records

***

We prove (5) of
[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_index|L15490]]
under (P). Apply the [prime estimate](progressions.md) to
finite approximations of a bounded test of the records.
All choices of approximation accuracy and finite subdivisions
precede $X\to\infty$.

## 1. Removing the deterministic steps

For a row $Ax+b$ take the first $i$ steps, $i$ the exponent
of two in $A$. Its first $i$ parities are fixed, so the
remaining input has the form
$$
 Y=a'x+b',\qquad a'=3^J l,\qquad J=j+J_i(Ax+b)\le B/10000.
$$
Indeed $T^t z=3^{J_t(z)}2^{-t} z+U_t(z)$ where $U_0=0$
and $U$ updates to $(3^\beta U+\beta)/2$ at parity $\beta$.
Thus $0\le U_i\le(3/2)^i$ and $Y\asymp a'X$.
All these first $i$ sites exceed $K$ by successive halvings.
Use dates relative to the new input.

For even dates up to the largest even $t_*\le(1-0.0006)B/\gamma$
use nodes
$$
    Z(t,j')=\lfloor3^{t/2+j'}2^{-t}Y\rfloor
$$
with centered count $j'=O(\sqrt B)$, using only $j'=0$ at
zero. Each node has site at least $X^{0.0006-o(1)}$.
Write $h$ for the largest even integer at most $10^{-5}B$.
Take runs of even lengths $u\le10^{-5}B$ proportional to
$B$ that partition the dates through $t_*$. The first run
has length $u_0$ the largest even integer at most
$10^{-5}B/(1+r)$ for $r$ rows. Split the rest into a fixed
sufficiently large number of nearly equal even lengths.
Every run leaves time for a further $h$ steps by date
$n-i$, since $0.0001+10^{-5}<0.0001/\gamma$. Each run
and its verification from either node stay above $K$ by
the halving bound. The verification steps may overlap
later runs.

## 2. The law on one run

Let $R=\lceil B^{2/3}\rceil$ at positive start dates $t$
and $R=0$ at $t=0$. Write
$$
 \lambda=3^{t/2-R}2^{-t},\qquad
 \lambda Y=w+v,\quad w\in\mathbb Z,\quad 0\le v<1 .
$$
The ideal experiment uses a uniform word $w\bmod 2^{u+h}$,
and an independent uniform fraction $v$ at positive times,
with $v=0$ at zero. Given each word one may retain the
cell of $v$ in any partition into $X^{o(1)}$ intervals.
Under either sample, the mean of a nonnegative test is
at most an absolute constant times its ideal mean plus
$o(1)$ times its supremum.

Indeed, if $t\le B/2$, expose $x\bmod 2^{t+u+h}$. The
uniform integer sample is uniform there up to a vanishing
relative error. Each class under the prime sample has
probability $O(2^{-t-u-h})$ by (P) applied with progression
step $W2^{t+u+h}$, since the number of terms exceeds $X^{0.49}$
for large $X$ and the prime count follows from (7).
The numerator of $\lambda Y$ has odd slope. A uniform
residue therefore gives the uniform word and the independent
fraction on the mesh $2^{-t}$. At positive dates $t\gg B$
the cost of using a uniform fraction is $2^{-t}X^{o(1)}$.

For $t>B/2$ put $s=a'\lambda$. We have
$$
 X^{-1+0.0006-o(1)}\le s\le X^{-\gamma/2+0.0001\theta+o(1)}
                                    \le X^{-0.10}.
$$
For each fractional cell of length $b$ and specified word,
there are at most $Xs/2^{u+h}+2$ inverse intervals, each
of length $b/s$ before clipping. Enlarge to length at least
$X^{-0.01}/s$ even at the ends. The resulting length is at
least $X^{0.09}$, so (P) with step $W$ bounds the probability
by a constant times the length divided by $X$. This also
holds by counting under the uniform sample. Since
$Xs/2^{u+h}\to\infty$, the cost per cell is
$O(2^{-u-h}(b+X^{-0.01}))$. Summing the enlargement losses
proves the comparison.

## 3. One rounded update

For fixed $j'=O(\sqrt B)$ use the integer proposal
$$
          p=j'+J_u(3^{R+j'}w)-u/2.
$$
Here counts on a residue mean counts on any positive lift.
Under the ideal law, the proposal increment is centered
binomial, because the multiplier is odd. The affine site
at the start is
$$
    z=Z(t,j')=3^{R+j'}w+\lfloor3^{R+j'}v\rfloor .
$$
By [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at degree zero, the chance that the proposal differs from
$j'+J_u(z)-u/2$ is $O(\sqrt{(1+R)/u})=o(1)$. Here the
translation has logarithm $O(R+1)$ and, at fixed $v$, the
untranslated input is uniform modulo $2^u$.

On a fixed bounded range in units of $\sqrt B$, round $p$
to $j''$ with error at most $\epsilon\sqrt B+1$ and set
$z'=Z(t+u,j'')$. Outside an event of probability
$O((1+\epsilon\sqrt B)/\sqrt h)+o(1)$, whenever the proposal
lies in range we have
$$
 T^{u+h}z=T^h z',\qquad
 j'+J_{u+h}(z)=u/2+j''+J_h(z').                          \tag{11}
$$
To see this, condition in the ideal experiment on $v$ and
the first $u$ bits of $w$. Set $b_1=J_u(z)$,
$k'=b_1-u/2+j'-j''$, and $P=3^{u/2+j''-j'}2^{-u}<1$.
The value of $z'$ is $\lfloor P(z+\{3^{R+j'}v\})\rfloor$.
Hence
$$
 \frac{|T^uz-3^{k'}z'|}{1+3^{k'}}\le 1+U_u(z).
$$
As functions of the unread quotient, $T^u z,z'$ have odd
slopes $3^{R+j'+b_1},3^{R+u/2+j''}$. Ordering these gives an
affine pair of integer intercept and degree $|k'|$ on a
uniform residue modulo $2^h$. Agreement with adjusted counts
is exactly (11). On the retained event $|k'|\le\epsilon\sqrt B+1$.
Apply L14135 with the normalized intercept bound above.
Its additional numerator cost is
$O(1+\sqrt{\ln(2+U_u)})$ in expectation, which is bounded
since $\mathbb E\sqrt{U_u}=O(1)$ under fair bits. Indeed
the offset update contracts this moment by the factor
$(1+\sqrt3)/(2\sqrt2)<1$ up to an additive constant.

These comparisons on residues apply because one can choose
positive lifts, and after equality of adjusted counts the
difference of the final sites is unchanged by lifting.
The initial floor needs $X^{o(1)}$ cuts in $v$ per word.
Between these cuts the second floor needs at most one
additional cut since $P<1$. Thus Section 2 transfers the
unconditional error to both samples.

Start with $j'=0$ and use (11) successively. At each run
the list of possible input counts is finite, fixed before
choosing the next range and mesh. Choose the range large
by the binomial tail and then the mesh small to make the
sum of errors over that list arbitrarily small. This gives
a new finite list. Sum also over all runs and rows. Each
successful comparison preserves the late record and the
whole first-entry record because the verification precedes
$n-i$ and there is no visit through verification. This uses
transitivity of equality of records, without conditioning
any estimate on earlier successes.

## 4. Reducing the number of digits used

At a positive start date split the run into $M$ cells of
nearly equal even lengths, with $M$ fixed. For a cell of
length $b$ starting $a$ steps into the run, take the word
$$
     w_a=\lfloor3^{a/2}2^{-a}(w+v)\rfloor\bmod 2^b.
$$
For fixed $v$, the cell words in the ideal experiment are
independent and uniform. Given the low $a$ bits of $w$, this
word is an odd multiple of the next $b$ bits plus a fixed
offset, modulo $2^b$. This proves the assertion inductively
and gives a permutation of full words. At fixed $w$ each
boundary needs at most one cut in $v$ since $3^{a/2}2^{-a}\le1$.

Compose the updates
$$
      j\longmapsto j+J_b(3^{R+j}w_a)-b/2
$$
using identity outside $|j|\le R$. The result agrees with
the original proposal with probability $1-o_M(1)$ under
the ideal law, uniformly for initial $|j'|\le R/4$.
Indeed follow the orbit from $3^{R+j'}w$. At each cell
boundary put $j_a=j'+J_a-a/2$, with $J_a,U_a$ taken on
that orbit. By the binomial law and the moment estimate,
$|j_a|\le R/2$ and $U_a\le B^4$ outside probability
$o_M(1)$. Given $v$ and the low $a$ bits, compare the site
there with
$$
      3^{R+j_a}\lfloor3^{a/2}2^{-a}(w+v)\rfloor .
$$
The two slopes in the remaining word are equal and odd.
The translation is bounded by $U_a+3^{R+j_a}$ in modulus.
Under the local bounds L14135 at degree zero gives
$O(\sqrt{(1+R)/b})=o_M(1)$ chance of different counts
in this cell. Sum the unconditional errors over the
boundaries and induct.

For a remaining group of consecutive cells of total
length $u'$ we can generate the independent words from
a fresh whole word and fraction. For inputs $j_1,j_2$ of
modulus at most $R/4$, the probability that the composed
outputs differ is therefore
$$
            O((1+|j_1-j_2|)/\sqrt{u'})+o_M(1).
$$
Apply the preceding comparison twice and L14135 to the
whole-word inputs with degree $|j_1-j_2|$ and translation
zero. Adjusted agreement gives equal output counts.

Let $F$ be a test of modulus at most one of the composed
output from $j'=O(\sqrt B)$ and $F^{(i)}$ its value
after resampling cell $i$ independently. The counts in
each copy form a martingale with increment variance at
most the cell length, by the binomial law and the identity
extension. The probability of leaving $[-R/4,R/4]$ in
either copy is $o_M(1)$ by the second moment at the fixed
list of boundaries. The expected absolute gap just after
resampling is $O(\sqrt{u/M})$. The remaining words are
independent of both counts. Thus for $i<M$ the two tests
differ with probability $O((M-i)^{-1/2})+o_M(1)$. Bounding
the final cell trivially gives
$$
             \sum_i\mathbb E|F-F^{(i)}|^2\ll\sqrt M+o_M(1).
$$
Let $E_i$ average over cell $i$. Expanding the commuting
orthogonal projections gives
$$
    F=\sum_{S\subseteq[1,M]} F_S,\qquad
    F_S=\prod_{i\in S}(1-E_i)\prod_{i\notin S}E_i F .
$$
The preceding sum equals $2\sum_S|S|\|F_S\|_2^2$ by
conditional variance. Keep only $|S|\le M^{3/4}$. The
discarded squared norm is $O(M^{-1/4})+o_M(1)$.
Expanding the factors $1-E_i$ gives at most $3^M$
signed functions, each bounded by one and using at most
$M^{3/4}$ cells. Their sum thus approximates the test
of the original proposal in mean absolute error
$O(M^{-1/8})+o_M(1)$. This holds for both real samples by
Section 2, since the test bound is fixed for fixed $M$,
and the leading constant is independent of $M$.

## 5. Fitting the arithmetic estimate

Fix a test of modulus at most one of the joint record.
Expand the rounded construction over its finitely many
histories, using zero on overflow. Each summand is the
product of transition indicators and a final bounded test
depending on the initial interval and terminal nodes.
At a fixed history the counts at terminal dates are fixed.
Each terminal node is monotone in $x$, with range of
length at most
$$
         X^{0.0006+\theta/10000+o(1)}<X^{0.0008}.
$$
Thus the final test, including all later deterministic
paths, is constant on each of at most $X^{0.001}$ intervals
after refinement. The original $i$ parities, date offsets
and rows are fixed throughout.

Use Section 4 on the positive-date transition indicators.
Replace them one at a time. The next mean error costs at
most the product of the previous $3^M$ bounds times its
own mean error, by telescoping with the remaining indicators
bounded by one. Take successive $M$ large enough to make
the total arbitrarily small. At the same time demand that
in any product term the sum of selected cell lengths is
at most $10^{-5}B$. This is possible since each run
contributes $O(u M^{-1/4})$ digits. All choices remain
fixed as $X$ grows. The first transitions use just
$x\bmod 2^{u_0}$ for every row together. Keep this word
exactly.

Each resulting product on a terminal interval is a bounded
table of that first word and, say, $m$ selected words.
For each selected word let $t_i$ be its absolute cell date
relative to its own trimmed input, $u_i$ its length, and
$Y_i=3^{J_i}l_i x+b_i'$ its row. It is precisely the word
$$
   \lfloor 2^{u_i} z_i\rfloor,\qquad
   z_i=\{3^{t_i/2-R}2^{-t_i-u_i}Y_i\}.
$$
Indeed the cell uses the entire real $w+v$. Regard the
table as a function on the cyclic first word and $m$
circles, constant in each circle between consecutive
multiples of $2^{-u_i}$. Convolve on each circle with the
Fejér kernel of order $\lfloor2^{u_i}X^\eta\rfloor$,
where $\eta=10^{-5}/(m+1)$. The result is bounded by
one globally, since the kernel is nonnegative of mass
one. Away from
$$
          \|2^{u_i}z_i\|_{\mathbb R/\mathbb Z}
                                      \le X^{-\eta/2}
$$
for all $i$, the error is $o(1)$. Indeed the integral of
the order-$N$ kernel at distance greater than $d$ from
zero is $O(1/(Nd))$ by its squared sine formula.

These strips cost $o(1)$ even multiplied by $B$ under
integer sampling, which suffices for both samples by
the prime count. If $t_i\le B/2$, count complete periods
of length $2^{t_i}$ using the odd numerator slope. The
cost is $O(X^{-\eta/2}+2^{-t_i}+2^{t_i}/X)$, with
$t_i\gg B$. At later times take $s$ as in Section 2 at
date $t_i$. The cost by spacing is at most
$$
        O\big((Xs+1)(1+X^{-\eta/2}/s)/X\big).
$$
The strips are common to all terminal intervals in this
term, so there is no factor for their number.

Take the finite Fourier expansion in the first word as
well. All coefficients have modulus at most one. The
number of modes is at most
$2^{u_0+\sum u_i}X^{m\eta+o(1)}<X^{0.001}$.
In the notation of (7), the first word uses
$t=v=0$, length $u_0$, and no extra coefficient cost.
Each other word uses $v_i=t_i/2-R+J_i\ge0$ and frequency
coefficient at most $2^{u_i}X^\eta l_i\le2^{u_i}X^{2\eta}$.
The total budget is at most
$10^{-5}+10^{-5}+2m\eta<1/10000$. The global bound on
the polynomial holds for every integer even after fixing
the terminal test. Thus (7) compares expectations on these
terms. There are finitely many at fixed accuracy. Take
$X$ to infinity and then send the approximation error to
zero. All bounds were uniform in the original test, proving
(5) in total variation.
