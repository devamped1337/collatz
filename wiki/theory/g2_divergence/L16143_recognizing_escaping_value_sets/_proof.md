---
name: theory/g2_divergence/L16143_recognizing_escaping_value_sets/_proof
desc: |
  Project the two logarithmic steps onto one irrational rotation.
  Count a long block by comparison with a rational grid. Reachable
  automaton states then supply many short accepted extensions.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

***

For [[theory/g2_divergence/L16143_recognizing_escaping_value_sets/_index|the value-set criterion]]
we first keep track of which iterates of a single rotation occur.

## 1. The two time indices

Write $J_t$ for the number of odd departures before date $t$.
Put $u=\log_b2$, $w=\log_b a$, $\phi_t=\log_b x_t$, and
$$
       E_t=\sum_{\substack{s<t\\ x_s\ {\rm odd}}}
                   \log_b(1+c/(a x_s)).
$$
All factors inside the logarithms are positive by the orbit
hypothesis. Each new summand tends to zero along the odd sites.
We have
$$
        \phi_t=\phi_0-tu+J_t w+E_t,\qquad iu+jw=d.
$$
For $j>0$ this gives
$$
 j\phi_t\equiv j\phi_0-(jt+iJ_t)u+jE_t\pmod1.
$$
The integer times $jt+iJ_t$ increase by $j$ or $j+i$.
Here $u$ is irrational since $b$ has an odd prime factor.

For $j=0$ let $\tau_t$ be the date of the odd site with index $t$.
These dates exist since a positive integer cannot halve forever.
Now $iu=d$, $J_{\tau_t}=t$, and
$$
 i\phi_{\tau_t}\equiv i\phi_0+t\,iw+iE_{\tau_t}\pmod1 .
$$
Between two such dates $E$ gains just one summand. In this case
$iw$ is irrational since $b$ is a power of two and $a$ is odd
and greater than one.

In both cases $Q\log_b y_t$ modulo one equals
$\gamma+k_t\alpha+D_t$ with $\alpha$ irrational,
$1\le k_{t+1}-k_t\le H$ integral, and $D_{t+1}-D_t\to0$.

## 2. Uniform windows

Cover the image of $U$ under multiplication by $Q$ on the circle
by $M$ arcs of total length at most $Q|U|$. One can first separate
$U$ into disjoint arcs and then take their images, using the full
circle if an image wraps all the way around.

There are arbitrarily large positive $q$ with a reduced fraction
$p/q$ satisfying $|\alpha-p/q|\le1/q^2$. Indeed, placing the
first $m+1$ multiples of $\alpha$ in $m$ equal arcs gives a
denominator $1\le s\le m$ and error at most $1/(ms)$. Reducing
the fraction preserves the required bound and the denominators
are unbounded by irrationality.

Fix such a $q$. On any sufficiently late block $r\le t<r+q$,
$|D_t-D_r|\le1/q$. The $q$ distinct indices satisfy
$0\le k_t-k_r<Hq$. Divide this larger range into $H$ blocks of $q$
successive integers. On each block the corresponding rotation
points with error frozen at $D_r$ lie within $1/q$ of the points
of a translated grid of mesh $1/q$, one point per grid position.
Indeed one keeps the initial phase of the block and replaces the
next increments by $p/q$.

Every visit to $U$ therefore uses a grid point within $2/q$ of
one of the image arcs. An arc of length $l$ enlarged at both ends
by $2/q$ contains at most $ql+5$ grid points, even including its
endpoints. This gives at most $H(qQ|U|+5M)$ visits in the late
block. Partition any long window into such blocks. For fixed $q$
the discarded initial dates and partial blocks cost a bounded
number of visits, uniformly over the window start. Take the upper
limit in the window length and then send $q$ to infinity to get (1).

For a block of $n$ digits read as an integer $\pi$, the corresponding
arc has endpoints $\log_b\pi-(n-1)$ and $\log_b(\pi+1)-(n-1)$.
Its length is at most $b^{1-n}/\ln b$. For fixed $n$ only finitely
many sites have fewer digits. Apply (1) to the union over
$\pi\in P_n(A)$ and then let $n$ tend to infinity. This proves (2).

## 3. Accepted extensions

For a complete deterministic automaton with $q$ states let $D$
be the set of states from which acceptance can be reached. Once
outside $D$, the run cannot return. After any prefix in $P_n(A)$
a shortest accepting extension needs at most $q-1$ more digits,
since a shortest path repeats no state. Distinct prefixes therefore
give distinct elements of $A$ below $b^{n+q-1}$. If $A$ has density
zero this proves $|P_n(A)|=o(b^n)$.

For $A=V$, (2) rules out this prefix estimate since all the $y_t$
belong to $V$. The automaton has $q\ge2$ since it accepts a nonempty
language and rejects the empty word. Some reachable state must have
every continuation in $D$. Otherwise each reachable state in $D$
has a path of length at most $q-1$ leaving $D$, which can be padded
to length $q-1$. Hence
$$
        |P_{n+q-1}(V)|\le(b^{q-1}-1)|P_n(V)|.
$$
Iteration in each residue class would give the excluded estimate.

Choose a shortest word reaching a state all of whose continuations
stay in $D$. This word has length $l\le q-1$ and begins with a
nonzero digit. It cannot be empty because the initial digit zero
leads outside $D$. For $h=\lfloor\log_b X\rfloor\ge 2q-2$,
append arbitrary digits to length $h-q+1$, then a shortest accepting
extension. The resulting distinct numerals all have value below
$b^h$. Their number is at least
$b^{h-q+1-l}\ge b^{h-2q+2}>b^{1-2q}X$, proving (3).

## 4. Occupation for multiplier three

An escaping orbit has distinct sites, since any repeat forces
periodicity. Put $n=\lfloor\log_2 X\rfloor$ for $X\ge1$. The
length-$n$ parity words correspond bijectively to residues modulo
$2^n$. In fact adding $2^r$ times an odd integer leaves the first
$r$ parities unchanged and changes the site at date $r$ by that
odd integer times a power of three. This flips the next parity.

If $z\le X$ and the word has $k$ ones at positions
$p_1<\cdots<p_k$ counted from zero, iteration gives
$$
 2^n T^n z=3^k z+c\sum_{l=1}^k 3^{k-l}2^{p_l},
 \qquad T^n z\le(2+|c|)3^k.
$$
The second bound uses $\sum_l2^{p_l}<2^n$.
For $k\le3n/5$ the images after $n$ steps of the counted orbit
sites are distinct and positive, so there are at most
$(2+|c|)3^{3n/5}$ such sites. Each other word occurs at most
twice below $2^{n+1}$. Its probability under independent bits
of mean $3/5$ is at least $(3/5)^{3n/5}(2/5)^{2n/5}$.
Consequently
$$
        \#(V\cap[1,X])\le
              (2+|c|)3^{3n/5}+2(3125/108)^{n/5}=o(X).
$$
Indeed $27<32$ and $3125<32\cdot108$. This contradicts (3)
in every stated base for $a=3$.
