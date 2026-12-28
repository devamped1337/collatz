---
name: theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/_proof
desc: |
  Read off both state coordinates from a continuation
  table. Count the states from above by types and from
  below by a Bernoulli source read backwards.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/_proof

***

For [[theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/_index|L16032]]
we first identify the exact state set, then use the
stationary record theorem for one binary source. Use
the shortcut $T$, odd counts $J_t$, and binary logs
of the statement.

## 1. Continuations

Write $r=v+2^\ell w$ with $0\le v<2^\ell$ and
$0\le w<2^s$, $s=n-\ell$. Put $j=J_\ell(v)$,
$y=T^\ell v$. Then
$$
 T^\ell r=3^j w+y,\qquad
 J_n(r)=j+J_s(3^j w+y),\qquad 0\le y<3^j.             \tag{1}
$$
Indeed the initial difference $2^\ell w$ is multiplied
by $3^e/2$ at each step of common parity $e$, remaining
even before each of the first $\ell$ steps. For the
range assertion start at $v<2^\ell$. An integer below
$2M$ maps below $3^e M$ on a step of parity $e$ for
integral $M$. Iterating proves (1). The difference formula
at an arbitrary cut $i$ also shows that changing bit $i$
of the input toggles departure parity $i$ and leaves
all earlier parities unchanged. Thus the parities through
any length permute the residues of that length.

For fixed $v$ take the row of all values of $J_n(r)$
indexed by $w$. By (1) and the permutation property it
depends only on $(j,Y)$, with $Y=y\bmod 2^s$. Conversely
its minimum is $j$ and is reached just once, at
$w_0$ satisfying $3^j w_0+Y=0\bmod 2^s$. Indeed all
$s$ departures are even exactly on residue zero, and
$3^j$ is odd. This includes $s=0$, when there is only
the empty suffix. The minimum and its position recover
the pair.

Different rows require different states since the state
and the remaining bits determine the output. To attain
the bound, begin with $(0,0)$ and at a cut with $s>0$
update on input bit $d$ by forming
$$
 z=(Y+3^j d)\bmod 2^s,\qquad
 (j',Y')=(j+(z\bmod 2), Tz\bmod 2^{s-1}).
$$
The extended prefix has site $y+3^j d$ at date $\ell$
by (1). Applying $T$ to congruent inputs loses at most
one binary digit of precision. This proves the update,
and $j$ gives the final answer. All reachable states
were counted by $M_{n,\ell}$.

## 2. Upper estimate

Suppose $\ell>0$. At count $j$, at most
$$
 \min\left\{\binom{\ell}{j},3^j,2^s\right\}
$$
states occur by the permutation and (1). With
$t=j/\ell$, $\binom\ell j\le 2^{\ell h(t)}$ by the
probability of $j$ successes in $\ell$ trials of bias
$t$, including the endpoints. On $[1/2,1]$ the entropy
decreases from one to zero and $\theta t$ increases
from below one. This gives the unique intersection $p$.
For $t\le p$ we have $\theta t\le q$ and for $t\ge p$
we have $h(t)\le q$. Summing the upper bound gives
$$
 \log M_{n,\ell}\le \min(q\ell,s)+\log(\ell+1).
$$
This holds also at $\ell=0$.

## 3. A law on reachable states

Generate the reversed departure word of the prefix
by $\ell$ independent bits of bias $p$. Each word
chooses one $v$ by Section 1. If its ones occur at
positions $a_1<\cdots<a_j$ counting from one in this
reversed order, expansion of $T(x)=(3^e x+e)/2$ gives
$$
 y=3^j2^{-\ell}v+\sum_{i=1}^j 3^{i-1}2^{-a_i}.
$$
The $i$th one has $i-1$ later odd steps and $a_i$
halvings including its own. Modulo $3^j$ the first term
vanishes, taking powers of two as units. By (1) the
residue is exactly $y$. Thus $(j,y)$ is the finite
record of
[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
for its binary encoding, one even letter per bit
followed by an odd letter just for a one. Extending by
infinitely many independent bits changes no residue.
The process is stationary ergodic with finite mean
duration and entropy rate $h(p)$. Consequently
$$
 H(j,y)=\ell\min(h(p),\theta p)+o(\ell)=q\ell+o(\ell).
$$

Given $(j,Y)$ the number of possible $y$ is at most
$\lceil 3^j/2^s\rceil$. Therefore
$$
 \begin{aligned}
 H(y\mid j,Y)
 &\le 1+\mathbb E(\theta j-s)_+\\
 &\le 1+(q\ell-s)_++\theta\sqrt{\ell p(1-p)} .
 \end{aligned}
$$
The last step uses the binomial variance of $j$.
Subtracting from $H(j,y)$ bounds $\log M_{n,\ell}$
below by $\min(q\ell,s)-o(n)$ uniformly. Indeed an
error $o(\ell)$ depending only on $\ell$ has maximum
absolute value $o(n)$ over $1\le\ell\le n$ by splitting
at a fixed large length. The empty prefix is immediate.
The profile peaks within a bounded rounding error at
$\ell=n/(1+q)$, proving the last assertion.
