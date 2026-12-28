---
name: theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/_proof
desc: |
  Retain the reversed minimum in the entropy and character
  tests. Stop a walk with a barrier in a strip giving a
  lower bound in one octave. Sieve the difference between
  start and destination and rule out coincident rotations.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/_index|L15885]]. Sections 1 through 3
extend [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_proof|the comparison proof of L13897, Sections 1 through 4]],
using [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|the minimum argument of L13856, Section 2]].
We give the details because a test of the maximum can
distinguish words having the same odd count. In residues
at odd moduli, divide by powers of two using their inverses.

## 1. A trit on a progression with the maximum retained

On a reversed word of fair independent bits $\epsilon_i$
write
$$
 K_l=\sum_{i\le l}\epsilon_i,\quad U_l=2K_l-l,\quad
 m_l=\min_{0\le i\le l} U_i,\quad
 W_l=\sum_{1\le i\le l}\epsilon_i3^{K_{i-1}}2^{-i}.
$$
The chronological maximum is $U_l-m_l$. The affine map
of the chronological word is $x\mapsto 3^{K_l}2^{-l}x+W_l$,
by composition. At a split in reversed order,
$$
 m_{l+s}=\min(m_l,U_l+m'_s),\qquad
 W_{l+s}=W_l+3^{K_l}2^{-l}W'_s,                               \tag{6}
$$
where primes refer to the second part.

First stop at the $j$th one in an infinite fair sequence.
Write $L_i$ for the position of the $i$th one and
$V_j=W_{L_j}$. For $Q$ prime to six let $I_h(j)$ be the
expectation of $I(\pi)=3\sum_{a=0}^2(\pi_a-1/3)^2$
for the conditional distribution $\pi$ of trit $h$ of
$V_j$, counting from one, given
$$
            L_j,\quad m_{L_j},\quad V_j\bmod Q,\quad
                               V_j\bmod3^{h-1}.
$$
For each $B>0$, some $\eta_B>0$ gives
$$
 e\ge1,\qquad e+\log Q\le\eta_B j
       \quad\Longrightarrow\quad \sqrt{I_{j+e}(j)}\ll_B j^{-B}. \tag{7}
$$

Here is the entropy argument with the extra minimum.
Prepending a gap $g$ changes $V$ to $2^{-g}(1+3V)$.
Given the gap and the old data the new minimum is known
by (6), and the next trit is permuted. Splitting after
$r$ ones, reveal both totals, both minima, both residues
at $Q$, and respectively $h-1$ and $h-1-r$ lower trits.
These determine the combined data. The next digits are
conditionally independent and add with a unit multiplier
and a fixed carry. Since $I$ is twice the squared modulus
of the first nontrivial Fourier coefficient on three points,
convolution multiplies the two informations and divides
by two. Forgetting information decreases the mean by
convexity. Hence
$$
 I_{h+1}(j+1)\le I_h(j),\qquad
 I_h(j)\le I_h(r)I_{h-r}(j-r)/2
                       \quad(1\le r<\min(j,h)).                \tag{8}
$$

For $r$ ones let $N=\max(0,\lceil(L_r-\log Q)/\theta\rceil)$.
L13897, proof Section 1, bounds the average entropy deficit
of the first $N$ trits given $L_r,V_r\bmod Q$ by
$O(\log(2r))$, uniformly in $Q$. Its estimate uses
equiprobable gap compositions given $L_r$ and recovery of
the gaps from $2^{L_r}V_r$ and $L_r$. Adding $m_{L_r}$
increases this deficit by at most
$\mathbb E\log(L_r+1)\le\log(2r+1)$. The entropy chain rule
and $\log 3-H(\pi)\ge I(\pi)/(6\ln 2)$ for entropy in bits
therefore give
$$
             \sum_{11v<h\le12v} I_h(10v)\ll\log(2v)
                         \qquad(\log Q\le v/2).
$$
Indeed $N<12v$ costs exponentially little for $r=10v$,
by the lower tail of a sum of positive geometric gaps of
mean two and $12\theta+1/2<20$. The event is known from
$L_r$ and $I\le2$.

For fixed $e$, $F_h=I_h(h-e)$ decreases weakly for $h>e$.
Average over this same range of $h$ and use (8) with
$r=10v$ to get $F_{12v}\ll F_v\log(2v)/v$ for $v>e$,
$\log Q\le v/2$. Iterate $b>2B+1$ times, $b$ integral,
starting at $v=\lfloor(j+e)/12^b\rfloor$. Taking
$\eta_B=1/(4\cdot12^b)$ proves (7) by $F_v\le2$. The mean
absolute mass error in making the next trit uniform and
independent of the data is at most $\sqrt{I}$ by
Cauchy–Schwarz, with $I$ here denoting the mean information.

Let $q=3^v Q$ be odd with $(Q,6)=1$. For an index $u$
uniform on any $2^r$ consecutive integers and $qu+d$
positive throughout, the law of
$$
                         (u\bmod3,Z_r(qu+d))                   \tag{9}
$$
is within $O_B(r^{-B})$ in summed absolute mass of uniform
on three points times its second marginal if
$\log q\le\alpha_B r$ for a sufficiently small $\alpha_B>0$.
Indeed adding $2^j$ to a start fixes $j$ parities and changes
the site at date $j$ by the odd integer $3^{J_j}$. By induction
each word occurs once since $q$ is odd. For count $k$ the
endpoint is the representative of $3^k2^{-r}d+W_r\bmod q3^k$
in $3^k2^{-r}(qu_0+d)+[0,q3^k)$, where $u_0$ starts the
block, except for a possible crossing at the right. Since
$W_r\le(3/2)^k-1$, for $k\ge r/3$ a crossing requires the
last $2^{-r/3}$ fraction of indices up to rounding. Smaller
counts have exponentially small probability.

For given $k\ge r/3$ the word subprobability equals the
gap law multiplied by $2^{L_k-r}[L_k\le r]$. This factor
is bounded by one. The remaining zeros are known from the
total, so the minimum in (7) determines $m_r$ together
with $L_k,k$. The representative $y$ uses only the lower
$k+v$ trits and the residue at $Q$. Off a crossing,
$$
             u\equiv Q^{-1}
               \frac{2^r(y-W_r)-3^k d}{3^{k+v}}\pmod3 .
$$
This permutes the next trit. Use (7) with $e=v+1$ and
exponent $B+1$, say $\alpha_B=\eta_{B+1}/6$. Sum over
$k$ and restore the actual endpoint and index on the
exceptional set to obtain (9). One can replace $r$ in
$Z_r$ by any later date because the triple determines
all later triples.

## 2. Moduli prime to six

For every $B>0$ there exists $\beta_B>0$ such that, with
$\log Q\le\beta_B l$ and $(Q,6)=1$,
$$
 \|\mathcal L(W_l\bmod Q,K_l,m_l)
     -\mathcal U_Q\otimes\mathcal L(K_l,m_l)\|_1\ll_B l^{-B}.  \tag{10}
$$
Here $\mathcal U_Q$ denotes uniform mass. Take $Q>1$
since the other case is immediate. Put $\mathrm e(x)=e^{2\pi i x}$
and $\chi(x)=\mathrm e([x]_Q/Q)$ using the least residue.
Write
$$
 F_l=\sup_{a\ne0\bmod Q,\ |\psi|\le1}
      |\mathbb E[\chi(aW_l)\psi(K_l,m_l)]|.
$$
For fixed frequency the supremum over complex tests is the
mean absolute conditional expectation of the character given
the two data, by choosing a phase separately at each pair.
Equation (6) gives $F_{l+s}\le F_l F_s$. After a first
piece the new frequency is $a3^{K_l}2^{-l}\ne0\bmod Q$,
and the expectation over the continuation after removing
the first character depends only on $K_l,m_l$.

### Short pieces

Assume $\log Q\le l/2$. Take a nonzero centered integer
representative $a$ and $d=1+\nu_2(a)\le l/2+1$. For
$d\ge2$, reducing the last division by two modulo $Q$ gives
$$
          \chi(aW_d)=(-1)^{\epsilon_d}\mathrm e((a/Q)W_d).   \tag{11}
$$
Indeed $a/2^{d-1}$ is odd and $2^dW_d$ has last bit
$\epsilon_d$. Use a piece of $d$ bits followed by two
extra bits. When the extra bits are zero, interchanging
the mixed orders $01,10$ at positions $d-1,d$ preserves
the count and minimum of the piece. The extra zeros descend
below both intermediate values and do not change $W_d$.
The signs in (11) oppose. The offsets differ by
$3^{K_{d-2}}2^{-(d-2)}/4$, whose mean is $1/4$.
Thus the mixed cases together cost at most $\pi/16$ using
$|a/Q|\le1/2$ and $|\mathrm e(t)-1|\le2\pi|t|$, including
the weight $1/4$ of each order. Equal bits cost at most
$1/2$.

For $d=1$ use two bits followed by two extra bits.
With the extra bits zero the mixed phases differ in turns
by $(a/Q+j)/4$ modulo one, where $j$ is odd because
$4\mid a+jQ$. Their distance modulo one is at least $1/8$.
The bound is then $(1+\cos(\pi/8))/2$. Take $\rho<1$
the larger of this and $1/2+\pi/16$. Using the trivial
bound on all other choices of extra bits gives the fixed
contraction $1-(1-\rho)/4$ in both cases.

### A long piece

For $d\ge l^{4/5}$ use (11) with no extra bits.
Set $u=\lfloor d/2\rfloor$. Replacing $W_d$ by $W_{d-u}$
in the real rotation costs
$O(((1+\sqrt3)/(2\sqrt2))^{d-u})$ by (6),
$|\mathrm e(t)-1|\ll\sqrt{|t|}$, and the bounded square-root
moment of a fair offset in L13897, proof (7). Reveal the
first $d-u$ bits and the count and minimum of the last $u$.
By (6) these determine the whole test. It suffices to show
$$
 \mathbb E|\mathbb E[(-1)^{\epsilon_u}\mid K_u,m_u]|
                           \ll u^{-1/2}.                      \tag{12}
$$

Let $p_v(j)=2^{-v}\binom v{(v+j)/2}$, zero at invalid
indices, and $G_v(j)=p_v(j)-p_v(j+2)$. Reflection at the
lower barrier and subtraction of consecutive barrier laws
give
$$
 \Pr(U_u=s,m_u=-b)=G_u(s+2b)\quad(b\ge0,\ s\ge-b).
$$
The boundary $s=-b$ contributes at most
$\sum_{b\ge0}G_u(b)=O(u^{-1/2})$ by telescoping and Stirling.
Otherwise the minimum was attained earlier. For fixed
$j=s+2b$ the possibilities are $b=0,\ldots,j-1$. The
two incoming masses are $G_{u-1}(j-1)/2,G_{u-1}(j+1)/2$.
Summing the absolute differences gives, with $v=u-1$,
$$
 \frac12\sum_{h\ge0}(h+1)|p_v(h)-2p_v(h+2)+p_v(h+4)|.
$$
For $v\ge1$ the binomial ratio $(v-h)/(v+h+2)$ on the
support gives a bound $O(p_v(h)(1/v+h^2/v^2))$ for the
second difference. Indeed subtract successive first
differences $2p_v(h)(h+1)/(v+h+2)$, using that the
coefficient changes by $O(1/v)$. The first and third
absolute moments are $O(\sqrt v)$ and $O(v^{3/2})$ by
the second and fourth moments $v$ and $3v^2-2v$.
This proves (12), including $u=1$ by the trivial bound.
Thus the long piece costs $O(l^{-2/5})$.

### From characters to summed masses

At each successive frequency apply the short test until
the first long test or $\lceil C\ln l\rceil$ short tests.
The latter contract by at least a factor $l^{-1}$ for
large enough fixed $C$. The short pieces use
$O(l^{4/5}\ln l)=o(l)$ bits and a long piece still fits.
At each step the continuation, with previous data fixed,
is a test of the current pair bounded by the largest of
the remaining bounds over its possible values. Induction
backwards gives $F_l\ll l^{-2/5}$. Splitting into a fixed
number $h$ of nearly equal pieces with $2h/5>E$ gives
$F_l\ll_E l^{-E}$ whenever $\log Q\le l/(3h)$.

Put $s=\lceil\log Q\rceil$ and $H=l^{2B+4}$. Keep the
first $s$ reversed bits with $W_s\le H$, losing
$O(H^{-1/2})$ by the same moment. Given a pair
$\nu=(K_s,m_s)$ realized by $N_\nu$ words, let $\mu_\nu$
be the conditional subprobability of the retained residue.
At fixed count $2^sW_s$ determines the word. Its parity
reads the last bit, which tells whether to subtract
$3^{K_s-1}$ and decrement the count before halving.
Thus each atom is at most $(1+2^s H/Q)/N_\nu$.
Character orthogonality gives
$$
 \mathbb E_\nu \sum_{a\bmod Q}|\widehat\mu_\nu(a)|^2
       \le Q(s+1)^2 2^{-s}(1+2^s H/Q)
       \ll (s+1)^2(1+H),
$$
using at most $(s+1)^2$ pairs with weights $2^{-s}N_\nu$.
Condition also on the independent pair in the second piece.
By (6) each Fourier coefficient gains the conditional
character of that piece at frequency $a3^{K_s}2^{-s}$.
For nonzero $a$ its mean squared modulus is at most
$F_{l-s}$ since the modulus is at most one. By orthogonality
and Cauchy–Schwarz the mean distance to uniform of equal
mass is at most
$$
                 O\big((s+1)\sqrt{(1+H)F_{l-s}}\big).
$$
Use $E=4B+10$ and choose $\beta_B$ small enough for
$l-s\ge l/2$ and the corresponding frequency estimate.
Restore the lost mass on both sides and combine the pairs
to get (10).

## 3. Comparing individual odd classes

Fix $A,c$ from (1). Put $B=A+3$,
$r=\lfloor\min(1,c)(\log Y)/8\rfloor$, and $s=\lfloor r/2\rfloor$.
Choose $\varepsilon>0$ so small that for all large $Y$,
$q=3^v Q\le Y^\varepsilon$ implies
$$
 \log q\le\alpha_B r,\qquad \log Q\le\beta_B s,\qquad
 v\le r/6,\qquad q2^{2r}/Y\le Y^{-1/2}.
$$
Test the triple at time $t$ against any function bounded
in modulus by one. Represent the starts by a half-open
interval $I$ of length $Y$. Sum on one class $R\bmod q$
dividing by $Y/q$, a change of $O(q/Y)$ from probability
normalization. In each child use its real length divided
by $q$ as normalizer. Keep the count and maximum to date.
Together with the remaining triple these determine the test
by concatenation.

For current interval $I'$ and class $R'$ the even images
are the class $R'/2\bmod q$ in $I'/2$. The odd images are
the class $(3R'+1)/2\bmod 3q$ in $(3I'+1)/2$, exactly
by inverting the branch. In the odd child first take only
the class modulo $q$. The stronger requirement selects one
trit of its progression index. Tile the indices by blocks
of length $2^r$. In the first $r$ levels the real length
divided by $q$ is at least $2^{-r}Y/q$, so the remaining
block and rounding cost $O(q2^{2r}/Y)$ relatively. Since
$t\ge2r$, use (9) on each complete block to replace the
selection by weight $1/3$ at normalized cost $O_B(r^{-B})$.
The even and odd weights after replacement are $1/2$ and
$(3/2)/3$. Errors over $r$ levels therefore total
$O_B(r^{1-B}+rq2^{2r}/Y)$.

There remains a fair chronological word of length $r$,
with $k$ ones and offset $W_r$ in reverse notation, and
a sum in
$$
 3^k2^{-r}I+W_r,\qquad y\equiv3^k2^{-r}R+W_r\pmod q.
$$
Remove the shift in the real interval only. At most
$O(1+W_r/q)$ points change, giving normalized error
$O(q2^r/Y)$ since $W_r<3^k$. The resulting function of
the count, maximum, and class has modulus at most
$1+O(q2^r/Y)$.

Keep the reversed pair of count and minimum on the first
$s$ chronological bits and the entire remaining word.
These determine the full maximum. Except with exponentially
small probability the second piece has at least $v$ ones,
by its binomial law. On that event the class modulo $3^v$
depends only on the second piece. Modulo $Q$ the offset
of the first piece enters with a unit coefficient. Apply
(10) to it jointly with its pair. By independence of the
second word and the Chinese remainder theorem the resulting
law is independent of $R$ at cost $O_B(s^{-B})$ plus
the exceptional probability. This compares every class
with the same law. Taking their mixture and then the
supremum over tests proves (1).

## 4. A lower bound in one octave

Fix $C$ as on the card. Multiplying the ratios along one
lap gives
$$
 0<\lambda=\sum_{u\in C,\ u\ {\rm odd}}\log(1+1/(3u))
                  <\log(29/20)<3/4
$$
by [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]. As $u\ge3$ here, $P/K\le\log(10/3)<2$.
Thus $\delta=(2K-P)/P$ is bounded below by an absolute
positive constant. On the two-sided periodic walk the
running maximum over the past is finite and increases by
one at exactly the departures from records. It gains
$\delta P$ in one lap. Write $b=\lambda/(\gamma P)$,
so that $a_*=b/\delta$.

We only need a lower count in the interval $(X/2,X]$.
For its logarithmic upper endpoint $B=\log X$ put
$F=p^{1/10}$. Let a fair walk $h_i$ start at zero with
increments $+1$ for even and $-1$ for odd. Set
$$
 V_i=B-\gamma i-\theta h_i/2,\qquad
 \sigma=\min\{i:V_i\le F\},\qquad
 \tau=\min\{i:h_i=-1\}.
$$
Before killing, the walk must stop by
$\lceil(B-F)/\gamma\rceil<p$. Write
$P_0(t,H)=\Pr(\sigma=t<\tau,h_t=H)$. At a stop put
$V=B-\gamma t-\theta H/2$, $s=p-t$. Then
$$
 \frac{|B_w|}{X}
 =\sum_{t,H}P_0(t,H)2^{-V}
    \sum_{2^{V-1}<y\le2^V}
      [T^s y=w,\ S_s(y)=H,\ M_s(y)\le H]+O(p^{-2}).           \tag{13}
$$

To see this, use the inner normalized test at each current
date $i$ and allowance $h_i$. The even images halve the
interval and give half the next test at $h_i+1$. Odd steps
at zero allowance contribute nothing. Otherwise odd images
are the class two modulo three in the interval with new
log size $V'=V_i+\theta-1$ translated by $1/2$. Removing
this translation costs $O(2^{-V_i})$. There are
$p-i-1\ge V_i/\gamma-1$ steps left since $h_i\ge0$ and
$p\ge B/\gamma$. Thus (1) with $q=3$ applies to the
remaining triple on that interval of consecutive integers,
with any fixed inverse power of $V_i$ in the error.
Rounding the class proportion costs $O(2^{-V_i})$.
The odd multiplier is then $(3/2)/3=1/2$, with allowance
$h_i-1$. Taking an inverse power greater than 30 absorbs
all errors over $p$ dates since $V_i>F$ and the weights
at each date sum to at most one. This proves (13).

We need only the following range of stopping cells,
with $v=a\delta/b>0$ fixed,
$$
 \begin{gathered}
 F-3/4\le V\le F,\qquad t=p+O_{C,a}(\sqrt p),\qquad
 H/\sqrt p\to v,\qquad H\equiv t\bmod 2,\\
                         P_0(t,H)\gg_v p^{-1}.                \tag{14}
 \end{gathered}
$$
For the bound reverse the last $d=\lfloor p^{1/5}\rfloor$
steps. Earlier log sizes must exceed $F$, so the reversed
partial sums of the decrements $1,1-\theta$ must exceed
$F-V$. There is an absolute positive probability that all
these sums exceed $3/4$. Indeed for a decrement $Z$ choose
$\eta>0$ small with $\rho=\mathbb E\exp(-\eta Z)<1$ by
positive drift. Force a fixed number $j$ of initial
decrements equal to one. The conditional probability of
any subsequent failure is at most
$e^{-\eta(j-3/4)}\sum_{i\ge1}\rho^i<1/2$ for large fixed
$j$. The unconditional probability of any failure at
a reversed date beyond $d$ is $O(\rho^d)$ by the same
exponential estimate.

For each acceptable final piece the required earlier
height at $u=t-d$ is $h=H+O(d)$ of the right parity.
All heights on that piece are positive since $d=o(H)$.
Reflection at $-1$ gives mass
$$
       2^{-u}\binom u{(u+h)/2}\frac{2(h+1)}{u+h+2}
                            \gg_v p^{-1}
$$
for survival to $h$, by Stirling. Independence, followed
by subtraction of the exponentially small late failure
bound, proves (14). At $v=1$ the lower constant is absolute.

Let $d_C$ be the natural density of the basin of $C$.
By [[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_proof|L14207, Section 3, (7)]],
$d_C\gg\lambda$ with an absolute constant, since the log
drop there is $\lambda\ln 2$. Choose finitely many states
in this basin carrying at least $d_C/2$ of the limiting
law of the state at the first minimum of $2^{i/128}T^i y$.
This is possible by [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]] since the
basin is invariant. Applying that law at both ends gives
$\gg d_C2^F$ integers
$$
                       2^{F-1}<y\le2^{F-3/4}
