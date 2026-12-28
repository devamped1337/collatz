---
name: theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/_proof
desc: |
  Group frequencies by the first nonzero digit. Refresh
  the real input at a sequence of heights while following
  a single fair word. Preserve all early fair agreements
  together and bound extra agreements pair by pair.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/_index|L15791]].
Write $\theta=\log_2 3$ and use binary logs throughout.
The crucial comparison is at an earlier date $r<H$. We
couple all the integer rows to a continuation of the same
fair prefix. We only have to preserve the pairs already
together on this prefix. Marginal probabilities then bound
the chance of any further change of the partition.

## 1. Common bits

For a path from $y$ let
$$
 T^n y=3^{J_n(y)}2^{-n}y+U_n(y).
$$
Its word of parities up to date $n$ is determined by the
first $n$ low bits. The count and $U_n$ depend only on that
word. Indeed changing $y$ by $2^n v$ adds $3^{J_n(y)}v$
at the last date and preserves all the parities read.
These identities hold also with odd denominators, reducing
modulo powers of two by inversion. Each parity word has
one input class since each new bit enters with odd slope.
On fair bits the count is binomial with parameter $1/2$.
Also $\mathbb E U_n=n/4$, by the recurrence which halves
the offset on an even step and multiplies it by $3/2$
then adds $1/2$ on an odd one.

For $m$ fresh bits compare $v,3^d v+A$ with respective
initial counts $0,d$, $d\ge0$ integral. Write
$A=u/3^b$ with $u$ integral and $b\ge0$ integral.
If $v$ has uniform low $m$ bits, failure of agreement of
sites and adjusted counts by $m$ has probability
$$
 \ll\frac{1+d+\sqrt b+
          \sqrt{\log(2+|A|/(1+3^d))}}{\sqrt m}.               \tag{2}
$$
This is `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
We may use any lift of $v$ with the exact intercept,
since the count adjustment ensures equal changes at
a meeting. This also covers a rational lower site. Lift
its residue to an integer and change the other site by
the corresponding multiple of $3^d$. For integral $A$
we also use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
When the logarithm in (2) is $o(m)$ and $d/\sqrt m\to a$
finite, failure probability tends to $\operatorname{erf}(a)$.
Identical rows agree surely.

## 2. Low frequencies with a variable margin

Take $n$ even, $G\to\infty$, $G\le n^{1/4}$ and $B=n/G^{1/5}$.
Take integers $0\le e_i\le n/G$ and arbitrary integers $I_i$.
Let $A(v)$ be a function of all $\ell$ counts
$J_n(3^{e_i}v+I_i)$, with $|A(v)|\le1$. Use normalized
Fourier coefficients on the integers modulo $2^n$ and centered
frequencies. For every fixed $a>0$,
$$
 \sum_{0<|r|/2^n\le 2^{-\gamma n-B}}
                     |\widehat A(r)|^2\ll_{a,\ell} G^{-a}.     \tag{3}
$$
We adapt the argument for `prop_low_frequency_mass` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`.
A separate estimate for each of $n$ possible digit positions
would lose too much when $G$ grows slowly.

Reduce $(4/3)^p r$ to the centered residue modulo $2^n$ and
divide by $2^n$ to get $q_p$. The digits $c_p=4q_p-3q_{p+1}$
are integers of absolute value at most three. A first nonzero
digit $c_j$ exists since $q_0\ne0$ and $q_{n/2}=0$. We have
$$
 2^{-(n-2j)}\le |q_j|=(4/3)^j |q_0|\le 2^{-B}.
$$
Thus $n-2j\ge B$. Take all powers of $10^6$ in
$[n/G^{.7},n/G^{.3}]$, in increasing order $L_1,\ldots,L_m$.
There are $.4\log_{10^6}G+O(1)$ of them. Divide the possible
$j$ into consecutive groups of length $\lfloor L_1/10^6\rfloor$,
shortening the last one. There are $O(G^{.7})$ groups.

Fix a group with left endpoint $b$. For each $L=L_i$,
$4^L|q_j|\le3^L$ for large $G$, so
$$
 \left|\sum_{p=0}^{L-1}4^{L-1-p}3^p c_{j+p}\right|
 =|4^Lq_j-3^L q_{j+L}|\le2\cdot3^L.
