---
name: research/models_computation/relaxed_paths/signed_offsets
title: "Which targets are reachable for an odd offset?"
desc: |
  For either sign of the odd offset in 3x+q, a sign condition
  and a finite congruence classify paths with unbounded upward
  counts. This includes the relaxed maps 3x+1 and 3x-1.
tags: []
sources: []
created: 2026-12-26T23:20:28Z
updated: 2026-12-26T23:20:28Z
---

# Which targets are reachable for an odd offset?

***

Fix a nonzero odd integer $q$ of either sign. Work on
positive integers with the moves
$$
    U_q(z)=3z+q,\qquad D(z)=z/2\quad(z\text{ even}).
$$
A word is legal if it stays positive and every halving is
integral. The upward move is available on both parities when
its output is positive. Let
$$
       |q|=3^s m,\qquad 3\nmid m.
$$
Let $G_m$ be the group of multiplications by products of powers
of two and three on residues modulo $m$. Negative powers are
allowed since these multipliers are invertible. The condition
modulo one is empty. The residue being multiplied need not
be invertible.

## Classification

For positive $x,y$, legal words from $x$ to $y$ with arbitrarily
many upward steps exist if and only if
$$
 \boxed{\quad 2x+q>0,\qquad v_3(y)=s,\qquad
          y\bmod m\in G_m(x\bmod m).\quad}                      \tag{1}
$$
Here $v_3$ counts factors of three. When (1) holds, for **any**
$H>0$ there are such words in which all upward departures
after an initial climb by $U_q$ are above $H$.

For $2x+q<0$ every legal move strictly decreases the input.
For $2x+q>0$ and (1) false, any word to $y$ has at most
$k=\max(0,s-v_3(x))$ upward steps. This leaves a finite
test for reachability without any requirement on the counts.
In the second case all intermediate sites are at most
$U_q^k(x)$, since halving decreases the site and $U_q$
preserves order.

For either $q=1$ or $q=-1$, every positive starting integer
can therefore reach every positive target prime to three.
A target divisible by three then requires halvings alone.
For $q=5$, starting at a multiple of five keeps the path on
multiples of five. For $q=3$ an arbitrarily long climb can
lead to three but cannot lead to one. Thus both arithmetic
conditions in (1) matter.

## Necessity

For a word with $a$ upward steps and $b$ halvings the affine
identity is
$$
    2^b y=3^a x+q c,\qquad
    c=\sum_{j=1}^a3^{a-j}2^{f_j},
$$
where $f_j$ counts halvings before upward step $j$.
This gives the condition modulo $m$. If $a>0$ the last
summand gives $3\nmid c$. Hence $a>s$ forces $v_3(y)=s$.
In detail, writing $t=v_3(x)$ gives for $a>0$
$
 v_3(y)=\begin{cases}
   t+a, & t+a<s,\\
   s+v_3\big(x/3^t+(q/3^s)c\big), & t+a=s,\\
   s, & t+a>s.
 \end{cases}
$
Only one upward count permits cancellation at three. This
gives the finite bound above. Equality $2x+q=0$ is impossible
by the oddness of $q$.

## Transferring the criterion

Here is the key use of the
[[../library/astra_2026_relaxed_collatz_conjecture/proposition_1_2|prescribed-count criterion]].
Allow rational inputs $X,Y$ with odd denominators. Read residues
of such inputs modulo powers of two by inverting the denominator.
Suppose $a\ge2$, $b\ge0$, $r=2^b/3^a\ge133/200$, and
$$
    c=2^bY-3^aX\in\mathbb Z,\qquad 3\nmid c,\qquad
    rY-X-1/2\in W_{X\bmod128}.
$$
There is a word with these counts taking $X$ to $Y$ by
$U(z)=3z+1$ and $D$, in which every intermediate denominator
is odd. No sign assumption is needed for this transfer.

Indeed choose a large positive integer $u$ agreeing with $X$
modulo $2^{\max(7,b)}$. Then
$$
            v=(3^a u+c)/2^b=Y+3^a(u-X)/2^b
$$
is a positive integer prime to three. The displacement and the
row are unchanged. The criterion gives a word from $u$ to $v$.
At a prefix with counts $i,k$ its value on $X$ differs by
$3^i(X-u)/2^k$ from the value on $u$. This has odd denominator
as $k\le b$. The word ends at $Y$. If $X,Y$ are both negative,
the path stays negative, since a nonnegative site could never
return to a negative one.

## Choosing the counts

Under (1), climb by upward steps alone to an arbitrarily
large integer $z$, using
$$
                  U_q^\ell(x)+q/2=3^\ell(x+q/2).
$$
Put $X=z/q$, $Y=y/q$. The congruence condition persists, since
$U_q$ multiplies residues by three modulo $m$. Choose $a,b$
in respective residue classes with common positive period $P$
such that $2^b y\equiv3^a z\bmod m$. Such classes exist by
(1), taking a common period of the two multiplications.
Take $a>s$. Then
$$
             c=(2^b y-3^a z)/q
$$
is an integer prime to three by the valuation of $y$.

Choose an open interval $I$ in row $X\bmod128$. For large $z$,
the ratios in
$$
                  \{(X+1/2+d)/Y:d\in I\}
$$
form an open interval above one for either sign of $q$. The
order of the endpoints reverses for $q<0$. It contains ratios
$2^b/3^a$ for arbitrarily large $a,b$ in the chosen classes.
Indeed write $a=a_*+Pi$, $b=b_*+Pj$ and use density of the
fractional parts of $i\log_2 3$ after taking binary logarithms
and dividing by $P$. Thus the transfer applies.

Multiplying the path by $q$ gives the required positive integer
path from $z$ to $y$. In fact $U_q$ preserves integrality.
An illegal halving at an odd integer would yield an even
denominator in the rational path because $q$ is odd. Positivity
follows from the sign argument when $q<0$ and is immediate
when $q>0$.

## Heights and components

If $w$ runs over the upward departures after the climb, then
$$
     \prod_w\left(1+\frac{q}{3w}\right)
       =\frac{2^by}{3^az}
       =1+\frac{q}{z}(1/2+d).
$$
All factors are positive and on the same side of one. Each
differs from one by at most the absolute difference of the
product from one. As $0<d<2$, every such $w$ exceeds $2z/15$.
Taking $z>15H/2$ proves the height assertion.

Now retain all positive integers at least $H$, using only
moves between them. A strongly connected component is a
maximal set whose members can all reach one another. Group
the vertices satisfying
$
                         2x+q>0,\qquad v_3(x)=s
$
by their residue orbits under $G_m$. Each group is a whole
strongly connected component. Indeed the climb stays high,
and a path constructed above cannot dip below $H$, since
thereafter it could only halve. Distinct residue orbits
cannot communicate by the affine identity. Each remaining
vertex forms a component by itself. Any nonempty return to
it could be repeated and would force (1).

## Reading and scope

This is a research argument with no tier. One Astra reader
derived the rational transfer and classification. A separate
Astra reader checked both and sharpened the bound on exceptional
counts. The argument uses the criterion at its stated partial
verification status. It concerns
the choice of an upward step on either parity. The congruences
do not force the ordinary rule to take that path.
