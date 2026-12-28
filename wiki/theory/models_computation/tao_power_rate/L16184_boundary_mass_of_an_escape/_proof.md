---
name: theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/_proof
desc: |
  Telescope the delay equation at a cut, read the same sum modulo
  powers of two, and test the spectral gap with normalized tails.
  Recurring transitions constrain the boundary masses.
tags: []
sources: []
created: 2026-12-27T10:45:16Z
updated: 2026-12-27T10:45:41Z
---

# theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/_index|L16184]].
Logarithms are natural unless a base is indicated.

Take a binary sequence $b_i$ with $m_i=3^{b_i}/2$, and put
$J_{it}=\sum_{l=0}^{t-1}b_{i+l}$. In a native sequence $x_i$ are positive
integers, $b_i=x_i\bmod2$ and $x_{i+1}=(3^{b_i}x_i+b_i)/2$. An escape is a
trajectory tending to infinity. We use the transfer equation (1), delay
recurrence (2) for $D_i=4x_i+2$, residual (3), and finite cost bound (6) of
[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_proof|L16182]].
For a ray $P_i$ let $\delta(P_i)$ sum $\log(1+1/(3x_j))$ over all odd
departures $j\ge i$.

## 1. The scalar amplitude

On the half-line starting at $i$, write
$$
 h_{i,0}=1,\qquad h_{i,t}=\prod_{j=0}^{t-1}m_{i+j}^{-1}
 =2^t/3^{J_{it}},\qquad H_i=\sum_{t\ge0}h_{i,t}.
$$
The positive line of (1), meaning the line $(1,1)$, has wave amplitudes
$\sqrt{h_{i,t}}$ for unit initial amplitude. It has zero indefinite flux. Its
ordinary squared norm in the scalar line coordinate is $H_i$. Define the
bounded half-line operator
$$
 (A_i f)_t=f_t-\sqrt{m_{i+t}}f_{t+1},\qquad t\ge0,
$$
on square-summable sequences with $\|f\|^2=\sum |f_t|^2$. The triangle
inequality gives norm at most $1+\sqrt{3/2}$. The energy $\|A_i f\|^2$ is the
quadratic form of $A_i^*A_i$. Its zero mode, if present, is unique up to scale
by the first-order recurrence. When $H_i<\infty$, its normalized mass at the
cut is
$\mu_i=1/H_i$. Equivalently this is the squared length of the projection of the
endpoint basis vector onto the kernel.

### 1.1. A real norm and a binary lattice condition

On any native escape all $H_i$ are finite and
$$
 \log\left(1+\frac{H_i+1}{4x_i}\right)=\delta(P_i),\qquad
 \frac{H_i}{x_i}\longrightarrow0,
 \tag{19}
$$
where $P_i$ is the ray from that cut. The real norm terms on the left can thus
be used directly in (6) for disjoint unit-rooted rays. For a bounded native
orbit $H_i=\infty$ for every cut.

Multiply (2) by $h_{i,t+1}$ and telescope to obtain
$$
 \sum_{t=0}^n h_{i,t}=h_{i,n}D_{i+n}-4x_i-1 .
 \tag{20}
$$
Also $h_{i,n}x_{i+n}=x_i\exp(\delta_{i,n})$ by multiplication of the actual
step ratios, where $\delta_{i,n}$ counts odd costs through date $i+n-1$. On an
escape these costs sum finitely by (6), even with a finite initial prefix. As
$x_{i+n}\to\infty$, $h_{i,n}\to0$. Passing to the limit in (20) proves (19),
including the little-oh statement since the tails of a convergent nonnegative
series go to zero. For a bounded orbit the repeated cycle has $\prod m_j<1$ by
multiplying its exact step ratios around a lap, so the $h$'s grow geometrically
at successive returns. This proves the dichotomy.

**Exact converse for abstract layers.** The same series always has a binary
reading $\widehat H_i$, defined by stable residues modulo each $2^k$. All
denominators are odd and terms from $t=k$ onward vanish modulo $2^k$. An
equality to an ordinary integer means equality for every such modulus. The
condition for the bit string to come from a positive integer $x$ is precisely
$$
 \widehat H_0=-4x-1 .
 \tag{21}
