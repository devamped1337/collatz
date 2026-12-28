---
name: theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs
desc: |
  Compare both directions of a change of mark on two affine
  rows with survival on fair bits. A short initial exposure
  allows even a small linear number of prescribed trits.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs

***

For [[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|the singleton estimate]]
we need a relative estimate for a pair of rows. The same
argument gives an absolute estimate on a wider range for
[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|messages about low digits]].
It uses fair counted survival, erasure of a ternary class,
and the comparison of two marks on one real argument.

## 1. The two estimates

Use the mark $f$, mean $p$, and variance $V$ of L15549.
Write $\theta=\log_2 3$, $\gamma=1-\theta/2$, and let
$J_s(y)$ count odd departures before date $s$. Take $u$
uniform over the integers in $[2^U,2^{U+1})$ with $U$ real.
Put
$$
 x_i=3^{a_i}u+t_i,\qquad 0\le a_1\le a_2,\qquad
 0\le t_i<3^{a_i},
$$
with integral parameters. Write $d=a_2-a_1$ and
$I=t_2-3^d t_1$.

On fair low bits of $x$ compare $x,3^d x+I$. At any finite
horizon use a uniform residue modulo the corresponding power
of two, with a lift making both starts positive. Let $D_j$
be the second odd count plus $d$ minus the first count.
Let $P_j(d,I)$ be the probability the sites differ or
$D_j\ne0$ at date $j$. Set
$$
 L(d,I)=\lim_{j\to\infty}\mathbb E|D_j|,\qquad
 M=\left\lfloor\frac{U+\theta a_1}{\gamma}\right\rfloor .
$$
A common site and zero gap persist together. Identical rows
give $P_j=L=0$.

For either $e\in\{0,1\}$ put
$B_e=\Pr(f(x_1)=e,\ f(x_2)=1-e)$. As $U\to\infty$ the
following estimates hold along every sequence in their
respective ranges.

* If $a_2=o(U)$ and $d=o(\sqrt U)$, then for distinct rows
  $B_e=(2V\sqrt{\gamma/\pi}+o(1))L(d,I)/\sqrt U$.
* For some absolute $\delta>0$, if $d=0$ and
  $a_2\le\delta U$, then $B_e=V P_M(0,I)+o(1)$.

The fair part of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401, proof §1]]
and `pair_absolute_gap` in
`paper/parts/p02_two_starts/pair_law.tex` give, for distinct rows,
$$
 \begin{aligned}
  L&\ge1,\qquad
  0\le L-d\ll\sqrt{\ln(2+|I|/(1+3^d))},\\
  P_j(d,I)&\sim\operatorname{erf}(L/\sqrt j)
    &&\text{if }d=O(\sqrt j),\quad \ln(2+|I|)=o(j).
 \end{aligned}
$$
Here $\operatorname{erf}(z)=(2/\sqrt\pi)\int_0^z e^{-v^2}\,dv$.
In the first range $L=o(\sqrt U)$, so it suffices to compare
$B_e$ with $V P_M(d,I)$ to error $o(L/\sqrt U)$.

## 2. Erasing a small linear number of trits

For `tracks_erasing_residue` in the same manuscript file
take an interval of length $2^w$, integers $n,g\ge0$ with
$n\to\infty$, and an integer $J$ with
$$
        2n\le w,\qquad g+\log_2(2+|J|)\le n^{7/10}.
$$
Consider the two sites and counts after $n$ steps from
$y,3^g y+J$, for $y$ uniform on the integers of the interval.
We use an interval on which both starts are positive.
Prescribing any class for $y$ modulo $3^m$ changes this law
by $O(n^{-1})$ in total variation for
$m\le\epsilon n$, with $\epsilon=100^{-67}$.

Here is the range check. The lemma is stated for $m=o(n)$
with arbitrary inverse polynomial accuracy. For this fixed
accuracy use the proof of `eng_digit_lemma` (b) at the end of
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
For a digit index $0\le b<m$ apply
`lem_two_track_digit_round` with $P=4$ at the 65 lengths
$n_i=\lfloor n/100^i\rfloor$, $0\le i<65$. They satisfy
$$
 g+\log_2(2+|J|)\le n_i^{3/4},\qquad
 g+b\le n_i/100
$$
for all sufficiently large $n$. These are the two separate
hypotheses of the round. Each round multiplies the shorter
mean squared character bound by $O(n_i^{-1/16})$ and adds
$O(n_i^{-4})$. The last shorter mean is at most one. Thus
the squared bound is $O(n^{-4})$ and the joint error per
digit is $O(n^{-2})$.