$$
with one of these states. The minimum occurs by date
$128F$ since $T^i y\ge1$. Thus every retained $y$ first
visits $w$ by some date $r=O_C(F)$, uniformly at large $p$.

For this $y$ choose $s=r+jP$ and $H=S_s(y)$, $t=p-s$.
The resulting expression
$$
 V=B-\gamma p+s-\theta J_s(y)
   =B-\gamma p+r-\theta J_r(y)+j\lambda
$$
lies in $[F-3/4,F]$ for $\gg1/\lambda$ integers $j$,
with an absolute constant since $\lambda<3/4$. All are
positive for large $p$. They satisfy
$$
 s=(a/b)\sqrt p+O_{C,a}(F),\qquad
 H=\delta s+O_C(F)=v\sqrt p+O_{C,a}(F).
$$
Here and below the threshold allows the bounded log offset.
The parity in (14) holds since $p$ is even. Before the
first visit the maximum is $O_C(F)<H$, and on the remaining
laps every suffix ending just before $w$ has nonnegative
excess by the record property. Thus $M_s(y)\le H$.
Our interval for $y$ lies inside every required octave in
(13). Distinct $j$ give distinct dates, so keeping just
these nonnegative terms gives
$$
               |B_w|/X\gg_v d_C/(p\lambda)\gg_v 1/p.         \tag{15}
