---
name: theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/_proof
desc: |
  Use the distribution of departure digits and the height
  bands of the endpoints to bound the conditional entropy
  of a sum. Include a nonlinear version on full segments.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:30:17Z
---

# theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/_proof

***

For the [claim](_index.md) we prove the entropy
inequalities directly, beginning with the effect of the
two endpoints on the binary digits of a uniform site.

Use the positive shortcut $T(x)=(3^e x+e)/2$ with $e=x\bmod 2$.
A segment consists of $N$ distinct consecutive sites
$x_0,\ldots,x_{N-1}$. They need only be distinct within this
list. Write $h$ for binary entropy, $H$ for Shannon entropy
in bits, and use binary logarithms except for $\ln$. Put
$$
 p=1/\log 3,\qquad u=2p-1,\qquad
 h_*=h(p),\qquad \gamma_k=h((1-u^k)/2)/h_* .
$$

Take $k\ge2$ possibly different segments of the same size
$N$, and independent uniform sites $X^{(j)}$ from the
respective segments. For any nonzero real $a_j$,
$$
               H\left(\sum_{j=1}^k a_j X^{(j)}\right)
                    \ge \gamma_k\log N-O(1).                     \tag{S}
$$
The constant is absolute. The number of different sums is
therefore at least a constant times $N^{\gamma_k}$.
For example $\gamma_2=1.04910\ldots$ and
$\gamma_3=1.05243\ldots$. This applies in particular to
sums and differences inside one cycle or one segment of
any escaping orbit. As always, an entropy lower bound by
itself gives no comparable upper bound on collision probability.

## 1. Entropy at each digit

For one segment take a uniform $t$ in $0,\ldots,N-1$ and
put $X=x_t$, $W_i=x_{t+i}\bmod2$, continuing the orbit
as far as necessary. The first $l$ departure bits determine
and are determined by $X\bmod 2^l$. Indeed each successive
input digit toggles the next parity since the numerator
slope of the corresponding branch is odd. If $X_i$ is
binary digit $i$ counting from zero, put
$$
 h_i=H(X_i\mid X_{<i})=H(W_i\mid W_{<i}).
$$
For $q$ the fraction of odd sites, $h_0=h(q)$ and
$\sum_i h_i=\log N$. We claim for $N\ge2$ that
$$
                  \sum_{i\ge1}(h_i-h_{i-1})_+\le h(1/N).         \tag{7}
$$

Adjoin the indicator of $t=N-1$ to the conditioning.
The sum over $i$ of the lost conditional mutual informations
is at most $h(1/N)$ by the chain rule. On $t=N-1$ there
is no entropy. On $t<N-1$, for $i\ge1$, omit the first
parity from the past. This can only increase the conditional
entropy. After shifting the starting date by one it gives
the entropy at $i-1$ conditional on starting after date zero.
With weight $1-1/N$ this is at most $h_{i-1}$, by conditioning
on the initial date indicator. This proves (7) for any
starting height and every continuation.

In particular $h_i\le h(q)+h(1/N)$. Let $L$ be the number
of dyadic bands $[2^j,2^{j+1})$ occupied by the segment.
Their indices have no gaps since adjacent values differ by
a factor at most two. The exact identity
$$
 \log(x_N/x_0)=N(q\log 3-1)
       +\sum_{0\le i<N,\ x_i\ {\rm odd}}\log(1+1/(3x_i))           \tag{8}
$$
has correction $O(\log(N+1))$ by distinctness. The left
side has magnitude at most $L+1$. With $c_*=p|h'(p)|$,
concavity of $h$ and $h'(p)<0$ give
$$
     q\ge p(1-L/N)-O(\log N/N),\qquad
     h_i\le h_*+c_*L/N+O(\log N/N).                              \tag{9}
$$

## 2. Binary entropy calculation

For $0\le s\le1$ let $t(s)\in[0,1]$ satisfy
$h((1-t(s))/2)=s$. The entropy of the sum modulo two of
independent bits of entropies $s_j$ is
$$
        B(s_1,\ldots,s_k)=h\left((1-\prod_j t(s_j))/2\right).
