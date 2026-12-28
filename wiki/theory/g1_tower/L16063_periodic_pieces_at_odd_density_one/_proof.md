---
name: theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/_proof
desc: |
  Subtract the fixed point at each phase and weight by the even
  count and the fixed denominator. A grid places changes early
  in each shift. Divisibility propagates equal sums to late
  dates where the digits can be recovered.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/_proof

***

Use [the statement's notation](_index.md). Division by $c$
preserves parity, keeps the denominator odd, and conjugates
the map to the case $c=1$. It also sends $-c$ to $-1$.
Work in that case and write $x=r/v$ with $v>0$ odd, so that
$v x_t$ is integral at every date. All logarithms are binary.
Set $g=\log(3/2)$, with $1/2<g<3/5$ by squaring and taking
fifth powers.

## 1. Signed growth and an integer recurrence

No two states coincide. Otherwise the word would become periodic,
and $e(t)=o(t)$ would force it to be eventually all ones.
At the start $s$ of an all-ones tail one has
$x_{s+j}+1=(3/2)^j(x_s+1)$. Integrality of $v(x_{s+j}+1)$
for all $j$ would give $x_s=-1$. Since bounded intervals contain
only finitely many multiples of $1/v$, we have $|x_t|\to\infty$.
On odd steps at sufficiently late dates,
$$
 \log|x_{t+1}|-\log|x_t|=g+\log|1+1/(3x_t)|=g+o(1).
$$
The even increment is $-1$, so $\log|x_t|=gt+o(t)$.
In particular the error is $o(m)$ uniformly for $m\le t<6m$.

Take a minimizing partition of this window for a cap $P\le\sqrt m$.
Write $k$ for its number of internal cuts. Continue each periodic
word in both directions. In any phase, a full period of length
$p\le P$ with $K$ ones composes by its prescribed branches to
$$
 z\longmapsto (3^K z+C)/2^p,\qquad
 C=\sum_{i:\,\text{bit }i=1}2^i3^{\#\text{ ones after }i}
      \le p3^{p-1},
$$
where positions start at zero. The fixed point
$C/(2^p-3^K)$ has absolute value at most $P3^P$.
The denominator is nonzero and odd. By composition the next
branch sends this point to the fixed point at the next phase.

Let $r_t$ be the fixed point for the current phase of the piece
at $t$. Take $D$ to be the product of $|2^p-3^K|$, one factor
per piece. Thus $Dr_t$ is integral and $\log D=O((k+1)P)$.
Define
$$
 Z_t=v\,3^{e(t)} D(x_t-r_t),\qquad
 A=1+e(6m)+(k+1)P+\log(2m).
$$
These are integer $Z_t$. Since $P3^P=2^{o(m)}$, the reference
has negligible magnitude compared with $|x_t|$ throughout
the window. Hence
$$
             \log|Z_t|=gt+o(m)+O_x(A).                        \tag{3}
$$

For consecutive dates in the window let $r'_{t+1}$ be the
continuation of the old reference, even at a cut. On an odd
step differences are multiplied by $3/2$. On an even step they
are halved and the weight gains a factor of three. Consequently
$$
 2Z_{t+1}=3Z_t+\delta_{t+1},\qquad
 \delta_{t+1}=2v\,3^{e(t+1)}D(r'_{t+1}-r_{t+1}).                \tag{4}
$$
The old reference still has a denominator dividing $D$.
Therefore the errors are integers, of magnitude at most
$2^{O_x(A)}$, and can be nonzero only at cuts.

## 2. Aligning the cuts

Clearly $R=R(m)\to\infty$. If (1) fails, along a subsequence
there is a fixed $0<\eta<1$ with
$k\le(1-\eta)\log R/\log 100$. Put $Q=\lceil R^{\eta/3}\rceil$.
Consider $100^k+1$ vectors, indexed by $0\le j\le100^k$, with
coordinates the fractional parts of $jQ(c'-m)/(5m)$ over the
cut dates $c'$. Divide each coordinate into $100$ equal
intervals. Two vectors occupy one box. Multiplying the positive
index difference by $Q$ gives an integer $q$ with
$$
 Q\le q\le Q100^k=O(R^{1-2\eta/3})=o(R).
$$
With $M=5m/q$, each cut is within $M/100$ of some
$m+jM$ with integer $j$. For $k=0$ take $q=Q$.

Now $M\to\infty$ and $M=o(m)$. Also $A=o(M)$ because
$$
 \frac{q(1+e(6m))}{m}\le\frac qR,\qquad
 \frac{q(k+1)P}{m}=O(m^{-1/6}\log m),\qquad
 \frac{q\log(2m)}m=o(1).
$$
In particular (3) gives $\log|Z_t|=gt+o(m)$ uniformly.

## 3. Propagating an equality

Put
$$
 n=\lfloor 2q/5\rfloor,\quad L=q-n-1,\quad
 h=\lfloor M/50\rfloor,\quad r=\lceil M/25\rceil,
$$
$$
 s_i=\lfloor m+(i+1)M\rfloor-h\quad(0\le i<n),\qquad
 t_l=\lfloor l M\rfloor\quad(0\le l\le L).
$$
Each $s_i+t_l$ precedes $m+(i+l+1)M$ by at least $h$
and less than $h+2$. The grid index ranges from $1$ to $q-1$,
so all samples are inside the window for large $m$.
An interval from one sample to the next shift, excluding the
first sample and including the second, can meet only the cut
neighborhood at its first grid point. Indeed $h>M/100$
eventually. Since $h+2+M/100<r$ eventually, all errors lie
within its first $r$ steps.

For $l<L$ set $b=t_{l+1}-t_l=M+O(1)>r$, independent of $i$.
Iteration of (4) at $s=s_i+t_l$ gives
$$
 2^b Z_{s+b}=3^b Z_s+3^{b-r}E_{il},\qquad
 E_{il}=\sum_{j=1}^r2^{j-1}3^{r-j}\delta_{s+j}.
$$
The weights sum to $3^r-2^r$, so $|E_{il}|\le2^{r\log 3+O_x(A)}$.

For integer digits $0\le u_i<B=\lfloor 2^{9M/10}\rfloor$ form
$X_l(u)=\sum_{i<n}u_i Z_{s_i+t_l}$. If $X_l(u)=X_l(u')$,
then $2^b$ divides $\sum_i(u_i-u_i')E_{il}$ because $3^{b-r}$
is odd. The magnitude of this sum is at most
$$
 nB\,2^{r\log 3+O_x(A)}
     \le 2^{(9/10+(\log 3)/25)M+o(M)}<2^b
$$
by $\log n=O(A)$ and $\log 3<8/5$.
Thus the sum vanishes, giving $X_{l+1}(u)=X_{l+1}(u')$.
An equality at $l=0$ persists through $l=L$.

## 4. Recovering the digits

Take the last shift $t=t_L$ and set
$$
 S=s_{n-1}-s_0=2m+O(M),\qquad
 \lambda_i=(3/2)^{s_i-s_0},\qquad W=Z_{s_{n-1}+t}/\lambda_{n-1}.
$$
Since $(q-n)M=3m+O(M)$, we have
$\log|W|=g(s_0+t)+o(m)=4gm+o(m)$.
For $s=s_i+t$, solve (4) backwards from $w=s_{n-1}+t$.
This gives
$$
 Z_s=(2/3)^{w-s}Z_w
        -\frac13\sum_{j=1}^{w-s}(2/3)^{j-1}\delta_{s+j}.
$$
The first term equals $\lambda_i W$. The absolute error weights
sum to at most one. Thus equality at the last shift implies
$$
 \left|\sum_{i<n}(u_i-u_i')\lambda_i\right|
 \le nB\,2^{O_x(A)}/|W|=2^{-4gm+o(m)}<2^{-S}
$$
since $4g>2$. The sum vanishes as its denominator divides $2^S$.
After multiplying by $2^S$, the coefficient of digit $i$
is $3^{s_i-s_0}2^{s_{n-1}-s_i}$. Reducing modulo
$2^{s_{n-1}-s_{n-2}}$ determines the last digit because
its coefficient is odd and the modulus exceeds $B$.
Subtract that term and divide by the same power of two.
Every adjacent spacing is $M+O(1)$, so iteration recovers
the entire list.

Thus $X_0$ takes $B^n$ distinct integer values. Their count
has logarithm $9m/5+o(m)$ since $nM=2m+O(M)$. But
$s_{n-1}\le3m$, so all these integers have magnitude at most
$nB\,2^{3gm+o(m)}=2^{3gm+o(m)}$. Allowing both signs gives
at most $2^{3gm+o(m)}$ choices, a contradiction since $3g<9/5$.
This proves (1).

## 5. Runs separated by fixed gaps

Restart after the finite prefix, preserving rationality and
the odd denominator. Any such word with $a_j\to\infty$ has
$e(t)=o(t)$ since the mean block length tends to infinity and
the gaps have fixed length $d$. There are infinitely many
even bits, so the orbit cannot reach $-1$.

First take the eventually nondecreasing case. For fixed
$0<\epsilon<1$ and large $J$ with $a_J\le(\log J)^2$, take
disjoint windows $m\le t<6m$ for $m=6^i$ between $J^\epsilon$
and $J/6$. All blocks meeting these windows have index at most
$J$ and length at most $a_J+d\le\sqrt m$ for large $J$.
All are past the onset of monotonicity. Consecutive blocks of
equal length form a periodic piece. Hence each window has at
least $k(m,\lfloor\sqrt m\rfloor)$ internal changes, all increases.

Taking $\epsilon=1/2$ and using (1) gives at least one change
per window eventually, so $a_J\gg\log J$ for all large $J$,
including the omitted $a_J>(\log J)^2$. This gives
$e(t)=O(t/\log t)$. Indeed if $s$ blocks are complete by $t$,
then $e(t)\le d(s+1)$, and for $s>\sqrt t$ the last half of
these blocks have total length $\gg s\log t$. For $s\le\sqrt t$
the estimate is immediate.

Now $R(m)\gg\log m$. For each fixed $\epsilon$ the same windows
require at least $(1-o(1))\log\log J/\log 100$ increases apiece,
uniformly by (1) since $m\ge J^\epsilon$. There are
$(1-\epsilon)\log J/\log 6+O(1)$ windows. Summing these
disjoint counts and letting $\epsilon$ decrease to zero proves
(2). The omitted $J$ again satisfy the bound directly.

Finally take $d=1$ and $a_j=2\lfloor\log j\rfloor+(j\bmod 2)$.
For $2^b\le j<2^{b+1}$, $b\ge1$, the blocks are repetitions
of the word $1^{2b}0\,1^{2b+1}0$ of length $4b+3$.
Write $\tau_b$ for the starting date of block $2^b$.
The preceding blocks each have length at most $2b$, so
$\tau_b<2b\,2^b$. The next $2^b$ blocks each have length
at least $2b+1$, hence $\tau_{b+1}>2\tau_b$.
At most three such boundaries lie in any window $m\le t<6m$.
Every block meeting the window has index at most $6m$, so the
periods used have length at most $4\log(6m)+3\le\sqrt m$
eventually. This gives at most three cuts, contradicting (1).
It also explains the long repetitions in this example. A shift
by $4b+3$ matches for more than $\tau_b-(4b+3)$ steps,
exceeding $g(\tau_b+4b+3)+O(1)$ for large $b$.
