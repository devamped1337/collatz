---
name: theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count
desc: |
  At one odd count the initial even and odd classes have a
  smaller signed difference with an explicit leading term.
  On square dates its ratio to the count detects extra
  cycles. Higher divisibility differences have Hermite
  multipliers and a second difference retains the barrier.
tags: []
sources: []
id: L15653
statement: |
  Use the positive shortcut T and notation of L15652 at p=N.
  Take log_2 X=gamma N+O(1), h=N mod 2, u=h/sqrt N in any
  compact positive interval, xi=log_2 X-gamma N-theta h/2,
  v_C=u/b_C. For U_w={1<=x<=X:D_N=-h,T^N x=w} let A_w be
  its part with M_N=0. For fixed integer d>=0 put
  W_d(x)=sum_(j=0)^d (-1)^(d-j) binom(d,j) 2^j [2^j divides x]
  and He_d(v)=d! [z^d] exp(vz-z^2/2). As N tends to infinity,
  uniformly in this range and bounded log offset, N^((d+1)/2)/X
  times the sum of W_d on U_w is sqrt(2/pi) He_d(v_C)
  exp(-v_C^2/2) H_w(xi)+o(1) at w in C. Also N^2/X times the
  sum of 4[4 divides x]-3 on A_w is 2 sqrt(2/pi) v_C(v_C^2-3)
  exp(-v_C^2/2) H_w(xi)+o(1). Both errors vanish in l1 over
  all sites, with zero main term off cycles. In particular
  N/X times the sum over w of abs(#A_w-2 sum_(x in U_w)(-1)^x)
  tends to zero. Take N=l^2, X=2^(gamma l^2), S_l the starts
  through X with J_N=l(l-1)/2. Then S_l is eventually nonempty.
  The mean of l(-1)^x there tends to one in the absence of
  extra cycles and has liminf greater than one otherwise.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13856, L15652]
created: 2026-12-26T23:13:35Z
updated: 2026-12-26T23:13:35Z
---

# theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/_proof|_proof]]: Make the divisibility substitutions before stopping,
then take differences of fair kernels at the same cells.
Reflection gives the multiplier under survival and
sampling without replacement gives the unrestricted ones.

[[theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/evidence/_index|evidence/]]: Compare the integer numerators of the sampling and
reflection identities with signed divisibility counts.
Replay the two lowest degrees on actual shortcut starts.

***

**On one exact row of odd counts, the initial parity
compared with the average over positions distinguishes the
presence of an extra cycle.**

## Statement

Use [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652]] for the positive shortcut $T$, the odd count
$J_N$, excess $D_N=2J_N-N$, maximum $M_N$, cycle quantities
and functions $H_w$. Fix $p=N$ and take
$$
 \log_2 X=\gamma N+O(1),\qquad h\equiv N\bmod 2,\qquad
 u=h/\sqrt N,\qquad \xi=\log_2 X-\gamma N-\theta h/2,\qquad
 v_C=u/b_C .
$$
Let $U_w=\{1\le x\le X:D_N(x)=-h,\ T^N x=w\}$ and
$A_w=\{x\in U_w:M_N(x)=0\}$. For fixed integer $d\ge0$
write
$$
 W_d(x)=\sum_{j=0}^d(-1)^{d-j}\binom dj 2^j[2^j\mid x],
 \qquad \mathrm{He}_d(v)=d![z^d]\exp(vz-z^2/2).
$$
As $N\to\infty$ uniformly for bounded log offset and $u$ in
a compact subinterval of $(0,\infty)$, for $w\in C$,
$$
 \frac{N^{(d+1)/2}}X\sum_{x\in U_w}W_d(x)
 =\sqrt{2/\pi}\,\mathrm{He}_d(v_C)e^{-v_C^2/2}H_w(\xi)+o(1),    \tag{1}
$$
$$
 \frac{N^2}X\sum_{x\in A_w}(4[4\mid x]-3)
 =2\sqrt{2/\pi}\,v_C(v_C^2-3)e^{-v_C^2/2}H_w(\xi)+o(1).         \tag{2}
$$
Both errors tend to zero in $\ell^1$ over all sites, taking
zero main term off cycles. In particular
$$
 \frac N X\sum_w\left|\#A_w-2\sum_{x\in U_w}(-1)^x\right|
                              \longrightarrow0.                \tag{3}
$$

For integers $l\to\infty$ take $N=l^2$, $X=2^{\gamma l^2}$,
and $S_l=\{1\le x\le X:J_N(x)=l(l-1)/2\}$. This set is
eventually nonempty, and for $F_l=l\sum_{x\in S_l}(-1)^x/\#S_l$,
$$
 \begin{array}{ll}
 F_l\to1 &\text{if the only positive cycle is }\{1,2\},\\
 \liminf F_l>1 &\text{if there is an extra positive cycle}.
 \end{array}                                                   \tag{4}
$$

## What it says

For every $x\in S_l$ the average of $l(-1)^{T^i x}$ over
$0\le i<N$ is exactly one. In (4) only the initial bit is
used after selecting the row. The result requires no test
on the endpoint or the earlier maxima.

## What it does not give

There is no estimate here showing $F_l\le1+o(1)$ on any
subsequence. The absence of extra cycles would still
leave escape undecided.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix/_index|L14364]] gives the unrestricted local count with a possible
independent fair suffix. [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652]] keeps the barrier. The
differences in (1) and (2) are taken before passing to a
limiting profile, at a scale finer than the count itself.

**The search behind "new".** On 2026-12-26 the comparison
used the ledger, power rate theory and research pages,
research frontiers and library cards for local odd counts,
first-bit bias, fair suffixes, ballot heights and
$J_{l^2}$. No outside search was made.

## Standing

Proved, tier 0. A working argument supplied the initial
divisibility differences and the parity criterion. A
separate GPT-6 research reader independent of its writer
and the card author read that argument and this proof.
The GPT-6 card author read the entire source and derived
the differences, the common-cell error bounds and the
criterion here. No independent verification record is filed.

**Dependency roles.** Both inputs are tier 0.
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652]] supplies the stopped comparison, cycle and minimum
cuts, limiting phase integration and the ballot count for
(3). [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] controls the class error in the recursion
allowing negative heights. The author used this last
estimate at its stated scope without rederiving it.

## How to verify

In the [proof](_proof.md) check the remaining duration when
the barrier is removed and the common strip for all input
substitutions. The [[theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/evidence/_index|integer checks]]
compare reflection and sampling without replacement with
full periods of the shortcut bits.

## Roadmap

The signed laws are proved. The upper comparison in (4)
that would exclude extra cycles remains to be shown.
