---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/simulation
desc: |
  Compute the partition weights by finite fair blocks and
  independent continuations. A single fair deadline suffices
  if the logarithmic separation from full scale dominates
  the square root of the log height.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/simulation

***

For [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]] put $b=\log_2X$,
$c_i=h_i/X$, $d_i=0$. The following experiments concern
the weights of the partition. They require no input about
masses of labels. Use the count block law defined in
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|the proof]], with $\theta=\log_2 3$,
$\gamma=1-\theta/2$.

## A finite experiment for arbitrary shifts

Fix a large $W$ with $b>1.02W$. Sort the $c_i$ and cut
at every successive gap at least $2^{-3W}$, obtaining
a partition $\mathcal B$. It restricts **only the pairs
that can be reported as meeting**. Start one count
experiment with all the rows.

1. At height $w>1.02W$ with first exponent zero choose
   the even length in $[.04w,.06w]$ by (6) of the
   [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer|transfer argument]] for a single
   list, at the current parameters. Take one fresh block.
   If any count deviates from half its length by more
   than $\sqrt w(\ln w)^{.03}$, return singletons for
   this branch. Otherwise update and reanchor at the
   first row to obtain height $w'$ and exponents $d_i'$.
2. If $\sum_{i>1}|d_i'|>\sqrt{w'}(\ln w')^{.03}$, cut
   in exponent order at every consecutive gap greater
   than $\sqrt{w'}(\ln w')^{.03}/(2k^2)$. Reanchor at
   the first row of each child and continue independently
   across children. Report no meeting between children.
   Without a cut just continue. Original $c_i$ are kept
   throughout.
3. At $w\le1.02W$ run the deterministic terminal schedule
   in [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/means|the fixed-rank argument]] with
   $b$ there replaced by $w$ and $R=w/(\ln w)^{.001}$.
   Use a fixed choice of comparable even blocks there.
   Report equality of final exponents within each
   intersection of the branch with a block of
   $\mathcal B$. Take the union of all returned partitions.

Call the output law $\nu_{X,W}$. Then, writing
$\mathcal P_X$ for the integer partition,
$$
 \lim_{W\to\infty}\limsup_{X\to\infty}
 \sup_{0\le h_i\le BX}
 \|\nu_{X,W}-\mathcal L(\mathcal P_X)\|_{\rm TV}=0.        \tag{1}
$$
For $\max h_i-\min h_i=o(X)$ put
$$
 H=\log_2\frac{X}{1+\max h_i-\min h_i},\qquad W_X=H/4.
$$
Then the same variation distance with $W=W_X$ tends to
zero, uniformly along such sequences. In this version
$\mathcal B$ has one block.

Indeed for fixed $W$ the cost of forbidding meetings
between blocks of $\mathcal B$ is $o(1)$ by macroscopic
exclusion in the main proof. Keep the joint partition
within the blocks throughout the transfers. For $W_X$
the diameter in the $c_i$ is below $2^{-4W_X}$, so this
first step costs nothing.

Each split makes at least two children. The sum of their
distances from their own anchors, even combined, is at
most half the triggering threshold, before a relative
$o(1)$ change due to reanchoring. Thus each starts in the
range for the one-list descent. The retained exponents at
a split are $O_k(\sqrt w(\ln w)^{.03})$. Gaps across
children divided by $\sqrt w$ diverge uniformly as $W$
increases. The factorization in the main proof therefore
permits independent continuations at a cost $o_W(1)$ per
split in total variation, before any restriction by
$\mathcal B$. There are at most $k-1$ splits. The one-list
descent sums the regular errors and discards up to each
split or the terminal band, at cost $o_W(1)$ per branch,
including the last step. This uses the indicated tighter
count cutoff to bound the terminal value of the potential.
Product laws lose at most the sum of their marginal errors.
Thus the costs can be added over at most $2k-1$ branches
including ancestors, weighted by their probabilities of
being reached.

Terminal heights lie in $[W,1.02W]$ since the step
factor including reanchoring is
$1-\gamma n/w+O_k(w^{-.49})$. The terminal descent costs
$o_W(1)$ by the ordinary transfer. Within each block of
$\mathcal B$ the shift difference is at most $k2^{-3W}$,
below $2^{-2w}$. By (3) of the fixed-rank argument each
such pair ends at equal exponents or at a gap exceeding
$M_W\sqrt R$ for a common $M_W\to\infty$ chosen slowly,
up to vanishing probability. In the latter case the real
meeting probability tends to zero by the main proof,
since the terminal exponents are $O(w^{.6})=o(R^{.61})$
except on negligible tails. In the former case the fresh
floors agree apart from an exponentially small error by
the bounded density of the fractional part on the full
interval. This proves (1) and its version with $W_X$.

