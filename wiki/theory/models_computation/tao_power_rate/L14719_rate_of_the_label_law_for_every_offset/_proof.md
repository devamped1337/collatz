---
name: theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_proof
desc: |
  Count the fixed points of the label above the offset by parity
  words. Average the law of a function with few defects over one
  step, on all positive starts at once, with the residue sum of
  L15322 and every error in terms of X/|q|. The renewal estimate
  from the proof of L14159 turns the averaging into a rate.
tags: []
sources: []
created: 2026-12-26T08:42:58Z
updated: 2026-12-26T10:22:46Z
---

# theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_proof

***

For [[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|L14719]].
Use the notation of the statement. Fix $q$, put $Q=|q|$ and write
$T=T_q$. For a start $x$ let $J_n(x)$ be the number of odd sites
among the first $n$ sites $x,Tx,\dots,T^{n-1}x$ of its orbit. Put
$\theta=\log_23$ and $\gamma=1-\theta/2$. The first norm of a
signed measure $\nu$ on a countable set is
$\|\nu\|_1=\sum_y|\nu(\{y\})|$, and
$d_{\rm TV}(\mu,\nu)=\sup_A|\mu(A)-\nu(A)|=\frac12\|\mu-\nu\|_1$
for probabilities. A constant written $C$ or $c$, with or without
an index, is absolute unless its parameters are shown. No constant
depends on $q$.

The proof uses three inputs.

1. The statement of clause (c) of
   [[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]],
   the residue sum for $T_q$ (Step 5 of Proposition 3.1).
2. The renewal estimate that is stated and derived in the section
   "Renewal in logarithmic height" of
   [[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_proof|the proof of L14159]].
   It is Proposition 4.1 below. This input is a proof and not a
   statement.
3. The statement of
   [[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]],
   for the size of $D(h)$ (Lemma 4.2).

[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]]
supplies the names $\Lambda$, $\varpi$ and $d(B)$. The limits that
it asserts for all positive starts are proved again in Section 6,
and no step of its proof is used. Everything else is proved here.

Two parts follow arguments on file. The averaging over one step
in Section 3 follows `one_step_averaging` (c) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
which treats $q=1$, and Lemma 3.1 of
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_proof|the proof of L14710]],
which works inside one class modulo $|q|$ with constants that
depend on $q$. The passage from the averaging to a rate in
Section 5 follows `entrance_upper` in
`paper/parts/p01_one_random_start/entrance_rates.tex` and the
section "A finite set anywhere on the positive integers" of the
proof of L14159, both for $q=1$.

**Where the offset enters.**

1. *Fixed points of the label.* An orbit is compared with its
   start after $n$ steps, where $2^n$ is the ratio of the start to
   $|q|$. At that time the term of the offset is of the size of
   the main term. This gives the factor $Q^{\epsilon_0}$ in
   Lemma 2.3.
2. *The odd branch.* The odd starts up to $X$ are mapped onto one
   class modulo $3$ in an interval moved by $q/2$. The ends cost
   $O(Q/X)$.
3. *Residues.* The residue sum of L15322 (c) has the error
   $|q|2^d$ at delay $d$. It is small against $X$ when $d$ is
   small against $\log_2(X/Q)$.
4. *Signs.* For $q<0$ the orbit of a positive start may become
   negative. Defects and sites are counted on both signs.

The sample is never split into classes modulo $|q|$. The renewal
estimate concerns a walk on the real line and involves no map.

## 1. Elementary facts

**1.1. Steps.** Since $3\nmid q$, $Tx\ne0$ for $x\ne0$. For
$x\ne0$,
$$
 |Tx|+Q\le2(|x|+Q),\qquad\text{so}\qquad
 |T^ix|+Q\le2^i(|x|+Q)\quad(i\ge0).
$$
A site $z$ has at most the two parents $2z$ and $(2z-q)/3$. So
for each $i\ge0$ at most $2^i$ starts $x$ have $T^ix=z$.

**1.2. Parity words.** In this paragraph extend $T$ by $T(0)=0$.
For integers $x,k$ and $0\le i\le j$,
$$
 T^i(x+2^jk)=T^ix+3^{J_i(x)}2^{j-i}k ,
