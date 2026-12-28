---
name: theory/g2_divergence/L16230_octal_continuations_of_binary_faces/_proof
desc: |
  The Fourier product with its first h phases removed.
  Count carries on a common set of later dates.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16230_octal_continuations_of_binary_faces/_proof

[[theory/g2_divergence/L16230_octal_continuations_of_binary_faces/_index|..]]

***

## A prescribed octal word

Let $r_j(w)$ be the unique residue modulo $8^j$ with the
given first $j$ digits. Unrolling the recurrence gives
$$
 r_j(w)=\left[\sum_{i<j}8^i9^{-1-i}w_i\right]_{8^j}.
$$
Conversely reduction modulo eight and then application
of $f$ recover the word by induction. For prefix $v$ at
the start, the candidate marks are
$r_a(v)+8^a j$, $0\le j<8^m$, with $r_0=0$.
Their images at date $a$ form a progression of step
$9^a$ starting at $f^a(r_a(v))$.

For a binary string $u$ of length $m$ followed by $z$
the required residue at this date modulo $8^l$ is
$$
  \sum_{i<m}8^i9^{-1-i}u_i+8^m9^{-m}r_h(z).
$$
Translate and multiply by $9^{-a}$ modulo $8^l$ to
send the progression to $[0,8^m)$. Dividing by $8^l$
gives an arc of length $D=8^{-h}$ on the circle.
Exactly one mark realizes each $u$ before requiring
$z$, by the bijection at precision $a+m$. Thus $p_z$
is the mass of this arc under the transformed law
of the displayed residues for independent fair $u_i$.

## Counting the remaining phases

Choose an odd representative $U$ of $9^{-a-l}$ modulo
$8^l$. At frequency $t$ write
$$
 x_i(t)=\left\langle\frac{tU9^{i-1}}{8^i}\right\rangle,
 \qquad
 G(t)=\prod_{i=h+1}^{l}|\cos(\pi x_i(t))|,
$$
centering in $[-1/2,1/2)$. Reversing the order of
the bits gives $G(t)$ as the modulus of the Fourier
coefficient. The translation affects only its phase.
For $h<i<l$ put $e_i=9x_i-8x_{i+1}$. These are integers
of modulus at most eight. Let $K(t)$ count nonzero
entries. By the Euclidean triangle inequality,
$$
 K(t)\le17^2\sum_{i=h+1}^l x_i^2,\qquad
 G(t)\le e^{-\gamma K(t)},\quad\gamma=\pi^2/578 .
$$
The cosine estimate follows by integrating $\tan u\ge u$
up to $\pi|x_i|$ and taking limits at the endpoint.

We recall the sole input, the interval lemma in L14334.
Put $C=10^5$, $\eta=10^{-4}$. Suppose rational phases
$|y_i|\le1$ at $s\le i\le(C+1)s$ have integer
$f_i=9y_i-8y_{i+1}$, with reduced denominator $2^v$
at $s$ and $3s/2\le v\le3s$. In any partition of the
edge indices into consecutive intervals of length at
most $L$, at least $\eta\ln(s/L)$ intervals $[p,b)$
have
$$
                 \sum_{i=p}^{b-1}f_i(8/9)^{i-p}\ne0
$$
when $s/L$ is sufficiently large. Call them active.

In the relative-error range take $Z=\max(h\ln8,(\ln l)^2)$.
For the sublinear upper bound take $Z=h\ln8$. Set
$$
 T_*=\lceil e^{4Z}\rceil,\quad d=\min\{j:8^j>2T_*\},
 \quad R=\ln(l/d),\quad L=\lceil\sqrt{ld}\rceil,\quad
 s_0=\lceil\sqrt{lL}\rceil .
$$
Then $R\to\infty$, $h<d=o(s_0)$. For $1\le t\le T_*$
and $s\ge s_0$ the denominator exponent at $s$ is
$3s-\nu_2(t)$, in the required range. For a difference
of two distinct frequencies the same holds with $t-t'$
in place of $t$, and the phase differences have modulus
at most one.