$$
Fix an integer $P\ge10^5$. By `lem_occupied_cells` of
the same paper, for all sufficiently large $L$ the
consecutive cells of length $\lceil L/P\rceil$ from
$j+\lceil L/10000\rceil$ through $j+L-1$ include
$\gg P$ cells with a nonzero digit, shortening the last
cell as needed. The constant is absolute. This is the
step using the finite-place Subspace Theorem, with $P$
fixed before taking the limit.

Use common cells of the same length over
$[b+\lfloor L/20000\rfloor,b+2L]$ instead. This contains
the previous interval for every $j$ in the group, and
one new cell meets at most three old cells. Hence a
positive absolute fraction remain occupied. The cells
and one extra position are before $n/2$ since $L_m=o(B)$.

At each scale independently draw a common cell $[p_i,t_i]$
uniformly from all cells and form the translation
$$
 V_i=\sum_{p=p_i}^{t_i+1}\xi_{ip}(4/3)^p
$$
with fresh fair bits. An occupied digit forces one of
$|q_p|,|q_{p+1}|$ to be at least $1/7$. Its corresponding
bit bounds the absolute mean character by $\cos(\pi/7)$.
Thus the expected squared difference of the character
from one is at least an absolute $c>0$ at every scale.
With $\nabla_v A(y)=A(y+v)-A(y)$, Parseval bounds the
group's energy by
$$
        c^{-m}\mathbb E\|\nabla_{V_1}\cdots\nabla_{V_m} A\|_2^2.
$$

Fix the translations. In the comparison at scale $i$
add $V_i$ to a translate by any subset of earlier
translations. At time $2p_i$ the parity prefixes agree
within each row. Writing $h$ for that row's prefix count,
its displacement at this time is
$$
 3^{e+h-p_i}\sum_{d=0}^{t_i+1-p_i}\xi_{i,p_i+d}(4/3)^d,
$$
where $e$ is its original exponent. The unread input has
odd slope in the remaining bits. Compare up to $2p_{i+1}$,
or $n$ at the last scale. These lengths are at least
$8L_i$ by the spacing of the scales and $L_m=o(B)$.
If $|h-p_i|\le n/G^{.8}$ then both the denominator exponent
and the log of two plus the absolute numerator are
$O(n/G+n/G^{.8}+L_i/P)=O(L_i/P)$, with absolute constants
once $G$ is large at fixed $P$. Hence (2) bounds conditional
failure in any of the rows by $C\ell/\sqrt P$.