$$
Set $G_k(s)=B(s,\ldots,s)$. We use three elementary facts.

* $B$ is convex in each argument separately. Writing $v$ for
  the product of all other biases and $t=t(s)$, the derivative
  in this argument is $v\operatorname{arctanh}(vt)/
  \operatorname{arctanh}(t)$. This ratio decreases weakly in
  $t$ since the ratio of derivatives of the two inverse
  hyperbolic tangents, $v(1-t^2)/(1-v^2t^2)$, does. Here a
  ratio of functions vanishing at zero with positive denominator
  derivative is a weighted mean of the derivative ratio.
  The variable $t$ decreases in $s$.
* $B(s_1,\ldots,s_k)\ge G_k(\bar s)$ for their mean $\bar s$.
  Indeed $\ln t(s)$ is concave since its derivative
  $-\ln2/(t\operatorname{arctanh} t)$ decreases with $s$.
* $G_k$ is increasing and concave. Its derivative is
  $k t^{k-1}\operatorname{arctanh}(t^k)/\operatorname{arctanh}t$.
  The ratio here increases in $t$, as its derivative ratio
  $k t^{k-1}/(1+t^2+\cdots+t^{2k-2})$ does. Divide the denominator
  by $t^{k-1}$ and pair opposite powers to see this. Thus
  $G_k(s)/s$ decreases weakly for $s>0$, since $G_k(0)=0$.

Use continuity at endpoints. We will also use
$B(s,t)\ge (G_2(s)+G_2(t))/2$ by the last two facts.

First take integer coefficients $a_j=2^{d_j}b_j$ with $b_j$
odd of either sign. At output digit $i$ reveal the input digits
below $i-d_j$ in each coordinate with $i\ge d_j$. These
histories fix all lower output digits and the carry. The new
bit is the sum modulo two of the current active input bits
up to a known flip, also for negative coefficients by working
modulo powers of two. The conditional bit entropies for these
histories are independent random variables. Their means are
$h^{(j)}_{i-d_j}$, taken as zero for negative indices. Conditioning
on the histories and using Jensen in each argument separately
gives a lower bound on the conditional output entropy at $i$ of
$$
              G_k\left(k^{-1}\sum_j h^{(j)}_{i-d_j}\right).       \tag{10}
$$
This step works for any independent finitely supported integral
inputs. Sum over the digits. Eventually the observed residues
distinguish all different sums.

For real coefficients choose a basis over the rationals of
their finite dimensional span. Send its elements to successive
powers of an integer $z$ avoiding all the finitely many roots
that would kill one of the coefficients. The resulting rational
linear functional takes every sum to a sum with nonzero rational
coefficients. Its application cannot increase entropy. Clear
denominators to use (10).


## 3. Many or few occupied bands

We give the constants to keep the loss uniform in $k$.
We have $h_*>.94$, $c_*<.52$. Indeed
$1.58<\log 3<1.59$ by taking hundredth powers, so
$p<.633$, $u<.266$, $p/(1-p)<1.73<2^{.8}$. Also
$$
 d(v):=1-h((1-v)/2)=
   \frac1{\ln2}\sum_{l\ge1}\frac{v^{2l}}{2l(2l-1)}
       \le\frac{v^2}{2(1-v^2)\ln2} \quad(0\le v<1),             \tag{11}
$$
by integrating $\operatorname{arctanh} v$. Use $\ln 2>2/3$
to bound $d(u)<.06$.

Assume $N$ large. By conditioning on surplus coordinates it
suffices to treat $m=\min(k,\lceil\log N\rceil)$ inputs, since
$(\gamma_k-\gamma_m)\log N=O(1)$ if $m<k$ by (11).
In segment $j$ choose $B_j$ with one point per occupied dyadic
band, stopping at $\lfloor N/8\rfloor$ points. Let $C_j$ be
the complement within that segment. Put
$$
 \beta_j=|B_j|/N,\quad b=\sum_j\beta_j,\quad
 w=\prod_j(1-\beta_j),\quad P=1-w .
$$

