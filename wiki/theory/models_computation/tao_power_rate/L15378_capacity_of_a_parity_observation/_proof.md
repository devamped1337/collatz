---
name: theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/_proof
desc: |
  Keep the reports in the entropy estimate for the finite
  ternary offset. One more trit removes a starting class.
  Preserve the same reports at every restart and test the
  converse by likelihood ratios at a passage date.
created: 2026-12-26T10:10:56Z
updated: 2026-12-26T10:10:56Z
---

# theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/_proof

***

For [[theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/_index|L15378]]
we use the rational Subspace Theorem in Section 3. We first
estimate a digit of a finite word given all its reports. This
allows one to replace the next parity by a fair bit while
preserving later reports and eventually the exact site.

All logs are binary. Write $[z]_M$ for reduction into $[0,M)$
modulo $M$, using modular inversion for denominators prime to
$M$. Entropies use bits. Total variation is half the sum of
absolute mass differences.

## 1. Words and reports

For a word of length $n$ with $K$ ones at positions
$0\le i_1<\cdots<i_K<n$ put
$$
 P_n=\sum_{j=1}^K 2^{i_j}3^{K-j},\qquad U_n=2^{-n}P_n.
$$
Iteration gives $T_q^n x=3^K2^{-n}x+qU_n$. Each word occurs
on a single class modulo $2^n$. Indeed adding $2^i$ preserves
the first $i$ parities and changes the next site by an odd
number. Conversely $V_n=[-3^{-K}P_n]_{2^n}$ encodes the word
bijectively. Its low $i$ bits encode the first $i$ letters,
since the summands before reduction are $-2^{i_j}3^{-j}$.

For the positive assertions group reports into $B$ bits, a
multiple of $b$ so large that $\log(B+1)/B\le\eta/2$. Append
the number of ones in that group. The individual channels are
independent under the fair law, so the reports before appending
cost $Bh$ bits of information. The count adds at most
$\log(B+1)$ bits. Use $B=b$ directly if the report determines
the count. More generally we can use any such augmented
channel with count determined and conditional word entropy
at least $\alpha B$ for a **fixed** $\theta/2<\alpha<1$.
In the first construction take $\alpha=\theta/2+\eta/2$.
Make the conditional entropy exactly $\alpha B$ if necessary
by also revealing the word with a suitable independent
probability and reporting whether it was revealed. Matching
these labels implies matching the original reports.

Use $\mathcal D_n$ for the complete label list on $n$ fair
bits, $B\mid n$. Given the labels, the blocks are independent
with their respective posterior laws. Every block count is
known. Constants in the next estimates may depend on $B$
and $\alpha$, uniformly over the finite label alphabet and
transition probabilities. The same channel is used throughout
an experiment.

## 2. Binary addition with the labels retained

On a fresh group of $l$ bits, $B\mid l$, let $V=V_l$.
Write $I_V(i)$ for minus the log probability of its sampled
low $i$ bits given $\mathcal D_l$. Then
$$
        \mathbb E\max_{0\le i\le l}|I_V(i)-\alpha i|=o(l).
                                                        \tag{1}
$$
At block boundaries the increments are independent with mean
$\alpha B$. Each increment $S$ has conditional tail
$\Pr(S>B+t\mid\text{label})\le 2^{-t}$ for $t\ge0$, by
counting the at most $2^B$ atoms. Thus their second moments
are uniformly bounded. For independent centered increments
the probability that the absolute partial sum ever reaches
$u>0$ is at most the total variance divided by $u^2$. Split
at the first crossing and expand the final square, whose
cross term then has mean zero. Integrating the bound capped
at one gives $O_B(\sqrt l)$ for the expected maximum at
boundaries. Within a block the extra surprise is between
zero and its full increment. Their largest increment has
mean $O_B(1+\log(l+1))$ by the same tail and a union bound.

Let $D$ be any independent residue modulo $2^l$, and let $C$
independently be uniform on the powers of three modulo $2^l$.
We claim
$$
 H([V+CD]_{2^l}\mid\mathcal D_l,C)
 \ge \alpha l+(1-\alpha)H(D)-o(l).                     \tag{2}
$$
At precision $j$ the powers project uniformly onto at least
$2^j/4$ residues, since $\nu_2(3^{2^s}-1)=s+2$ for $s\ge1$
by squaring. Fix the sample of $V,D$ and the labels. Compare
with an independent conditional copy at the same multiplier.
If the two $D$'s differ at valuation $i<l$, collision requires
the same low $i$ bits in both pairs and specifies $C$ modulo
$2^{l-i}$. Including equality at $i=l$, the sampled sum's
conditional probability averaged over $C$ is at most
$$
             4\sum_{i=0}^l 2^{-(l-i)-I_V(i)-I_D(i)}