$$
Necessity follows from (20). For sufficiency the binary residues satisfy
$\widehat H_i=1+(2/3^{b_i})\widehat H_{i+1}$ and $\widehat H_i\equiv3\bmod4$
from the first two terms. Given $\widehat H_i=-4x_i-1$, the recurrence yields
$\widehat H_{i+1}=-3^{b_i}(2x_i+1)$ (divide the congruence modulo $2^{k+1}$ by
two). Its residue 3 modulo 4 forces $x_i\equiv b_i\bmod2$. Rearranging gives
$\widehat H_{i+1}=-4x_{i+1}-1$ with the native positive integer successor.
Induction proves (21). In particular an eventual bit period on a native orbit
repeats a binary reading, hence repeats a state, since unequal integers cannot
agree modulo arbitrarily large powers of two.

Together, $H_0<\infty$ and (21) are equivalent to a native escaping start for
the proposed word. We cannot rule out this joint behavior. Using only the real
norm would also admit the all-odd word, with $H_i=3$ and $\widehat H_i=3$ at
every cut. Equation (21) would then require $-1$.

## 2. Isolation of the zero mode

Assume $H_0<\infty$. This implies finiteness at every cut by the positive
series. Say the mode has a gap if some $g>0$ satisfies
$$
 \|A_0 f\|^2\ge g\|f\|^2
 \quad\text{for every } f\perp(\sqrt{h_{0,t}})_{t\ge0}.
 \tag{22}
$$
This gap refers only to the specified energy operator at zero frequency.

A gap exists exactly when $M=\sup_i H_i<\infty$. In that case one can take
$$
 g=\frac{(1-\sqrt{1-1/M})^2}{M}.
 \tag{23}
$$

Write $h_t=h_{0,t},\ W_i=\sum_{j\ge i}h_j=h_i H_i$. If $M$ is finite,
$W_{i+1}\le(1-1/M)W_i$ so $h_t/h_j\le M(1-1/M)^{t-j}$ for $t\ge j$. For
$r=A_0 f$, iteration gives
$$
 f_t-f_0\sqrt{h_t}=-\sum_{j<t}\sqrt{h_t/h_j}\,r_j .
$$
Take the norm by summing over positive lags, each a shift of $r$ with entries
multiplied by factors at most $\sqrt M(1-1/M)^{(t-j)/2}$. The geometric sum is
at most $\sqrt M/(1-\sqrt{1-1/M})$. One can first bound every finite truncation
and pass to the supremum. For orthogonal $f$, the left norm is at least
$\|f\|$, proving (23).

Conversely take the mode truncated to $t\ge i>0$ and divide by $\sqrt{W_i}$.
Its energy is $h_{i-1}/W_i=m_{i-1}/H_i$ by the single jump. Its squared
projection onto the full normalized mode is $W_i/W_0\to0$. Subtracting this
projection leaves the energy unchanged. Along a subsequence with $H_i\to\infty$
these tests disprove (22).

## 3. How many different masses must recur?

Use the half-open bins $[j\epsilon,(j+1)\epsilon)$ for $j\ge0$. Count a bin
only if $\mu_i$ lies in it infinitely often. Let $k=k(\epsilon)$ denote that
count. It is finite since $H_i\ge\sum_{t\ge0}(2/3)^t=3$.

For a native escape the following alternatives hold.

**Gapped case.** At every width $\epsilon>0$ we have
$$
 2 M^2\epsilon\,54^{2k}\ge1 .
 \tag{24}
$$

**Recurrent positive masses.** If the gap vanishes and $\liminf H_i<\infty$,
then $k(\epsilon)$ is at least a positive constant times $\log(1/\epsilon)$ for
sufficiently small $\epsilon$.

**Vanishing masses.** Otherwise $H_i\to\infty,\ \mu_i\to0$. In this case
$\liminf (\log x_n)/n=0$ and $\liminf J_{0n}/n=\log2/\log3$.