On the event that at least one sampled site belongs to its
$B_j$, condition on the first such index and the residue
modulo three of that site's band index. This partitions the
event into at most $3m$ parts. On a part of probability
$\pi>0$ the chosen site is uniform on some $U$ with
$|U|\ge\pi N$. A second coordinate is uniform on some $V$
of size at least $7N/8$. Independence persists and we may
condition also on all other coordinates.

Consecutive sizes in $U$ have ratio at least four. Every
nonzero difference has a unique ordered representation, since
a positive difference with larger term $z$ lies between $3z/4$
and $z$, determining $z$. For two nonzero weights the number
of equal weighted sums in $(U\times V)^2$ is at most
$|U||V|+|V|^2$. For distinct terms in $V$ their difference
specifies the required nonzero difference in $U$. The entropy
is at least minus the logarithm of collision probability by
Jensen, hence at least $2\log N+2\log\pi-O(1)$. Averaging over
these parts their total contribution is at least
$$
       2P\log N-2P\log(3m/P)-O(P),                                \tag{12}
$$
with the zero convention.

On the remaining part of probability $w$, all inputs lie in
their $C_j$. The entropy is at least $\log N-O(1)$ by retaining
one input. This suffices if any $\beta_j\ge1/12$, since then
$1+P-\gamma_m\ge .02 P$ by $\gamma_m\le1/.94$.

Otherwise there was no truncation. Each conditional digit
entropy on $C_j$ is at most
$$
         (h_*+c_*\beta_j+O(\log N/N))/(1-\beta_j)
$$
by (9) and conditioning on membership. Hence their average
$s$ in (10) is at most
$h_*+12(h_*+c_*)b/(11m)+O(\log N/N)$ at every digit.
Below $h_*$ use $G_m(s)\ge\gamma_m s$. Above $h_*$ use
$G_m(s)\ge\gamma_m h_*$ and $h_*/s\ge 1-(s-h_*)/h_*$.
Since $(1/.94)(1+.52/.94)6/11<.91$, in either case
$$
          G_m(s)\ge(\gamma_m-.91 b-O(\log N/N))s.
$$
The sum of the averages is the average input entropy,
between $\log N+\log(7/8)$ and $\log N$. Thus this part
contributes at least $w(\gamma_m-.91b)\log N-O(1)$, using
nonnegativity if the coefficient is negative. We have
$P\ge wb$ by multiplying $(1-\beta_j)^{-1}\ge1+\beta_j$.
Consequently
$$
       2P+w(\gamma_m-.91b)-\gamma_m
                  \ge(2-\gamma_m-.91)P\ge .02 P .
$$

In both cases (12) and the last part together give at least
$\gamma_m\log N+P(.02\log N-2\log(3m))-O(1)$, since
$P\log(1/P)=O(1)$. The parenthesis is bounded below by an
absolute constant since $m\le\lceil\log N\rceil$. Bounded
$N$ is harmless. This proves (S).

## 4. Nonlinear functions on full segments

Assume $x_N\ge x_0$ for each segment as in the
[claim](_index.md). From (8) we have
$q\ge p-O(\log N/N)$ for each one. By (7) and
concavity at $p$ every digit entropy satisfies
$$
                  h_i\le h_*+O(\log N/N).
$$

At digit $i$ of $F$ reveal the lower digits of input
$j$ through position $i-d_j-1$ if $i\ge d_j$.
These determine all earlier output digits by changing
the inputs one at a time. Changing any one of the new
active digits flips the output digit, regardless of
later digits, by the specified valuation identity.
The possible next-bit lists given the histories form a
Cartesian product. Thus the output bit is their sum
modulo two up to a known flip, also when some bits
are forced. This proves the same lower bound (10).

Now every average $s$ in (10) is at most
$h_*+O(\log N/N)$. As in the preceding section,
$G_k(s)\ge(\gamma_k-O(\log N/N))s$, uniformly in
$k$ since $\gamma_k\le1/h_*$. These averages sum to
$\log N$, so the extra loss is bounded absolutely.
This proves the nonlinear assertion in (1), including
arbitrary delays $d_j$. For $F(x,y)=x+y+2xy$ each
difference in one input is multiplied by an odd
integer, as required.

The [odd-site argument](odd_sites.md) proves (2)
when each sample is restricted to odd sites.