Only finite words and fractional parts are used.
At a boundary the term $2^w3^{d_i}c_i$ is
$2^{-t}3^{C_i(t)}h_i$ for total elapsed steps $t$ and
cumulative traversed odd count $C_i(t)$ on that branch.
Thus the fractional draw selects among finitely many
floor patterns with rational endpoints.

## One fair word

If $H/\sqrt b\to\infty$ let $M=\lfloor b/\gamma\rfloor$
and take $u$ uniform modulo $2^M$. Partition the rows by
equality of
$$
             (T^M(u+h_i),J_M(u+h_i)).
$$
Changing the lift of $u$ does not change this partition,
since at equal counts it adds the same site increment.
Its law differs from $\mathcal L(\mathcal P_X)$ by
$o(1)$ in total variation. This permits the same leading
cell and block-label approximation as in the statement.

Compare both laws using the preceding tree for $W=H/4$.
For a branch at height $w$ let $N=M-t$ be the remaining
deadline. The fair test starts with the block law at its
current parameters and runs for $N$ steps without an
intervening reset. At the root this is exactly the
single-word law since $2^b c_i=h_i$ is integral. With
anchor $a$,
$$
 w=b-t+\theta C_a(t),\qquad d_i=C_i(t)-C_a(t),\qquad
 \gamma N-w=\gamma M-b-\theta(C_a(t)-t/2).
$$
Every row follows a single branch with fair bits along
it, extended independently after termination. The total
regular time is $O(b)$ by geometric decrease. Prune when
any centered count exceeds $T_0=\sqrt{H\sqrt b}$ in
modulus. The loss is $O_k(b/T_0^2)=o(1)$ by the maximal
inequality. Thus the spread and $|\gamma N-w|$ are
$O(T_0)=o(H)$, including before a division. In particular
$N\sim w/\gamma$ while $w\ge W$.

## Resetting the fair rows

At a regular step condition on the initial fractional
part and $l$ exposed bits for that step. Let $y_i$ be
the real expressions before flooring using an integral
lift, $J_i$ the counts through $l$ and
$x_i^*=T^l\lfloor y_i\rfloor$. Then
$$
 x_i^*=3^{J_i}2^{-l}y_i+R_i,\qquad
 R_i=U_i(l)-3^{J_i}2^{-l}\{y_i\}.
$$
The corrections are determined by the conditioned data.
Except with probability $O_k(w^{-3})$ all satisfy
$|R_i|\le w^4$ by the means $l/4$ and one of the two
bounds on the right. Write $p_i'$ and $w'$ for the
updated exponents and height. For $a$ attaining the
minimum exponent put $A_i=3^{p_i'-p_a'}$. Then
$$
 x_i^*= A_i x_a^*+2^{w'}3^{p_i'}(c_i-c_a)+R_i-A_iR_a.
$$
The unread site $x_a^*$ has odd slope in the unread bits.
Use the same site to form
$$
 A_i x_a^*+\lfloor A_i\phi'+2^{w'}3^{p_i'}(c_i-c_a)\rfloor
$$
with one fresh common uniform fractional part. This is the
fresh block law after translating the anchor. Each row
has been displaced by a fixed integer, conditional on the
data and new fractional part, of absolute value at most
$1+A_i+|R_i|+A_i|R_a|$. Its log size after adding two
is $O_k(w^{.51})$. Over $N-l\gg w$ further fair bits
the pair bound at gap zero makes the probability of any
changed final site or count $O_k(w^{-.245})$, summed
over the rows. Thus the full partition law transfers
with errors summable over the geometric bands and
boundedly many branches.

At a split use [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/deadline|separation]]
for a single word with $K=\min(w,H)$ at the updated height before
child reanchoring. Its size condition follows from
$K\ge H/4$ and the pruning bound. The shift diameter is
at most $2^{-H}$. Thus the fair test too can be continued
independently on the children. Each child's marginal is
its own test by the sublist property. These are $o(1)$
costs at the bounded number of splits.

For this comparison use the same terminal schedule on
both sides with
$$
 R=\max\!\left(\frac{w}{(\ln w)^{.001}},
                  \sqrt{w(1+|\gamma N-w|)}\right).
$$
It satisfies $R=o(w)$ and leaves $N-n\sim R/\gamma$
steps after the terminal descent of length $n$. The real
side transfers as before. The fair side uses the reset
above on every terminal block, at cost
$O_k(\sqrt{w^{.6}/R}+w^{-3})$ per block since exponents
remain $O(w^{.6})$ off negligible tails. The sum tends
to zero. Again exponents end equal or separated by much
more than $\sqrt R$ apart from vanishing probability.
Equal exponents give identical fresh sites except at
exponentially small cost by the shift bound. For the
large gaps, the fair probability of reaching zero over
the remaining $O(R)$ dates is negligible by the maximal
inequality. Thus the same exponent partition suffices
for both terminal tests. This proves the one-word claim.
