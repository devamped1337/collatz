---
name: theory/models_computation/L15364_local_counts_for_confined_powers/_proof
desc: |
  Pair two returns at marked dates in the strict language.
  Record the nonzero carries on strips and one intervening
  gap. Count the records by subsets to control every sublinear
  loss of digits. A determinant suffices for the subexponential bounds.
created: 2026-12-26T09:44:08Z
updated: 2026-12-26T09:44:08Z
---

# theory/models_computation/L15364_local_counts_for_confined_powers/_proof

***

We prove [[theory/models_computation/L15364_local_counts_for_confined_powers/_index|L15364]]
using the lift and grammar in
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|L15362(a,b)]]
and the weighted interval lemma of
[[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_index|L14334 for the binary case]].
All logarithms without a base are natural. Write
$e(x)=\exp(2\pi i x)$ and let $\|x\|$ be distance to an integer.

## 1. Cancellation at marked positions

For arbitrary real phases $z_0,\ldots,z_{N-1}$, let $B$ count
the indices with $\|z_i\|\ge1/(p+q)$. Call these phases
large. We claim
$$
 \left|\frac{1}{|\mathcal A_N|}\sum_{d\in\mathcal A_N}
      e\left(\sum_{i<N}z_i d_i\right)\right|
 \ll \exp(-B/4500).
 \tag{1}
$$
For $q=8$ the modulus factors into $|\cos(\pi z_i)|$.
The inequality $1-|\cos(\pi z)|\ge2\|z\|^2$ follows from
the chord bound on the sine. Here $2/17^2>1/4500$.

### Returns for the strict language

Now $q=2$. Put $r=2/3$. Starting at $b_0=1$ form
$P_i=\lfloor b_i/r\rfloor$ and $b_{i+1}=b_i/r-P_i$.
A word read from state zero has a unique parsing into complete
returns and one possibly empty unfinished prefix. The return
of length $l\ge1$ exists when $P_{l-1}=1$ and consists of
the first $l-1$ letters of $P$ followed by zero. An unfinished
prefix of length $l$ consists of the first $l$ letters of $P$.

Normalize each word of length $l$ by weight $r^l$. Complete
returns have length law $f_l=P_{l-1}r^l$, since
$$
 F_j=\sum_{l=1}^j f_l=1-r^j b_j\longrightarrow1.
$$
Take independent successive lengths with this law. Let $U_j$
be the probability of a return boundary at date $j$ counting
the initial boundary, so $U_0=1$. For $j\ge1$,
$$
 U_j=\sum_{l=1}^j f_l U_{j-l}
       \ \ge\ \prod_{i=1}^j F_i.
$$
Indeed in the induction every $U_{j-l}$ is at least the
product through $j-1$. The first eight digits are $10100000$.
Thus $F_1=F_2=r$ and $F_3=\cdots=F_8=26/27$. For the tail
use $1-F_i\le r^i$ and bound one minus a product by the sum
of the losses. At every date, including the first eight,
$$
 U_j\ge r^2(26/27)^6(1-3r^9)>a,\qquad a=3/10.
 \tag{2}
$$

### Pairing complete returns

Discard the last two indices and greedily mark the earliest
remaining large phase, skipping the next 31 indices each time.
This gives $m\ge(B-2)/32$ marks with successive distances at
least 32, the last at most $N-3$. When a return boundary hits
a mark $i$, the next three digits can be $000$ or $100$, both
ending at a boundary. Combining these two terms before using
the triangle inequality saves at least
$$
 2r^3(1-|\cos(\pi z_i)|)\ge g,\qquad g=4r^3/25
$$
in total weight, since the two suffix sums are identical.

Put $\lambda=1-ag/2>1/2$, $C=12/(ag)$. For any suffix
starting from state zero with $m$ marks in it, the modulus
of its sum weighted by $r^{\text{suffix length}}$ is at most
$C\lambda^m$. For $m=0$ use $|\mathcal A_l|\le3r^{-l}$.
For the induction let $i$ be the first mark. Read returns up
to the first boundary at or beyond $i$. If it is exactly $i$,
continue to the first boundary at or beyond $i+3$ and pair
the two paths above. Otherwise stop at that first boundary.

