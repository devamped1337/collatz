---
name: theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors
desc: |
  A ternary density gives the distribution of large odd
  terminals. On an exponential interval it is stationary
  for the successive odd record sites. The joint comparison
  allows a growing number of records and gives no speed
  estimate for a fixed orbit.
tags: []
sources: []
id: L15871
statement: |
  Use positive T(2v)=v, T(2v+1)=3v+2, and let p be the
  eventual fixed point of P fixing odd x and sending even
  x to (3x+2^(v_2(x)))/4. Use binary logs except ln.
  Set theta=log 3, gamma=1-theta/2, d=2 gamma, c0=sqrt(2/pi),
  E_B=2^(-B) times summation over positive x through 2^B,
  N=B/gamma, A=B^(2/3), K=floor(B^(1/8)), w_n=B-gamma n.
  D_i is twice the ones in i bits minus i, using odd
  departure bits for T. Let P_i(h) be the fair probability
  of nonnegative prefixes ending at h after i steps.
  For each word r of length k with nonnegative D throughout,
  set h=D_k, l=(k+h)/2. Read r from u, using 0:v->2v and
  1:v->(2v-1)/3. Let I_r(u) indicate legality (integrality)
  in the ternary integers. Define R_k and R_(n,k), n>=k,
  by summing 2^(-k) 3^l I_r times h+1 and P_(n-k)(h)
  respectively over those r. Their Haar means are 1 and
  P_n(0). For all H>0 the sum of the Haar L1 differences
  from k to k+1 for R_k and the supremum over n>k of
  those for R_(n,k) is O_H((1+k)^(-H)). Let R be the
  resulting L1 limit of R_k. As real B tends to infinity
  the E_B law on odd u=p(x)>2^A with date n immediately
  before D first exceeds zero differs by O_H(B^(-H)) in
  l1 for every H>0 from mass 2^(-w_n) R_(n,min(K,n))(u)
  at every even n>=0 and odd 2^A<u<=2^w_n, zero elsewhere.
  On the odd terminals 2^A<u<=2^(cB) for fixed 0<c<1,
  forgetting n, the mass at u equals
  2 c0 R_K(u) ((B-log u)/gamma)^(-3/2) times
  2^(-{B-log u}_d)/(u (1-2^(-d))) with total l1 error
  o(B^(-1/2)), where {z}_d=z-d floor(z/d).
  Averaging E_b over [B,B+d] with other parameters fixed
  replaces 2^(-{B-log u}_d)/(1-2^(-d)) by 1/(d ln 2).
  These formulas approximate the law including the even
  terminals with the same o(B^(-1/2)) error by assigning
  them zero mass in the approximation. For fixed 0<a<c
  condition on odd 2^(aB)<u=p(x)<=2^(cB) under uniform
  starts through 2^B. Let u_i=p(2^i x). Take q=floor(eta B),
  0<(1+theta)eta<a, and integer m>=0 with m=o(sqrt(B)).
  The joint law of the first m intervening departure words
  and u_0,...,u_m modulo 3^q, using a cemetery symbol on
  a failed odd record, differs by o(1) in l1 from the
  stationary chain on the ternary integers reduced mod 3^q.
  The chain uses independent words 1 rev(r) with probabilities
  2^(-1-2j) for each r as above of length 2j ending at zero,
  j>=0, applying the corresponding forward affine T branches.
  Its unique stationary law has Haar density R. If also
  m tends to infinity then (log u_0-log u_m)/m^2 tends
  in distribution to gamma/Z^2 for Z standard normal.
  [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13856, L15870]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/_proof|_proof]]: Leave the last few letters exact and reverse them. An
input trit controls successive densities. Splitting
the conditioned reverse walk at its last zero gives
stationarity for the forward records.

[[theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/evidence/_index|evidence/]]: Test legal classes and both families of density increments.
Compare complete blocks of odd starts with the predicted
record words and final ternary classes.

***