$$
where $I_D(i)$ uses the marginal law of $D$. Apply Jensen
to the negative logarithm and bound the sum by $l+1$ times
its largest term. Use (1) and
$$
 l-i+\alpha i+I_D(i)
 \ge \alpha l+(1-\alpha)(l-i+I_D(i)).
$$
Given an $i$-bit prefix there are at most $2^{l-i}$ extensions.
Hence $\max_i(I_D(l)-I_D(i)-(l-i))$ exceeds $t$ with
probability at most $(l+1)2^{-t}$. Its expectation is
$O(\log(l+2))$. This proves (2).

Now use a longer word of length $d$, $B\mid d$, count $K$.
Given $K$, let auxiliary data $(Y,Z)$ be independent of the
word and its labels, with $0\le Y<2^d$ integral. We need
$$
 \begin{aligned}
 H([Y-P_d]_{2^d}\mid Z,\mathcal D_d)
 &\ge \alpha d+(1-\alpha)H(Y\mid Z,K)\\
 &\qquad -o(d).
 \end{aligned}                                         \tag{3}
$$
The error is uniform in these data.

Apply the entropy chain rule from low to high in groups of
$l$ bits. At cut $t$ also give the previous letters and the
low $t$ bits of $Y$. This can only lower the conditional
entropy. It gives the earlier sum bits and the carry
$$
 \left\lfloor
 \frac{[Y]_{2^t}-3^{K-J_t}P_t}{2^t}
 \right\rfloor .
$$
Subtract that carry and multiply the current group by
$3^{J_t-K}$. The new residue is
$$
              [V_l^{\rm loc}+3^{J_t-K}D_t]_{2^l},
$$
where $D_t$ is the next group of $Y$ and the local word
supplies $V_l^{\rm loc}$. The local law is the posterior
given its own labels. The law of $D_t$ given $Z,[Y]_{2^t}$
and the word data depends on the latter only through $K$.

The multiplier is already fixed by the labels. To use (2),
average the conditional entropy first over the auxiliary
kernel at each $K$. The remaining integrand lies in $[0,l]$
and depends only on the local labels, $K$, and the multiplier.
For fixed $l$ its average changes by $o(1)$ if we give the
local group its fresh law and the multiplier an independent
uniform law, keeping the marginal of $K$. Here both exterior
lengths must tend to infinity.

Let $m_l$ be the order of three modulo $2^l$. For
$\zeta^{m_l}=1$, $\zeta\ne1$, the Fourier coefficient in
$J_t$ at each outside total is the corresponding coefficient
of
$$
 ((1+\zeta z)/2)^t ((1+z)/2)^{d-t-l}.
$$
The sum of absolute coefficients is bounded by
$((2+|1+\zeta|)/4)^{\min(t,d-t-l)}$ by pairing factors.
Finite Fourier inversion gives uniformity modulo the order
jointly with the outside total and the local word. Replacing
$J_t$ by $J_t-K$ permutes the residues at each total. Making
the local word independent of $K$ costs at most $l$ times the
largest atom of a binomial with $d-l$ trials, by unimodality
and comparison of shifts. At $2m$ trials this atom equals
$\prod_{j=1}^m(1-1/(2j))\le1/\sqrt{m+1}$ by taking natural
logs. Another trial cannot increase it. Applying the local
channel cannot increase total variation.

Apply (2) at each conditioning value for $D_t$. The input
entropies add to $H(Y\mid Z,K)$ up to fewer than $l$ bits.
Omit the end groups where either exterior length is less
than $\sqrt d$, losing $o(d)$ for fixed $l$. Let $d$ tend to
infinity before $l$. This proves (3).

## 3. Entropy beyond the count

Put $a_*=\alpha-\theta/2>0$, $a=\lfloor a_* n/\theta\rfloor$.
For $K=J_n$ we prove
$$
 H([P_n]_{3^{K+a}}\mid\mathcal D_n)
                  =\theta(n/2+a)-o(n).                  \tag{4}
$$
The upper bound is the mean log modulus. The random modulus
is known from the labels.

**Replacement.** Divide the word into a fixed number $m$ of
blocks of lengths $d_i$ that are multiples of $B$ differing
by at most $B$. Use cuts $s_0=0,\ldots,s_m=n$ and counts
$k_i=J_{s_i}$. Fix small $\delta>0$. Reveal the initial
whole blocks up to the first cut at least $\delta n$ and
subtract their contributions. Each remaining block numerator
has coefficient $c_i=2^{s_{i-1}}3^{K-k_i}$.

Mark each remaining block independently with probability
$\alpha$. Replace the numerator in a marked block by an
independent uniform $d_i$-bit integer and in an unmarked block
by zero. The mean conditional entropy after replacement,
given also the marks, is at most the original plus $o_m(n)$.