First consider branches reaching their stopping boundary by
$N$. Their combined absolute prefix weights are at most $1-ag$.
Indeed the unbounded sequence of returns has total probability
one, and by (2) reaches $i$ with probability at least $a$.
The paired paths always fit. Paths overshooting $N$ can be
discarded. Unfinished prefixes are accounted for separately.

If exactly $j$ later marks precede the stopping boundary,
the induction bound on the suffix is $C\lambda^{m-1-j}$.
A mark exactly at the boundary still belongs to the suffix.
For $j\ge1$ the last return starts by $i+2$, so its length
$l$ is at least $32j-2$. For each $l$ there are at most $l+3$
possible starts, each reached with probability at most one,
and the return costs at most $r^l$. Thus after factoring out
$C\lambda^{m-1}$ the excess from $\lambda^{-j}-1$ is at most
$$
 \begin{aligned}
 &\sum_{l\ge30}(l+3)r^l\,2^{(l+2)/32}\\
 &\quad\le 2\sum_{l\ge30}(l+3)(11/16)^l < ag/4 .
 \end{aligned}
 \tag{3}
$$
Here $(33/32)^{32}>2$, and the last sum without the factor
two is $v^{30}(33+v/(1-v))/(1-v)$ at $v=11/16$.

Finally a word can end in an unfinished prefix before the
stopping procedure has produced a boundary. Its last boundary
is at most $i+2$, leaving length $l\ge32(m-1)+1$. At each
such length the preceding returns cost at most one in total,
and there is just one unfinished prefix. Summing $r^l$ costs
at most $3\lambda^{m-1}$ since $r^{32}<\lambda$. Hence the
full bound is at most
$$
 C\lambda^{m-1}(1-ag+ag/4+3/C)=C\lambda^m.
$$
This proves the induction. Now $r^N|\mathcal A_N|\ge1$ and
$ag/64=1/4500$, giving (1).

## 2. Carries and Fourier coefficients

For each word the allowed starts form one class modulo $q^N$,
and the classes are distinct. In fact iteration gives
$$
 M_0\equiv s\sum_{i<N}p^{-1-i}q^i d_i\pmod{q^N}.
 \tag{4}
$$
Let $\mu_N$ be uniform on these classes divided by $q^N$
on the circle. Write $\widehat\mu_N(f)=\int e(fx)\,d\mu_N(x)$.

For integer $f$ and $1\le j\le N$ put $A_j$ equal to the representative of
$f p^{-(N+1-j)}$ modulo $q^j$ in $[-q^j/2,q^j/2)$, and set
$$
 x_j=A_j/q^j,\qquad Y_j=p^{N+1-j} A_j.
$$
By (4) the phase on digit $i$ is $s x_{N-i}$ modulo one.
The carries
$$
 c_j=q x_{j+1}-p x_j\quad(1\le j<N)
$$
are integers since $A_{j+1}\equiv p A_j\bmod q^j$.
Their absolute values are at most $p$. A nonzero carry forces one
of its two phases to have distance at least $1/(p+q)$ from
an integer. Each phase occurs at most twice. Let $K(f)$
count the nonzero carries. We have
$$
 |\widehat\mu_N(f)|\ll\exp(-\gamma K(f)),\qquad
 \gamma=\begin{cases}
  1/9000&q=2,\\
  1/100&q=8 .
 \end{cases}
 \tag{5}
$$
For $q=2$ this follows from (1). At $q=8$ use the product
of cosines and
$$
 K(f)\le\sum_j c_j^2\le17^2\sum_j x_j^2
$$
by the triangle inequality in Euclidean norm. Integrating
$\tan t\ge t$ on $[0,\pi |x_j|]$ for $|x_j|<1/2$ gives
$|\cos(\pi x_j)|\le\exp(-\pi^2 x_j^2/2)$, also true at
the endpoint. Now $\pi^2/(2\cdot17^2)>1/100$.

## 3. Comparing frequencies on a progression

