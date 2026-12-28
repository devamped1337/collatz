---
name: theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/_proof
desc: |
  Stop at the count gap, order a growing family of records,
  and locate its unique change by intermediate powers of
  three. Bound the count bias of a chosen parity suffix by
  entropy. Condition separately on the two flag outcomes.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16127_adaptive_shifts_at_a_count_gap/_index|the shift laws]].
We first put all three tests on a common scale. An adjusted
record with initial count $j$ at a site $y$ after $l$ steps
is $(T^l y,j+J_l(y))$. Equality persists. Thus each test is
inequality of equivalence classes, since even two agreements
at different dates hold together at the later date.

## 1. Restarting at a prefix

After reading $t$ bits of $x$, the site of each original row
is affine in $\lfloor x/2^t\rfloor$ with slope $3^{J_t}$.
Indeed each new parity uses one bit through an odd slope.
For a further block of $m$ bits this gives a bijection between
the $m$ bits and the parity word of each fixed translate.
The constants in the affine forms are bounded by $2^{O(t+1)}$
by iterating the shortcut. The intercept in $E$ cancels
the unread variable, making $E$ a prefix decision.

Here and below a prefix of $l=o(B)$ bits, possibly of
variable length, means a fixed cylinder given by those bits.
The remaining quotient is uniform in an interval of length
$2^{B-l}+O(1)$. Any next $b$ bits with $l+b\le r$ are
therefore fair up to $O(2^{r-B})$ in total variation.
This applies to every test of those bits together, even
when it selects from an exponentially large list.

Consider two sites after such a prefix, of the form
$3^{j_i}\lfloor x/2^l\rfloor+c_i$, with tags $j_i$ up to a
common additive constant, $0\le j_i=o(B)$ and
$\log(2+|c_i|)=o(B)$. Order by tag, put $g=j_2-j_1$ and
$I=c_2-3^g c_1$. Let $\psi(g,I)$ be the limiting mean absolute
gap on fair bits for $y,3^g y+I$ with tags $0,g$. For distinct
states, by
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, Section 1]]
and the first departure at a tie,
$$
 \psi\ge\max(1,g),\qquad
 0\le\psi-g\ll\sqrt{\log(2+|I|/(1+3^g))}.                       \tag{6}
$$
For identical records put $\psi=0$. For $g=o(\sqrt B)$,
the conditional mismatch probability for the two rows satisfies
$$
                 s\Pr(\text{mismatch}\mid\text{prefix})
                    =(c+o(1))\psi(g,I).                       \tag{7}
$$
For $c>0$ and arbitrary $g$ in the prefix range,
the right side still gives an upper bound.

Indeed for $A$ apply the fair part of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
through $r-l\sim r$. For $P,F$ the smaller-tag site ranges
through a single class modulo $3^{j_1}$ on an octave of log
height $B-l+\theta j_1=B+o(B)$, up to endpoint error
$2^{-B+o(B)}$ by the bound on $c_1$. L14401 applies to the
two initial intervals defining this octave. Subtract their
counts. The leading error-function arguments differ by a
relative $o(1)$, and the class populations have ratio tending
to two. For $F$, membership in the basin is invariant.
Independent labels on permanent failure multiply the leading
probability by $2p(1-p)+o(1)$. For $g=O(\sqrt B)$ the arguments
of the error functions are thus $(1+o(1))\psi/s$. Linearization
at zero gives (7) in the small range, and the tangent upper
bound works throughout this bounded-ratio range. If $g>C\sqrt B$
with a sufficiently large fixed $C$ depending on $c>0$, the
probability bound one suffices. These estimates are uniform
by the sequence quantifiers of L14401. The prefix also fixes
any independent random choices already used, without changing
the conditional law of the unread quotient.

