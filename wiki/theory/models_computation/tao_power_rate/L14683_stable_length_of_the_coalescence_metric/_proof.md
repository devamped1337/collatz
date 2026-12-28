---
name: theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_proof
desc: |
  Conjugation by 3x clears the denominator, and the powers of
  an integral map keep a bounded normalized intercept. Along a
  block of multiples of r two parity words become independent,
  and their counts differ by a difference of binomials.
tags: []
sources: []
created: 2026-12-24T10:30:55Z
updated: 2026-12-24T10:30:55Z
---

# theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_index|L14683]].
The proof uses
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
for the metric on $G$ and its right invariance,
[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]]
for the lower bounds of its clause (d),
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
for the constants at integral intercepts, and one theorem of the paper.

## 1. Two inputs

**The length function.** By right invariance
$d(\alpha,\beta)=\psi(\beta\alpha^{-1})$. Hence
$$
 \psi(g^{-1})=d(\mathrm{id},g^{-1})=d(g,\mathrm{id})=\psi(g),\qquad
 \psi(gh)\le d(\mathrm{id},h)+d(h,gh)=\psi(h)+\psi(g),             \tag{1}
$$
and for $h\in G$
$$
 |\psi(hgh^{-1})-\psi(g)|\le2\psi(h).                             \tag{2}
$$
For a state $(a,I)$, $\psi(a,I)=L(a,I)$. By L14682 (d),
$\psi(g)\ge|\deg g|$.

**Integral intercepts.** Theorem `pair_absolute_gap` of
`paper/parts/p02_two_starts/pair_law.tex` gives an absolute constant
$C$ with
$$
 0\le L(a,I)-a\le C\sqrt{\ln\bigl(2+|I|/(1+3^a)\bigr)}
 \qquad(a\ge0,\ I\in\mathbb Z,\ (a,I)\ne(0,0)).                  \tag{3}
$$
Its $L_{d,I}$ is the limit of the fair means of $|D_t|$, which is
$L(d,I)$ by L14558 (d).

## 2. Nonzero degree

Let $g=(c,r)$ with $c\ne0$. The lower bound is $\psi(g^n)\ge|\deg g^n|
=|c|n$. For the upper bound use $\psi(g^n)=\psi(g^{-n})$ and replace $g$
by $g^{-1}$ if $c<0$. So let $c\ge1$. Choose $j\ge0$ with
$I=3^jr\in\mathbb Z$. Then $h=t^jgt^{-j}$ is $x\mapsto3^cx+I$, and
$$
 h^n=(cn,\ I_n),\qquad I_n=I\,\frac{3^{cn}-1}{3^c-1},\qquad
 \frac{|I_n|}{1+3^{cn}}\le\frac{|I|}{3^c-1}\le\frac{|I|}2 .
$$
By (3), $\psi(h^n)\le cn+C\sqrt{\ln(2+|I|/2)}$. Since
$g^n=t^{-j}h^nt^j$, (2) gives
$$
 \psi(g^n)\le cn+C\sqrt{\ln(2+|I|/2)}+2\psi(t^j).
$$
The last two terms do not depend on $n$. This proves (a).

## 3. An average over multiples

Let $r\ne0$ in $\mathbb Z[1/3]$. Write $r=2^vq$ with $v\ge0$ and $q$
odd in $\mathbb Z[1/3]$, so $q$ is a unit in $\mathbb Z_2$. Let $w\ge1$.
Take $u$ with Haar law on $\mathbb Z_2$ and $n$ independent of $u$ and
uniform on a set of $2^w$ consecutive integers. Consider the paths of
$u$ and $u+nr$, and put $D_m=J_m(u+nr)-J_m(u)$.

**The first $v$ steps.** Since $u+nr=u+2^v(nq)$ and $nq\in\mathbb Z_2$,
the lift computation in Section 2 of the proof of L14682 shows that the
first $v$ parities of the two paths agree and that
$$
 T^v(u+nr)=T^vu+3^{J}nq,\qquad J=J_v(u).
$$

**The next $w$ steps.** Condition on $u$ modulo $2^v$. This fixes $J$,
and $y=T^vu$ has Haar law, because it is an affine function, with a
unit as slope, of the unread quotient of $u$. Condition also on $y$
modulo $2^w$. Then $n$ is still uniform modulo $2^w$, and $3^Jq$ is a
unit, so $y+3^Jnq$ is uniform modulo $2^w$. So $y$ and $y'=y+3^Jnq$ are
independent and uniform modulo $2^w$.