To prove this one block at a time, write $d=d_i$, $P$ for
its numerator, $T$ for the sum of other terms, and $Y$ for
a fresh uniform $d$-bit integer. Denote by $Z_0$ the labels,
the revealed initial words, and marks already used. Set
$$
 G=[T+c_iY]_{3^{K+a}},\qquad L=[Y-P]_{2^d}.
$$
From $[T+c_iP]_{3^{K+a}}$ and $L$ we recover $G$ with the
quotient $\lfloor P/2^d\rfloor$ and one bit indicating
$Y<[P]_{2^d}$. This costs $O(\log(d+2))$ bits on average.
Indeed $\mathbb E(P/2^d)=d/4$ by the update of $U_d$ on
a fair letter. A nonnegative integer of mean $u$ has entropy
at most $\log(e(1+u))$ by comparison with the geometric
distribution of that mean.

Given $Z_0$, $L$ is uniform. Apply (3) with side information
$G$ and the data of $Z_0$ **outside** the current block.
Given its count, its letters and labels are independent of
those data and $(Y,G)$, since the coefficients and modulus
use only counts. For the same reason its labels add nothing
about $Y$ given the count and that side information. Hence
$$
 \begin{aligned}
 H(G\mid L,Z_0)
 &=H(G\mid Z_0)+H(L\mid G,Z_0)-d\\
 &\ge H(G\mid Z_0)-(1-\alpha)I(Y,G\mid Z_0)-o(d)\\
 &=\alpha H(G\mid Z_0)\\
 &\quad +(1-\alpha)H(G\mid Y,Z_0)-o(d).
 \end{aligned}
$$
The last conditional entropy is that of $[T]_{3^{K+a}}$
given $Z_0$, by translation. These are exactly the two
replacement choices. Iteration gives the claim.

**Separation.** With probability tending to one,
$|k_i-s_i/2|\le n^{2/3}$ at all cuts by variance. For fixed
$\varepsilon>0$ and $m$ sufficiently large, except for
probability $O(1/(m\varepsilon^2))$, the unmarked blocks
ending by any $t\in[0,n]$ have total length at least
$$
           t-\alpha(t-\delta n)_+-2\varepsilon n.        \tag{5}
$$
Count the initial revealed part as unmarked. Apply the maximal
variance bound to the centered marked lengths, of total
variance $O(n^2/m)$. Allow $n/m+B$ for an unfinished block.

For these good counts and marks the replaced sum determines
all marked integers once $n$ is sufficiently large. Otherwise
divide a collision difference by the modulus to obtain
$$
 D_*=\sum_i 2^{s_{i-1}}3^{-a-k_i}\Delta_i\in\mathbb Z,
 \qquad |\Delta_i|<2^{d_i}.
$$
Only marked blocks can differ. The first difference has the
unique lowest valuation at two, so $D_*\ne0$. Write
$|D_*|=2^{un}$. The initial zeros and the bound
$2^{\gamma s_i-a_* n+o(n)}$ on each summand give
$$
               \delta-o(1)\le u\le\gamma-a_*+o(1).
$$
Let $z=(u+a_*-\varepsilon)/\gamma$, so $0<z<1$ for small
$\varepsilon$ and large $n$. Retain each maximal run $[x,y]$
of agreeing blocks with $x\le zn$, including the initial run
and keeping any run crossing the cut whole. Let $Z_x$ be
$D_*$ minus the terms through the cut at $x$. Then
$$
 \begin{aligned}
 |Z_x-D_*|&\le2^{\gamma x-a_* n+o(n)}=o(|D_*|),\\
 |Z_x|_3&\le3^{a+J_x}.
 \end{aligned}
$$
The second inequality follows by subtracting from an integer.
Thus a differing block follows the run. If its right cut is
$s_i$, its first difference gives $y\le\nu_2(Z_x)<s_i$.
Consecutive valuations are separated by at least the shortest
block length, since the next run starts at or after $s_i$.

Apply the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
to the vector of $Z_x$ cleared by $3^{K+a}$. At two and three
use the coordinates. At infinity use $Z_0=D_*$ and the
differences $Z_x-Z_0$ for $x>0$. These forms are independent
at each place. The common clearing factor has product of norms
one. The cleared height is at most $2^{O(n)}$. Along any
infinite sequence of ties pass to a fixed number of runs.
No fixed nonzero rational relation can recur, by the growing
gaps between valuations at two. The product of all form norms
is therefore at least $2^{-o(n)}$, since a fixed exponential
loss would place the vectors in finitely many proper rational
subspaces. In dimension one use integer divisibility.

