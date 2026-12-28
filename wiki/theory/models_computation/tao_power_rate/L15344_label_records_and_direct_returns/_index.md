---
name: theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns
desc: |
  Count the levels where adjacent cost minima are joined by
  one odd return. A second count requires a single winner for
  cost and duration, both on units and on all odds. The bounds
  apply at a finite target and on any escaping component.
tags: []
sources: []
id: L15344
statement: |
  Use T(2u)=u, T(2u+1)=3u+2, odd return S and shortcut
  duration H. At depth d to a positive unit y prime to six,
  allow all unit sources x with S^d x=y. Write m_d for the
  minimum duration, h_d for the duration of the unique winner
  minimizing x/2^H_d(x). From depths n down to one count s
  switches where S of the winner is not the next winner.
  Let m'_n be the shortest duration over all odd sources.
  Then 5s+h_n-m_n<=4(m_n-n), and 5s<=4(m'_n-n).
  At least max(3n-2m_n,3n-2m'_n-1)
  depths have the same unique winner for both tests even over
  all odds. On escape use level j, label h increasing by
  (1,v_2(3u+1)), maximum unit label K_j and unit minimum
  of x 2^h. Put theta=log_2 3, b=theta-1, beta=limsup K_j/j-1.
  From any fixed origin the direct fraction 1-s/n has upper
  limit >=1-4 beta/5, and for beta<b lower limit at least
  1-beta/min(5/4,b+(b-beta)(theta+4/3)/(5/2-theta)).
  The two tests (minimum cost and maximum label) have the same
  unique winner in both domains on a set of lower density at
  least 1-2 beta. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13828, L15101, L15341]
created: 2026-12-26T03:18:01Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_proof|_proof]]: Two integer potentials count switches and failed common
comparisons. A shifted phase remainder handles every interval.
A cutoff argument uses the upper growth rate alone.

[[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/evidence/_index|evidence/]]: Integer inequalities for the direct return count and the
common winner count. Finite profiles with three final fours
and with eight all-odd switches.

***

**The cost of changing inverse paths can be charged to the
extra shortcuts on a shortest path.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers, and on
positive odds put $g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$,
$H_d(x)=\sum_{i=0}^{d-1}g(S^ix)$. A unit is a positive integer
prime to six. Use either of these lists of levels.

* **Finite.** Fix a unit $y$ and $n\ge1$. At level $j$ from
  zero to $n$ include all odd $x$ with $S^{n-j}x=y$, even if
  they visit $y$ earlier. Give them label $h=-H_{n-j}(x)$.
* **Escaping.** Fix a unit $r$ on any path tending to infinity.
  Use the whole component, defined by meeting at possibly
  different dates. For every odd $x$ in it use any meeting
  $S^a r=S^d x$. Give $x$ level $j=a-d$ and label
  $h=H_a(r)-H_d(x)$.

At each level let $K_j$ be the largest **unit** label,
$w_j$ the unit of least cost $2^h x$, $k_j$ its label and
$p_j=K_j-k_j$. Write $K_j^+,w_j^+,k_j^+$ for the same
comparisons over **all** odds. Cost minima are unique.
Count the following events on $n$ consecutive levels with
a next level. Use $[0,n)$ for the full finite list.

* A **direct return** has $Sw_j=w_{j+1}$. Count these by $D$
  and the remaining transitions, or **switches**, by $s=n-D$.
  Each switch loses $v=k_j-k_{j+1}\ge1$ labels.
* A **common winner** means that $w_j=w_j^+$ and this is
  the unique maximizer of the label in both domains. Count
  these levels by $G$. Count by $N_d$ the levels at which
  both winning labels are at least $K_j^+-d$.

### A finite target

Write $m_n=-K_0$, $m_n^+=-K_0^+$ for shortest durations
over units and over all odds, respectively. Put $h_n=-k_0$,
the duration of the unit cost winner. Charge a switch of
size $v$ by
$$
 q(v)=\max(5,6\mathbf 1_{v=3},v+2,\lceil6v/5\rceil),
 \qquad Q=\sum_{\text{switches}} q(v).
$$
Then
$$
 \begin{aligned}
 Q+h_n-m_n&\le 4(m_n-n),\\
 Q+\max(0,h_n-m_n^+-2)&\le 4(m_n^+-n),\\
 G&\ge\max(3n-2m_n,3n-2m_n^+-1).
 \end{aligned}                                               \tag{1}