For the original pair (7) gives $s\Pr(M)\to cL$. On fair
bits the absolute gap has drift one at moves from a tie
and zero otherwise. Its limiting mean $L$ is the expected
number of such moves, positive by the first step and finite
by (6). Stop at record agreement or gap $d$. The stop is
finite almost surely by
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
Summing the drift first with a bounded deadline, then using
bounded convergence of the stopped gap, gives $d$ times the
hit probability equal to the expected number of departures
from zero before stopping. As $d$ increases these counts
increase to the full count. Missing the deadline $H$ while
still live costs $O(1/\sqrt H)=o(1/d)$ by L14135. At every
date with ordered gap $g$ and intercept $I$, the quantity
$\sqrt{|I|/(1+3^g)}$ has bounded mean by the contraction
in (4) of the proof of L15406. Hence the intercept rejection
costs $O(H/d^6)=o(1/d)$. Since $H=o(B)$ we obtain $d\Pr(E)\to L$
also for integer inputs.

On each retained prefix, (6) gives $\psi=d+O(\sqrt{\log d})$.
By (7), $s\Pr(M\cap E)\to cL$ as well. This proves (1).
There is no early loss of the visiting test since both rows
remain at least $X2^{-H}$ before stopping.

## 2. One change across all shifted records

Fix a kept prefix and $b>\max(b_-,b_+)$, $b>0$. Include
both windows of integer shifts of magnitude at most $2^{bd}$
and the extra sites $3^i Z$ with counts $a+i$, $0\le i\le d$.
All sites are positive for large $X$. Read a further
$l=\lceil C_b d\rceil$ low bits, with $C_b$ sufficiently
large. For this block we may use $Z$ as the common fair
variable because its slope is odd.

Relative to $a$ these are affine rows $3^i Z+c_i$ with
$0\le i\le d$ and $|c_i|\le2^{O_b(d)}$. Replacing $Z$ by
$Z-h$ as base for a common integer $h\ge\max_i|c_i|$
of the same size makes the constants nonnegative. It preserves
uniform low bits. Identify duplicate rows. The hypotheses of
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|L15456, first moments independent of list size]]
hold with $k=O_b(d)$ large enough to bound the exponents,
the log family size, and half the log of each positive constant.
Its limiting mean range is $O_b(d)$ by the first bound on
the card. Sort the distinct records after $l$ bits by count,
breaking ties by index. If successive count gaps are $g_e$
and their conditional pair distances are $\psi_e$, equation
(3) of that proof gives
$$
              \mathbb E\sum_e(\psi_e-g_e)=O_b(\sqrt d).         \tag{8}
$$
This uses only the fair moment estimate at $l\ge Ck$.
All gaps sum to the range $D\le d+l$. Equations (6) and
the word formula give deterministic bounds $2^{O_b(d)}$ on
the summed errors, so the fair replacement is harmless.

Apply (7) to the adjacent pairs and to the two extremes.
In the remaining quotient the slopes have exponents equal
to the updated counts including $a$, and all constants have
$o(B)$ bits. The distance for the extremes is at least $D$.
Thus the expected number of changes of class in this order,
minus the probability that the extremes differ, is $o(d/s)$.
The difference of the corresponding random variables is
nonnegative and at least one at two or more changes. On a
center mismatch there must be a change. Furthermore any
event of probability $o(1)$ in the $l$ bits costs $o(d/s)$
in conjunction with **any** change. Indeed the conditional
upper sum has numerator bounded by a constant times
$D+\sum_e(\psi_e-g_e)$, so (8) applies even there.

For $c>0$ the center mismatch probability on the prefix is
$(c+o(1))d/s$. Conditional on it there is therefore exactly
one change with probability tending to one. On $F$ when
$0<p<1$ the conclusion for $P$ also applies since $F\subseteq P$
and the probabilities on the prefix are comparable. The two
resulting record classes then have different visiting values,
so the two tests agree throughout the displayed family.

## 3. Extrema in the two windows

Use scaled coordinates $(j-a-l/2)/d$ for the updated count
$j$. The centers have coordinates tending in probability to
$0,1$ and all intermediate sites have coordinates $i/d+o(1)$
simultaneously by marginal binomial tails and a union bound.