The initial run contributes at most $un-y$ to the log product
since $D_*$ is an integer. Each other run contributes at most
$$
        \gamma x-a_* n-y+\theta(a+J_x)+o(n)=x-y+o(n).
$$
The retained length is at most $un+o(n)$. It includes all
unmarked blocks ending by $zn$. By (5) its fraction minus
$u$ is at least the smaller of
$$
 \frac{(1-\gamma)u+a_*-\varepsilon}{\gamma}-2\varepsilon,
 \qquad \alpha\delta+a_*(1-z)-3\varepsilon .
$$
Both are bounded away from zero for sufficiently small
$\varepsilon$ relative to $\delta,a_*$. This is impossible.

Thus the entropy after replacement is at least the expected
marked length minus $O(n/(m\varepsilon^2))+o_m(n)$.
The expected marked length is at least
$\alpha(n-\delta n-n/m-B)$. Take $n$ to infinity first,
then $m$ to infinity, then $\delta$ to zero. This proves
(4), uniformly since the separation used only counts, cuts,
and marks with the fixed parameters.

## 4. A specified extra digit

Number ternary digits from one at the low end. For the law
$p$ of a trit let $Z(p)=|\sum_{j=0}^2 p_j e^{2\pi i j/3}|^2$.
Then
$$
 Z(p)=\tfrac32\sum_j(p_j-1/3)^2\le3(\theta-H(p)),
 \qquad d_{\rm TV}(p,\mathrm{unif})\le\sqrt{Z(p)} .
$$
Use the lower bound one on the second derivative of $x\ln x$
on $(0,1]$, then Cauchy-Schwarz. Let $I(n,s)$ be the mean
of $Z$ for the conditional law of digit $K+s$ of $U_n$ given
$\mathcal D_n$ and all lower digits, $s\ge1$. Multiplication
by $2^{-n}$ permutes the residues and each fiber of three
lifts. By (4) and the entropy chain rule,
$$
      \sum_{s=1}^{\lfloor\beta n\rfloor} I(n,s)=o(n),
      \qquad \beta=a_*/\theta .                            \tag{6}
$$

Split a word into pieces at label boundaries. A piece of count
$k$ with $p$ earlier ones and $l$ later letters contributes
$3^{K-p-k}2^{-l}$ times its own offset to $U_n$. Reveal its
digits through position $p+k+s-1$ in every piece, as well as
all labels. This refines the original data. The labels fix the
counts, so after this revelation the pieces are conditionally
independent. The sought trit is a known translate of a sum
of their next trits with unit coefficients. Conditional squared
characters therefore multiply. Forgetting data decreases their
expected squared modulus by convexity. Any factors in the
product can be omitted for an upper bound.

Take an integer $C>4/\beta$, and let $u$ be the largest
multiple of $B$ at most $n/(C+2)$. Use an initial piece of
length $u$, a spacer of $jB$ letters with $0\le j\le u/B$,
a piece of length $Cu$, and any remaining letters. Keep just
the initial and length-$Cu$ factors. Given the initial piece
and spacer count, the expectation of the latter factor is
$I(Cu,s+J_u+J_{\rm spacer})$. Average the inequalities over
$j$. Each spacer count $k$ has mean probability at most
$2/(1+u/B)$ by $\sum_{i\ge0}2^{-i}\binom ik=2$. Thus
$$
 I(n,s)\le I(u,s)\frac{2}{1+u/B}
                       \sum_{j=1}^{2u+s} I(Cu,j).        \tag{7}
$$
The law on the length-$Cu$ piece does not change with the
spacer length. This is where the use of one channel matters.

For $1\le s\le u$ the multiplier is $o(1)$ uniformly by (6).
For any fixed $0<\kappa<1$ and $D>0$ this gives
$$
             \max_{1\le s\le n^\kappa} I(n,s)
                          =O_{B,\alpha,\kappa,D}(n^{-D}). \tag{8}
$$
Indeed at each step $u\ge n/(2(C+2))$ for large input length
$n$. Hold $s$ fixed and iterate until the next length would
be below the **original** $n^\kappa$. This gives at least
$(1-\kappa)\log n/\log(2(C+2))-O(1)$ steps, each multiplier
below any chosen positive constant for large starting $n$.
Use $I\le1$ at the end.

## 5. Removing a starting residue

Let $y$ be uniform on $2^d$ consecutive integers beginning at
$y_0$. Observe the labels over these $d$ steps and the terminal
site, $B\mid d$. For $1\le m\le d^\kappa$ the joint law of
this observation and $y\bmod 3^m$ differs in total variation
from the product with an independent uniform residue by at most
$$
              \sum_{s=1}^m\sqrt{I(d,s)}+10(5/6)^d.       \tag{9}
$$
In particular the error is smaller than every fixed inverse
power of $d$. This joint estimate alone does not give such
an error conditional on an arbitrarily rare residue.