Success in all rows cancels this difference even after
adding later shifts. Such shifts vanish modulo two to
the power of the comparison date, and add equal amounts
at that date by equal counts. A nonzero mixed difference
therefore requires a branch of successive failures, by
expanding each difference into its two children. There
are at most $2^m$ branches. On each fixed branch all prefix
counts are marginally binomial. Their exceptional probability
is $O_\ell(m\exp(-c' n/G^{1.6}))$ by the binomial tail.
On the remaining event multiply the conditional bounds,
testing each prefix only at the start of its comparison.
The square of the mixed difference is at most $4^m$.
Summing over groups gives at most
$$
 O_\ell(G^{.7}) C_1^m
 \left((C\ell/\sqrt P)^m+m\exp(-c'n/G^{1.6})\right).
$$
Since $n\ge G^4$, choosing $P$ sufficiently large in
terms of $a,\ell$ proves (3).

## 3. One block followed by a delay

Let $z$ be uniform on $I$, $0\le b_i\le C$, and take
$$
 y_i=2^w3^{e_i}(z+b_i),\qquad \min_i e_i=0 .
$$
Let $.03w\le n\le .1w$ be even, with $G,e_i$ as in §2,
and put $m=\lfloor w/4\rfloor$. Choose an anchor $a$
with $e_a=0$. The ideal block draws one uniform $v$
modulo $2^n$ and one independent uniform fraction $\phi$
in $[0,1)$. Read counts $C_i$ over $n$ steps from
$$
       3^{e_i}v+\lfloor 3^{e_i}(\phi+2^w(b_i-b_a))\rfloor .
                                                               \tag{4}
$$
For each row compare the two procedures below, retaining
the vector of all final sites and counts.

* Start at $\lfloor y_i\rfloor$ and run $n+m$ steps.
* Draw the ideal block. With one independent fresh $z'$
  uniform on $I$, start at
  $\lfloor3^{C_i}2^{-n} y_i(z')\rfloor$ with count $C_i$
  and run $m$ steps.

The joint distance in total variation is $O(G^{-.05})$.
We may add fixed starting counts to both sides. The comparison
does not expose the initial block counts as extra outputs.

**Rounding.** With $v=\lfloor2^w(z+b_a)\rfloor$ and
$\phi$ the corresponding fraction, (4) gives exactly
$\lfloor y_i\rfloor$. The fraction and low $n+m$ bits of
$v$ differ from independent uniform data by $O(2^{n+m-w})$,
by counting complete periods. Discard the event that some
$|C_i-n/2|>G^{.05}\sqrt n$, of probability
$O_\ell(\exp(-cG^{.1}))+O(2^{n-w})$ for some $c>0$.
Round each count deterministically to the nearest point
on a fixed mesh of spacing $\lceil\sqrt n G^{-.05}\rceil$
in $[0,n]$, including both ends. Denote the rounded counts
by $r_i$. There are $O_\ell(G^{.1\ell})$ retained tuples.

Replace the sites after $n$ steps in the first procedure
by $\lfloor3^{r_i}2^{-n}y_i\rfloor$ with counts $r_i$.
Condition on $\phi$ and the low $n$ bits of $v$.
The two sites in one row are affine in the unread quotient
with slopes $3^{e_i+C_i}$ and $3^{e_i+r_i}$. Express the
larger slope site as $3^d$ times the other plus $A$,
where $d=|C_i-r_i|$. Cancellation of $y_i$ gives
$$
     |A|/(1+3^d)\le 1+U_n(\lfloor y_i\rfloor)+3^{C_i}2^{-n}.
$$
The last two terms have fair means $n/4$ and one.
The smaller slope is odd and the count offsets differ by
$d$ in the correct order. By (2) and Jensen's inequality,
this costs $O((1+\sqrt n G^{-.05}+\sqrt{\log n})/\sqrt m)$
plus the negligible period error.

**Smoothing.** Keep the rounded counts fixed. In the rounded
future alone translate $v$ by a uniform integer in
$[0,M)$, $M=\lceil2^{\gamma n+2B}\rceil$. Given the same
low data and the translation, the two future starts have
equal odd slope in the remaining quotient. Their displacement
is at most
$$
           1+M 3^{e_i+r_i}2^{-n}\le 2^{O(B)}
$$
on the retained event. Thus the price by (2) is
$O(\sqrt{B/m})=O(G^{-.1})$. This price is paid before
any summation over rounded tuples.

Change variables to the translated $v$. The endpoint cost
is $O(M2^{-w})$. At fixed $\phi$ the dependence on the old
word is now through the backward moving average of each
retained tuple indicator on the group modulo $2^n$.
Its mean square deviation from its mean is bounded by
$O_{a,\ell}(G^{-a}+2^{-2B})$. Indeed use (3) at low
frequencies. At the others the geometric average has
modulus at most $2^{-B}$ and Parseval applies.
The same first norm bound after taking square roots holds
on the actual integer range up to $O(2^{n-w})$ by complete
periods. Choose $a>2+.2\ell$ and sum over the tuples.
This replaces the old word by an independent uniform
word, still sharing the fraction.

Resample the fraction for the future too. At each retained
tuple, changing it moves the real input to each final floor
by at most $3^{e_i+r_i}2^{-n}=2^{-\gamma n+o(n)}$.
For a fixed tuple this affine function of $v$ crosses an
integer in at most $O(1+2^w 3^{e_i+r_i}2^{-n})$ unit cells.
The total error remains exponentially small after summing
over tuples and allowing endpoint cells. This gives the
fresh point $z'$ independently of the ideal block.

**Undoing rounding.** Fix the ideal counts. The two real
future arguments have ratio $3^{|C_i-r_i|}$ in increasing
order. Condition on the fraction of the smaller argument.
Its integer part is uniform on an interval of log length
$w-\gamma n+o(w)$, so the low $m$ bits are uniform up to
exponentially small error. The normalized intercept is
bounded by one. Apply (2) once more at cost $O(G^{-.05})$.
This proves the comparison.

## 4. Following one word down to a late cut

Let $W/\sqrt N\to\infty$, $W=o(N)$ and take $r$ nearest
even to $(N-W)/\gamma$. Draw the fair word $U$ through $H$,
put $P_i(t)=J_t(U+k_i)$ and take an independent uniform
$z$ on $I$. At date $r$ restart from
$$
 \left(
 \left\lfloor2^{N-r}3^{P_i(r)}(z+k_i/X)\right\rfloor,
 P_i(r)\right).                                               \tag{5}
$$
In these auxiliary experiments use $T(0)=0$ if a restart
floor vanishes. Continue to $H$ and denote the resulting
partition by $Q$.
We claim
$$
              d_{\rm TV}(\mathcal L(Q),\mathcal L(P_H(x)))=o(1).
                                                               \tag{6}
$$

Use intermediate even dates $t$ with nominal heights
$w_t=N-\gamma t$ decreasing geometrically from $N$ to
$W+O(1)$. For instance divide $[W,N]$ geometrically with
the number of steps nearest to
$\ln(N/W)/(-\ln(1-\gamma/20))$ and round the corresponding
dates to the nearest even integers. The next block length
$n$ satisfies $n/w_t=1/20+o(1)$ uniformly. At each cut use
(5) with $t$ instead of $r$, followed by ordinary evolution
to $H$. At zero the initial floors are $\lfloor Xz\rfloor+k_i$,
giving the required sample up to $O(1/X)$ in total variation.

Put $D=(W/\sqrt N)^{1/2}$. Stop the comparisons at the first
cut where some
$$
 |P_i(t)-t/2|>D\sqrt N
 \quad\text{or}\quad U_t(U+k_i)>N^{10}.
$$
The first exception has probability $O_\ell(D^{-2})$ by
the martingale maximal inequality in each fair row, and
the second has probability $o(1)$ by the offset mean and
the number of cuts. To charge the stopping cost just once,
compare successive experiments frozen at that first bad
cut if it has already occurred. Unfreezing at the end
costs at most the probability of stopping.

At a good cut before $r$ let $p=\min_i P_i(t)$ and set
$$
 w=N-t+\theta p,\quad e_i=P_i(t)-p,\quad b_i=k_i/X,\quad
 G=\min(n^{1/4},n/(3D\sqrt N)).
$$
Here $w=w_t+O(D\sqrt N)\sim w_t$ since $D\sqrt N=o(W)$.
At any good cut through $r$ the floors in (5) are
positive for large $X$ because
$W-\theta D\sqrt N\to\infty$ and $\min I>0$.
The assumptions of §3 hold uniformly. Its entire delay
ends before $H$ since $H-t=w_t/\gamma+O(1)$. The vector
at the end of this delay determines the partition at $H$.
It therefore suffices to replace the ideal block counts
by the increments on the **original** common word.

Fix the first $t$ bits with representative $U_0$ and write
$U=U_0+2^t V$ with fresh low bits in $V$. For an anchor $a$
at count $p$ use in (4)
$$
                v=3^pV+\lfloor3^p2^{-t}(U_0+k_a)\rfloor
$$
and a fresh common fraction. This has the required law
modulo $2^n$. The actual sites have formula
$$
 3^{P_i(t)}V+3^{P_i(t)}2^{-t}(U_0+k_i)+U_t(U+k_i).
$$
The ideal and actual slopes in $V$ agree. Their intercepts
differ by at most $1+3^{e_i}+N^{10}$ since
$2^w(b_i-b_a)=3^p2^{-t}(k_i-k_a)$. By (2) the probability
of unequal increments at $n$ is at most
$$
 O_\ell\left(\sqrt{(1+\max_i e_i+\log N)/n}\right)
                  =O_\ell(G^{-1/2}).
$$
Use the same fresh $z'$ after this coupling. This yields
the next cut experiment, since the cut needs only the
cumulative counts and an independent real point.
It exposes no extra bits from the comparison delay.

Summing the bounds of §3 and this last comparison costs
$$
      O\left(W^{-1/80}+(D\sqrt N/W)^{1/20}\right)=o(1)
$$
by the geometric spacing. This proves (6).

## 5. From simultaneous inclusion to equality in law

We work along subsequences. Delete repeated shifts, reinserting
them deterministically at the end. For each remaining pair
put $k=|k_i-k_j|$ and $\Delta=N-\log k$. After a further
subsequence each pair satisfies one of
$$
      \Delta=O(\sqrt N),\qquad \Delta/\sqrt N\to\infty .
$$
Choose $W$ as in §4 with $W=o(\Delta)$ for every pair in
the second case. This is possible since the list is fixed.

Let $\mathcal F=P_H(U)$ and $\mathcal A=P_\infty(x)$ in this
section, writing $i\sim_P j$ for membership in one block of $P$.
For each pair,
$$
  \Pr(i\sim_{\mathcal A} j)=\Pr(i\sim_{\mathcal F} j)+o(1).   \tag{7}
$$
Indeed in the second case this is the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/simulation|one-word estimate of L15455]]
for the two shifts alone. In the first case both sides
are $o(1)$ by
[[theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/_index|L15790]]
part (b) when $k\le X$. Translate the fair input by the
smaller shift modulo $2^H$. On the integer side
absorb it into the interval. Its ratio to $X$ has a
convergent subsequence and replacing the translated
interval by its limiting translate costs $o(1)$.
For $k>X$ the actual exclusion follows directly from
L15455 at macroscopic distance. On the fair side apply
L15790 at scale $(1+C)X$ and use persistence, since its
deadline is at least $H$.

We now compare $\mathcal F$ with $Q$ using their shared fair word.
It is enough to show
$$
             \Pr(i\sim_{\mathcal F} j,\ i\not\sim_Q j)=o(1)               \tag{8}
$$
for each pair in the second case. This holds trivially
in the first case. In the second case let $\tau$ be the
first fair counted meeting of this pair. We first prove
$$
                    \Pr(r<\tau\le H)=o(1).                    \tag{9}
$$
Take $s$ nearest to $(N-\Delta/2)/\gamma$. Order the rows
by their counts at $s$, smaller first, and let $d$ be the
difference. Conditional on the prefix, their sites are
$v,3^d v+A'$ with integral intercept and $v$ uniform in
the remaining low bits. If the larger count is $P$, the
intercept contains the signed term $3^P2^{-s}k$ and the
difference of the two offsets with the lower one multiplied
by $3^d$. The logarithm of the shift term in absolute
value is
$$
             -\Delta/2+O_{\Pr}(\sqrt N)
$$
by the marginal counts. Both offsets are at most $N^{10}$
outside vanishing probability. Thus the logarithm in (2)
is $O(\log N)=o(\Delta)$ on good prefixes.

For $q=r-s$ and $q=H-s$ we have $q\sim\Delta/(2\gamma)$
and
$$
       \Pr(\tau>s+q)=\mathbb E\operatorname{erf}(d/\sqrt q)+o(1).
$$
On bounded ranges of $d/\sqrt q$ apply the moving-gap
limit of §1 uniformly by compactness. For larger gaps
the chance of reaching zero is $O(q/d^2)$ by the maximal
inequality for the two centered count increments.
This bound holds conditionally on the prefix, as each row
has fresh uniform bits. Let the bounded range increase.
Since the ratio of the two lengths tends to one, the two
error functions differ uniformly by $o(1)$, by boundedness
of $u\exp(-u^2)$ for $u\ge0$. This proves (9).

On $\tau\le r$ the counts at $r$ agree. The two real
arguments of the floors in (5) differ by
$$
        2^{W-\Delta+O_{\Pr}(\sqrt N)}=o_{\Pr}(1).
$$
Their common slope in $z$ is $2^{W+O_{\Pr}(\sqrt N)}$,
tending to infinity in probability. Conditional on the
word, counting the possible integer crossings shows that
the floors agree with probability tending to one after
averaging. The agreement persists to $H$. This proves (8).

Finally, by (6), actual persistence and (7),
$$
 \Pr(i\sim_Q j)
 \le \Pr(i\sim_{\mathcal A} j)+o(1)
 =\Pr(i\sim_{\mathcal F} j)+o(1).
$$
Together with (8) this bounds the opposite discrepancy
$\Pr(i\sim_Q j,\ i\not\sim_{\mathcal F} j)$ by $o(1)$. The finite
union over pairs gives $\Pr(Q\ne\mathcal F)=o(1)$ in the same
coupling. It also gives
$\Pr(P_H(x)\ne\mathcal A)=o(1)$ since each actual pair can only
join and its two probabilities now differ by $o(1)$.
This uses the joint coupling in (8). Matching the pair
probabilities alone would not give the partition law.

## 6. Drawing the labels

The resampling estimate
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455 (1)]]
uses the law of $\mathcal A$ followed by its common block kernel
$K_P$. The partition comparison permits replacing that
law by the law of $\mathcal F$ since applying a probability kernel
contracts total variation. This also works with the
independent leading cell and the finite clock readings
there. When all distances are at least $X2^{-B\sqrt N}$
the first case of §5 holds for each pair. The union bound
then gives the singleton law and hence independence.
Every sequence admits the required subsequences, proving
uniformity and (1) of the statement.