In the progression argument of `tracks_erasing_residue`
retain the two counts, the pair state, and the first
$J_n(y)$ ternary digits of the affine offset of $y$.
Conditional on the low binary digits, the unrestricted
terminal $y$-site runs on this class with step $3^{J_n(y)}$.
The restriction selects one of $3^m$ lifts. The lift index
is given by the next $m$ offset digits plus a fixed translate
modulo $3^m$. If the digit estimate uses the other track,
its offset equals $3^{g'}$ times this offset plus the known
ordered intercept, with $g'$ the terminal adjusted gap.
The lower digits determine the carry, so the next digits
differ by a known translate. Replace the extra digits from
highest to lowest, keeping their lower digits in each joint
law. The total cost is $O(m n^{-2})$. A uniform lift gives
the unrestricted progression up to the endpoint errors
$O(3^m2^{n-w})$ of that proof, exponentially small here.
This proves the stated extension.

## 3. Exposing the common prefix

Choose $\eta=\epsilon/16$, $\delta=\gamma\eta/(4\theta)$,
$s=\lfloor\eta U\rfloor$, and $n=\lfloor U/4\rfloor$.
In both ranges eventually $a_2\le\delta U$. Write
$u=2^s v+r$ with $0\le r<2^s$. The low digits of $u$ are
fair at cost $O(2^{s-U})$ by endpoint counting. The same
is true for $x_1$ by its odd slope, so we can run the fair
pair to $s$.

Write $j_i=J_s(x_i)$, $m_i=a_i+j_i$,
$m=\min m_i$, and $g=|m_2-m_1|$. The lifts are
$$
 T^s(x_i)=3^{m_i}v+b_i,\qquad
 b_i=T^s(3^{a_i}r+t_i)\in[0,3^{m_i}).
$$
Indeed, two starts differing by a multiple of $2^s$ have
the same first $s$ parities. The offset bound follows by
updating the strict upper bound $2^s3^{a_i}$ at each step,
halving on even steps and multiplying by $3/2$ on odd ones.
Before every step the bound is even.

For either row the parity word is fair. Each next parity
uses a fresh bit with odd coefficient. The additive term $E_i$
in $T^s(x_i)=3^{j_i}2^{-s}x_i+E_i$ starts at zero and
updates by $E\mapsto(3^eE+e)/2$ for parity $e$. Thus
$\mathbb E E_i=s/4$. Discard histories with
$|j_i-s/2|>U^{3/5}$ or $E_i>U^2$ on either row. Binomial
tails and Markov's inequality give total cost $O(1/U)$.

Order by $m_i$, breaking ties by index. The lower site $Y$
is uniform in one class modulo $3^m$ on the octave
$[2^w,2^{w+1})$, up to at most two endpoint terms and
relative error $O(2^{s-U})$, where
$$
 w=U-s+\theta m=U+\theta a_1-\gamma s+O(U^{3/5}).
$$
The other site is $3^gY+J$. Subtracting the two affine
expressions and using $0\le t_i/3^{a_i}<1$ gives
$$
 \frac{|J|}{1+3^g}\le 2U^2+3^m2^{-s}\le 2U^2+1 .
$$
Indeed $\theta m-s\le\theta\delta U-\gamma s+O(U^{3/5})$.

Fix $K>0$ and restrict to $g\le K\sqrt U$. Then
$m\le\epsilon n$, $2n\le w$, and
$g+\log_2(2+|J|)\le n^{7/10}$ eventually. Section 2 removes
the class restriction at cost $o(1)$ on this history by
testing the marks after $n$ steps. The original starts
stay above all defects through $s$ steps. On either sampling
of $Y$, both sites start at least $2^{w-1}$ for large $U$
and stay above the defects through the next $n$ steps,
since $T^i(z)\ge z/2^i$ on positive integers.

## 4. Returning to a common real argument

Replace $J$ by an independent uniform $Q\in[0,3^g)$ on the
integers. For any such $Q$ the two upper sites differ by
$J-Q$ of log size $O_K(\sqrt U)$. The first $n$ low bits
of $3^gY+Q$ are fair up to $O(2^{n-w})$ by its odd slope.
For nonzero difference
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at initial count gap zero bounds failure to agree by then
by $O_K(U^{-1/4})$. This also bounds the cost for the
marks, since the replacement path stays above all defects.
For zero difference there is no cost.

Up to $O(2^{-w})$ at the ends the new pair is
$$
       \lfloor2^w z\rfloor,\qquad\lfloor 3^g2^w z\rfloor
$$
for one uniform real $z\in[1,2)$. In a complete unit cell
of $2^w z$ the fractional part produces precisely $Q$.
Use `prop_two_marks_one_argument` in
`paper/parts/p02_two_starts/erased_digits.tex` at $w+1$
and $w$. Twice the first average over $[0,1)$ minus the
second gives the octave average. For Boolean marks the
squared difference is the mismatch indicator. The proposition
therefore gives half the mismatch as
$$
                   V\operatorname{erf}(g\sqrt{\gamma/w})+o_K(1)
$$
since $2\Phi(\sqrt2 u)-1=\operatorname{erf}(u)$ for the
standard normal distribution function $\Phi$. The two
marginal means tend to $p$ by natural density. The difference
of the two directed mismatch probabilities is their marginal
mean difference, so each direction has the displayed estimate,
including after undoing the ordering.

On the same prefix the original fair pair survives to $M$
with conditional probability
$\operatorname{erf}(g/\sqrt{M-s})+o_K(1)$ by L14135.
The normalized intercept has logarithm $O(\log U)$ and
$w/\gamma=M-s+O(U^{3/5})$. Compactness of the scaled gaps
gives uniform errors at fixed $K$. Thus the two error
functions differ by $o_K(1)$.

## 5. Relative error

Already merged prefixes give zero for both comparisons
because the positive paths have stayed above the defects.
The conditional errors in §§3 and 4 therefore multiply at most
$P_s(d,I)$. For the first range this is $O(L/\sqrt U)$
by §1. Moreover $\mathbb E g\le L$, since $|D_j|$ is a
submartingale, so $g>K\sqrt U$ costs at most $L/(K\sqrt U)$.
All earlier discarded mass is $o(L/\sqrt U)$. Taking upper
limits and then sending $K$ to infinity proves the relative
comparison. For the second range use $P_s\le1$ and
$\mathbb E g^2\le s$ since the initial gap is zero and each
martingale increment is at most one in magnitude. The same
argument gives the absolute comparison.