**The arithmetic weights for large odd terminals converge
to the stationary density of the chain of record sites.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Let $P$ fix odd $x$ and send even $x$ to
$(3x+2^{v_2(x)})/4$. Write $p(x)$ for its eventual fixed
point. Use binary logs except $\ln$, and put
$$
 \begin{gathered}
 E_B F=2^{-B}\sum_{1\le x\le 2^B}F(x),\quad
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad d=2\gamma,\quad
 c_0=\sqrt{2/\pi},\\
 N=B/\gamma,\quad A=B^{2/3},\quad
 K=\lfloor B^{1/8}\rfloor,\quad w_n=B-\gamma n.
 \end{gathered}
$$
The limit is through real $B\to\infty$. On a bit word,
$J_i$ counts ones in its first $i$ letters, $D_i=2J_i-i$,
and $M_i=\max_{0\le t\le i}D_t$. On an orbit use the
parities of the departure sites. Write $P_i(h)$ for the
probability that $i$ independent fair bits have nonnegative
$D$ throughout and end at $h$.

**Reverse words.** Let $\mathcal R_k$ be the words of length
$k$ with $D_i\ge0$ for all $i\le k$. Read such a word $r$
from $u$ in inverse order of time, with zero taking $v$ to
$2v$ and one taking it to $(2v-1)/3$. Let $I_r(u)$ indicate
that every step stays in the ternary integers $\mathbb Z_3$.
Include the empty word. For $n\ge k\ge0$ put
$$
 \begin{aligned}
 R_{n,k}(u)&=\sum_{r\in\mathcal R_k}2^{-k}3^{J_k(r)}
                               I_r(u)P_{n-k}(D_k(r)),\\
 R_k(u)&=\sum_{r\in\mathcal R_k}2^{-k}3^{J_k(r)}
                               I_r(u)(1+D_k(r)).
 \end{aligned}                                                    \tag{1}
$$
Their means under Haar probability are $P_n(0)$ and one.
For every $H>0$,
$$
 \|R_{k+1}-R_k\|_{L^1}+
    \sup_{n>k}\|R_{n,k+1}-R_{n,k}\|_{L^1}\ll_H (1+k)^{-H}.         \tag{2}
$$
Thus $R_k$ tends in Haar first norm to a density $R$ at
every inverse power of $1+k$.

**Odd terminals.** For $u=p(x)>2^A$ odd let $n(x)$ be the
date immediately before $D$ first exceeds zero. Write
$\delta$ for unit mass and sum absolute masses for the
first norm. For every $H>0$,
$$
 \begin{aligned}
 \Big\|&E_B\big([p(x)>2^A,\ p(x)\text{ odd}]\delta_{(n(x),p(x))}\big)\\
 &-\sum_{\substack{n\ge0\\n\text{ even}}}2^{-w_n}
   \sum_{\substack{2^A<u\le2^{w_n}\\u\text{ odd}}}
          R_{n,\min(K,n)}(u)\delta_{(n,u)}
 \Big\|_1\ll_H B^{-H}.                                           \tag{3}
 \end{aligned}
$$
For fixed $0<c<1$ restrict to $2^A<u\le2^{cB}$ and forget
the date. On this interval the $E_B$ mass of terminals
equals the following measure with first-norm error
$o(B^{-1/2})$, even if the even terminals are included.
Write $\{z\}_d=z-d\lfloor z/d\rfloor$.
$$
 \sum_{\substack{2^A<u\le2^{cB}\\u\text{ odd}}}
    \frac{2c_0 R_K(u)}{u((B-\log u)/\gamma)^{3/2}}\,
    \frac{2^{-\{B-\log u\}_d}}{1-2^{-d}}\ \delta_u .              \tag{4}
$$
Averaging $E_b$ for $B\le b\le B+d$, keeping $A,K,cB$
fixed, gives the same assertion with the phase factor
$2^{-\{B-\log u\}_d}/(1-2^{-d})$ replaced by $1/(d\ln2)$.

**Successors.** From a uniform start through $2^B$ condition on
$$
            2^{aB}<u=p(x)\le2^{cB},\qquad u\text{ odd},\qquad
                          0<a<c<1                                \tag{5}
