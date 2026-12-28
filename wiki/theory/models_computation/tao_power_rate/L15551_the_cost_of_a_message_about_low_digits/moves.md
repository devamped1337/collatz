---
name: theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/moves
desc: |
  On fair bits, few dates with unequal counts or a move
  permit few translations for a fixed first input. For
  a short translation a lazy walk bounds increasing
  functions of the absolute gap.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/moves

***

For [[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|L15551]]
the lower bound needs a count of possible translations.
The upper bound needs a distributional comparison even
when the number of moves depends on their signs.

## 1. The walk

Write $\theta=\log_2 3$ and $\gamma=1-\theta/2$.
Run $x,y=x+z$ on common fair low bits for a fixed integer
$z$. At any finite horizon take $x$ uniform on a complete
set of consecutive residues modulo the corresponding power
of two, lifted high enough that both starts are positive.
Write $X_i,Y_i$ for the sites and
$D_i=J_i(y)-J_i(x)$ for the difference of odd counts.
Use $P_n(z)=P_n(0,z)$ and $L(z)=L(0,z)$ in the notation
of the [[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|pair estimates]].

Let $q_i$ indicate a move $D_{i+1}\ne D_i$. Call date $i$
active when $D_i\ne0$ or $q_i=1$ and let $a_i$ indicate
this event. Put $Q_n=\sum_{i<n} q_i$, $A_n=\sum_{i<n}a_i$.
With gap $g=|D_i|$ the site with higher count equals
$3^g$ times the other site plus an integer $I$, with
ties ordered by index. The low $i$ bits determine $I$
by cancellation of the common unread quotient. A move
occurs just when $I$ is odd. At that date the next bit
gives a fair sign, since both slopes are odd. Thus
$$
                      D_i=S_{Q_i}
$$
for a simple symmetric walk $S$ from zero. Use successive
independent signs for moves and separate fair bits for
holds, continuing the walk with unused signs. In particular
$\mathbb E D_i^2\le i$. The expected number of departures
from a tie before $n$ is $\mathbb E|D_n|\le\sqrt n$,
by summing the drift of the absolute gap.

For a word of length $l$ and count $j$, write the endpoint
from $v$ as $3^j2^{-l}v+E$. The additive term $E$ is
nonnegative and has mean $l/4$ on either fair track, as in
§3 of the pair estimates. For fixed $l,j$, the integer
$2^l E$ determines the word. Indeed it determines $v$
modulo $2^l$ by the endpoint congruence, hence all $l$
parities.

## 2. Counting at a fixed first input

Fix $\epsilon>0$. Suppose
$$
                \log_2(2+|z|)\le(\gamma-\epsilon)n.           \tag{3}
$$
There are good histories of probability $1-o(1)$ uniformly
for each such $z$ with the following property. For every
fixed first input $x$ and every $0\le t\le n$ the number of
$z$ satisfying (3) on a good history with $A_n\le t$ is at most
$$
                          2^{\gamma t+o(n)}.                 \tag{4}
$$

On both tracks require on every interval of $l\ge1$ steps
through $n$ that the local additive term be at most $n^5$
and the local odd count differ from $l/2$ by at most
$2\sqrt{l\ln n}$. These hold except on $o(1)$ by the mean
bound, binomial tails, and a union bound over intervals.
Require at most $n^{2/3}$ maximal stretches of consecutive
active dates. Each begins with a departure from a tie, so
the extra failure probability is $O(n^{-1/6})$ by §1.

The final $g$ is $O(\sqrt{n\ln n})$. With $j_+$ the upper
count, and $E_+,E_-$ the two additive terms in count order,
the ordered intercept satisfies
$$
              I=\pm3^{j_+}2^{-n} z+E_+-3^g E_- .
$$
After division by $3^g$ the first term tends to zero by
(3) and the count bound. Thus $|I|\le3^g(2n^5+1)$.
Given $x$, specifying $D_n,I$ determines $Y_n$ and costs
$o(n)$ bits. The endpoints of all active stretches and the
odd counts of the second track on them also cost $o(n)$
bits since there are at most $n^{2/3}$ stretches.