For shifts of magnitude below $2^{wd}$ about either center,
$0<w\le b$, the minimum and maximum relative to its initial
coordinate converge in probability to
$$
                         -w/2,\qquad z_*w.                    \tag{9}
$$
The same holds using nonnegative shifts only. We detail which
portions of [[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/windows|the window proof of L15498]]
are used here. They concern just initial fair bits, before
any comparison of integer labels. Enclose the window in a
block and take a subblock in the nonnegative half, each
of length $2^D$ with $D=wd+O(1)$. Each left endpoint is
individually fair modulo $2^l$.

In Section 2 of that proof use level one. Stop each row when
$h-\theta J_h$ first reaches $D$. The binomial tail over
all $2^D$ rows puts the stops before $l$ with probability
tending to one, choosing $C_b$ large. At a stop of count
$j$ and date $h$, $D\le h-\theta j<D+1$. The expected
number with $q=j/h$ is at most
$2^{D-h(1-H_2(q))}$ for this $(h,j)$. Hence no $q$ above
$q_*+\epsilon$ occurs with high probability, by summing
over the $O(l^2)$ choices. Here $H_2(q)-\theta q$ decreases
strictly from positive to negative on $[1/2,1/\theta]$.
The centered count at a stop is
$(D+O(1))(q-1/2)/(1-\theta q)$.

For each $(h,j)$ the sites at that stop lie within $1+h/2$
of $3^j2^{-h}$ times the block's left endpoint. Indeed the
terminal slope contracts the initial displacement to at most
one, and after each additive correction the remaining slope
is at most one by the first crossing. Conditional on the low
$h$ bits, each integer candidate in this interval has an odd
slope in the unread quotient. A binomial tail over $O(l^3)$
candidates shows every centered count changes by $o(d)$
through the remaining dates with high probability. Taking
$\epsilon\downarrow0$ gives both outer bounds.

The next multiple of $2^D$ at or above the subblock's start
gives $D$ even departures followed by fair bits. For the
other extreme use Section 3 of the cited window proof.
For each fixed rational $1/2<q<q_*$ it supplies, with probability
tending to one, a row with count $qh$ at a deterministic date
$h=(D-\sqrt D)/(1-\theta q)+O_q(1)$, selected by the first
$h$ bits. The hypothesis for its repeated blocks holds since
$H_2(q)>\theta q$. Only the selection through that date is
needed. Choose $C_b>1+b/(1-\theta q_*)$ as well. Continuing
this row by marginally fair bits and taking $q\uparrow q_*$
proves (9). The two window steps and (8) use no arithmetic
comparison at large times. Section 2 transfers all these
high-probability statements to the sample conditioned on a
center mismatch.

## 4. Location of the change

Condition on a center mismatch. With probability tending
to one the unique change lies between the centers. Denote
the coordinate immediately before the change by $V$, using
zero on exceptional cases. The intermediate sites make the
largest spacing between the centers $o_{\Pr}(1)$. For any
fixed $0<w<1$ the site $3^{\lfloor wd\rfloor}Z$ has mismatch
probability against $Z$ equal to $(c+o(1))wd/s$ on the kept
prefix by (7) before reading the block. Except on probability
$o(d/s)$ this mismatch also implies center mismatch, since
the site lies between them and there is only one change.
Here the error estimate on **any** change in Section 2 is
essential. The conditional probability that this site is on
the upper side tends to $w$. Its coordinate tends to $w$,
so applying the result at $w\pm\epsilon$ gives
$V\Rightarrow U$. All prefix estimates are uniform, so
(1) permits averaging over the stop.

Now the lower window must pass the cut to meet the upper
center, and the upper window must reach back across the
cut to meet the lower one. By (9) both fail with limiting
probability $\Pr(z_* b_-<U<1-b_+/2)$. Ties and the extra
one inside the logarithm have no effect by perturbing the
fixed radii and using the absence of atoms. The same reasoning
on either window alone gives both marginal tails. These
joint and marginal tails give (2). With only two classes,
failure of both individual searches is equivalent to failure
of the pair search, proving (3). On $F$ the classes for
$P$ and $F$ coincide on every fixed pair of windows with
high conditional probability, giving the joint assertion.