$$
In particular $5s\le4(m_n^+-n)$, using **unit** switches.
For integers $d\ge2$ put
$$
 \rho_2=\log_2(35/12),\qquad
 \rho_d=\log_2\left(3-\frac1{3\cdot2^{d-1}+1}\right)
       \quad(d\ge3).
$$
Then $(\rho_d-1)N_d\ge\rho_d n-m_n^+$.

### An escaping component

Use binary logarithms and write
$$
 \theta=\log 3,\quad b=\theta-1,\quad
 \Lambda=\limsup_{j\to+\infty} K_j/j,\quad \beta=\Lambda-1.
$$
Here $0\le\beta\le b$. Starting at **any fixed level** and
letting $n$ tend to infinity gives
$$
 \limsup D/n\ge1-4\beta/5,\qquad
 \liminf G/n\ge1-2\beta,\qquad
 \liminf N_d/n\ge\frac{\rho_d-\Lambda}{\rho_d-1}.
$$
For $\beta<b$ also
$$
 L=\min\left(\frac54,\ b+\frac{(b-\beta)(\theta+4/3)}{5/2-\theta}\right),
 \qquad \liminf D/n\ge1-\beta/L.                            \tag{2}
$$
In particular **every subcritical upper rate** $\Lambda<\theta$
gives a positive lower density of direct returns and a fixed
finite tolerance $d$ with a positive lower density for $N_d$.

### Arbitrary intervals

A strict record $t$ means that $10t-7K_t<10i-7K_i$ at **every
later** available level $i$. The finite terminal qualifies.
For consecutive records $a,t$ one has
$$
 s([a,t))\le K_t-K_a-(t-a).
$$
At each level put $B_j=2^{k_j}w_j/3^j$. Use $P=(y+1)/3^n$
in the finite list and $P=\lim_{j\to+\infty} B_j$ on escape.
For any interval $[a,t)$ in range,
$$
 P-B_t\ge (2/3)^{D([a,t))+1}(P-B_a).
$$
The extra one can be dropped when $t$ is the finite terminal.
The exponential rate per direct return is sharp on finite lists.

## What it says

For example, at $\Lambda=6/5$ the lower densities of direct
returns and common winners are at least $21/25$ and $3/5$.
At $\Lambda=3/2$ the estimate for $N_2$ still gives more
than eight percent. These assertions need no limit for $K_j/j$
and no control of gaps between records. On escape a common
winner remains the unique winner of both tests to **every**
positive depth along its own forward path.

## What it does not give

The switch count uses unit minima. At target $105486011$
the all-odd list of depth eleven has eight switches and
shortest duration eighteen. Even $5s\le4(m_n^+-n)$ fails
in that convention. At $\Lambda=\theta$ the upper limit
bound remains, but (2) gives no positive lower limit there.
None of these estimates rules out escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]] constructs the level minima. [[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
bounds the duration of an individual minimum. [[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_index|L14189]]
and [[theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths/_index|L15101]] count direct steps, the latter using
both extreme growth rates for a lower limit. The estimate
here uses **only the upper rate** for that limit. It includes
a bound from a single finite shortest duration, a remainder
inequality on every interval and a count for simultaneous
choices in two domains. [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|L15341]] supplies local
slope conditions. [[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_index|L15342]] treats ties and
[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|L15343]] compares starts at different levels.
The common winner here compares at just one level.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, library and pending changes were searched
for direct steps, adjacent minima, optimal inverse paths,
unit and odd sources, common winners, ties and growth of
labels. The comparison is within this corpus. No outside
priority is asserted.

## Standing

Recorded at tier 0. Separate Astra readers derived the
switch estimate, the passage to incomplete intervals, and
the simultaneous and approximate winner counts. One reader found the 66 thresholds and another
sharpened the tolerance bound at an odd endpoint. The card
author derived the shifted remainder and the ten thresholds
for the common count and wrote the combined checks. Other Astra readers examined the underlying arguments
independently of their writers and the card author. No
independent verification record is filed here.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828 on levels]] gives
attainment, convergence and the common limit on escape.
[[theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths/_proof|L15101 on label growth]] supplies the equality of
upper rates and the upper bound on a missing suffix.
[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|L15341]] gives the finite minima and the strict
slope test at a record.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_proof|proof]] check the exception for three final
fours, the two scaling arguments and the estimates at a cut
inside a long interval. The [[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/evidence/_index|exact checks]]
test both tables and the finite boundary examples.

## Roadmap

Can the lower limit for direct returns stay positive at
$\Lambda=\theta$? For the common winner count, decide whether
zero lower density is possible at $\Lambda=3/2$.