The first $w$ parities of an element of $\mathbb Z_2$ depend only on it
modulo $2^w$, and the map from residues modulo $2^w$ to words is a
bijection onto $\{0,1\}^w$. This is lemma `lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex`; also, by
induction on $w$, the two lifts of a residue modulo $2^{w-1}$ have
images under $T^{w-1}$ that differ by an odd number, so their last
parities differ. So $J_w(y)$ and $J_w(y')$ are independent variables
$B,B'$ with the binomial law of parameters $w$ and $1/2$. At date $v+w$
the gap is $D_{v+w}=J_w(y')-J_w(y)$. Therefore
$$
 2^{-w}\sum_n\mathbb E|D_{v+w}|=\mathbb E|B-B'|
   =\frac w{4^w}\binom{2w}w ,                                    \tag{4}
$$
the outer sum being over the $2^w$ values of $n$ and the mean on the
left over $u$. For the last equality, $B-B'+w$ has the binomial law of
parameters $2w$ and $1/2$. Sum
$$
 (j-w)\binom{2w}j=w\left(\binom{2w-1}{j-1}-\binom{2w-1}j\right)
$$
over $j>w$. The sum telescopes to $w\binom{2w-1}w=\frac w2\binom{2w}w$.
Doubling by symmetry and dividing by $4^w$ gives (4).

By L14682 (d), $L(0,nr)\ge\mathbb E|D_{v+w}|$ for each $n\ne0$. At
$n=0$ both sides are zero. So
$$
 2^{-w}\sum_nL(0,nr)\ge\frac w{4^w}\binom{2w}w\ge\tfrac12\sqrt w . \tag{5}
$$
The last step is $\binom{2w}w\ge4^w/(2\sqrt w)$. It holds with equality
at $w=1$, and passing from $w$ to $w+1$ multiplies
$\sqrt w\binom{2w}w4^{-w}$ by
$\sqrt{(w+1)/w}\,(2w+1)/(2w+2)$, whose square is
$(2w+1)^2/(4w(w+1))>1$.

## 4. Translations

**Lower bound.** For $N\ge2$ let $w\ge1$ be the integer with
$2^w\le N+1<2^{w+1}$. By (5) for $0\le n<2^w$ some $n$ with
$1\le n\le2^w-1\le N$ has $L(0,nr)\ge\frac12\sqrt w$. Since
$2w\ge w+1>\log_2(N+1)$, this is at least a positive absolute constant
times $\sqrt{\ln N}$.

**Upper bound.** Choose $j\ge0$ with $I=3^jr\in\mathbb Z$. Then
$(0,nr)=t^{-j}(0,nI)t^j$, and (2) and (3) give for $1\le n\le N$
$$
 L(0,nr)\le2\psi(t^j)+C\sqrt{\ln(2+n|I|/2)}
        \le C_r\sqrt{\ln N}\qquad(N\ge2).
$$
This proves (b), and it shows $L(0,nr)/n\to0$. A map $g$ of degree zero
is the identity or a translation, and $\psi(g^n)=L(0,nr)$ for
$g=(0,r)$. Together with (a) this proves (c).

**Intercepts in the unit interval.** For $n\ge0$ apply (5) with
$r=3^{-n}$ to the integers $0\le k<2^w$. This is the first sentence of
(d). Given $w$ choose $n$ with $3^n\ge2^w$. Then all $k/3^n$ lie in
$[0,1)$, and one of them has $L(0,k/3^n)\ge\frac12\sqrt w$. So $L(0,r)$
is unbounded over $0\le r<1$. There $\ln(2+r/2)\le\ln(5/2)$, so the bound
in (d) would make $L(0,r)$ bounded. At integral pairs that bound is (3).

## 5. Left composition

Let $k\ge0$ be an integer. The map $s^kt$ is $x\mapsto3x+k$ and $s^{-k}$
is $x\mapsto x-k$, so
$$
 s^kt\,s^{-k}=(1,\,k-3k)=(1,-2k),\qquad d(s^k,s^kt)=L(1,-2k).
$$
Also $(1,-2k)\circ t^{-1}=(0,-2k)$, so (1) gives
$$
 L(0,2k)=\psi(0,-2k)\le L(1,-2k)+L(1,0).
$$
By (b) with $r=2$ the left side is unbounded over $k\ge0$, hence so is
$L(1,-2k)$. If left composition with $s$ preserved $d$ on the monoid,
then $d(s^k,s^kt)$ would equal $d(\mathrm{id},t)=L(1,0)$ for every
$k\ge0$. This proves (e).