Let $Z\to\infty$, $Z=o(N)$, $T=\lceil\exp(4Z)\rceil$.
Fix arbitrary integers $v,u$ with $u$ odd. Consider the
frequencies $f_t=v+ut$ for $0\le t\le T$. Write
$x_i(t),c_i(t),K_t$ for the associated phases, carries,
and counts. Put
$$
 d=\min\{j\ge1:q^j>2T\},\qquad R=\ln(N/d).
$$
Here $d=4Z/\ln q+O(1)$ and $R\to\infty$.

For distinct $t,t'$ put $y_i=x_i(t)-x_i(t')$. We have
$|y_i|\le1$ and
$$
 g_i=p y_i-q y_{i+1}=c_i(t')-c_i(t)\in\mathbb Z.
$$
For $w=\log_2 q$, the reduced denominator of $y_i$ is
$2^{wi-v_2(t-t')}$ when the exponent is positive. Indeed in
the difference of the two residues $A_i$ the frequency offset
cancels and both $u$ and the modular inverse are odd.

Use the following fact on indices $[m,(C+1)m)$ when the
denominator of $y_m$ is $2^a$ with $wm/2\le a\le wm$.
Partition the indices into intervals of length at most $L$.
For $m/L$ sufficiently large, at least $\eta\ln(m/L)$
intervals $[i,j)$ are active, meaning
$$
 \sum_{l=i}^{j-1}g_l(q/p)^{l-i}\ne0.
$$
For $q=8$ use
[[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_proof|L14334, Sections 1 to 3]]
with $C=10^5$, $\eta=10^{-4}$. For $q=2$ use the
[[theory/models_computation/L15364_local_counts_for_confined_powers/activity|degree-two argument]]
with $C=500$, $\eta=1/500$.

**Separation of two indices.** Put $h=\lfloor v_2(t-t')/w\rfloor$.
After dropping the first $h<d$ phases the denominator exponent
at new index $m$ is between $wm-w+1$ and $wm$.
Apply the fact with $L=1$ on disjoint blocks beginning at
$m=\lceil\sqrt N\rceil(C+1)^j$, $j\ge0$,
$(C+1)m\le N/2$. There are $\gg\ln N$ blocks since the
remaining length is at least $N/2$ eventually. Each gives
$\gg\ln N$ nonzero differences. Thus
$$
 K_t+K_{t'}\gg(\ln N)^2.
$$
Remove an index of least $K_t$. Every remaining index has
$K_t\ge c_0(\ln N)^2$ for an absolute $c_0>0$.

## 4. Counting sparse records

We use the two lists of
[[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_proof|L14334, Section 5]]
and count their entries as subsets. The saving from this
choice matters when $R$ grows very slowly.

Fix a remaining class $K_t=K$. Put
$$
 L=\lceil\sqrt{Nd}\rceil,\qquad m_0=\lceil\sqrt{NL}\rceil.
$$
Mark strips of $d$ consecutive residues modulo $L$ in the
carry indices, with the same offset in each period. Choose
for each $t$ an offset marking at most $Kd/L$ nonzero entries.
Such a choice exists by averaging over all $L$ offsets.
Record the offset and the positions and signed values of
the marked nonzero carries. Choose the least $t_*$ in each
group with this same first record as its representative.

For $t\ne t_*$ use the differences in Section 3 with $t'=t_*$.
All marked $g_i$ vanish. At most $2K$ differences are nonzero.
For $m=m_0(C+1)^j$, $j\ge0$, $(C+1)m\le N$, the denominator
condition holds since $v_2(t-t_*)<wd=o(m_0)$. Partition each
block by strips and intervening gaps, clipping at the ends.
Both $\ln(N/m_0)$ and $\ln(m_0/L)$ are $R/4+o(1)$. There
are at least $R/(5\ln(C+1))$ blocks eventually, each with
$\ln(m/L)\ge R/5$. Every active interval is a gap. Drop the
first two and last two intervals of the partition so each
remaining gap has a full strip on each side. At least
$\eta R/5-4\ge\eta R/6$ active gaps remain per block.
Thus there are at least $B=\beta R^2$ disjoint active gaps,
where
$$
 \beta=\begin{cases}
 10^{-5}&q=2,\\
 2\cdot10^{-7}&q=8 .
 \end{cases}
$$
Indeed $\eta/(30\ln(C+1))>\beta$ in both cases. Choose one
such gap with at most $2K/B$ nonzero differences. Record its
endpoints and the positions and signed values of those entries.
Use a separate flag for the representative.

**Why the lists identify the frequency.** Suppose two
nonrepresentatives $t,t'$ have the same records. Both use
$t_*$. Write $y_i,g_i$ for the differences from the
representative at $t$, and $y'_i,g'_i$ for those at $t'$.
With $l=t-t_*$ and $l'=t'-t_*$, the number
$$
 D_i=l'y_i-l y'_i
$$
is integral because the phases modulo one depend affinely on
the index. Also $|D_i|\le2T$. Along each flanking strip,
$qD_{i+1}=pD_i$, so $q^d$ divides the initial value. Since
$q^d>2T$, both strips have zero values through their endpoints.
Therefore for the recorded gap $[a,b)$, $D_a=D_b=0$.
The arrays $g_i$ and $g'_i$ agree there, so
$$
 0=p(D_a-(q/p)^{b-a}D_b)
    =(l'-l)\sum_{i=a}^{b-1}g_i(q/p)^{i-a}.
$$
Activity gives $l=l'$ and hence $t=t'$.

**Summing by subsets.** The offset, endpoints, and flag have
$O(N^3)$ possibilities. Each list entry consists of its list
number, a position, and a nonzero signed value. There are at
most $100N$ possible entries in all since $|c_i|\le9$ and
$|g_i|\le18$. Their order is recovered by sorting positions
within each list. The total number $j$ of entries satisfies
$$
 j\le Kd/L+2K/B\le3K/B
$$
eventually since $d/L\le\exp(-R/2)$. Thus a subset of size
$j$ costs at most $\exp(-\gamma Bj/6)$ from half the exponent
in (5). Sum the other half over $K\ge c_0(\ln N)^2$. The
geometric tail absorbs the polynomial factor, so, dropping
a largest modulus instead of the term of least $K_t$ if desired,
$$
 \begin{aligned}
 \sum_{t=0}^T{}' |\widehat\mu_N(f_t)|
 &\le e^{-c_1(\ln N)^2}
       (1+e^{-\gamma B/6})^{100N}\\
 &\le \exp\big(-c_1(\ln N)^2+100N e^{-\gamma B/6}\big)
 \end{aligned}
 \tag{6}
$$
for some absolute $c_1>0$. The prime omits a single largest
term. All choices were uniform in $v,u$.

## 5. Smoothing a progression

Use $A=10^5$, $W=N\exp(-A\sqrt{\ln N})$. For $Z=W$ we have
$R=A\sqrt{\ln N}+O(1)$, and $\gamma\beta A^2/6>1$ in each
case. Thus $100N e^{-\gamma B/6}=o(1)$ and (6) has size at
most $\exp(-c(\ln N)^2)$ for some absolute $c>0$.
For general $Z\to\infty$, $Z=o(N)$,
$$
 N e^{-\gamma B/6}=d\exp(R-\gamma\beta R^2/6)=o(Z).
$$
This gives both Fourier estimates.

An integer progression $I$ with $H\le q^N$ terms and odd
step has distinct residues. Multiply by the inverse step $u$
modulo $q^N$ and translate to obtain consecutive residues.
Apply this permutation also to the allowed starts, then divide
by $q^N$. The new probability has Fourier moduli
$|\widehat\mu_N(ut)|$. In (6) with $v=0$ we can omit $t=0$.
The desired relative count $B_N(I)/|\mathcal A_N|$ is the
mass of an arc of length $D=H/q^N$ cut between grid points.

The kernel $T^{-1}|\sum_{j=0}^{T-1}e(jx)|^2$ has integral
one and Fourier weights $(1-|t|/T)_+$. Away from zero it is
bounded by $1/(4T\|x\|^2)$ by the sine bound. Its mass outside
$\|x\|\le\epsilon=T^{-1/2}$ is therefore $O(\epsilon)$.
Enlarge and shrink the arc by $\epsilon$ at each end, stopping
at the full or empty circle. Convolution with the kernel gives
an upper and a lower bound for the indicator up to this tail
error. Indeed on the original arc translations by at most
$\epsilon$ stay inside the enlargement, and outside the arc
they miss the contraction. Each Fourier coefficient of either
indicator is bounded by its length. Consequently
$$
 \left|\frac{B_N(I)}{|\mathcal A_N|}-D\right|
 \ll\epsilon+(D+2\epsilon)
           \sum_{t=1}^{T}|\widehat\mu_N(ut)|.
 \tag{7}
$$
For $D\ge e^{-Z}$ we have $\epsilon/D\le e^{-Z}$. Taking
$Z=W$ proves (a), since $W/(\ln N)^2\to\infty$. For (b)
use $Z=n\ln q$ and $D=e^{-Z}$. Equation (7) gives the upper
bound with factor $\exp(o(n))$. For each fixed step the exact
mean over initial residues is $D|\mathcal A_N|$ by counting
each position separately. This gives the lower bound.

## 6. A shorter proof for all odd steps

Part (b) and the general $\exp(o(Z))$ bound in (c) need
no active interval lemma or polynomial construction. Use
$T=\lceil\exp(4Z)\rceil$ and $h=\lceil\log_q T\rceil$,
so $h\to\infty$ and $h=o(N)$. Take any odd $u$ and any
integer $v$. For $0\le t\le q^h$ use $A_j,Y_j,c_j$ from
Section 2 at frequency $v+ut$.

Call $a$ bad if two distinct indices have the same carries
on $[a,a+b)$, where $b=h+2$, $1\le a\le N-b$. Put
$m=N+1-a$, $z=a+b$. Write $E$ for the difference of
**indices**, so the frequency difference is $uE$.
The differences of the $A_j$ multiply by $p$ at each step,
so the difference $Y$ of the $Y_j$ is constant through $z$.
At the two ends,
$$
 \begin{gathered}
 p^m\mid Y,\qquad Y\equiv uE\pmod{q^z},\\
 0<|Y|<p^{m-b}q^z,\qquad 0<|E|\le q^h.
 \end{gathered}
$$
Since $u$ is odd and $z>h$, $q^z$ cannot divide $uE$.
The strict upper bound uses the half-open representatives.

At an adjacent bad start $a+1$ take any such pair $Y',E'$.
Then $YE'-Y'E\equiv uEE'-uE'E\equiv0\bmod q^z$.
It is also divisible by $p^{m-1}$. Its absolute value divided
by $p^{m-1}q^z$ is less than $q^h p^{1-b}(1+q/p)<1$, so
coprimality gives equality to zero. Thus all chosen ratios
$Y/E$ along a run of bad starts agree. For a run from $a_0$
to $t_0$, the first ratio in modulus is at least
$p^{N+1-a_0}/q^h$ and the last is below
$p^{N+1-t_0-b}q^{t_0+b}$. Consequently
$$
 (1-\log_p q)(t_0+b)<a_0+h\log_p q.
$$
This is impossible for $a_0\ge2h$ and $t_0+b=32a_0$ since
$p^{61}>q^{64}$ in both cases. Each segment $[a_0,32a_0)$
with $a_0=2h\cdot32^j$, $j\ge0$, $32a_0\le N$, therefore
contains a length-$b$ block identifying $t$.

There are $J=\lfloor\log_{32}(N/(2h))\rfloor\to\infty$
such disjoint segments. In (5) keep only the chosen blocks
and apply Hölder with all powers $J$. For each block, the
strings are distinct in $[-p,p]^b$. A string with $k$
nonzero entries contributes $e^{-\gamma Jk}$ after raising
the block weight to power $J$. Sum over all strings, including
the zero string, and take the product of the $J$th roots.
This gives
$$
 \sum_{t=0}^{T}|\widehat\mu_N(v+ut)|
 \ll (1+2p e^{-\gamma J})^b\le\exp(o(Z))
$$
since $b=O(Z)$ and $J\to\infty$. This proves the general
bound in (c) even before omitting a term. Using (7) with
$Z=n\ln q$ gives (b) as in Section 5. This argument does
not yield the stronger decay in (c) at $Z=W$.
