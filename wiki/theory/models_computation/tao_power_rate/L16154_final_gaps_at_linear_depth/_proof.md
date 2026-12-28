---
name: theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/_proof
desc: |
  Balance the number of odd sites in a prescribed class
  against the length of the return to that site. Use the
  strict approach to one to control early cancellation.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/_proof

***

Use the notation of the [claim](_index.md) and write
$\theta=\log 3$, so $c=2-\theta$. All estimates below are
uniform for $r\le n\le\lambda B$ with $\lambda,\epsilon$
fixed. In particular $n\ge28$ for sufficiently large $X$.

## 1. One adjustable gap

By [[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/_proof|L16048, Sections 1 and 2]],
there is an integer $C$ determined by the first of its two
words with
$$
   0<C/2^h\le101/47,\quad \rho_n\equiv2^{-h}C\pmod{3^n},
                   \qquad h=2n-2 .
$$
For odd $z\equiv\rho_n\bmod3^n$ the integer
$x=(2^h z-C)/3^n$ realizes the two words as soon as it
is positive. Indeed the congruence modulo $2^{h+1}$
with the rational seed in that proof is independent
of the size of $z$. The two odd endpoints are $z,z-2$
with the minima in (1).

Let $a$ be a positive integer to be chosen. To prescribe
a gap $a$ from $z$ to an odd site $t$, impose
$$
 2^a t\equiv1+3\rho_n\pmod{3^{n+1}},\qquad
 z=(2^a t-1)/3.
$$
This prescribes one odd class modulo $m=2\cdot3^{n+1}$
for $t$. It makes $z$ an odd integer in the required
class. The start is
$$
       x=\frac{2^{h+a}}{3^{n+1}}t-D,\qquad
       D=\frac{2^h+3C}{3^{n+1}}=O(2^{cn})=o(X).                 \tag{2}
$$
Put $Y=(3/2)X3^{n+1}2^{-h-a}$, $L=\log Y$. For
$3Y/4<t\le Y$ the leading term in (2) is greater
than $9X/8$ and at most $3X/2$. Thus $x\in[X,2X)$
for large $X$. Distinct $t$ give distinct $x$.

## 2. The number of choices

Set $A=B-cn$. Choose $a$ so that
$$
        \frac{cA}{1+c}-\frac{\epsilon B}{2}
          \le L<\frac{cA}{1+c}-\frac{\epsilon B}{2}+1.           \tag{3}
$$
Changing $a$ by one changes $L$ by minus one. Since
$L=A-a+O(1)$ this choice gives
$$
        a=\frac{A}{1+c}+\frac{\epsilon B}{2}+O(1)\gg B.
$$
Also
$$
 \begin{aligned}
   L-\log m
   &=\frac{cB-(c^2+\theta(1+c))n}{1+c}
                          -\frac{\epsilon B}{2}+O(1)\\
   &=\big(g(n/B)-\epsilon/2\big)B+O(1).                         \tag{4}
 \end{aligned}
$$
This uses $c+\theta=2$. The last expression is at least
$(g(\lambda)-\epsilon/2)B+O(1)$. Thus $L\asymp B$,
$L\le B$ for large $B$, and $m\le Y^{1-\delta}$ for
the fixed $\delta=(g(\lambda)-\epsilon/2)/2>0$.