$$
and the two orbits have the same parities before step $j$. Indeed
for $i<j$ the added term is even, and one step turns it into
$3^{J}2^{j-i-1}k$ on an even site and $3^{J+1}2^{j-i-1}k$ on an
odd site. Let two integers differ by $2^lk$ with $k$ odd and
$l<n$. By the identity with $j=l$ their parities agree before
step $l$, and their sites at step $l$ differ by the odd number
$3^Jk$. So their words of the first $n$ parities differ. Hence
among $2^n$ consecutive integers each of the $2^n$ words of
length $n$ occurs exactly once.

**1.3. Offsets.** For $x\ne0$ and $n\ge0$, with $J=J_n(x)$,
$$
 T^nx=3^J2^{-n}x+qU,\qquad 0\le U\le(3/2)^J-1 .
$$
This holds at $n=0$ with $U=0$. An even step replaces $U$ by
$U/2$. An odd step replaces it by $(3U+1)/2$, which is at most
$\frac32(3/2)^J-1$.

**1.4. Words with many letters one.** Let $0<\lambda<1$ and
$z>1$. The sum of $z^j$ over the words of length $n$, with $j$
the number of letters $1$, is $(1+z)^n$. So at most
$((1+z)z^{-\lambda})^n$ words have at least $\lambda n$ letters
$1$. Take $\lambda=57/100$ and $z=4/3$ and put
$$
 \rho=\tfrac76\bigl(\tfrac34\bigr)^{57/100},\qquad
 \epsilon_0=-\log_2\rho .
$$
Then at most $(2\rho)^n$ words of length $n$ have at least
$57n/100$ letters $1$. Since $7^{100}3^{57}<6^{100}4^{57}$,
$\rho<1$. Also $\rho>\frac76\cdot\frac34>\frac12$. So
$0<\epsilon_0<1$.

**1.5. The exponent.** Put $\kappa=\frac{57}{100}\theta+\frac1{16}$.
Since $3^{76}<2^{125}$, $\theta<125/76$ and
$\frac{57}{100}\theta<\frac{15}{16}$, so $\kappa<1$. Put $n_0=69$.
Then
$$
 5\cdot2^{\kappa n}\le2^n\qquad(n\ge n_0).
$$
Raised to the power $1600$ this reads
$5^{1600}3^{912n}\le2^{1500n}$. It holds at $n=69$, and
$3^{912}<2^{1500}$.

## 2. The label

For $x\ne0$ the tilted value at time $s$ is $2^{s/16}|T^sx|$. Let
$t(x)$ be the earliest time at which it is least, so
$\Lambda(x)=T^{t(x)}x$, and let $E$ be the set of fixed points of
$\Lambda$.

**2.1.** For $s>16\log_2|x|$ the tilted value exceeds $|x|$,
since $|T^sx|\ge1$. So the minimum exists and
$t(x)\le16\log_2|x|$.

**2.2.** A point $x$ lies in $E$ exactly when $t(x)=0$, that is
when $2^{s/16}|T^sx|\ge|x|$ for every $s\ge1$. Indeed, if
$T^tx=x$ with $t=t(x)>0$, the tilted value at time $t$ is
$2^{t/16}|x|>|x|$, which is not the least. An even $x$ is not in
$E$, since $2^{1/16}|x/2|<|x|$. Let $x\notin E$. The tilted
values of $Tx$ are those of $x$ at the times $s\ge1$, divided by
$2^{1/16}$, and $t(x)\ge1$. So $t(Tx)=t(x)-1$ and
$$
 \Lambda(Tx)=\Lambda(x)\qquad(x\notin E).
$$
Repeating this, $\Lambda(x)$ has label time $0$, so
$\Lambda(x)\in E$. Thus $E$ contains the range of $\Lambda$, and
it is a defect set of $\Lambda$.

**Lemma 2.3 (fixed points above the offset).** Put
$$
 K_0=\frac{2^{1+\epsilon_0}\rho^{-n_0}}{1-2^{\epsilon_0-1}} .
