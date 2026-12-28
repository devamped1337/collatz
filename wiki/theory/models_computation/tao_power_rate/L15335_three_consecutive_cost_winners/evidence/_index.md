---
name: theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/evidence
desc: |
  Compare exact inverse searches by duration and last gap.
  Check repeated visits, the fourth-return comparison, and
  the least passing middles through depth nine. Check two
  rational cycles and two decreasing bounds.
tags: []
sources: []
created: 2026-12-26T05:34:01Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/evidence

[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|..]]

[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/evidence/main.py|main.py]]: ...

***

Run from the repository root with the shared tools package.
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/evidence/main.py
```
Both modes take about a second or less, using Python integers
and exact fractions. Both modes check the rational cycles at all indicated inputs.
The quick option reduces the depths for the other checks.

For every unit $1\le y\le63$ compare the sources and durations
at depths zero through six (quick mode through three). One search
tests candidates forward by (1) of the
[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_proof|proof]].
The other searches independently by last gap. The offset
$E_i=y-3^i x/2^{H_i(x)}$ is largest at least cost. Starting
at zero it changes from $E$ at the parent to $(1+3E)/2^g$.
Hence $0\le E_i\le(3/2)^i-1$ and
$1+3E_{i-1}\le3(3/2)^{i-1}-2<2^i$ by induction for $i\ge1$.
A last gap $g\ge i+4$ gives less than $1/16$, beaten by a
legal gap through four.

At one the constant path checks repeated visits. At $187$
three fours can end a winning path. The starts $2993$ and
$28357$ have initial gaps $2,4,4$ and $4,4,4$, respectively.
At the fourth return the competing starts $187$ and $443$
beat them, respectively. The check computes both paths and
durations for each comparison.

For each $q=12u+1$ with $1\le u\le99$ compare the two
duration differences with the three source identities and check
nesting. Both tests have the following counts and minima over
this range. The minimum lies inside the range in every row,
so it is also the unrestricted minimum.
$$
 \begin{array}{c|rrrrrrrr}
 d &2&3&4&5&6&7&8&9\\ \hline
 \text{count}&87&77&62&52&42&36&31&28\\
 \text{minimum}&13&25&37&37&37&49&109&109
 \end{array}
$$
The explicit witness $1+6\cdot4^{d-1}$ is tested separately.
Quick mode stops these checks at depth four. No additional
cycle or escaping component is known to the checks. They do
not test the limiting assertions or the frequencies on such
components.

The [finite windows](../finite_windows.md) use the auxiliary
odd returns with constants 101 and 431. Both modes check the
two cycles, classify the 30 and 171 positive unit inputs through
the largest respective cycle sites, test the possible nonpositive
parents, and transfer three and two copies of the respective
words to integer terminals. The [helper](util/windows.py)
compares each predicted integer source and duration with the
adjacent search.

The [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_products|reciprocal and product bounds]]
use a separate scan over $q<2^d$. The helper
`util/check_products.py` adds 24 checks, or 18 in quick mode.
For each family and every $2\le d\le11$ (through eight in
quick mode), it computes both rational bounds with all earlier
edges retained. It checks the number of passing middles, the
new shell and its reciprocal sum, the widths of surviving
intervals, the union factor for survivors alone, and both
decreases. The two families give the same counts here,
$0,0,0,0,2,3,6,11,25,41$ in order.

At depth six the two middles are $37,49$ and their combined
graph reaches one, so $J_6=1$. At seven the path from $49$
reaches one. The other two middles are $109$ and $121$, with
$S^7(109)=121$ and $S^7(121)=263$. Their overlapping intervals
give $J_7=P_7(109)(P_7(121)+28\lambda^7/121)$. At eight, the
part of $229$ has sink $13$ if only current paths are used.
With earlier paths retained it reaches one. In full mode the
width for $313$ at depth eleven uses $i=9$, with $S^9(313)=95$
and duration $16$. The check at one tests the cycle calculation.
Abstract intervals test wrapping, overlap, a full circle, and
the suppression of visible cycles for the escape test. No
instance of an additional cycle or escape is known to these
checks.

Both modes also reconstruct the stored meetings at $91$ and
$2045$ using just the three passing paths specified in each
example. They check the two reward ratios and the original
tests at depths fourteen and fifteen.