Apply [[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
with the assumed finite-place rational Subspace Theorem
at infinity, two, and three. Use target one, upper cutoff
$Y$, lower fraction $3/4$, prime set $\{3\}$, and class
exponents $j=1$, $q=3^{n+1}$ so that $m=2^j q$.
The first bit is odd and the count imbalance is one,
at most $\sqrt L$. Thus the count condition holds with
$K=1$. With window parameters $-1,1$ there are
$\gg Y/m$ choices of $t$ in the class and interval above
with first visit to one at a date $H$ satisfying
$$
       |H-2L/c|<\sqrt L,\qquad
       T^i t>2^{(H-i)/16}\quad(0\le i<H).                       \tag{5}
$$
By (4) this count exceeds $X^{g(n/B)-\epsilon}$ for
large $X$. At $n=r$ we have $g(n/B)\ge g(1/8)$.
The inequality $3^{70}<2^{111}$ gives $c>29/70$,
hence $(7c-2)/(8(1+c))>7/88>79/1000$.

## 3. Length of the separation

Let $d$ be the number of odd departures from $t$ before
$H$. The positive affine corrections give
$1\ge3^d 2^{-H}t$. Since $\log t=L+O(1)$, (5) gives
$$
       d\le (H-\log t)/\theta\le L/c+O(\sqrt B).
$$
The first row reaches odd part one at index $k=n+1+d$.
Indeed $z$ first returns to $t$ after $a$ steps and
there could be no earlier odd part one, as it persists
under odd returns. For the second row, starting from
$z-2$ at index $n$, its subsequent odd sites are
$$
   u_{n+j}(x+1)=
     \begin{cases}
       2^{a-1}t-3,&j=1,\\
       3^{j-1}2^{a-j-2}t-1,&2\le j\le a-3 .
     \end{cases}                                               \tag{6}
$$
To see this take odd parts after multiplying by three
and adding one. The first two gaps are one and three,
and each further displayed step uses a gap of one.

Put $l=n+a-3$. All second-row odd sites from $n$
through $l$ are $\gg2^a$. Before index $n$ both rows
have sites at least $X2^{-h}$, which grows exponentially
in $B$ since $\lambda<1/2$. By (3),
$$
   l-k=a-d-4
         \ge\frac{1+c}{2c}\epsilon B-O(\sqrt B).
                                                                    \tag{7}
$$
In particular $r\le n<k<l<N$ for large $B$, since
$a\le B+O(1)$ and $2/c>2$.

## 4. Signed products

We include the comparison of the length bits because the
high prefix now extends to a linear odd depth. As in
[[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/_proof|L16048, Section 5]],
write $F_i(y)=\log(R^i(y)/(3^iy))$. The increments are
$\log(1+1/(3u_i(y)))$. By (6) and the earlier lower
bounds $F_l(x+1)=o(1)$. On the first row the corrections
through $t$ are also $o(1)$. For departures from $t$
at least $b$ steps before $H$, (5) bounds the sum of
corrections by
$$
             \frac1{3\ln 2}\sum_{j\ge b}2^{-j/16}.
$$
Choose a fixed $b$ making this less than $1/32$.
Thus through index $k-b$ we have $F_i(x)<1/16$,
since the remaining $b$ odd departures take at least
$b$ steps.

With $p_i=\log x+i\theta$ and $e_i(y)=F_i(y)+\log(y/x)$
we have
$$
       b_i(y)=\lfloor p_i+e_i(y)\rfloor
                  -\lfloor p_i-c+e_{i+1}(y)\rfloor .
$$
While the shifts on both rows lie in $[0,1/16]$, a
nonzero $V_i$ requires $p_i$ modulo one to lie in
one of the two intervals of length $1/16$ immediately
before $0,c$. The translation $2\theta$ modulo one
takes both intervals off their union, since
$19/12<\theta<8/5$ gives $1/6<2\theta-3<1/5$
and $2/5<c<5/12$. Hence only $O(1)$ products
starting before $k$ can be nonzero.

The $b_i$ are bits because $R(y)/y\in(3,4]$. From $k$
onward $b_i(x)=0$, so every further product is nonnegative.
On $[k,l)$ the second row has $c(l-k)+O(1)$ ones by
telescoping the lengths. A pair has at most one since
two steps multiply by more than eight. A triple has at
least one since three steps multiply by less than $32$
on these high sites. Thus a triple has sum one plus
the product of its outer bits. Summing over the triples
in this interval now gives
$$
         \sum_{i=r}^{N-3}V_iV_{i+2}
              \ge (3c-1)(l-k)-O(1).
$$
Use (7) and $N\le2B/c$. For large $B$ retaining half
the leading term gives the last inequality of (1).