$$
with $a,c$ fixed. Put $u_i=p(2^i x)$, so $u_0=u$. These
odd records are the sites just before $D$ first exceeds
$i$. Use the forward departure word from one such site
up to but excluding the next. Record failure by a cemetery
symbol for a missing record and the rest of the list.

For each $r\in\mathcal R_{2j}$ with $D_{2j}(r)=0$, $j\ge0$,
let $\phi_r$ apply the forward branches of the word
$1\,\mathrm{rev}(r)$ in order. The branches indexed by
zero and one are $v/2$ and $(3v+1)/2$ on $\mathbb Z_3$.
Consider the chain
$$
 U_{i+1}=\phi_{r_i}(U_i),\qquad
       \Pr(r_i=r)=2^{-2j-1}\quad(|r|=2j) .                       \tag{6}
$$
Draw the words independently of one another and of $U_0$.
There is a unique stationary law, with Haar density $R$.

Fix $\eta>0$ with $(1+\theta)\eta<a$ and let
$q=\lfloor\eta B\rfloor$. For every integer $m=m(B)\ge0$
with $m=o(\sqrt B)$, under (5) the joint law of the first
$m$ intervening words and $u_0,\ldots,u_m$ modulo $3^q$
differs in first norm by $o(1)$ from the first $m$ forward
words and the corresponding reduced sites of the stationary
chain (6). When also $m\to\infty$,
$$
        \frac{\log u_0-\log u_m}{m^2}
             \ \Rightarrow\ \frac{\gamma}{Z^2},
                      \qquad Z\sim\mathcal N(0,1).                \tag{7}
$$

## What it says

For a terminal distribution approximated through $2^A$,
(4) supplies the missing term through $2^{cB}$. More
precisely multiply masses by $\sqrt N$ and extend any
approximation supported through $2^A$ by zero. Its
first-norm error through $2^{cB}$ is its error through
$2^A$ plus $c_0((1-c)^{-1/2}-1)+o(1)$ by disjoint support
and [[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_index|L15870 (3)]].
Adding the scaled (4) leaves just the small-cutoff error
up to $o(1)$. Both assertions also hold for the window
average with its own phase factor. A reference measure
with $o(1)$ scaled mass above $2^A$ may first be truncated
there at this same cost.

## What it does not give

The all-orders error of (3) concerns odd terminals.
The Haar limit in (2) gives no value of $R$ at a specified
integer. Formula (4) retains $R_K$ for that reason.
The successor limit gives no speed along any fixed orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
has a stationary offset density under independent geometric
gaps. The reverse walk defining (1) is conditioned to
stay nonnegative. Here the terminal weights retain their
arithmetic classes and lead to the chain (6).

**The search behind "new".** On 2026-12-27 searches of
the ledger, related theory and research pages, and library
cards included stationary ternary, conditioned reverse walk,
large odd terminal, Dyck, and decreasing terminal. The
comparison is internal to the corpus.

## Standing

Proved, tier 0. Codex (GPT-6) working notes on terminal
cutoffs give the statement and argument. The Codex (GPT-6)
card author read them and derived the date comparison,
the digit estimate, the phase sum, and the stationary
and conditional laws. No independent verification record
is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** Both inputs are tier 0.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
supplies the trit estimate in (2) and the valuation bound
for the omitted powers in (4). The author read its statement
and took these estimates as inputs.
[[theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/_index|L15870]]
gives the allowance identity, short trit comparison, and
the mass used for conditioning in (5), derived by the same
card author.

## How to verify

Check in the [proof](_proof.md) the grouping by odd count
in (2), the uniform width bound on repeated paths in (3),
the span two in (4), and the order of letters after
splitting at the last zero in (6). The
[[theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/evidence/_index|finite checks]]
test the inverse classes, digit differences, and record
transition counts.

## Roadmap

The comparison is proved on each fixed interior
exponential interval. Extending the successor law to
$m$ comparable with $\sqrt B$ would require handling
the case where the word lengths exceed the available
binary precision.