$$
For every $q$ and every real $N\ge1$,
$$
 \#(E\cap[-N,N])\le K_0\,Q^{\epsilon_0}N^{1-\epsilon_0}.
$$

*Proof.* Let $e\ge0$ be the integer with $2^{e-1}<Q\le2^e$. For
$m\ge0$ let $O_m$ be the set of integers $x$ with
$2^m\le|x|<2^{m+1}$. It has $2^{m+1}$ members. The claim is
$$
 \#(E\cap O_m)\le\rho^{-n_0}\,2^{m+1}\rho^{\,m-e}\qquad(m\ge0).
                                                         \tag{2.1}
$$
If $m-e<n_0$ the right side is at least $2^{m+1}$, since
$\rho<1$. Let $n=m-e\ge n_0$. The positive members of $O_m$ form
$2^e$ blocks of $2^n$ consecutive integers, and so do the
negative ones. By 1.2 and 1.4 at most $(2\rho)^n$ members $x$ of
a block have $J_n(x)\ge57n/100$. That is at most
$2\cdot2^e(2\rho)^n=2^{m+1}\rho^n$ members of $O_m$. Let $x$ be
another member of $O_m$ and $J=J_n(x)<57n/100$. By 1.3, with
$|x|<2^{m+1}$ and $2^{e+1}<4Q$,
$$
 |T^nx|\le3^J2^{-n}|x|+Q(3/2)^J<3^J(2^{e+1}+Q)<5Q\cdot3^J .
$$
By 1.5 and $Q\le2^e$,
$$
 2^{n/16}|T^nx|<5Q\cdot2^{\kappa n}\le Q2^n\le2^m\le|x| .
$$
As $n\ge1$, 2.2 shows $x\notin E$. This proves (2.1).

Let $M\ge0$ be the integer with $2^M\le N<2^{M+1}$. The nonzero
integers of $[-N,N]$ lie in $O_0,\dots,O_M$. By (2.1), with
$\rho=2^{-\epsilon_0}$ and $2^e<2Q$,
$$
 \#(E\cap[-N,N])\le2\rho^{-n_0}2^{\epsilon_0e}
    \sum_{m\le M}2^{(1-\epsilon_0)m}
 \le\frac{2\rho^{-n_0}(2Q)^{\epsilon_0}N^{1-\epsilon_0}}
         {1-2^{\epsilon_0-1}} . \qquad\blacksquare
$$

## 3. One step of averaging

Throughout this section $S\ge Q$ is real, $K\ge1$,
$0<\epsilon\le1$, and $g$ is a function on the nonzero integers
with values in a countable set $\mathcal Y$. Let $E_g$ be a defect
set of $g$, so that $g(Tx)=g(x)$ for $x\notin E_g$, with
$$
 \#(E_g\cap[-N,N])\le K\,S^{\epsilon}N^{1-\epsilon}
 \qquad(\text{real }N\ge1).                              \tag{3.1}
$$
For real $w\ge0$ let $\alpha_w$ be the law of $g(x)$ for $x$
uniform on the integers $1\le x\le2^w$. It is a probability on
$\mathcal Y$.

**Proposition 3.1.** For every $A>0$ there is $C(A,K,\epsilon)$
such that for every $q$, every $S$, $g$ and $E_g$ as above and
every real $t\ge1$, with $w=\log_2S+t$,
$$
 \bigl\|\alpha_w-\tfrac12\alpha_{w-1}
        -\tfrac12\alpha_{w+\theta-1}\bigr\|_1
 \le C(A,K,\epsilon)\,t^{-A}.
$$

*Proof.* The left side is at most $2$, so let $t\ge4$. Put
$N=\lfloor2^w\rfloor$ and
$N'=\lfloor2^{w+\theta-1}\rfloor=\lfloor3\cdot2^w/2\rfloor$. Since
$2^w=S2^t\ge16$,
$$
 N\ge S2^{t-1},\qquad N'\ge S2^t,\qquad N'\ge Q .        \tag{3.2}
$$

