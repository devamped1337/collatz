---
name: theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/_proof
desc: |
  Differentiate the binomial approximation at the count level.
  Sum that derivative along a repeated visit before taking
  its positive part. The opposite sign survives on a cycle.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/_index|notation of L15694]].
Write $c=\ln(4/3)/2$. The argument uses no information on
the number of components.

## 1. A strict prefix and every admissible continuation

Cut at the earliest minimum of $2^{i/16}T^i x$ for
$0\le i\le n$. Write $z$ for that site, $t$ for the number
of steps left. Let $A_m(k,z)$ sum $1/x$ over strict arrivals
at $z$ of length $m$ with $k$ odd departures, meaning
$$
 T^m x=z,\qquad T^{m-b}x>2^{b/16}z\quad(1\le b\le m).
$$
Include the empty path. Put
$$
 L(z,y)=\{t\ge0:T^t z=y,\ 2^{i/16}T^i z\ge z\ (0\le i\le t)\},
$$
using integer dates. This set can contain zero even for
even $z$. Every such continuation attaches to every strict
arrival, with ties kept on the continuation side. Thus
$$
 H_n(k,y)=\sum_z\sum_{\substack{t\in L(z,y)\\t\le n}}
               A_{n-t}(k-J_t(z),z).                              \tag{3}
$$

Write $p_m(k)=2^{-m}\binom mk$ on its support. Take all rows
zero at negative lengths and outside the count range. Set
$$
 \begin{aligned}
 e_a(i,z)&=A_a(i,z)-\tfrac12\big(A_{a-1}(i,z)+A_{a-1}(i-1,z)\big),\\
 b_z&=\sum_{a\ge0}\sum_i e_a(i,z).
 \end{aligned}
$$
For each $P>0$ we have uniformly in the target
$$
 \sum_i |e_a(i,z)|\ll_P (a+1)^{-P}/z,\qquad
 A_m(k,z)=\sum_{a=0}^m\sum_{i=0}^a e_a(i,z)p_{m-a}(k-i).          \tag{4}
$$
For the first estimate use the lemma “Summable errors on
strict arrivals” in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
Its row gives mass $3^i2^{-a}$ at $U=z-3^i2^{-a}x\in[0,8]$.
The product formula gives $z-U\ge z\exp(-8/z)$ since the
sum of $1/(3T^{a-b}x)$ over prior odd sites is bounded by
$\sum_{b\ge1}2^{-b/16}/(3z)<8/z$. Integrate the error row
against $1/\max(z-U,z\exp(-8))$, of bounded variation norm
$O(1/z)$. This converts the two rows to reciprocal weights.
Iteration gives the second identity. Summing over $k$ gives
$b_z=\lim_m\sum_k A_m(k,z)$, so $0\le b_z\ll 1/z$.

Call $z$ permanent if $2^{i/16}T^i z\ge z$ at every date.
It must be odd, by the first step. A permanent $z$ prime to
three is a head of
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
Write $\varpi$ for its probability law on heads. For each head
$$
                          b_z=c\varpi(\{z\}).                    \tag{5}
$$
Indeed strict arrivals at this $z$ are exactly the starts
selecting $z$ as first global tilted minimum. By “The offset
measure” in the same paper the row summed over counts
converges in offset to $B_z$, so $b_z=\int dB_z(U)/(z-U)$
using the continuous bounded test above. “Strict arrivals
below a cutoff” gives the natural density of these starts
as $b_z/c$.

If $3\mid z$, the only inverse branch is doubling, which
preserves divisibility by three. Hence
$A_m(k,z)=[k=0]2^{-m}/z$ and $b_z=0$, even if $z$ is
permanent. This case can contribute to (3) through a later
odd departure. If $3\mid y$ itself, both counts at the final
site vanish as soon as $j\ge2$.

Every component is invariant, hence its density is its
$\varpi$-mass. It contains a head. After an odd step, all
later sites are prime to three. On this tail the first
global tilted minimum exists since the tilted scores go
to infinity. Its site is permanent and therefore a head.
Every head has positive mass by L14130.

## 2. Counting possible cuts

Restrict to $y\ge3$. A path to $y$ never touches one or two.
Each odd departure at $u$ therefore satisfies
$3u+1\le(10/3)u$. For $t\in L(z,y)$, $0\le s\le t$,
$$
 2^{-s/16}z\le T^s z\le z(10/3)^{J_s(z)}2^{-s},
 \qquad J_s(z)-s/2\ge\eta s,\qquad
 \eta=\frac{15/16}{\log_2(10/3)}-\frac12>0.                     \tag{6}
$$
In particular on an extra cycle $2^{p_E}\le(10/3)^{q_E}$
and $q_E-p_E/2\ge\eta p_E$.

For some $\alpha>0$ and every $R\ge1$,
$$
 \sup_{y\ge3}\sum_{\substack{z>R\\ L(z,y)\ne\varnothing}}1/z
                      \ll R^{-\alpha}.                          \tag{7}