Now proceed backwards. On inactive stretches the two parity
words agree, so the first word gives the inverse steps for
the second track. Over an active stretch of length $l$
with second count $j$, the known terminal value allows at
most $1+n^5 2^l3^{-j}$ initial integers by the affine formula.
Its binary logarithm is at most
$$
               \gamma l+O(\sqrt{l\ln n}+\log n).
$$
The sum of the error terms is $o(n)$ by Cauchy-Schwarz
and the stretch count. The total active length is at most
$t$. At the beginning $y$ determines $z$, proving (4).

## 3. Moves on active dates

Partition the first $n$ dates into blocks of
$b=\lfloor n^{1/5}\rfloor$ consecutive dates with a possible
short last block. Uniformly for **all** integer $z$,
$$
 \mathbb E\sum_{\text{blocks }B}
      \left|\sum_{i\in B}(q_i-a_i/2)\right|=o(n).              \tag{5}
$$
We use `eng_pair_chain` (vi) and adapt the proof of
`two_paths_common_bits_clock` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
The initial intercept here can be large.

First count active dates with $|D_i|\le3b$. At zero these
are just the departures. Each nonzero level in this range
has $O(\sqrt n)$ expected entries by moves, since the
first $n$ positions of $S$ have atom probabilities bounded
by $O(1/\sqrt j)$ at step $j\ge1$ by the central binomial
bound. At each entry to absolute gap $g>0$ the conditional
mean wait through the next move is at most $4+v_2(g)$
by the pair chain, where $v_2$ is the exponent of two.
Truncation at $n$ only shortens the wait. Thus all these
active dates have expected count $O(b\sqrt n\log n)=o(n)$.
This covers every block starting with gap at most $2b$.

Ignore the first $\lceil n^{3/4}\rceil$ dates and blocks
cut by either endpoint, at cost $o(n)$. At a remaining
block start $l$ with $g>2b$, require the two prefix counts
to differ from $l/2$ by at most $2\sqrt{l\ln n}$ and both
prefix additive terms to be at most $n^5$. Failure anywhere
has probability $o(1)$. Fix the counts and track order.
Then $g=O(\sqrt{n\ln n})$ and
$$
                  I=\pm3^{j_+}2^{-l}z+E_+-3^gE_- .
$$
Thus possible $I$ lie in $O(n^5)$ intervals of $3^g$
consecutive integers each. Their location may depend on
$z$ but their number does not.

The joint probability of this data and any particular $I$
is at most $2^{-l}+n^5 3^{-g}\ll n^5 3^{-g}$. Indeed
$2^l E_+\equiv 2^l I\pmod{3^g}$ since $j_+\ge g$.
There are at most $1+2^l n^5/3^g$ possible numerators.
Each determines one upper parity word of probability
$2^{-l}$ by §1. This bounds joint mass without conditioning
on a rare value of the counts.

The next block on fresh bits has law given by $g,I$ and
the order, with the lower site uniform modulo $2^b$.
Averaging $I$ uniformly on $3^g$ consecutive integers,
independently of this residue, makes the two residues
independent uniform up to total variation $2^b/3^g$.
The same holds for the two parity words by their bijection
with residues. For independent words the number of moves
is binomial with parameters $b,1/2$. The averaged chance
of deviation above $b^{3/4}$ is therefore at most
$$
                      2e^{-2\sqrt b}+2^b/3^g .
$$
By the joint mass bound we lose only polynomial factors in
$n$ in summing this over the intervals, counts, orders,
and blocks. Since $g>2b$ the total is $o(1)$. Each such
block is entirely active. Outside the exceptional event
the contribution is $O(n b^{-1/4})$. The total on any
history is at most $n$, proving (5).

## 4. An upper comparison

Let $Z$ be standard normal. For every fixed bounded
Lipschitz even function $f$ nondecreasing on $[0,\infty)$,
uniformly in $z$,
$$
           \mathbb E f(D_n/\sqrt n)
              \le\mathbb E f(Z/\sqrt2)+o(1).                 \tag{6}