*Step 1, the first step.* Let $x$ be uniform on $[1,N]$ and let
$\beta$ be the law of $g(Tx)$. By (3.1) and (3.2) the probability
of $x\in E_g$ is at most $K(S/N)^\epsilon\le2K2^{-\epsilon t}$.
Off $E_g$, $g(Tx)=g(x)$. So
$$
 \|\alpha_w-\beta\|_1\le4K2^{-\epsilon t}.
$$

*Step 2, parities.* The even starts are $x=2y$ with
$1\le y\le\lfloor N/2\rfloor=\lfloor2^{w-1}\rfloor$, and $Tx=y$.
So they contribute $\frac{\lfloor N/2\rfloor}N\alpha_{w-1}$ to
$\beta$. Let $\lambda$ be the law of $g(Tx)$ for $x$ uniform on
the odd integers of $[1,N]$. They contribute
$\frac{\lceil N/2\rceil}N\lambda$. Both weights are within
$1/(2N)$ of $\frac12$, so
$$
 \bigl\|\beta-\tfrac12\alpha_{w-1}-\tfrac12\lambda\bigr\|_1
 \le1/N\le2^{1-t}.
$$

*Step 3, the odd branch.* The odd starts are $x=2k-1$ with
$1\le k\le M$, $M=\lceil N/2\rceil$, and $Tx=3k+(q-3)/2$. Let $a$
be the class of $(q-3)/2$ modulo $3$, which is the class of $2q$.
Then $T$ maps the odd starts one to one onto
$$
 I=\{y:\ y\equiv a\bmod3,\ (q+3)/2\le y\le3M+(q-3)/2\},