In particular the mass can never converge to a positive number on a native
escape. The quantitative part of (24) uses the binary coding of periodic near
returns.

**Proof of (24).** Keep the recurrent bins as vertices. Put a directed edge
labeled $b$ when the move occurs infinitely often with this bit. A finite
prefix removes all transient vertices and moves. The graph is strongly
connected because every vertex is seen arbitrarily late after any other. Choose
any base vertex, simple paths $L_v$ from it to $v$ and $R_v$ back, empty at the
base. Examine all nonempty closed words
$$
 L_v R_v,\qquad L_v\,e\,R_w\quad(e:v\to w).
$$
Lengths are at most $2k$. At least two have distinct infinite periodic
repetitions. Indeed if all repetitions equal one stream, each nonempty word is
a prefix whose length is a period. Every such length is a multiple of the
shortest positive period $d_0$, by division with remainder and periodicity. The
lengths of the two types of words imply $|L_v|+1\equiv |L_w|\bmod d_0$ on every
edge, including the empty base paths. Each edge label is the stream bit at
position $|L_v|$ starting at zero. Every walk then reads a periodic stream from
its starting phase. This contradicts (21) and escape.

Use the backward maps $F_b(u)=1+2u/3^b$, so $H_i=F_{b_i}(H_{i+1})$. Within one
bin the $H$'s differ by at most $M^2\epsilon$, by subtracting reciprocals.
Choose $u$ at the midpoint of the infimum and supremum of attained $H$'s in the
base bin. For a closed word of length $l$, choose an actual pair for each edge.
At each internal splice the error is at most $M^2\epsilon$, and at either base
endpoint the distance to $u$ is at most half that. Under backward composition
the error at the splice after $t$ edges is multiplied by the product of their
slopes.

Let the word have $j$ ones and prefix slopes $h_t=2^t/3^{J_{0t}}$. Thus
$|F_{b_0}\circ\cdots\circ F_{b_{l-1}}(u)-u|$ is at most
$M^2\epsilon(1/2+\sum_{t=1}^{l-1}h_t+h_l/2)$. The composition has fixed point
$$
 U=\frac{\sum_{t=0}^{l-1}h_t}{1-h_l}.
$$
Dividing the error by $|1-h_l|$, and multiplying numerator and denominator by
$3^j$, bounds the distance to $U$ by $6^l M^2\epsilon$. Here is an explicit
check of this constant. For $j\le l-1$, use $\sum_{t=0}^l2^t<2^{l+1}$,
$3^j\le3^{l-1}$, and $|3^j-2^l|\ge1$. For $j=l$ all $h_t=(2/3)^t$, so the
parenthesis is $5/6$ at $l=1$ and less than 3 for $l\ge2$, in either case at
most $2^l$.

The denominator of $U$ divides $|3^j-2^l|\le3^l$ and is odd. The fixed point
itself equals the binary reading of the periodic stream by summing the
geometric progression modulo each power of two. Distinct streams have distinct
readings. In fact each tail reading is $3\bmod4$, so the next bit is recovered
from the current reading modulo 8 by $1+(2/3^b)3\bmod8$, respectively 7 or 3.
The next reading is then determined by the recurrence. Hence the two selected
fixed points differ by at least $3^{-4k}$ by cross multiplication. Both are
within $6^{2k}M^2\epsilon$ of the same base midpoint. This proves (24).

**Remaining alternatives.** With unbounded $H_i$ but finite liminf, choose
$b>0$ below $\limsup\mu_i$. Masses fall arbitrarily close to zero and return
above $b$ infinitely often. Since $H_{i+1}=m_i(H_i-1)\le(3/2)H_i$, each
downward crossing of $b4^{-j}$ lands in $[(2/3)b4^{-j},b4^{-j}]$. For levels
above $4\epsilon$ these intervals are separated by more than $\epsilon$, and
each contains infinitely many readings, hence meets a recurrent bin. This
proves the stated order. If $H_i\to\infty$, then $W_{i+1}/W_i=1-1/H_i\to1$.
Averaging log ratios gives $\log W_n=o(n)$. If $\liminf (\log x_n)/n>0$, then
by the bounded cost and $h_n=x_0\exp(\delta_{0,n})/x_n$, the $h_n$ have an
exponentially decreasing upper bound. Summing that bound gives exponential
decay of $W_n$, a contradiction. This proves zero lower speed. Taking logs of
the same identity gives the assertion about the lower odd frequency. The
argument allows intermittent high peaks and gives no matching upper speed in
this case.

