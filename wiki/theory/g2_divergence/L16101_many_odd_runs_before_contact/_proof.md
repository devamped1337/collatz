---
name: theory/g2_divergence/L16101_many_odd_runs_before_contact/_proof
desc: |
  Encode terminal residues by blocks of length one or two.
  Exclude every short or long approach with few odd runs.
  Count distinct least starts by marking later sites or
  requiring a strict arrival at one.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16101_many_odd_runs_before_contact/_proof

***

Use the notation of the [claim](_index.md). Sections 1
through 3 and Section 5 give the elementary count. Section 4
replaces Section 3 for the terminating version.

## 1. Targets with a prescribed approach

Write $\theta=\log 3$, so $3/2<\theta<8/5$ by comparing
integer powers. Put $M=I+1$, so $2^{M-1}\le X<2^M$.
Fix $0<\beta<\min(1/100,\epsilon/2)$, allowing a further
restriction in Section 4. Let
$$
     h=2\lfloor\beta M/2\rfloor,\quad p=5h/2,\quad
     u=M-2-p,\quad K=2h,\quad Y=3^K2^u .
$$
In particular
$$
   \log Y=M-2+(2\theta-5/2)h>(1+\beta/4)\log X
$$
for large $X$.

A parity word of length $q$ determines one residue modulo
$2^q$ and conversely. Adding $2^i$ keeps the first $i$
parities and toggles the next by an odd multiplier,
proving this by lifting. If $x<A2^q$ for a positive
integer $A$ and there are $j$ odd departures, then
$T^q x<A3^j$. Indeed the strict bound at each step
loses one power of two and gains a factor of three
for an odd departure. In the latter case the integer
input is at least one below its bound, so the added
one preserves strictness.

Start a word with $h$ ones. Append $h$ blocks, each $1$
or $10$, exactly half of each kind. The word has length
$p$ and $K$ odd departures. Let $v$ be its representative
in $0\le v<2^p$ and $F=T^p v$. For each integer
$2^u\le V<2^{u+1}$ we have
$$
   z=2^p V+v<2^{M-1},\qquad y=T^p z=3^K V+F,\qquad
            0\le F<3^K,\quad Y\le y<2Y.                        \tag{2}
$$
The formula follows by tracking the difference along
the same word. Thus each such $y$ has a source through $X$.

Distinct words give distinct residues of $y$ modulo $3^h$.
The last block of length $a\in\{1,2\}$ maps an odd $w$
to $(3w+1)/2^a$. The residue of the output modulo three
identifies $a$. From the residue modulo $3^h$ one then
recovers $w$ modulo $3^{h-1}$ by multiplying by $2^a$,
subtracting one, and dividing by three. Continue backwards.
All lifts of a word give the same residue by (2).
There are $\binom h{h/2}\ge2^h/(h+1)$ words.

## 2. Excluding other approaches with few runs

If $T^t w=y\in[Y,2Y)$ with $1\le w\le X$ and $k$
odd departures, then
$$
           (3/2)^k\ge\frac{y+1}{w+1}
                        \ge 2^{(2\theta-5/2)h-2}.
$$
Track the site plus one, which an odd step multiplies
by $3/2$ and a halving cannot increase. Since
$2\theta-5/2>\theta-1$, we have $k\ge h$ for large $X$.

Choose $0<\nu<1/4$ so that $H_2(2\nu)<\beta/2$, where
$H_2$ is binary entropy, and let $R=\lfloor\nu M\rfloor$.
The number of words of any one length at most $M$
having at most $R$ odd runs is bounded by
$$
               N=2\sum_{j=0}^{2R}\binom Mj
                    \le 2^{1+M H_2(2\nu)} .
$$
Record the first bit and the transition positions.
For the bound, weight the binomial expansion by $2\nu$
and $1-2\nu$. Each term's weight before its binomial
coefficient is at least $2^{-M H_2(2\nu)}$ over this range.

For $t<M$, each word with $k\ge h$ determines at most
one terminal residue modulo $3^h$. The input coefficient
is $3^k/2^t$ and the additive term has a power of two
as denominator. Thus at most $MN$ residues arise from
short paths with at most $R$ odd runs.

For $t\ge M$ the first $M$ parities determine $w$ exactly,
so there are at most $N$ candidate starts. From each,
follow the path only while the word so far has at most
$R$ odd runs. There are at most $2R+1$ nonempty constant
runs in any such word. Within an odd run the site grows
by a factor at least $3/2$ at each step. Within an even
run it halves. Each run therefore has at most two departure
sites in $[Y,2Y)$. Allow one extra site for the final
endpoint. This gives at most $(4R+3)N$ targets for
all long paths together, even allowing repetitions.