$$
This gives the required absolute lower constant at $a=a_*$
without an asymptotic formula for the endpoint law.

## 5. The full denominator tests

For $x\in B_w$ the $n$th departure is from $w$, hence odd,
and $T^n x=z$. Append $i$ laps from $z$. The resulting
word has $k_i$ ones in $n_i$ steps. Its affine carry is
$$
 c_i=2^{n_i}z-3^{k_i}x>0,
 \qquad
 \frac{c_i}{D_i}=z-\frac{3^{k_i}}{D_i}(x-z)=r_i.
$$
The carry is positive since it starts at zero, each even
branch preserves it, and an odd branch at date $j$ triples
it and adds $2^j$. Uniformly in $i\ge0$,
$$
             3^{k_i}2^{-n_i}=(3/2)2^{-\gamma p-i\lambda}.
$$
Thus $D_i\sim2^{n_i}$ and $r_i>0$. We have
$r_i\equiv z\bmod3^{k_i}$ and
$r_i-x=2^{n_i}(z-x)/D_i$, so $r_i\equiv x\bmod2^{n_i}$.
Two odd-denominator rationals congruent modulo $2^h$ for
$h\ge1$ have the same parity and their images are congruent
modulo $2^{h-1}$. Thus the word of $r_i$ is as claimed,
and composing gives $T^{n_i}r_i=r_i$. Since $x-z\asymp X$
for large $n$, this proves (5).