Indeed the word is fair. Predict its endpoint by the unique
integer $\tilde y$ congruent to $qU_d$ modulo $3^K$ in
$$
                 3^K2^{-d}y_0+[0,3^K).
$$
The mean of $U_d/3^K$ is $((2/3)^d-2^{-d})/2$, by summing the
terms $2^{i-d}(2/3)^i/6$ over $0\le i<d$. Discard
$|q|U_d/3^K>(5/6)^d$ and one input margin of that relative
width at the end determined by the sign of $q$. The cost is
at most
$$
        (7/2)(4/5)^d+(5/6)^d+2^{-d}\le5(5/6)^d
$$
for $d\ge2$, by dividing through and checking $d=2$.
On the rest $\tilde y=T_q^d y$. The case $d=1$ is trivial.

The prediction uses only the labels and the first $K$ digits.
In the predicted experiment the input residue is computed from
$2^d(\tilde y-qU_d)/3^K$. Given these data, the next $m$
digits of $U_d$ map bijectively to this residue since $3\nmid q$.
Making the digits uniform costs at most the sum in (9).
Replace the last digit first, then the penultimate one, and
so on, using the conditional bound of Section 4 and Jensen.
Restoring the endpoint in both laws gives (9).

We also need the observation consisting of $c<B$ initial raw
bits, followed by $d$ bits of labels and the terminal site.
Use a sample of size $2^{c+d}$. Given that raw prefix of count
$k$ and the later labels, the offset is
$$
                 U_d+3^{K-k}2^{-d}U_c
$$
where $K$ now counts all ones and $U_d$ uses the later piece.
The second term is known. Translation permutes the three lifts
of a fixed lower residue. Thus for one extra trit the digit
term in (9) becomes at most
$\max_{0\le k<B}\sqrt{I(d,k+1)}$. The margin term uses $c+d$.
For any interval of $N$ consecutive integers split into complete
periods of this length in bits and a remainder. The latter costs
at most $2^{c+d}/N$ in joint variation. For large $N$ a given
class modulo three has probability at least $1/4$, so restricting
the observation to that class changes its law by at most eight
times the joint error, by the triangle inequality.

## 6. Preserving reports across restarts

At a fair prefix of length $s$ and log width $w=v_s$ put
$I_s=2^{w-v}I$. Compare two experiments. In the first, draw
$y$ uniformly among integers in $I_s$ and continue by its
parities. In the second, draw a fair bit $e$ and continue
by the parities from an integer $u$ drawn uniformly in
$3^e 2^{-1}I_s$ given $e$. In each experiment attach labels
to the entire word, including the given fair prefix, according
to the independent channels on aligned $B$-blocks.

**One step.** Let $c$ be the unique integer with $0\le c<B$
and $B\mid s+1+c$. For sufficiently large $w$ let $d$ be the
largest $B$-multiple at most $w^{1/8}$. Match the next bit,
the following $c$ raw bits, the next $d/B$ labels, and the
site after these $1+c+d$ steps. On the second side the site
is $T_q^{c+d}u$.

The bits $y\bmod2$ have probabilities $1/2+O(2^{-w})$.
On the even branch the image is uniform on the halved
interval. On the odd branch it is uniform in the class
$2z\equiv q\bmod3$ on $(3/2)I_s+q/2$, by inversion. Removing
the translation costs $O(2^{-w})$ by counting endpoints.
Removing the class restriction for the displayed observation
costs $O_{B,\alpha,D}(w^{-D})$ for every $D$ by Section 5,
since $N\asymp2^w$, $d\asymp w^{1/8}$, and $c<B$.
This bounds the failure probability by matching the common
mass of the two tuple laws and sampling conditionally on
the tuples. For bounded $w>2$ use the trivial bound one.

On success the words agree through the boundary at $s+1+c$,
and after the compared pieces they have equal sites. Use
identical channel draws on the initial blocks through that
boundary and on the later tail. These blocks were not used
in the tuple, and their conditional label laws agree. The
intervening tuples give identical labels and hence identical
block counts. On failure use the remaining conditional laws.
This constructs a coupling of the entire experiments, including
their label sequences. From $s+1+c+d$ onward both sites and
total counts agree on success.

**Iteration.** Start at $x_0=x$ with its random labels.
At stage $s$ use the conditional law of the second experiment
given the current first experiment, including its labels.
These conditional draws exist, for example by conditioning
on the finite tuple and current integer, copying the unused
labels on success as above. Given only the fair prefix the
current experiment has the stated first law, by induction.
Averaging over it therefore restores the second law. The
new bit is fair and given the extended prefix the new integer
$x_{s+1}$ and labels have the required law. We never condition
the step estimate on earlier success.