For a single choice divide both exponents by
$\max(1,z_* b_-+b_+/2)$. Using just the block, choose a
maximal count in the smaller lower window and a minimal one
in the smaller upper window. Their limiting positions are
ordered and separated by $(1-z_* b_- - b_+/2)_+$. They
differ only for a cut between them up to vanishing probability.

For (4) use
[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413, Section 2]]
at exponent and time parameter one. In first mean with
error $o(1/\sqrt N)$ the absolute length contrast divided
by $N$ equals $\mathbf1_P\gamma|a_C-a_D|$ for the actual
component slopes. The slope is one on the basin of one and
in $[0,\log(10/9)/(2\gamma)]$ elsewhere. The threshold $1/10$
lies strictly between $\log(10/9)/2$ and
$\gamma-\log(10/9)/2$ by raising to the tenth power in
$(10/9)^5<2$ and $(6/5)^5>2$. Since $F\subseteq P$, the
positive separation proves (4).

## 5. The block information bound

Fix a retained prefix and use fair $W$. For each row and
any shift from the progression, the first $m-u$ parities are
unchanged. The conditional entropy of the shifted parity word
given its shift $K$ is $m-I(W;K)$ by the bijection in Section 1.
Thus its last $u$ bits have entropy at least $u-h$ under budget
$h$. If $S$ is their population, subadditivity and concavity
bound this entropy by $uH_2(\mathbb E S/u)$. Fold the word
by complementing it when $S>u/2$. The lost flag costs at most
one bit, and the new population is $u/2-|S-u/2|$. It follows
that
$$
              \mathbb E|S-u/2|\le C_u^{-1}(h)+O(\sqrt u).
$$
Indeed $C_u''\ge4/(u\ln2)$ on the interior, so increasing
the budget by one, capped at $u$, moves the inverse by
$O(\sqrt u)$.

Compare each shifted row with its unshifted copy after
reading $W$. The expected absolute tag gap is at most
$v_\pm+O(\sqrt u)$ by this estimate and the fair binomial
bound. For any pair from these four records, the new
intercept has log size $O(d+m)$, since the common $Z$
term cancels after multiplication by the power of three
given by the tag gap. Explicitly, starting with relative
tag $j=0,d$ each site after $m$ dates is
$3^{j+J_m}2^{-m} Z+w$, where $|w|\le2^{O(d+m)}$ by the
word formula. Thus (6) costs at most $O(\sqrt{d+m})=o(d)$
beyond the tag gap. The $m$ bits have exponentially small
sampling error, and all compared gaps are at most $d+m$.

When $c>0$ and $v_-+v_+\le d$, removing an original mismatch
requires changing at least one row's class. Sum the two
upper bounds from (7), use $d\Pr(E)\to L$ and (1), and
obtain the lower bound in (5) even for the intersection.
Otherwise nonnegativity suffices.