$$
Count each site $z$ only once. In $2^r\le z<2^{r+1}$ use
$s=\min(r,t)$. By (6) there are at most $2^{hs}$ parity
words with $h=H_2(1/2+\eta)<1$, using binary entropy
$H_2(a)=-a\log_2 a-(1-a)\log_2(1-a)$. This follows by
bounding each word's probability below by $2^{-hs}$ for
independent bits with success probability $1/2+\eta$.
For $s=r$ each word fixes the starting residue modulo
$2^r$, since lifting by $2^i$ preserves the first $i$
parities and changes the next site by an odd integer.
For $s<r$ the word ends at $y$ and successive inversion
is unique. Summing $2^{hs}$ over $0\le s\le r$ gives
$O(2^{hr})$ sites, proving (7) with $\alpha=1-h$.
The bound for $s=r$ also holds across **all** endpoints
together, since the initial word alone then suffices.

## 3. The adjacent difference

Define
$$
 \begin{aligned}
 G(v)&=\sqrt{2/\pi}\exp(-2v^2),\qquad g(v)=-G'(v)=4vG(v),\\
 F(u)&=g(1/2-u)=\frac{d}{du}G(1/2-u),\\
 u_t&=(J_t(z)-t/2)/\sqrt n,\qquad k_t=j-J_t(z),\\
 Q_{n,t}(z)&=n\big(A_{n-t}(k_t-1,z)-A_{n-t}(k_t,z)\big).
 \end{aligned}
$$
For $t\in L(z,y)$, $t\le n$, some absolute $\beta>0$ gives
$$
 Q_{n,t}(z)=b_z F(u_t)+
 O\left(\frac1z\left(\frac1n+
    \frac{1+t/\sqrt n}{\sqrt n}\exp(-\beta t^2/n)\right)\right). \tag{8}
$$

First, uniformly for $k\in\mathbb Z$ and $m\ge1$,
$$
 p_m(k-1)-p_m(k)=m^{-1}g\left(\frac{k-m/2-1/2}{\sqrt m}\right)
                          +O(m^{-2}).                            \tag{9}
$$
In Fourier inversion on $[-\pi,\pi]$ the multiplier against
$\exp(-i(k-m/2-1/2)s)$ is $2i\sin(s/2)\cos(s/2)^m$.
Replacing it by $is\exp(-ms^2/8)$ on the whole line costs
$O(m^{-2})$ in integral norm. Indeed at small $s$ Taylor
expansion of the sine and log cosine bounds the difference
by $O((|s|^3+m|s|^5)\exp(-bms^2))$ for some $b>0$.
Both tails away from zero are exponentially small. Gaussian
inversion with the negative derivative gives (9).

In (4) keep $a\le n^{1/8}$ and use $P=32$ to discard the
rest, also from $b_z$, at cost $O(n^{-2}/z)$ even after
multiplication by $n$. For $t\le n/2$ take
$m=n-t-a\ge n/3$ for large $n$, $k=k_t-i$ and $s=m/n$.
The main term of (9) multiplied by $n$ becomes
$$
 s^{-1}g((1/2-u_t+v)/\sqrt s),\qquad |v|\le(a+2)/\sqrt n .
$$
On $1/3\le s\le1$, $|v|\le1$, its first derivatives in
$s,v$ are $O(\exp(-\beta t^2/n))$ by (6) and Gaussian
decay. Replace $s,v$ by $1,0$ and sum using (4), including
the first absolute moment in $a$. The error from (9)
is $O(1/(nz))$. This proves (8) for these $t$.
For $t>n/2$, every retained term with $m\ge0$ has
$k-m/2\le\sqrt n/2-\eta t+a/2\le-\eta n/4$ eventually.
The two probabilities are exponentially small by the
binomial tail, or zero off the support, including when
$m=0$. By (6) the proposed main term is exponentially
small too.