$$
This needs more than an upper bound on $Q_n$ since the
move count may depend on the signs of the walk.

First smooth $f$ by convolution with a centered Gaussian
of fixed small standard deviation. The uniform cost tends
to zero with that deviation by the Lipschitz bound.
The smoothed function has bounded derivatives and is still
even and nondecreasing on the positive half-line, since
the Gaussian mass of a centered interval decreases on
translating it to the right.

Set $h=n^{-1/2}$, $\Delta F(x)=F(x+h)+F(x-h)-2F(x)$,
and $B=1+\Delta/4$, the averaging operator of a lazy walk.
Write $F_i=B^{n-i} f$ with $f$ now smoothed. On the grid
$h\mathbb Z$, $B$ preserves evenness and monotonicity in
absolute value. In particular
$BF(h)-BF(0)=(F(2h)-F(0))/4$ for even $F$.
At $x_i=hD_i$ the conditional expected change from
$F_i(x_i)$ to $F_{i+1}(x_{i+1})$ is
$$
              \tfrac12(q_i-1/2)\Delta F_{i+1}(x_i).
$$
Inactive dates contribute nonpositively since $x_i=0$.
We may therefore replace $q_i-1/2$ by $q_i-a_i/2$ in
an upper bound.

The second difference is $O_f(h^2)$ and changes by
$O_f(h^3)$ under one spatial step by the third derivative
bound. One time step also costs $O_f(h^3)$ since $B$
averages over such steps. All derivative bounds hold
uniformly under the averaging. Freeze the second difference
at the first date of each block in §3. The total error is
$O_f(n b h^3)=o(1)$, and (5) makes the remaining expected
sum $o(1)$. Thus the left side is bounded by $B^n f(0)+o(1)$.
The central limit theorem gives (6), removing the smoothing
last. The comparison also holds for $f(v)=|v|$ by truncation
since $\mathbb E D_n^2\le n$.

## 5. Short translations

Under (3), as $n\to\infty$,
$$
 \begin{aligned}
 L(z)&\le\sqrt{n/\pi}+o(\sqrt n),\\
 P_M(z)&\le\frac2\pi\arcsin\sqrt{n/M}+o(1)
          &&(n/M\le1-\epsilon).
 \end{aligned}                                               \tag{7}
$$
At date $n$ restart the fair pair in order of increasing
count. On the good event of §2 the normalized intercept
$|I|/(1+3^g)$ is at most $2n^5+1$. Even off this event
its logarithm after adding two is $O(n)$ by the intercept
formula, (3), and the bound $E_\pm<3^{j_\pm}$ on offsets.
The expected departure bound in §1 of the
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|pair estimates]]
therefore gives $L(z)=\mathbb E|D_n|+o(\sqrt n)$.
Indeed on each prefix the future limiting mean absolute
gap exceeds $g$ by at most a constant times the square
root of that logarithm. The restart involves finitely many
prefixes for each $n$. Now apply (6) to the absolute value.

For the second bound additionally restrict to
$g\le K\sqrt n$ at cost $1/K^2$. On these good histories
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives conditional survival to $M$ equal to
$\operatorname{erf}(g/\sqrt{M-n})+o_K(1)$, also true at
an absorbed state. Indeed $M-n\gg_\epsilon n$ and the
normalized intercept has logarithm $O(\log n)$. Let $K$
grow after taking limits. On a subsequence with $n/M\to r$
apply (6) to $\operatorname{erf}(|v|\sqrt{r/(1-r)})$.
The varying coefficient costs $o(1)$ by the second moment
bound. For an independent standard normal $Z'$ the limiting
upper bound is
$$
 \Pr\bigl(|Z'|\le |Z|\sqrt{r/(1-r)}\bigr)
          =\frac2\pi\arcsin\sqrt r
$$
by uniform angle, also at $r=0$. This proves (7) by
subsequences.