For the one-step stop run through $\tau_1$. At the stop
append fresh independent fair bits. This gives the conditional
restart law even given the entire fair sequence. For the
grouped stop run instead through $\tau_B$ when $r>2B+2$.
Before this stop $v_s>r-B$ since the log width drops by at
most one per step. At the stop the fair prefix ends on a
group boundary. Keep its reports and sample the rest of
the fair reports on the appended bits. Given the fair tape
this is the required product law. If $r\le2B+2$ the grouped
error bound follows by increasing its constant. The one-step
construction itself always works for $r\ge2$.

For completeness, for any $l\ge1$ the exponential Markov
bound with base $5/3$ gives
$$
             \Pr(J_l(\xi)\ge5l/8)\le 2^{-l/22}.
$$
Indeed $((4/3)^8/(5/3)^5)^{22}<2^{-8}$. Also
$3^{80}<2^{127}$, so $W_l\le l/128$ implies this many
ones. This proves almost sure passage. After first entering
a strip of length one, returning $l\ge128$ steps later needs
a fresh displacement at most one. The expected number of
visits to each strip is at most 256 by summation, using
$2^{-1/22}<63/64$. Thus the sum of failure probabilities
is bounded by a constant times
$$
          \sum_{j\ge0} (r/2+j)^{-A-2}=O_A(r^{-A}),
$$
using the step estimate with $D=A+2$ and the strip bound.
The common-mass coupling does not depend on $A$.

On success all stage words have the same labels by transitivity.
In particular their cumulative counts at every group boundary
are identical. Comparing stage zero to any stage $s$, the
pair agreement for each preceding replacement $i<s$ has
taken effect by
$$
 i+B+v_i^{1/8}\le s+B+v_s^{1/8},
$$
since $v_i\le v_s+s-i$. This proves the restart assertion.
The grouped construction gives (a) since $\tau_b\le\tau_B$.
When labels determine the original counts at length $b$ the
actual passage on those boundaries agrees on success. Total
variation of the stopped laws is then at most the failure
probability by the coupling inequality.

## 7. Controlling the actual sites

On $I=[X,2X)$ write $M=2^r$ and $R_i(x)=2^{W_i(x)}$.
Summing the single-step increments gives
$$
 R_n(x)T_q^n x=x+\frac q3
        \sum_{\substack{i<n\\T_q^i x\ {\rm odd}}} R_i(x).
$$
Use the grouped coupling. At group boundaries before the
stop the weights $2^{W_i(\xi)-(v-r)}$ have expected sum
at most 512 by the strip estimate. On success $W_i(x)$
equals the fair value there and can increase by at most $B$
inside the group. By Markov's inequality the correction in
the last display has absolute value at most $X/2$ at all
dates through $\tau_B$, except for an additional probability
at most $2^{12} B 2^B/M$. Indeed $(7/3)2\cdot512<2^{12}$.
Consequently, outside the same order of error as in (a),
$$
 \begin{aligned}
 T_q^i x &\ge M2^{-B-1} &&(0\le i\le\tau_B),\\
 T_q^{\tau_B}x&\le 3M .
 \end{aligned}                                          \tag{10}
$$
For the upper bound use $R_{\tau_B}(x)\ge X/M$.
Taking $M=F/3$ gives (c) since all four maps preserve
positive integers and the stop is at a complete boundary.

## 8. Keeping the running counts close

Use even $B$. For a word $w$ let $N(w)$ count the length-$B$
guides $g$ for which
$$
         0\le1+J_i(w)-J_i(g)\le3\qquad(0\le i\le B).
$$
Count the guides by a column indexed by the four possible
states in that inequality, initially concentrated at 1.
For each successive bit of $w$ the new column is the old
one plus its shift by one place up or down, dropping entries
outside the range. Use weights $f=(1,2,2,1)$. After two
bits the four possible rows of weights on the old column are
$$
 \begin{array}{cc}
 (1,4,7,7)&(3,7,7,4)\\
 (4,7,7,3)&(7,7,4,1).
 \end{array}
$$
At either end state the product of the four growth factors
is 84. At an interior state it is $1372/16\ge84$. For any
column the factors are mixtures with the same probabilities,
proportional to its four initial weighted entries. Concavity
of log gives expected log growth at least $(\log84)/4$
conditional on the past. Comparing initial weight two with
final weight at most $2N(w)$ gives
$$
              \mathbb E\log N(w)\ge B(\log84)/8.
$$

In an independent sequence of uniform guides, the first
compatible index $I_w\ge1$ has mean $2^B/N(w)$ for fixed
$w$. All words are covered almost surely since $g=w$ works.
By Jensen and averaging, choose one fixed covering list with
$$
             \mathbb E_w\log I_w\le B(1-(\log84)/8).