Remove any word of Section 1 whose residue is among
those excluded in either count. We lose at most
$(M+4R+3)N=o(2^h/(h+1))$ words. For every target of
every surviving word, all incoming paths from starts
through $X$ have more than $R$ odd runs.

## 3. Counting least sources

For each remaining word select the targets having at
most $u/2$ odd departures in their next $u$ steps.
There are at least $2^{u-1}$ such targets per word.
Indeed (2) runs through every residue modulo $2^u$ once,
so the parity words run through the entire binary cube.
The selected targets are all distinct. They satisfy
$$
       T^u y<2\cdot3^{K+u/2}<2^{9M/10}
$$
for large $M$, by the strict bound of Section 1 and
$K+u/2=(M-2)/2+3h/4$. Their number is at least
$$
          \frac{2^{h+u-2}}{h+1}
             =2^{(1-3\beta/2)M-O(\log M)}.                     \tag{3}
$$

For each selected target let $m$ be the least positive
start ever reaching it. By (2), $m\le X<y$. Hence $m$
is odd, as otherwise $m/2$ also reaches $y$.
No smaller start reaches any site of $m$ through its
first arrival at $y$, since it would continue to $y$.
Every site on this prefix therefore has the same least
source $m$.

We use the marking argument of
[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_proof|L14059, Removing duplicates]]
in the following form. Group the targets by least source.
In each group order them by first arrival from that source
and let $s_*$ be the last of these dates. Mark $T^u y$
for every arrival at date $s\le s_*-u$. The marked sites
are distinct across groups because they occur through
$s_*$ and have the given least source. Within a group,
a repeated site through $s_*$ would force a repetition
of the last target at an earlier date, by determinism.
This contradicts first arrival. There are therefore
fewer than $2^{9M/10}$ marked targets. This is negligible
in (3). Each source accounts for at most $u$ unmarked
targets, as their arrival dates are integers in
$(s_*-u,s_*]$. Thus (3) still bounds the number of
distinct sources from below with a possibly larger
constant in $O(\log M)$.

## 4. Requiring termination instead

The input for this part is
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
with target one and binary exponent zero. For some
absolute $\eta,b_1>0$, uniformly for odd residues $a$
modulo $2\cdot3^e$ with $0\le e\le\eta\log W$, the count
of positive integers $y\le W$ in that class satisfying
$$
        T^l y=1,\qquad T^i y>2^{(l-i)/128}\quad(0\le i<l)
$$
for some $l\ge0$ is $(b_1+o(1))W/3^e$ as $W\to\infty$.

Choose also $\beta<\eta/4$. For each surviving word
of Section 2 take $e=K$ and the odd class reducing to
$F$ modulo $3^K$. Use the input at $W=2Y-1$ and $Y-1$,
permitted since $\log(Y-1)\ge M$ for large $M$.
Subtracting gives $\gg 2^u$ targets per word, uniformly.
They all have the representation (2) by division by
$3^K$ and they reach one in fewer than $128\log y$
steps. Thus (3) holds up to an absolute constant.

Use the same least sources. Every such source reaches
one. Since the orbit of one stays in $\{1,2\}$, every
selected target on that orbit from the source occurs
within the last $128\log(2Y)$ steps before first reaching
one. A source thus accounts for $O(M)$ distinct targets.
Again we obtain at least $2^{(1-3\beta/2)M-O(\log M)}$
distinct sources.

## 5. Size and descent of the source

For either selection remove all $m\le X^{49/50}$.
Also remove those with more than $3I/5$ odd departures
in their first $I$ steps. By the parity bijection each
word occurs at most twice through $X$. The latter loss
is at most $2^{1+I H_2(3/5)}$ by the binomial bound.
Here $H_2(3/5)<49/50$ since $5^{50}<2^{69}3^{30}$.
Both losses are negligible because $\beta<1/100$.

Every remaining $m$ satisfies
$T^I m<2\cdot3^{3I/5}<X^{49/50}<m$ for large $X$
by Section 1 and $\theta<8/5$. Its first arrival at
the selected $y$ must precede date $I$, since otherwise
$T^I m$ is a smaller source. This proves (1) with
$c=\min(\nu,\beta/4)$. The source count exceeds
$X^{1-\epsilon}$ for large $X$ by the choice of $\beta$.