To attain it take $0\le s_\pm\le v_\pm$ with
$s_-+s_+=\min(d,v_-+v_+)$. For the lower and upper rows
respectively prescribe independent parity suffixes of length
$u$ with bit means $1/2+s_-/u$ and $1/2-s_+/u$. For every
$W$ the prescribed suffix determines a unique shift, since
the coset gives precisely the words with the original
initial $m-u$ parities. The shift marginal is uniform.
Indeed conditional on the first $m-u$ bits of $W$, the
original residue is uniform on the coset by its odd slope,
and the desired residue is independent of it. The information
equals $C_u(s_\pm)$ by the entropy of the prescribed suffix.
The two final adjusted counts have expectations, relative
to $a$, of $m/2+s_-$ and $m/2+d-s_+$, with mean absolute
deviations $O(\sqrt m)$ by the binomial variances. Hence
the mean absolute gap is at most
$(d-v_- -v_+)_++O(\sqrt m)$. Use (7) and (1) to get
the upper bound for $\Pr(M')$. For $c=0$ take zero shifts
and use (1). This proves (5).

## 6. The later flag

Use only $A$ and the upper shift. Work on a kept prefix
with fair remaining bits and set $q=\Pr(A)$, $q_w=\Pr(A\mid W=w)$.
By (7), $q\asymp Q=d/\sqrt B$. Let $\lambda$ be uniform on
the progression and $P_w$ the conditional law of the upper
shift from Section 5 with $s_+=d$. Each $P_w$ has relative
entropy $C_u(d)$ in bits against $\lambda$.

On $A$ use $P_W$. On $A^c$ draw independently with law
$$
          \lambda_0=\frac{\lambda-\mathbb E[\mathbf1_A P_W]}{1-q}.
$$
The numerator equals $\mathbb E[\mathbf1_{A^c}P_W]$, proving
nonnegativity. The marginal is $\lambda$ and the information
is bounded by
$$
 qC_u(d)+(1-q)\log(1/(1-q))=O(Qd^2/u)
$$
since $\lambda_0\le\lambda/(1-q)$ and $C_u(d)\asymp d^2/u$
on $0<d\le u/2$ by continuity of the ratio after scaling by
$u$ and Taylor expansion at zero. Here $u=o(d^2)$.
On $A$ bound failure by the prescription run without seeing
the flag on the whole prefix. Section 5 gives
$O(\sqrt{d+m}/\sqrt B)$ by L14135. On $A^c$ the unshifted
upper site already agrees with the lower one at $r$.
Run an independent uniform shift on the whole prefix and
compare the upper row to itself, multiplying the bound by
$1/(1-q)$. Section 5 with zero information gives the same
order. Multiplying by $\Pr(E)=O(1/d)$ gives $o(1/\sqrt r)$.
These tests are decided by the first $r$ bits and the
external coins, so transfer to the octave costs $O(2^{r-B})$.

For the converse let $h=o(Qd^2/u)$ be the uniform budget.
Write $g_w$ for the absolute unshifted gap after $W=w$.
Marginal binomial counts and L14135 give
$$
 \mathbb E(g_W-d)^2\ll m,\quad
 q_w\ll (g_w+\sqrt{d+m})/\sqrt B,\quad
 q_w\gg Q\quad\text{when }g_w\ge d/2 .
$$
Indeed $r-t-m\asymp B$ dates remain. It follows that
$\mathbb E q_W^2\ll Q^2$, $\Pr(q_W>1/2)\ll Q^2$, and
$\Pr(A,g_W<d/2)\ll Qm/d^2=o(Q)$.

Under either flag value $e$ of probability $p_e$, the law
of $W$ has density relative to uniform equal to $q_w/q$
or $(1-q_w)/(1-q)$. Both have bounded second moment, so
the entropy is at least $m-O(1)$ by Jensen applied to the
log density under this law. The chain rule gives
$I(W;K_+\mid\mathbf1_A=e)\le h/p_e$. Repeat the suffix
argument of Section 5 on both upper copies with this extra
entropy loss. For their absolute gap $G$ after $W$ it gives
$$
                  \mathbb E(G\mid\mathbf1_A=e)
                    \ll\sqrt{u(1+h/p_e)}=o(d),
$$
using $C_u(v)\gg v^2/u$ and $p_e\gg Q$.

For fixed $w,k$ the probability of unequal upper records at
$r$, without conditioning on the flag, is at most
$O((G+\sqrt{d+m})/\sqrt B)$ by L14135. Given $w,e$ the
choice of $k$ is independent of all further input bits.
Conditioning the last bound on the flag therefore costs at
most division by $q_w$ on $A$ or $1-q_w$ on $A^c$.
Discard the two exceptional events above of total probability
$o(Q)$. On the remaining histories these denominators are
at least a constant times $Q$ and $1/2$, respectively.
Averaging the conditional estimate with weights $q,1-q$
now costs $o(d/\sqrt B)=o(Q)$ within the prefix. Multiply
by $\Pr(E)$ and transfer the low bits as before. This proves
the converse.