$$
and $\lambda$ is the law of $g(y)$ for $y$ uniform on $I$. Put
$$
 S''=\{1,\dots,N'\},\qquad S'=\{y\in S'':\ y\equiv a\bmod3\}.
$$
Now $3N/2\le3M\le3N/2+3/2$, $2^w-1<N\le2^w$ and
$3\cdot2^w/2-1<N'\le3\cdot2^w/2$. So $|3M-N'|<5/2$. The upper
ends of $I$ and $S'$ differ by less than $Q/2+4$ and the lower
ends by at most $(Q+1)/2$. A real interval of length $\ell$ has
at most $\ell/3+1$ members of one class modulo $3$. Hence
$$
 \#(I\,\triangle\,S')\le Q/3+4\le5S .
$$
Two uniform laws on finite sets $I$ and $S'$ differ in first
norm by at most $2\#(I\triangle S')/\#S'$. Indeed, if
$\#I\ge\#S'$ the difference is $2\#(I\setminus S')/\#I$, and
otherwise it is $2\#(S'\setminus I)/\#S'$. By (3.2),
$\#S'\ge(N'-2)/3\ge N'/4\ge S2^{t-2}$. Let $\lambda'$ be the law
of $g(y)$ for $y$ uniform on $S'$. Then
$$
 \|\lambda-\lambda'\|_1\le40\cdot2^{-t}.
$$

*Step 4, a delay.* Put $d=\lfloor\sqrt t\rfloor$, so
$\sqrt t/2\le d\le\sqrt t$. Let $y\in S''$. If none of
$y,Ty,\dots,T^{d-1}y$ lies in $E_g$, then $g(T^dy)=g(y)$. By 1.1
and (3.2), $|T^iy|\le2^i(N'+Q)\le2^{i+1}N'$, and each site is
$T^iy$ for at most $2^i$ starts $y$. By (3.1) the number of
$y\in S''$ with a site in $E_g$ before time $d$ is at most
$$
 \sum_{i<d}2^i\,KS^\epsilon(2^{i+1}N')^{1-\epsilon}
 \le KS^\epsilon N'^{\,1-\epsilon}\sum_{i<d}2^{2i+1}
 \le KS^\epsilon N'^{\,1-\epsilon}4^d .
$$
Under the uniform law on $S'$ or on $S''$ every atom is at most
$4/N'$. So such a $y$ has probability at most
$4K4^d(S/N')^\epsilon\le4K4^d2^{-\epsilon t}$. Let $\mu'$ and
$\mu''$ be the laws of $g(T^dy)$ for $y$ uniform on $S'$ and on
$S''$. The law of $g(y)$ for $y$ uniform on $S''$ is
$\alpha_{w+\theta-1}$. Hence
$$
 \|\lambda'-\mu'\|_1+\|\alpha_{w+\theta-1}-\mu''\|_1
 \le16K4^d2^{-\epsilon t}.
$$

*Step 5, residues.* For a nonzero integer $z$ and $j\ge0$ let
$G(z,j)$ be the unit mass at $g(z)$, an element of first norm
one of $\ell^1(\mathcal Y)$. Apply L15322 (c) to the $N'$
consecutive integers of $S''$, the date $d$, the class $a$ and
the exponent $2A$. With $C_T(2A)$ its implied constant, which
does not depend on $q$,
$$
 \Bigl\|3\sum_{y\in S'}G(T^dy,J_d(y))
        -\sum_{y\in S''}G(T^dy,J_d(y))\Bigr\|_1
 \le C_T(2A)\bigl(N'd^{-2A}+Q2^d\bigr).
$$
The two sums are $3\#S'\cdot\mu'$ and $N'\mu''$, and
$|3\#S'-N'|\le2$. Dividing by $N'$ and using (3.2),
$$
 \|\mu'-\mu''\|_1\le2^{1-t}
     +C_T(2A)\bigl(d^{-2A}+2^{d-t}\bigr).
$$

*Conclusion.* By Steps 1 to 5 and the triangle inequality the
left side of the proposition is at most
$$
 4K2^{-\epsilon t}+2^{1-t}+\tfrac12\Bigl(40\cdot2^{-t}
   +16K4^d2^{-\epsilon t}+2^{1-t}
   +C_T(2A)\bigl(d^{-2A}+2^{d-t}\bigr)\Bigr).
$$
Here $d^{-2A}\le4^At^{-A}$, $4^d2^{-\epsilon t}\le
2^{2\sqrt t-\epsilon t}$ and $2^{d-t}\le2^{\sqrt t-t}$. Each
term is at most a constant depending on $A$, $K$ and $\epsilon$
times $t^{-A}$. $\blacksquare$

## 4. The renewal estimate and the series

For a function $f$ of a real variable put
$$
 (\mathcal Pf)(t)=\tfrac12\bigl(f(t-1)+f(t+\theta-1)\bigr).
$$

**Proposition 4.1 (renewal; from the proof of L14159).** Let
$f:[2,\infty)\to\mathbb C$ be locally absolutely continuous and
let $B>0$ with
$$
 |f(t)|+\|f'\|_{L^2[t,t+1]}\le B\quad(t\ge2),\qquad
 |(I-\mathcal P)f(t)|\le Bt^{-2}\quad(t\ge3).
$$
Then $f(\infty)=\lim_{t\to\infty}f(t)$ exists and
$$
 |f(h)-f(\infty)|\le C_RB\,D(h)\qquad(h\ge2),
$$
with an absolute $C_R$.

This is the estimate stated in this form and derived in the
section "Renewal in logarithmic height" of the proof of L14159.
It is `entrance_renewal` in
`paper/parts/p01_one_random_start/entrance_rates.tex`. The
statement of L14159 does not contain it, so it enters here on
the standing of that proof. Its derivation cuts $f$ off below a
height $r$, sums the iterates of $\mathcal P$ over the fair walk
with steps $-1$ and $\theta-1$, replaces the binomial weights by
a Gaussian, and applies Poisson summation and the Parseval
identity for $f'$. No map enters.

**Lemma 4.2 (size of the series).** $D$ is decreasing, and there
are absolute $c_D,C_D>0$ with
$$
 c_Dh^{-1/2}\le D(h)\le C_Dh^{-25/206}\qquad(h\ge1).
$$

*Proof.* Each term of the series decreases in $h$. The statement
of L14159 gives absolute $c,C,c',C'>0$ with
$cD(h)\le\Delta(h)\le CD(h)$ and
$c'h^{-1/2}\le\Delta(h)\le C'h^{-25/206}$ for $h\ge1$, where
$\Delta$ is defined there. So $c_D=c'/C$ and $C_D=C'/c$ serve.
$\blacksquare$

The same statement gives, for each real $\tau\ge1$, that
$D(h)\ll_\tau h^{-1/(2\tau)}$ for $h\ge1$ exactly when
$\inf_{k\ge1}k^\tau\|k\theta\|>0$.

## 5. Convergence with a rate: clause (a)

Let $S$, $K$, $\epsilon$, $g$ and $E_g$ be as in Section 3. Put
$X_t=S2^t$ and $\xi_t=\alpha_{\log_2S+t}$ for $t\ge0$. So
$\xi_t$ is the law of $g(x)$ for $x$ uniform on the integers
$1\le x\le X_t$. For a subset $A$ of $\mathcal Y$ and $t\ge0$ put
$$
 f_A(t)=\frac1{X_t}\int_0^{X_t}
        \mathbf 1_A\bigl(g(\lceil y\rceil)\bigr)\,dy .
$$

**5.1.** The integral over $[0,\lfloor X_t\rfloor]$ is
$\lfloor X_t\rfloor\,\xi_t(A)$, and the rest of the range has
length below one. So
$$
 |f_A(t)-\xi_t(A)|\le1/X_t\le2^{-t}.
$$

**5.2.** The integral is a Lipschitz function of its upper end.
So $f_A$ is locally absolutely continuous, and at every $t$ with
$X_t$ not an integer
$$
 f_A'(t)=(\ln2)\Bigl(\mathbf 1_A\bigl(g(\lceil X_t\rceil)\bigr)
          -f_A(t)\Bigr).
$$
Hence $|f_A|\le1$ and $|f_A'|\le\ln2$ almost everywhere.

**5.3.** Let $t\ge3$. A signed measure $\nu$ has
$|\nu(A)|\le\|\nu\|_1$. By Proposition 3.1 with $A=2$ at the
height $\log_2S+t$, and by 5.1 at the three heights $t$, $t-1$
and $t+\theta-1$,
$$
 |(I-\mathcal P)f_A(t)|\le C(2,K,\epsilon)t^{-2}+3\cdot2^{-t}
 \le\bigl(C(2,K,\epsilon)+6\bigr)t^{-2},
$$
since $2^{-t}\le2t^{-2}$ for $t\ge1$.

**5.4.** By 5.2 and 5.3, Proposition 4.1 applies to $f_A$ with
$B=C(2,K,\epsilon)+6$, for every $A$. So $f_A(\infty)$ exists and
$|f_A(h)-f_A(\infty)|\le C_RBD(h)$ for $h\ge2$. By 5.1, for
$t\ge h\ge2$,
$$
 |\xi_t(A)-\xi_h(A)|\le2\cdot2^{-h}+2C_RBD(h),
$$
because $D$ is decreasing. The right side does not depend on $A$
and tends to $0$ as $h\to\infty$, by Lemma 4.2. So the laws
$\xi_t$ form a Cauchy family in total variation. The space
$\ell^1(\mathcal Y)$ is complete, and a limit in first norm of
probabilities is a probability. Let $\xi_\infty$ be the limit.
Then $\xi_\infty(A)=\lim_t\xi_t(A)=f_A(\infty)$ by 5.1, and for
$h\ge2$
$$
 d_{\rm TV}(\xi_h,\xi_\infty)=\sup_A|\xi_h(A)-f_A(\infty)|
 \le2^{-h}+C_RBD(h)\le\bigl(1/c_D+C_RB\bigr)D(h),
$$
since $2^{-h}\le h^{-1/2}\le D(h)/c_D$. For $1\le h<2$ the
distance is at most $1\le D(h)/D(2)\le\sqrt2\,D(h)/c_D$. This
proves clause (a) with
$$
 C(K,\epsilon)=\sqrt2/c_D+C_R\bigl(C(2,K,\epsilon)+6\bigr).
$$

## 6. Clauses (b) to (e)

**6.1. Clause (b).** By 2.2 the label $\Lambda$ has countable
range and the defect set $E$. By Lemma 2.3, (3.1) holds with
$S=Q$, $K=K_0$ and $\epsilon=\epsilon_0$. Clause (a) gives a
probability $\xi_\infty$ with
$d_{\rm TV}(\xi_h,\xi_\infty)\le C(K_0,\epsilon_0)D(h)$ for
$h\ge1$. Here $\xi_h$ is the law of $\Lambda(x)$ for $x$ uniform
on the integers $1\le x\le X$, with $X=Q2^h$. As $h$ runs through
$[1,\infty)$, $X$ runs through $[2Q,\infty)$. So the law of
$\Lambda(x)$ converges in total variation as $X\to\infty$, and
its limit is the law that L14710 (a) calls $\varpi$. Clause (b)
holds with $C_0=C(K_0,\epsilon_0)$.

**6.2. Clause (c).** Let $B$ be invariant. Then $x\in B$ exactly
when $T^kx\in B$, for every $k\ge0$, and $\Lambda(x)$ is a site
of the orbit of $x$. So $x\in B$ exactly when $\Lambda(x)\in B$,
and $\#(B\cap[1,X])=\lfloor X\rfloor\,\xi_h(B)$. By 6.1,
$$
 \Bigl|\frac{\#(B\cap[1,X])}X-\varpi(B)\Bigr|
 \le C_0D(h)+\frac1X\le\bigl(C_0+1/c_D\bigr)D(h),
$$
since $1/X\le2^{-h}\le D(h)/c_D$. In particular $d(B)$ exists and
equals $\varpi(B)$, as in L14710 (b). The indicator of $B$ has
the empty defect set, so clause (a) with $S=Q$ and $K=\epsilon=1$
gives the same bound with $C(1,1)$ in place of $C_0$, without the
label.

**6.3. Clause (d).** Let $F$ be a finite set of nonzero integers.
For $x\notin F$ the orbits of $x$ and of $Tx$ meet $F$ first at
the same site, or both miss it. So $F$ is a defect set of
$\Lambda_F$, whose range lies in $F\cup\{\text{none}\}$. For real
$S\ge\max(Q,\#F)$ and $N\ge1$, $\#(F\cap[-N,N])\le S$, which is
(3.1) with $K=\epsilon=1$. Clause (a) gives the limit $\varpi_F$
and the bound $C(1,1)D(h)$ at $X=S2^h$. The limit does not depend
on $S$, since the laws are indexed by $X$ alone.

The pair $(\Lambda,\Lambda_F)$ has the defect set $E\cup F$ and
countable range. By Lemma 2.3, for $S\ge\max(Q,\#F)$,
$$
 \#\bigl((E\cup F)\cap[-N,N]\bigr)
 \le K_0Q^{\epsilon_0}N^{1-\epsilon_0}+\min(2N,S)
 \le(K_0+2)S^{\epsilon_0}N^{1-\epsilon_0}.
$$
So clause (a) gives the bound $C(K_0+2,\epsilon_0)D(h)$ for the
joint law. Put $C_2=\max\bigl(C(1,1),C(K_0+2,\epsilon_0)\bigr)$.

Let $y\ne0$ and $F=\{y\}$. A positive $x$ lies in $P^+(y)$
exactly when $\Lambda_F(x)=y$. Take $S=Q$. Then
$\#(P^+(y)\cap[1,X])=\lfloor X\rfloor\,\xi_h(\{y\})$ with
$X=Q2^h$. So $d^+(y)=\varpi_F(\{y\})$ is the natural density of
$P^+(y)$, and as in 6.2
$$
 \Bigl|\frac{\#(P^+(y)\cap[1,X])}X-d^+(y)\Bigr|
 \le\bigl(C(1,1)+1/c_D\bigr)D(h)\qquad(X\ge2Q).
$$
The constant does not depend on $y$. Clauses (c) and (d) hold
with $C_1=\max\bigl(C_0,C(1,1)\bigr)+1/c_D$.

**6.4. Clause (e).** Apply Lemma 4.2 with $h=\log_2(X/Q)$
in (b), (c), and the last estimate of (d). For the two laws
with a finite set $F$ in (d), use $h=\log_2(X/S)$ instead.
The condition $S\ge\max(Q,\#F)$ ensures that (3.1) holds
with the constants used in 6.3.