Use disjoint blocks of edges starting at
$s=s_0(C+1)^j$, $j\ge0$, with $(C+1)s\le l$.
Since $\ln(l/s_0)=R/4+o(1)$ there are eventually at least
$R/(5\ln(C+1))$ such blocks. With singleton intervals
the lemma gives at least $\eta\ln s$ nonzero carries
per block. All have indices above $h$. Thus
$$
                      K(t)\ge c_0 R\ln l .
$$

## Recovering each frequency

Fix $K(t)=K$. Mark $d$ consecutive residue classes of
edges modulo $L$, with offset chosen to mark at most
$Kd/L$ nonzero entries, possible by averaging.
Record this offset and the positions and values of
the marked nonzeros. For each such record choose
one representative $t_0$. For any other member $t$ put
$y_i=x_i(t)-x_i(t_0)$, $f_i=9y_i-8y_{i+1}$. These
differences of carries vanish in the marked strips and
have at most $2K$ nonzeros.

Partition each block into strips and gaps. Since
$\ln(s_0/L)=R/4+o(1)$, even discarding two pieces at
each end of every block, the lemma supplies at least
$B=2\cdot10^{-7}R^2$ disjoint active gaps with full
strips on either side. Indeed $\eta/(30\ln(C+1))>
2\cdot10^{-7}$. Record the endpoints and nonzero
entries of one such gap with at most $2K/B$ nonzeros.
Give $t_0$ a separate flag.

For two nonrepresentatives $t,t'$ with identical records
write $b=t-t_0$, $b'=t'-t_0$ and $y'$ for the second
array. Then $b'y_i-b y'_i$ is integral, of modulus at
most $2T_*$. On either strip it grows by the factor
$9/8$ at each step. Its initial value there is divisible
by $8^d$ and therefore zero, so it vanishes at both
ends of the gap. On the gap $f_i=f'_i$. Telescoping
from one end to the other gives $b'-b$ times the active
sum equal to zero. Hence $t=t'$.

## Counting and smoothing

For fixed $K$, apart from $O(l^3)$ choices for offset,
endpoints, and flag, the record is a subset of at most
$100l$ possible signed entries, distinguished by list
and position. Its size $j$ satisfies
$j\le Kd/L+2K/B\le3K/B$ eventually. Charge half of
$\gamma K$ to the entries, at least $\gamma B/6$ each,
as in L15364. Sum the other half geometrically from
$c_0R\ln l$ to absorb the polynomial factor. This gives
$$
 \sum_{1\le t\le T_*}G(t)
 \le \exp\{-c_1R\ln l+100l\exp(-\gamma B/6)\}.
$$
In the relative range $R\ge10^5\sqrt{\ln l}-O(1)$,
so the positive term is $o(1)$ since
$\gamma(2\cdot10^{-7})10^{10}/6>1$. For fixed $h$,
$R\sim\ln l$. In the general sublinear range the positive
term is $O(d\exp(R-c_2R^2))=o(Z)$.

Finally use the probability kernel
$T_*^{-1}|\sum_{j<T_*}e^{2\pi\mathrm i jx}|^2$. Its
Fourier coefficients are bounded by one and vanish for
$|t|\ge T_*$. Outside distance $\epsilon=T_*^{-1/2}$
from zero its integral is $O(\epsilon)$ by the geometric
sum bound $1/(4T_*\|x\|^2)$. Enlarge and shrink the arc
by $\epsilon$ on both sides before convolution. This
bounds $|p_z-D|$ by
$$
 O\left(\epsilon+(D+2\epsilon)\sum_{1\le t\le T_*}G(t)\right)
$$
since each Fourier coefficient of either arc is bounded
by its length. Now $\epsilon/D\le e^{-Z}$. The two
estimates follow. Sum the first over the $2^h$ legal
continuations to obtain the zero-cost fraction.