## 4. Edited paths

The
[[theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/evidence/_index|finite check]]
gives arrival at 1 from $M=10^{12}+3$ in 162 shortcut steps. Replacing the
single successor of $M$ by $M$ gives a repeated odd layer, periodic delay $-2$
and one-step error $-2(M+1)$. Its squared scalar norm is $H_0=3$, so its norm
is $\sqrt3$. Agreement at every other integer cannot justify (19) on this
altered orbit. More generally any changed successor $y$ shifts the delay by
$4(y-T(M))$ relative to the native one. If an integer-valued deterministic
one-point edit has an escaping orbit, the orbit visits the edited point at most
once and its remaining tail is native. This control by itself does not
construct an escaping integer trajectory. Moving into another state space would require
checking the integer condition there as well.

### 4.1. Congruence-preserving escape

Take either $Q=-1,\ m=2$, or $Q=2^s w>0$ with $s\ge0$ integral and $w$ odd and divisible by three
and $m=2^{s+1}$. Here $m$ is a modulus. At an odd $x\ge5$ prime to three with
$x+1=mu$, take
$$
 F(x)=T(x)+Q\,1_{\{u\ {\rm odd}\}},\qquad T(x)=(3x+1)/2 .
$$
For the signed rule the outputs are the odd one of $T(x),T(x)-1$, both choices
before parity selection being units modulo three. For positive $Q$ the change
preserves the output modulo $Q$. In either case $T(x)+1=3mu/2$ proves the next
site again satisfies the entry conditions. For $Q>0$ one has $F(x)+1=2^s(3u+w\,1_{\{u\ {\rm odd}\}})$, divisible by
$2^{s+1}$. The outputs satisfy $3F(x)\ge4x$, since the smallest possible image
is $(3x-1)/2$ and $x\ge5$. Such a chain can start beyond any fixed verification
range, leaving all sites off the chain unchanged. The edits recur infinitely
because a native odd run decreases the power of two dividing $x+1$ by one at
every step. Their nonzero errors in (3) are $4Q$.

For positive $Q$ and an odd input $x$ prime to three, a preliminary link can choose
$y=T(x)+kQ,\ 0\le k<m$ so that $T^s(y)\equiv-1\bmod m$. The first $s$ parities
agree by the residue proof and the final values vary by $3^j w k$ with $j$ odd
departures, an odd slope. This gives exactly one choice, including at $s=0$.
This is a finite arithmetic comparison. Joining such a link to a prescribed
tail in a single map would also require consistent successors at any repeated
sites. The finite check covers 420 links and 70 chains of 128 steps, with
4518 edits on the chains.

Every cut on the prescribed tail has $H_i=3,\ \mu_i=1/3$. A finite prefix
preserves boundedness of the $H_i$, so the mode has a gap by (23). Exactly one
bin recurs at every resolution. This violates (24) at small enough width even
if labels are hidden. The binary reading on the tail also forces $x_i=-1$. Thus
existence of a square-summable wave, its isolation, and arbitrary fixed
congruence checks all fail individually as native tests. The mass criterion
separates these prescribed tails. It need not separate an arbitrary aperiodic
edit, and says nothing about possible escapes on untouched native paths.

The norm identity uses the cost bound only for native paths. A family of
overlapping cuts on one ray cannot be added as disjoint rays in (6). The gap
criterion itself holds for arbitrary words with finite $H_0$. No argument here
excludes simultaneous real summability and the full positive integer reading
(21).