$$
Keep only its finite prefix through the last first match.
Report the index and final count. Given $j=\lfloor\log I_w\rfloor$
there are at most $2^j$ choices of index. Since $\mathbb E j\le B$,
the entropy of the two reports together is at most
$$
 B(1-(\log84)/8)+\log(e(1+B))+\log(B+1).
$$
At $B=8192$ this is below $207B/1000<\gamma B$, by
$84^{125}>2^{798}$, the last two terms below 15 and 14,
and $3^{500}<2^{793}$. Two words assigned the same guide
differ in running count by at most three. Since their final
counts agree, this bound holds over the entire concatenation,
both through the grouped stop and between all stage words in
the restart construction. In (10) the simultaneous estimate
for the sites then gives $T_q^i x$ within a factor $2\cdot3^3$
of $x2^{-W_i(\xi)}$ through the grouped stop.

One may take $B$ a sufficiently large even multiple of $b$
and append all the channel outputs. They add at most $Bh$
bits of information since the guide and count are deterministic
functions of the word. The available limiting margin is
$$
          \gamma-1+(\log84)/8=\log(28/27)/8.
$$
Apply Sections 1-6 directly to this whole channel of length
$B$, refining to a fixed conditional entropy as in Section 1.
For several observations independent given the word, their
joint information is at most the sum of their separate costs
by subadditivity of output entropy and additivity conditional
on the word. Each independent flip with probability $p_i$
costs $1-H_2(p_i)$ since the output bit is fair. In general,
the chain rule adds the conditional informations given earlier
answers. The joint report has one channel matrix even when
the next query depends on those answers.

An independent selector can be shared exactly. Include it
in the report. Selecting each individual bit with probability
$p$ then costs $p$ bits of information per bit. Draw the
entire sequence of independent selectors in advance. In
Section 6 couple the tuples conditional on those selectors,
using the common sequence on both sides even on failure.
Only the selectors in the delayed blocks enter the tuple
comparison. By induction given the fair prefix and selectors,
the current integer is uniform on its interval and the reports
have the prescribed conditional law. In particular the new
fair bit is fair given the prefix and selectors. Averaging
the conditional tuple distances over the selectors therefore
gives exactly the joint distance with those selectors retained,
since their marginal is common. The strip bound and the
conclusion are unchanged.

For comparison, if a class has count diameter at most one,
at each date its counts lie in two adjacent integers. The
zero-one transition matrix between successive pairs of
integers has at most three ones since counts step by zero
or one. With three ones its Euclidean operator norm is
$(1+\sqrt5)/2$ by the Gram matrix. With fewer it is at most
$\sqrt2$. If the final count is prescribed, the initial and
final vectors are unit coordinate vectors. The number of
paths is thus at most $((1+\sqrt5)/2)^B<3^{B/2}$. The
conditional entropy is below $\theta B/2$, excluding a
partition of this kind at rate below $\gamma$.

## 9. Likelihood ratios and the two stopping dates

Return to the fixed original channel. Write $S_j$ for the
sum of the information values $L$ on the first $j$ blocks,
evaluated on the respective input and report pairs. For a
specified integer $x$ and length $j$, evaluate this sum
using the actual blocks of $x$ but independent reports of
law $P$, setting $\log 0=-\infty$. Under that report law
$2^{S_j}$ has mean one. Hence
$$
       \Pr_{P^{\otimes j}}(S_j>v+v^{1/4})
                        \le2^{-v-v^{1/4}}.                \tag{11}
$$
There are at most $2^v+1$ starts. The union bound still
tends to zero if each start uses its own length, or even
$O(v)$ different lengths. Thus whenever matching requires
those reports, a sum on the actual side above the threshold
in (11) allows only negligible success probability.

**A scalar comparison.** Choose a fixed multiple $B$ of $b$
large enough to report the histogram of all $b$-words in
each $B$-block below rate $\gamma$. It costs at most
$2^b\log(B/b+1)$ bits and gives the count. Use the grouped
comparison with this deterministic report. Given the input,
the distribution of $S_j$ depends only on the histogram,
since the original reports are independent given the input.
Thus at a first grouped passage, the **actual** sum through
that many blocks has the fair law up to the histogram coupling
error in total variation. Use the actual passage of $W_i(x)$
on the actual side and allow a separate symbol for nonarrival.
The same comparison applies at a deterministic grouped date
with the added error of earlier fair passage. This transfers
a marginal law. It imposes no additional joint conditions on
a coupling being tested by (11).

**The fair sums.** For fair passage at fixed group length
$B$ write $J=\tau_B/b$ here for the number of $b$-blocks.
If $r=o(v)$ then $J/v\to1/(b\gamma)$ in probability and
$S_J/v\to h/\gamma$. Indeed the independent block increments
of $W$ and $S$ have means $b\gamma$ and $bh$ and bounded
variances. Use the maximal variance bound up to any fixed
multiple of $v$ and the bounded overshoot $B$.