As $D_i$ is prime to six,
$$
              \gcd(D_i,c_i)=\gcd(D_i,x-z).                    \tag{16}
$$
The denominator is unchanged by $T$, since the odd branch
adds the denominator to three times the numerator, and
neither two nor three divides this denominator. If the
denominator is $D_i$, the period is exactly $n_i$. Indeed
a proper repetition with $h\ge2$ copies would give a
denominator at most $2^{n_i/h}-3^{k_i/h}<D_i$ by the same
fixed point formula.

For every fixed $E>0$ take $\varepsilon>0$ sufficiently
small. On the interval $(X/2,X]$ of $Y\sim X/2$ integers,
(1) at time $p$ with exponent $E+2$ gives, for every odd
$q\le X^\varepsilon$,
$$
 \frac{\#\{x\in B_w:x\equiv z\bmod q\}}{|B_w|}
                 =\frac{1+O_{E,C,a}(n^{-E})}{q}.              \tag{17}
$$
Indeed $\log Y\asymp n$ and we can shrink the exponent
to fit $Y$ in (1). The event defining $B_w$ depends only
on the triple. Divide the absolute error by its probability
$\gg_{C,a}1/n$ using (15), and use class proportion
$1/q+O(1/Y)$.

For an integer $D$ prime to six first keep just its prime
divisors $q\le Q$. Write $S$ for their reciprocal sum.
Inclusion and exclusion through two successive orders
$r,r+1$ bound the fraction avoiding those primes above
and below. If $Q^{r+1}\le X^\varepsilon$, apply (17) to
each squarefree product. The total error is
$O_{E,C,a}(n^{-E}e^S)$ since $\prod(1+1/q)\le e^S$.
The two truncated reciprocal sums enclose $\prod(1-1/q)$
by the same inequalities applied to uniform residues modulo
the prime product. The gap is at most $S^{r+1}/(r+1)!$.
Each larger prime costs at most $X/Q+1$ starts and at
most $1/Q$ in replacing the product by $\varphi(D)/D$.

For $D=D_0<2^n$ there are at most $n$ primes, so
$S\le1+\ln(n+1)$ by ordering. Take $Q=n^{A+5}$,
$r=\lceil(\ln n)^2\rceil$, and $E=A+4$. The product bound
holds since $\log(Q^{r+1})=O_A((\ln n)^3)$. The gap is
smaller than every inverse power by the factorial bound.
The remaining prime costs divided by $|B_w|$ are
$O_{C,a}(n^2/Q+n^2/X)$ by (15). This proves (2).

For use in both counts we record the elementary bound
$$
                  \prod_{q\le U}(1-1/q)^{-1}\ll\ln U
                     \qquad(U\ge 2),                          \tag{18}
$$
over primes. Indeed $\sum_{q\le U}(\ln q)/q\le2\ln U$
by taking logs of $\lfloor U\rfloor!$ and using
$\lfloor U/q\rfloor\ge U/(2q)$. Replacing $1/q$ by
$q^{-1-1/\ln U}$ costs $O(1)$ in the log of the product
by the mean value theorem. The latter product is at most
$\sum_{m\ge1}m^{-1-1/\ln U}\le1+\ln U$.
In particular $\varphi(D_0)/D_0\gg1/\ln n$, since the
primes above $n$ dividing $D_0$ have reciprocal sum at most
one. At $a=a_*$ the sets $B_w$ are disjoint and there
are $\delta P\gg P$ of them. Equations (2) and (15) give (3).

Now take $D=\prod_{i=0}^L D_i$. There are at most
$\log D\le\sum_{i=0}^L n_i=O_C(L^2)$ prime divisors.
Use $Q=L^4$. Larger primes have reciprocal sum
$O_C(L^{-2})$ and cost $O_C(L^2(X/Q+1))$ starts, negligible
relative to (15) even after multiplication by any fixed
power of $n$. Thus (18) gives
$$
             \varphi(D)/D\gg1/\ln Q\gg(\ln n)^2/n
$$
with absolute constants at large $n$. Also $S\le2\ln n$
since $e^S$ is bounded by the reciprocal product.
Take $E=7$ and $r=\lceil100\ln n\rceil$. Now
$\log(Q^{r+1})=O(n/\ln n)$ and
$(eS/(r+1))^{r+1}\ll n^{-20}$. The fraction with all
denominators full is $\varphi(D)/D+O_{C,a}(n^{-5})$.
Summing as for (3) proves (4).

## 6. Distinction up to rotation

Take two starts $x,x'$ at the same index $i$ giving points
$r_i,r'_i$ on the same cycle, with corresponding successors
$z,z'$. Equality of points implies $x=x'$ by congruence
modulo $2^{n_i}$ and $X<2^{n_i}$. Otherwise interchange
them if necessary so that $T^t r_i=r'_i$ for
$1\le t\le n_i/2$. Let $2^t r'_i=3^j r_i+c$ with integer
carry $c$ and $j\le t$. By (5),
$$
 A=2^t z'-3^j z-c\equiv0\pmod{3^{k_i}},\qquad
 \frac{|A|}{3^{k_i}}
 \le(2^t+3^j)\frac{X}{D_i}
 \ll X2^{-\gamma n_i}=o(1).
$$
Hence $A=0$. Substituting the formulas for the points gives
$2^t(x'-z')=3^j(x-z)$. Consequently $x\equiv z\bmod2^t$.
The first $t$ departures of $x$ follow $z$, and $T^t z=z'$
by $A=0$ and the same carry.

If $t\ge P$, the first $P$ steps of $x$ have excess
$2K-P>0$, impossible since $p\ge P$ for large $n$. If
$t<P$, the segment from $z$ to $z'$ ends with a strict
increase of the running maximum on the periodic walk,
as $z'$ follows a record. Its excess is therefore positive
as well. In both cases $M_p(x)=0$ is contradicted.

Finally fix $n$ and the finite list in (4). Every $x-z$
is nonzero. Take a positive common multiple of $q-1$ over
all primes $q\ge5$ dividing one of these differences,
using one for an empty list. Translating $i$ by any positive
multiple of this number preserves $D_i$ modulo each such
prime by Fermat's theorem. By (16) it preserves every
full denominator test. The period, localization, and
rotation arguments hold uniformly for every $i\ge0$ with
a full denominator, proving the assertion on translates.