The error in (8) is $O(1/(z\sqrt n))$ individually and
$O(1/z)$ summed over all admissible lengths, even with
varying endpoints. Since $|F(u_t)|\ll\exp(-\beta' t^2/n)$
for some $\beta'>0$, we also have
$$
 \sum_{y\ge3}\sum_{\substack{t\in L(z,y)\\t\le n}}|Q_{n,t}(z)|
                       \ll \sqrt n/z .                          \tag{10}
$$
Each length has just one endpoint.

## 4. Repeated visits and the positive maximum

For each $y\ge3$ we have the **one-sided** bound
$$
 \sum_{\substack{t\in L(z,y)\\t\le n}}Q_{n,t}(z)\le K/z
                  \quad\text{for some absolute } K.            \tag{11}
$$
For at most one visit (8) gives even the absolute bound.
If two visits are allowed, $y$ lies on an extra cycle.
Once a whole lap passes the tilt test every subsequent
lap passes, since tilted scores at a given phase increase
by a factor $2^{p_E/16}$. Hence $L(z,y)$ consists of the
first visit $t_0$ and all $t_0+kp_E$, $k\ge1$. Put
$h=(q_E-p_E/2)/\sqrt n>0$. Comparison on each mesh interval
with its left endpoint gives
$$
 \left|\sum_{k\ge0}F(u_{t_0}+kh)
      +\frac{G(1/2-u_{t_0})}{h}\right|
                  \le\int_{\mathbb R}|F'(v)|\,dv.               \tag{12}
$$
Indeed the integral of $F$ from $u_{t_0}$ to infinity is
$-G(1/2-u_{t_0})$. Removing terms with $t>n$ changes the
sum by exponentially little, by the Gaussian bound after
(9). Use $b_z\ge0$ and the summed error in (8) to obtain
(11). The negative term in (12) can grow with $n$.

For $y>B$, (7) and (11) bound the contribution from $z>R$
to $D_n(y)$ from above by $O(R^{-\alpha})$.
For fixed $R$ and sufficiently large $B$, a contributing
$z\le R$ must escape and be permanent. A bounded orbit
has finite range, and a failed tilt test rules out every
later length. For each such $z$ at most one length gives
$y$, and all these $z$ belong to the same component.
Multiples of three have zero main term. Since the maximum
of $F$ is $F(0)=2G(1/2)$, (5) and (8) give
$$
 D_n(y)\le 2C\sup_{E\ \mathrm{escaping}}d_E
                +O(R^{-\alpha})+o_R(1)
$$
uniformly in $y>B$. Here $o_R(1)$ tends to zero with $R$
fixed. Let $R$ grow after $n$.

For a matching lower bound take any escaping component
$E$. Follow one fixed path in it until the first crossing
above $B$. Its new site $y$ satisfies $B<y\le(3B+1)/2$.
All the heads of $E$ through fixed $R$ merge into this
path before that crossing for sufficiently large $B$,
and their finite paths up to merger then stay below $B$.
Their first crossings therefore have the same site.
The times are at most $B$ by distinctness, so $u_t=o(1)$.
The tail in (7) now costs $O(R^{-\alpha})$ in absolute
value since $y$ cannot recur. Letting $n$ and then $R$
grow shows that $D_n(y)\to 2C d_E$ on this choice of sites.
Taking the supremum proves the first limit in (1), with
or without its upper cutoff. If there is no escape the
upper estimate already suffices by nonnegativity.

## 5. The cycle limit and its summed error

Divide by $\sqrt n$. By (7) and (10) the absolute tail from
$z>R$ at each $y\ge3$ is $O(R^{-\alpha})$ uniformly. Consider
one fixed $z$. A failed tilt test leaves only finitely many
lengths. Entry into $\{1,2\}$ leaves only finitely many
visits above two. Both cases vanish in sum norm by (8).
A permanent multiple of three has $b_z=0$, so the summed
error gives the same conclusion. An escaping head has at
most one visit per site, hence contributes $O_z(1/\sqrt n)$
uniformly.

For a head entering an extra cycle, the finite part before
entry vanishes in sum norm. On each cycle site $y$, (8)
and (12) with $u_{t_0}=O_z(1/\sqrt n)$ give the limit
$$
 \frac1{\sqrt n}
 \sum_{\substack{t\in L(z,y)\\t\le n}}Q_{n,t}(z)
    \longrightarrow
          -\frac{C\varpi(\{z\})}{q_E-p_E/2}.
$$
These limits sum absolutely over heads and cycle sites
since $p_E/(q_E-p_E/2)\le1/\eta$. They sum over heads to
$-P(y)$ by L14130. This proves uniform convergence in (2)
by taking $R$ to infinity. Since every fixed site lies
below $B$ eventually, it also proves the second maximum
in (1) and its uncapped version. Positivity of every
component density now gives the stated equivalence.

For the summed error on $[3,B]$, an escaping head has at
most $B$ visits there, so it still contributes $o(1)$ for
fixed $z$. For $z>R$ split the lengths at $r=\lfloor\log_2 z\rfloor$.

* For $t\ge r$, the all-endpoint count after (7) gives a
  reciprocal tail $O(R^{-\alpha})$. Use (10).
* For $t<r$ and $z\le B^A$, the bound per length after
  dividing by $\sqrt n$ is $O(1/(z\sqrt n))$. Counting
  each length at its only endpoint costs
  $O_A((1+\ln B)^2/\sqrt n)$.
* For the remaining $z>B^A$ apply the individual tail at
  each site, at total cost $O(B^{1-A\alpha})$.

Fix $A>1/\alpha$. Let $n$ grow and then $R$. This proves
the second assertion of (2).

Only the first crossing in §4 and the visits of an escaping
head in this section need $B=o(\sqrt n)$, apart from the
logarithmic cost, which vanishes for any polynomial cutoff.
For (c), [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098, sparse visits]]
with its stated inputs gives $O(B^\xi)$ sites through $B$
on every finite simple path, for a fixed $\xi<0.906311$.
Apply this uniformly to finite prefixes of each escaping
path. Under $B^{0.906311}=O(\sqrt n)$ the resulting bound
is $o(\sqrt n)$ at both uses, as required.
