---
name: theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/evidence
desc: |
  Check the constants exactly, rebuild eight explicit floor cycles
  and check on each the facts the proof uses, and certify pinned
  mean-clock caps against the witnesses above them.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/evidence

[[theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/_index|..]]

[[theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/evidence/main.py
~~~

Each mode takes a few seconds. The optional `--quick` flag checks
three repetitions of each cycle instead of five repetition counts up
to 40, and certifies four caps instead of twelve. The program uses
the standard library and the repository checker, with Python integers
and `fractions.Fraction` only; every comparison involving a logarithm
is decided by comparing integer powers.

**Checked.** The constants of the proof: the margins
$\tfrac{99}{100}-\tfrac{951}{1000}=\tfrac{39}{1000}$ and
$\tfrac{97}{100}-\tfrac{951}{1000}=\tfrac{19}{1000}$; that
$\varepsilon=0$ is admissible in S8859 ($3^{10}<2^{49}$); that its
range lies below $\tfrac{39}{1000}$ ($\log_23>1$); the bounds
$1.584<\log_23<1.585$; and $1+1/\log_23<1631/1000$.

Eight explicit floor cycles. Four are on file elsewhere: the
seven-edge cycle of
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005(b)]],
the loop $(46,73)$ at bank 1, among the 33 one-edge pairs of
[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_index|L15004]],
the loop $(41,65)$ at bank 1, which refutes
[[theory/g1_tower/pointwise_slack/L8844_small_cutoff_segments/_index|L8844]],
and the five-edge cycle through bank 1 with banks
$1,173,73,1871,37,1$, the exact cycle of the
[[research/spine_potential/pointwise_slack/profiles|scope analysis]].
Four are computed for this card: the sixteen-edge cycle of part (e),
with minimum depth 116 and minimum clock 131, found by a best-first
search from bank 1 in which every bank is the least bank
$\lceil3^{D_i}m_i/2^{K_i}\rceil$; the three-cycle
$1\to43283\to53\to1$; a nine-edge cycle through bank 65; and the
unit-toll cycle $1\to7\to71\to719\to455\to1$. The seven-edge and
sixteen-edge cycles are rebuilt from bank 1 by the least-bank rule
from their edge lists alone. On each cycle: closure,
banks and tolls prime to six, positive tolls, the floor on every
edge, its period, $N$, $E$, minimum depth and minimum clock (pinned);
$2^N>3^E$; $1\le P$ and $P^{1000}\le2^{951N}$; $N\ge t\min_iK_i$;
the two concavity bounds $t^t\prod(K_i+1)\le(N+t)^t$ and
$t^t\prod(D_i+K_i)\le(N+E)^t$; that $P^{100}<2^{97N}$ and
$P^{100}<2^{99N}$, so each cycle violates S8843 and S8864 at every
cutoff up to its minima; and that applying the cycle's own edges $r$
times from its first bank returns to that bank after every period.
The sixteen-edge cycle is the cycle of part (e), so it lies in
$\mathcal F_{116}$.

Mean-clock caps. For the shadow of L8833 with $A_h$ in
$\{1/8,1/4,1/2,1,7/4,2\}$, and for that of L8859 with
$(A,\varepsilon)$ in $\{(1/8,0),(1/4,0),(1/4,1/50),(1,0),(2,0),(2,1/50)\}$,
the program finds the least integer $X\ge1$ with $f(X)>0$ and
$f(X+1)\ge f(X)$ for the convex function
$f(x)=\mu x-A(1+\log(c(x+s)))$, the difference of the two sides of
inequality (1) of the proof at $\theta_t=0$, with $c=1$, $s=1$ for
L8833 and $c=1631/1000\ge1+1/\log_23$, $s=0$ for L8859. Convexity
then gives $f>0$ on $[X+1,\infty)$, so every cycle obeying the
shadow inequality has mean clock below $X+1$. The caps are 18, 42,
99, 228, 440 and 515 for L8833 and 21, 48, 114, 249, 556 and 1266
for L8859; each is pinned and compared. Each witness whose mean clock
is at least a cap is then checked to violate that shadow inequality
directly, from its own tolls and clocks; 26 such pairs occur in the
full run.

**Not checked.** The implications of the card are proved on paper.
No finite computation reaches (i) or its negation, which concern all
floor cycles at a cutoff; the witnesses only test steps of the proof.
The repetition limits of part (a) are algebra in the proof. The caps
illustrate part (d) at sample constants and are not claimed optimal.
A changed edge list or pinned witness value, a wrong margin in a cap
computation, or a cap that differs from its pinned value makes checks
fail.
