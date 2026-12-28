---
name: theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/_proof
desc: |
  Transfer the full competition to a signed rule ending
  at 29. A three-level comparison there excludes every
  source outside a graph of eight sites.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/_proof

***

## 1. Preserve the competition

At a site $u$ with $j$ returns and $b$ halvings left
to $y$, use the signed odd integer
$$
 a=37u-2^b3^{N+1-j}t.
$$
This preserves divisibility by three and ends at 29.
If $u$ goes to $u'$ with gap $g$ then
$3a+37=2^g a'$ for the corresponding transforms.
Thus every competitor gives a path of the rule
$F(a)=\operatorname{odd}(3a+37)$, removing all powers
of two and preserving sign. At the start,
$$
 37x/2^h=a/2^h+3^{N+1-n}t .
$$
It suffices to find the signed minima and show they
lift back.

## 2. The finite graph and its phases

The arrows below give $F$ with its gaps.
$$
\begin{aligned}
 121&\xrightarrow{4}25\xrightarrow{4}7\xrightarrow{1}29
 \xrightarrow{2}31\xrightarrow{1}65\xrightarrow{3}29,\\
 -3&\xrightarrow{2}7,\qquad 21\xrightarrow{2}25 .
\end{aligned}
$$
Call these eight vertices the core. Set the terminal
level and label to $(1,1)$. A site with $j$ returns and
$b$ halvings remaining has level $i=1-j$, label $l=1-b$
and phase $Q=2^l a/3^i$. At equal level this orders
the signed costs. Shifting $(i,l)$ by $(3,6)$ multiplies
the phase by $64/27$, in agreement with the loop.

Compare with
$$
 B_0=7,\quad B_1=121/12,\quad B_2=100/9,\qquad
 B_{i+3}=(64/27)B_i.
$$
These are the phases of $7,121,25$ using labels
$0,-2,2$ at the displayed levels, allowing shifts.
Substitution gives the following ratios at every
occurrence of each site.

| Site | Level modulo three | $Q/B_i$ |
|---|---|---|
| $7,121,25$ | $0,1,2$ respectively | $1$ |
| $29$ | $1$ | $232/121$ |
| $31$ | $2$ | $248/100$ |
| $65$ | $0$ | $1040/448$ |
| $-3$ | $2$ | negative |
| $21$ | $1$ | $84/121$ |

At depths $1,2,3$ the winners in the statement follow
the indicated paths to 29. Appending loops gives every
depth in their classes with the specified duration.
The two improving sites have no parent since three
does not divide $3a+37$.

## 3. Exclude other paths

For $a<-11$ odd the next value is negative. Thus any
first exit from this region lies in $[-11,-1]$.
Among odd integers from $-11$ through $39$ the ones
reaching 29, allowing zero steps, are precisely
$-3,7,21,25,29,31$. This finite check uses the following
procedure for each starting value.

~~~text
seen = empty set
while a != 29 and a not in seen and size(seen) < 1000
    add a to seen
    a = odd(3a + 37)
check a == 29 or a in seen
report the start if a == 29
~~~

The only negative hit is $-3$, which has no parent.
Consequently every site before first entry is at least
41. For each possible entry $b$ the least outside
parent $z$ and its gap follow by taking
$(2^g b-37)/3$ in increasing order of $g\ge1$, skipping
nonintegers and core sites.

| $b$ | 7 | 121 | 25 | 29 | 31 | 65 |
|---|---|---|---|---|---|---|
| $z$ | 137 | 149 | 521 | 297 | 153 | 161 |
| $g$ | 6 | 2 | 6 | 5 | 4 | 3 |

Put $f(x)=1+37/(3x)$ and $r_i=B_i/B_{i-1}$, with
periodic values $(112/75,121/84,400/363)$ from zero.
Going backwards from level $i$ to parent $x$ multiplies
the ratio by $r_i/f(x)$, directly from the step equation.
For $\ell=1,2,3$ steps back from entry the ratio is
therefore at least
$$
 \frac{Q(b)}{B_i}
 \frac{\prod_{j=0}^{\ell-1} r_{i-j}}
      {f(z) f(41)^{\ell-1}} .
$$
Taking the minimum over the six columns and these
three lengths gives $521/484>1$. Each further triple
multiplies by at least $(64/27)/f(41)^3>1$. This
excludes all competitors outside the core even in
comparison with the unit winner.

## 4. Return to positive sites

Undo the transform along each displayed winning path.
Starting at the integral terminal, integrality follows
backwards since $3$ is invertible modulo 37 in the
step equation for the numerators $a+2^b3^{N+1-j}t$.
They are odd and positive, including at $-3$ since
$t\ge2$ and $N+1-j\ge1$. Hence the lifts have the
exact indicated gaps. The two consecutive fours
correspond to $121,25,7$ on the same lifted path.
A negative difference cannot give a direct step.

The least positive even solution for $t$ modulo 37
is at most 74, giving the claimed size. For the other
choice solve
$$
 2^a\equiv1+3\cdot29/37\pmod{3^{N+2}} .
$$
Two generates the units since $v_3(4^{3^i}-1)=i+1$
by successive cubing and two has order two modulo
three. Hence arbitrarily large exponents work.
Then $y=(2^a-1)/3$ is odd, has $Sy=1$, and yields a
positive even $t=(37y-29)/3^{N+1}$ for large $a$.