If $r/\sqrt v\to\lambda<\infty$ the same estimate places
$J$ within $v^{3/4}$ of $j_0=\lfloor v/(b\gamma)\rfloor$
with probability tending to one. Before the early endpoint
a crossing requires an upward fluctuation of order $v^{3/4}$.
Use the first group boundary at or before the late endpoint
for the opposite deviation. At $h=\gamma$ the increments
$L-W_b(U)$ are centered and have positive variance $\sigma^2$.
Indeed at the all-ones word the conditional mean of $L$ is
a nonnegative relative entropy and $W_b$ is negative.
The maximal variance bound on both the forward and reversed
increments in this window changes the centered sum by
$o_{\Pr}(\sqrt v)$ on replacing $J$ by $j_0$. The ordinary
central limit theorem for bounded independent identically
distributed variables and $W_{bJ}=v-r+O(B)$ now give
$$
       (S_J-v)/\sqrt v\ \Longrightarrow\
             \mathcal N(-\lambda,\sigma^2/(b\gamma)).     \tag{12}
$$

Here is the normal approximation used in (12). At the
deterministic date standardize the centered increments to
variance one and divide them by $\sqrt{j_0}$. For any smooth
bounded test with bounded first three derivatives replace each
of these terms in turn by an independent normal of mean zero
and variance $1/j_0$. Taylor expansion to second order about
the sum of the other terms cancels the first two moments.
The expected error per replacement is $O(j_0^{-3/2})$ by
the absolute third moments. The final sum is standard normal
by convolution. Smooth upper and lower approximations to
each half-line indicator with a transition interval of width
$\varepsilon$ give convergence by continuity on letting
$\varepsilon$ decrease to zero.

**Physical stop.** Take the auxiliary histogram comparison
at $r=\log F+v^{1/4}$. For large $v$ this lies below $v$ in
the ranges of (d). By (10), through the actual grouped date
$t(x)$ all sites exceed $F$ with probability tending to one,
since $2^{r-B-1}>F$. Thus success requires matching through
$t(x)$ outside a negligible event. Use (11) at $j=t(x)/b$.
Under the actual law the probability of a sum at most
$v+v^{1/4}$ tends to zero for $h>\gamma$ by the scalar
comparison, and to the displayed normal probability on the
card at equality by (12). This proves both upper bounds.

**Fair stop.** For $h>\gamma$ fix $1/h<c<1/\gamma$.
With high probability $\tau_b>cv$. Use the histogram
comparison down to $r'=(1-c\gamma)v/2$ at the deterministic
date $B\lfloor cv/B\rfloor$. Earlier passage in that comparison
has probability tending to zero by maximal variance. The
actual sum divided by $v$ tends to $ch>1$. Apply (11).

At equality for deterministic channels, $L=-\log P(Y)$
depends only on the output. Use (12) on the fair side with
$B=b$. On a match the sum at that date equals the one
evaluated on the actual input. A union in (11) over starts
and the $O(v)$ possible lengths up to $2j_0$ suffices.

If instead the output determines the count, success forces
the same first $b$-boundary passage on both sides. Use the
auxiliary histogram stop on the actual side at
$r'=r+v^{1/4}+B$. Through this stop every actual $W_i$
is strictly below $v-r$, since at the preceding grouped
boundary it was below $v-r'$ and it rises by at most $B$
per group. Thus a match must reach the auxiliary date.
Now use (11) and (12) as for physical passage.

## 10. Threshold examples

For a single specified bit $h=1/b$ and $1/5<\gamma<1/4$.
For the count let $H_b$ be its entropy, $H_0=0$. The increment
$H_{b+1}-H_b$ equals the information about a fresh bit in the
sum of that bit and $b$ independent fair bits. Adding a further
independent bit can only decrease that information by conditional
entropy concavity. Thus $H_b/b$ is nonincreasing. With
$N_j=\binom bj$ the test $H_b/b<\gamma$ is equivalent to
$$
                   \prod_j N_j^{N_j}>3^{b2^{b-1}} .
$$
At 14 the two bit lengths are 181043 and 181777, and at 15
they are 393219 and 389521. This proves the two thresholds.
Reporting a periodic selection costs its density per bit.

Equality can occur for a deterministic channel. At $b=15$
partition the words using respectively
$(11,2,0,7,0,2,2,5,3)$ classes of sizes $3^j$ for $0\le j\le8$.
Their total size is $2^{15}$ and the sum of $j$ over the
words is $15\cdot2^{14}$. The class index therefore has
entropy $15\gamma$.
