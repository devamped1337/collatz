---
name: theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_proof
desc: |
  Separate two rational frequencies from one short correction
  record. Sum over their reduced denominators before inverting
  for the exact gcd. A maximum over the start residue permits
  sparse tests depending on the observed profile and carry.
tags: []
sources: []
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_proof

***

For [[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]] we use the correction
records in [[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_proof|Sections 2–5 of L14504]].
We first give the changes needed when both frequencies vary.

## 1. Characters of a progression and of the carry

Assume the following rational Subspace Theorem. For each fixed
dimension $n\ge2$ and fixed bases of rational linear forms
$L_{v,i}$ at $v=\infty,2,3$, the nonzero integer vectors with
$$
 \prod_{v}\prod_{i=1}^n |L_{v,i}(X)|_v < \|X\|_\infty^{-\epsilon}
$$
lie in a finite union of proper rational subspaces for each
fixed $\epsilon>0$. Use $|p|_p=1/p$.

First sample independent bits of bias $\alpha=r/m$ in
$[\kappa,1-\kappa]$ for some fixed $\kappa>0$. Write
$$
 \rho_j=K+J_j+1,\quad W=\sum_{j<m} w_j2^j3^{-\rho_j},
 \qquad W=3^{-K-r}C\quad\text{on }\Omega.
$$
Take $m\le N\le2m$. Write $[\,\cdot\,]_d$ for reduction to
an integer modulo $d$ by inversion of unit denominators, and
$e(t)=\exp(2\pi {\rm i}t)$. For reduced rationals $s=a/Q$ and
$t=b/U\in[0,1)$ with $Q,U$ prime to six, set
$$
 R_{s,t}=\sum_\pi
 \left|\mathbb E\left[{\bf1}_{\Omega,\Pi=\pi}
 e\left(\frac{[sW]_{2^N}}{2^N}+\frac{[bW]_U}{U}\right)\right]\right|.
$$
Only $t$ is reduced modulo one. Zero has denominator one.
There are $\beta,c_0>0$ such that counting distinct pairs
$(s,t)\ne(0,0)$ with $|a|\le2^{\beta m}$ and $Q,U\le e^{c_0m}$
gives
$$
                 \sum R_{s,t}\ll m^{C_2}.                       \tag{3}
$$
For each prescribed $h(m)=o(m)$, restricting the two denominators
to $\le e^{h(m)}$ gives $O_F(m^{-F})$ for every $F>0$.

Let $\mu_j$ be the representative in $[-1/2,1/2)$ of
$$
 2^{j-N}[s3^{-\rho_j}]_{2^{N-j}}+
              2^j[b3^{-\rho_j}]_U/U\pmod1,\qquad
 z_j=3^{\rho_j}\mu_j-s2^{j-N}.
$$
For all $0\le j<m$ reduction in both moduli gives
$$
 d_j=3^{w_j}\mu_{j+1}-2\mu_j\in\{0,\pm1,\pm2\},\qquad
 z_{j+1}=2z_j+3^{\rho_j}d_j.                                    \tag{4}
$$
Indeed $d_j$ is integral and has absolute value at most $5/2$.
On this forward reading $z_j$ has denominator dividing
$\operatorname{lcm}(Q,U)$. For the first summand this follows
because $Q3^{\rho_j}[s3^{-\rho_j}]_{2^{N-j}}-a$ vanishes
modulo $2^{N-j}$. Even for negative ranks in a backward reading
the congruence holds in $\mathbb Z_2$, so $z_j$ then still has
odd denominator.

## 2. Bounds for the correction record

From the left end of the paired interval of length $M_0$, take
$R\ge2$ successive windows of length $w_*=\lfloor M_0/(2R)\rfloor$.
Use only pairs contained in a single window. At a start $j$
call the pair useful if $|\mu_j|\ge4^{-s_0-2}$, mixed if its
sum is one, and safe if both $J_j,J_j+1$ satisfy the prefix
test at $j+1$. In a window $I$ let $U_I$ count useful pairs
and $M_I$ count those also safe and mixed. Given the profile,
the mixed orientations are independent and fair. Each of
these $M_I$ exchanges preserves the prefix and weight tests and changes the
phase by $\pm\mu_j$ since the one moves by one place without
a change of rank. Their changes add. Thus for
$\psi=\cos(\pi4^{-s_0-2})<1$,
$$
              R_{s,t}\le\mathbb E[{\bf1}_\Omega\psi^{\sum_I M_I}].
                                                                    \tag{5}
$$
The count $B_I$ of nonzero corrections in (4) satisfies
$B_I\le2s_0 U_I+O(s_0)$. For consecutive nonuseful pair starts
$i<j$ with $j-i\le s_0$, the integer
$3^{J_j-J_i}\mu_j-2^{j-i}\mu_i$ is smaller than one in modulus.
It vanishes. At an intermediate $k$ the difference
$\mu_k-2^{k-i}3^{J_i-J_k}\mu_i$ has denominator dividing a
power of three by (4) from the left and a power of two from
the right. It too has modulus less than one. All intervening
corrections therefore vanish. The other runs between successive
starts touch useful pairs or the ends.

Here are the precise record bounds we use from L14504. At a
right boundary $i$, in order of increasing offsets from the right,
write
$$
 A_t=\sum_{j<t}2^j d_{i-1-j}3^{\rho_{i-1-j}},\qquad
 z_i=2^t z_{i-t}+A_t.
$$
If $v=v_2(z_i)$ is finite, take a block of length
$v+D(v)$ with $D(v)=\max(1,\lfloor\log_2(1+v)/8\rfloor)$
when it fits. Repeat to the left. Otherwise use the rest as a
terminal piece, including when $v=\infty$. In the first $V=v$
positions of a complete block, or $V=\min(v,\text{length})$
of the terminal piece, $2^V\mid A_V$. Delete zero terms and
consecutive zero sums as in Section 2 there. Give the remaining
positions beyond $V$ literally. The resulting recorded corrections
$\widetilde d$ are zero at deleted positions and preserve the
weighted sum over the window.

With cost
$$
 C_I=B_I+\sum_{\rm complete}(1+\log_2(1+v))
$$
the number of records of cost $<b+1$ is at most
$m^{O(1)}2^{a_1 b}$ for an absolute $a_1$. The letters of the
window and the record determine $\widetilde d$. For any selection
of windows, also with arbitrary letters outside that selection
fixed, there is $a_0>0$ independent of $R$ with
$$
 \mathbb E[{\bf1}_\Omega 2^{a_0\sum C_I}\psi^{\sum M_I}]\ll_R1 .
                                                                    \tag{6}
$$
For fixed $L_0,F>0$, except on a set of probability $O_F(m^{-F})$
common to all frequencies, the support of $\widetilde d$ in each
window with $C_I\le L_0\log_2 m$ is covered by boundedly many
intervals of length $O_{L_0}(\sqrt m\log m)$. The number may
depend on $L_0,F$ and fixed parameters.

To check these imports, the code of Section 2 there needs only
the displayed divisibility, the five possible corrections, and
ranks decreasing by zero or one per offset. Rank differences
determine the two-adic valuations of the partial sums used to decode
the offsets. For Section 4 there,
usefulness and safety are known before each forward pair. Mixing
has conditional probability at least $\kappa$, and at an unsafe
pair the intermediate test fails with probability at least
$\kappa$. Hence for sufficiently small $\tau>0$ the forward
bound is $\mathbb E[{\bf1}_\Omega 2^{\tau\sum U_I}
\psi^{2\sum M_I}]\le1$.

Backwards, use ranks $K+r+1-\sum_{j\ge i}w_j$ at $i$ before
requiring $J_m=r$. They agree on $\Omega$. The suffix determines
$z_i$ and the block length. Equation (4) with odd denominators
forces a nonzero correction among the first $v+1$ positions
of a complete block. The backward sparse-list proof there tests,
for the last $t\le v$ with $A_t=0$,
$$
 z_i/2^t\equiv 3^{\rho_{i-t}}
 \sum_{j<v-t+D(v)}
 2^j d_{i-1-t-j}3^{\rho_{i-1-t-j}-\rho_{i-t}}
 \pmod {2^{v-t+D(v)}} .
$$
For each proposed $t$ expose offsets $t$ and higher in this
block. The left side has valuation $v-t$ and odd denominator,
the inner exponents are fixed, and the outer rank uses $t$
fresh bits. Section 3 there allows precisely this rational
target and every sparse correction list. Section 4 bounds the
chance of at most $\delta\log_2(1+v)$ nonzero corrections in a
large complete block by $O_\kappa(v^{-1/16})$. Its multiplication
over blocks and Cauchy–Schwarz with the forward bound thus give
(6), using the same $B_I$ estimate. The proof in Section 5
tests proposed records by dividing earlier partial sums by
$3^{\rho_i}$ and taking rank differences. It uses the same
sparse-list bound without the frequency or $z_i$ appearing in
the tests. This gives the asserted common exception with no
factor counting denominators.

## 3. Separating reduced pairs

Choose $R$ so that $a_0(R-1)>a_1+1$. A good word has at least
$\kappa w_*/2$ ones in every window. Failure costs at most
$R e^{-\kappa w_*/8}$ by the binomial tail bound. Since
$w_*\ge\rho m/(3R)$ eventually, choose $\beta,c_0>0$ so that
$$
 (\beta\log 2+8c_0)m<\kappa w_*/16,\qquad c_0<\beta\log 2/16.
$$
There are $O(2^{\beta m}e^{3c_0m})$ pairs, so the bad words
cost exponentially little in the sum of (5).

In a good window $[u_0,v)$, (4) and preservation of the
correction sum give the identity in $\mathbb Z_3$
$$
 s+2^{N-u_0}z_{u_0}+
 \sum_{j=u_0}^{v-1}2^{N-j-1}3^{\rho_j}\widetilde d_j
 =s+2^{N-v}z_v\equiv0\pmod {3^{\rho_v}} .                       \tag{7}
$$
Indeed the right side equals $2^{N-v}3^{\rho_v}\mu_v$,
where $\mu_v$ has denominator prime to three.

For fixed letters, entering count, and record, two possible
pairs would give the same sum in (7). Let $W_0$ be the least
common multiple of their four denominators, at most $e^{4c_0m}$.
If $s\ne s'$ take integer coordinates
$$
 X=W_0(s-s'),\qquad Y=W_0 2^{N-u_0}(z_{u_0}-z'_{u_0}).
$$
Then $0<|X|\le2^{\beta m+1}W_0<3^{\rho_v}$, forcing $Y\ne0$
by (7). For the coordinate forms with the first replaced at
three by the sum, the product in Section 1 is
$$
 \ll 2^{\beta m}W_0^2 3^{\rho_{u_0}-\rho_v}
 \le e^{-c_2m}
$$
for some $c_2>0$. Here $|z_{u_0}|,|z'_{u_0}|\ll3^{\rho_{u_0}}$
since $N-v\ge M_0/2$, and $\rho_v-\rho_{u_0}\ge\kappa w_*/2$.
The height is at most $e^{O(m)}$. Yet
$v_2(Y)\ge N-u_0$ exceeds $v_2(X)\le\log_2 |X|$ by order $m$.
No fixed rational relation can recur, since a nonzero term of
smallest valuation would be unique. The Subspace Theorem thus
excludes such pairs for all sufficiently large $m$.

If $s=s'$ the binary terms cancel. Differences of centered
phases have denominators dividing $W_0$, and (7) gives
$$
 3^{J_v-J_{u_0}}(\mu_v-\mu'_v)
       =2^{v-u_0}(\mu_{u_0}-\mu'_{u_0}).
$$
Hence $W_0(\mu_{u_0}-\mu'_{u_0})$ is divisible by a power of
three greater than $W_0$. This forces equality. Multiplication
by powers of two and three is invertible modulo $W_0$, so
$t=t'$. This proves uniqueness.

For the subexponential denominator range we also exclude a
nonzero pair whose recorded support lies in boundedly many
intervals of length $o(m)$. Otherwise pass to a subsequence with
constant interval count and limiting positions after division by
$m$. Merge coincident limiting positions. Multiply (7) by
$W_0=\operatorname{lcm}(Q,U)=e^{o(m)}$. Each group away from
$u_0$, supported between $i$ and $j$ inclusive, contributes an
integer coordinate $2^{N-j-1}3^{\rho_i}n$ with $|n|\le e^{o(m)}$,
by the span bound. Merge a group at the limiting position of
$u_0$ into the boundary term. This gives $2^{N-u_0-l}Z'$ with
$0\le l=o(m)$ and integral $|Z'|\le3^{\rho_{u_0}}e^{o(m)}$.

Delete zero coordinates and fix the surviving list on a subsequence.
For $s\ne0$ put $W_0s$ first. Some other coordinate survives since
$0<|W_0s|<3^{\rho_v}$. For $s=0$ put the boundary first.
Indeed $t\ne0$ and $z_{u_0}=3^{\rho_{u_0}}\mu_{u_0}$ has exact
denominator $U>1$. Before clearing this denominator, adding
integral corrections and multiplying by powers of two cannot
remove it.

The valuations at two of interior terms are $N-j-1+o(m)$,
that of the boundary at least $N-u_0-o(m)$, and that of $W_0s$
when present at most $\beta m+o(m)$. Thus all valuations are
separated by order $m$. The same fixed forms in this dimension
give a product at most
$2^{\beta m}3^{\rho_{u_0}-\rho_v}e^{o(m)}$. Each interior
power of two and of three cancels against its finite absolute
value, the boundary costs at most $|Z'|$, and the sum at three
gives $3^{-\rho_v}$. As before this is impossible by the
Subspace Theorem, or by $|n||n|_2|n|_3\ge1$ for a single
nonzero integer.

To prove (3), choose the first window of minimum cost and put
$b=\lfloor C_I\rfloor$ there. Given only this window's letters,
the possible pairs from all qualifying completions number at
most $m^{O(1)}2^{a_1b}$, including all possible entering counts.
For $b\ge L_0\log_2 m$ drop this window's factor in (5) and use
(6) on the others with their total cost at least $(R-1)b$.
After counting candidates the bound is
$m^{O(1)}2^{(a_1-a_0(R-1))b}$. Its tail beats $m^{-F}$ for
large enough $L_0$. Smaller costs contribute at most a polynomial
by the candidate count alone, giving (3) with $L_0$ fixed.
For subexponential denominators the exclusion just proved
precludes smaller costs except on the common exceptional set
of Section 2 with $L_0+1$. On it there are still only
$m^{O_{L_0}(1)}$ candidates per word. Choose the exponent for
that exceptional probability last. This proves both estimates.

## 4. From characters to residue classes

Use $N=m+\ell+1$, $P_0=2^{-m-\ell}|\Omega|$, and let $P_\Omega$
be uniform on $\Omega$. Fix $q,d'$ prime to six with $q\le e^{cm}$,
$d'\le e^{c_0m}$ and $c,\eta$ sufficiently small. They may
have common factors. We claim
$$
 \sum_\pi\max_{a,b}
 \left|qd'\frac{\Pr_i(E,\Pi=\pi,x\equiv a\bmod q,
                   C\equiv b\bmod d')}{P_0}-P_\Omega(\pi)\right|
 \le \mathcal E(q,d'),                                          \tag{8}
$$
where $P_\Omega(\pi)=P_\Omega(\Pi=\pi)$ and for fixed constants
$C_3,C_4,c_3>0$ we can take
$$
 \mathcal E(q,d')=C_3m^{C_4}
 \sum_{\substack{|h|\le2^{\beta m},\ 0\le t<1,\\
                   \operatorname{den}(t)\mid d'\\(h,t)\ne(0,0)}}
       R_{h/q,t}+C_3e^{-c_3m}.                                   \tag{9}
$$
Here $h$ is integral and $t$ rational.

The class of $x$ selects one progression of indices of length
$M/q+O(1)$. Divide it into blocks with lengths differing by
at most one, using the fewest blocks with lengths $\le 2^{m-1}$.
Every length $n$ is $\gg\min(M/q,2^{m-1})$. From the block's
first odd value $x'$ use $x=x'+q3^K v$, $0\le v<2^m$, with
$v/2^m\in I=[0,n/2^{m-1})$. The condition $w_0=1$ forces
$v$ even. Changing $v$ by $2^j$ preserves the first $j$ bits
and changes $T^jx$ by the odd number $q3^{K+J_j}$. Therefore
the word specifies exactly one $v\bmod 2^m$. By the same
bijection the arrival bit and prescribed continuation specify
a class $a'\bmod 2^{\ell+1}$ for $y$. On the row the two tests
hold precisely when
$$
 \frac{[q^{-1}(-3^{-K}x'-W+2^m3^{-K-r}a')]_{2^N}}{2^N}
                   \in 2^{-\ell-1}I\pmod1 .
$$
This is the unique lift of $v$ giving that endpoint class.
The arc has length $\xi=n/2^{m+\ell}\gg 2^{-2\eta r}/q$.
The carry test is a single class of $W$ modulo $d'$.

Bound the arc indicator above and below by functions with linear
ramps of width $\Delta=2^{-\beta m/2}$ outside and inside the
ends. Their means are $\xi+O(\Delta)$ and the nonconstant Fourier
coefficients are $O(\min(\xi,1/(\Delta h^2)))$ by integration
on the linear pieces. Multiply both bounds by the nonnegative
carry indicator, whose exact Fourier coefficients have modulus
$1/d'$. After division by $\xi/d'$, the mean error and the tail
$|h|>2^{\beta m}$ together cost $O(d'\Delta/\xi)$ times the
Bernoulli profile mass on $\Omega$. The other coefficients are
bounded by a constant after normalization. The varying start,
endpoint, and carry targets change only phases. Changing the
sign of a frequency or multiplying a carry target by a unit
permutes the same frequency set. Thus each profile has one
majorant for every block and both target classes before summing
over profiles.

All row words have Bernoulli mass $e^{-rS(u)}$. Cutting at a
minimum of $\theta J_i-i$ gives a qualifying rotation of each
word of weight $r$, so
$$
 |\Omega|\ge \binom mr/m\gg m^{-3/2}e^{rS(u)}                    \tag{10}
$$
by Stirling. Dividing by the global Bernoulli mass of $\Omega$
therefore costs only a polynomial. The factor $\xi/n=2^{-m-\ell}$
gives $P_0$ on passing from word counts to the sample.
Average over blocks by length. Restoring the class proportion
introduces relative rounding error $O(q/M)$ on the main term.
Both $q/M$ and $d'\Delta/\xi$ are exponentially small if
$c+c_0+2\eta\log 2<\beta\log 2/2$ and $c<(1-\eta)\log 2$.
This proves (8) with the maximum inside the sum.

## 5. Two elementary counting estimates

We give the prime estimates used in the sieve and its consequences.
With $\Lambda$ the von Mangoldt function, $\sum_{n\le x}\Lambda(n)
\ll x$ follows by summing the bound $\log\binom{2k}k$ on
$(k,2k]$ over dyadic $k$. Each prime power there contributes
at least its prime's logarithm by the factorial valuation
formula. Expanding $\log(\lfloor x\rfloor!)$ as
$\sum_{n\le x}\Lambda(n)\lfloor x/n\rfloor$ now gives
$\sum_{p\le x}(\log p)/p=\log x+O(1)$ after deleting higher
powers of bounded total contribution. Partial summation gives
$\sum_{p\le x}1/p=\log\log x+b+O(1/\log x)$ with constant $b$.

For the exact product constant put
$A(t)=\sum_{p^j\le e^t,\ j\ge1}1/(jp^j)=\log t+b'+o(1)$
as $t\to\infty$, since the terms with $j\ge2$ are summable.
For $s>0$ the Euler product gives
$$
 \log\zeta(1+s)=s\int_0^\infty e^{-st}A(t)\,dt
                =-\log s-\gamma_{\rm E}+b'+o(1)
$$
as $s\downarrow0$. The error follows by splitting at fixed
large $t$. Here $\int_0^\infty e^{-v}\log v\,dv=-\gamma_{\rm E}$
follows by approximating the exponential by $(1-v/n)_+^n$.
The integral then equals
$\frac n{n+1}(\log n-\sum_{j=1}^{n+1}1/j)$ by integration
by parts, and the integrands are dominated by $e^{-v}|\log v|$.
Since $s\zeta(1+s)\to1$ by integral comparison, $b'=\gamma_{\rm E}$.
Completing the higher-power sum costs $o(1)$, proving
$$
            \prod_{p\le x}(1-1/p)\sim e^{-\gamma_{\rm E}}/\log x.
                                                                    \tag{11}
$$

For every $d\mid D$ we also need
$$
   \#\{w\in\Omega:d\mid C\}\le m^{O(1)} e^{rS(u)}d^{-\lambda}.
                                                                    \tag{12}
$$
Write $C(v)$ with the actual weight of a subword $v$. Deleting
the first letter and appending it gives a rotation $w'$ with
$2C(w')=3^{w_0}C(w)-w_0D$, by expansion. Hence the divisibility
test survives rotation. Rotate at a minimum of $J_i-\alpha i$.
All prefixes now have density at least $\alpha$ and all suffixes
density at most $\alpha$. Delete the suffix $v$ of length
$$
 n=\max\left(0,\left\lfloor\frac{\log d-\log(m+1)}
                                  {\alpha\log3}\right\rfloor\right)
       <m .
$$
Its contribution at position $j$ is at most
$2^j3^{\alpha(n-1-j)}\le 3^{\alpha n}$ since
$\alpha\log3>\log2$. Thus $C(v)<d$, also for $n=0$.

Given the retained prefix $a$, its weight fixes that of $v$.
The identity $C(av)=3^{J_n(v)}C(a)+2^{m-n}C(v)$ then determines
$C(v)$ modulo $d$, hence exactly. At known length and weight
the parity of $C(v)$ gives its first bit. Subtract its possible
contribution and halve to continue. Thus the prefix determines
the entire rotation. Each possible prefix has Bernoulli mass
at least $e^{-(m-n)H(\alpha)}$, where
$H(\alpha)=-\alpha\log\alpha-(1-\alpha)\log(1-\alpha)$,
since $\alpha>1/2$. Count prefixes by total probability and
allow $m$ rotations. This gives (12) using $mH(\alpha)=rS(u)$
and $H(\alpha)/(\alpha\log3)=\lambda$.

## 6. Exact gcd and the sum over moduli

For $q$ prime to six, on the atom $G=l$ observe
$$
        \Pi,\quad l,\quad b=C/l\bmod q,\quad a=x\bmod q .
$$
Use the same observations in the model by Chinese remaindering
$C_p/l,X_p$ at the powers dividing $q$. For $q=1$ the residue
coordinates are trivial. Compare the measures
$\mathbf{1}_E G^z\,d\Pr_i/P_0$ and the unnormalized tilted model
of total mass $M_z$. Write $\delta_q(\pi,l,b,a)$ for the
difference of their observed masses and put
$$
       D_q=q\sum_{\pi}\sum_{l\mid D}\sum_b\max_a|\delta_q(\pi,l,b,a)| .
$$
We show for some $c,\eta>0$ and every fixed $B\ge1$, $F>0$ that
$$
 \sum_{q\le e^{cm}}'\frac{B^{\omega(q)}}q D_q\ll_{B,F}m^{-F} M_z,
 \qquad
 D_q\ll_F m^{-F}M_z\quad(\log q\le h(m))                         \tag{13}
$$
for every prescribed $h(m)=o(m)$. The second estimate allows
arbitrary powers of primes at least five and its constant may
depend on $h$.

Before weighting, invert the gcd condition by
$$
 {\bf1}_{G=l}=\sum_{l\mid d\mid D}\mu(d/l){\bf1}_{d\mid C}
$$
with the arithmetic Möbius function. The same identity holds
for the model, where $d\mid C$ means divisibility at every
local prime power. For each term the residue $C/l\bmod q$
is well defined even away from the atom. Put
$d'=\operatorname{lcm}(d,ql)\mid dq$. There are $d'/d$ classes
of $C\bmod d'$ compatible with $d\mid C$. Each gives just one
$b$. The untilted model has uniform independent $x,C$ classes
modulo $q,d'$ respectively, independently of the profile.
For $d'\le e^{c_0m}$, (8) therefore bounds the contribution
to $D_q$ before the coefficient $l^z|\mu(d/l)|$ by
$$
        q\,\frac{d'}{d}\,\frac{\mathcal E(q,d')}{qd'}
            =\frac{\mathcal E(q,d')}{d}.                        \tag{14}
$$
In particular no off-atom convention about the valuation of a
quotient is needed during inversion.

Choose
$$
       \lambda\le S(\theta)/\log3<v<\delta<\delta'<1 .
$$
This is possible since $S$ increases and
$S(\theta)=\theta H(1/\theta)<\theta\log 2$. Take $c<c_0/2$.

**Small divisors.** Fix $\log d\le m^\delta$ and $l\mid d$.
For the second estimate in (13), $\log d'\le m^\delta+h(m)=o(m)$,
so (9) and the smaller-denominator estimate of (3) give
$\mathcal E(q,d')\ll_F m^{-F}$ directly. For the first estimate,
sum (9) with weights $B^{\omega(q)}/q$. By Section 5 their sum is
at most $\prod_{p\le e^{cm}}(1+B/p)=m^{O_B(1)}$.
A reduced pair $(s,t)$ of denominators $Q,U$ occurs at most once
for each $q$, since $h=sq$ is fixed. Its occurrence forces
$$
   Q\mid q,\qquad U\mid dq,\qquad
       V=\operatorname{lcm}(Q,U/\gcd(U,d))\mid q.
$$
The sum of its weights is zero if $V$ is nonsquarefree and otherwise
at most $m^{O_B(1)}B^{\omega(V)}/V\ll_B m^{O_B(1)}V^{-1/2}$.
For the last bound put the finitely many primes below $B^2$
into the constant. If either denominator exceeds $e^{m^{\delta'}}$,
then $\log V\ge m^{\delta'}-m^\delta$. This saving absorbs
the polynomial in (3) and (9). For the remaining pairs apply
the smaller-denominator bound in (3) after increasing the
requested exponent. Thus the weighted sum of (9) is also
$O_{B,F}(m^{-F})$, uniformly in $d,l$.

The remaining cost in (14) satisfies
$$
 a_z(d)=\sum_{l\mid d}l^z|\mu(d/l)|
       =\prod_{p^j\parallel d}(p^{jz}+p^{(j-1)z}),\qquad
 \sum_{d\mid D}a_z(d)/d\le m^{O(1)}M_z .
$$
Indeed $\Pr(d\mid G_*)=1/d$ before weighting gives the stated
Euler factors of $M_z$ by telescoping. At $p^a\parallel D$
the left factor exceeds that of $M_z$ by
$2\sum_{j=1}^a p^{(j-1)z-j}\ll1/p$ since $z$ stays below one
by a fixed amount. Use Section 5 and $D\le3^r$. The polynomial
loss is harmless.

**Intermediate divisors.** If $m^\delta<\log d\le c_0m/2$,
(9) is polynomial by (3), as $d'\le e^{c_0m}$. The $q$ sum
again costs a polynomial. But
$$
 \sum_{\substack{d\mid D\\\log d>m^\delta}}a_z(d)/d
 \le e^{-(v-z)m^\delta}\sum_{d\mid D}2^{\omega(d)}d^{v-1}
 \le \exp(-(v-z)m^\delta+O(m^v)).
$$
Each local factor in the last sum is $1+O_v(p^{v-1})$ and the
$i$th of $O(m)$ primes is at least $i+1$.

**Large divisors.** If $\log d>c_0m/2$, replace each maximum
by the sum over $a$. The cost in $D_q$ before the coefficient
$l^z|\mu(d/l)|$ is bounded by $q$ times the sum of the two
untilted masses with $d\mid C$. In the model this mass is
$1/d$. For the sample each word occurs at most $M/2^{m-1}+1$
times by the parity bijection. Using (10) and (12), division
by $P_0$ gives at most $m^{O(1)}2^{2\eta r}d^{-\lambda}$.
Here the first $m$ bits suffice for an upper bound. Since
$z\le\lambda-\nu$, summing over $l,d$ and the moduli in (13)
costs at most
$$
        \exp\big((c+2\eta\log 2-\nu c_0/2)m+o(m)\big).
$$
Indeed the outside $1/q$ cancels the loss $q$ in the sum.
For a single $q$ in the second estimate of (13) this loss
is $e^{o(m)}$. Also $\tau(D)=e^{o(m)}$ and $B^{\omega(q)}=e^{o(m)}$
on the indicated ranges. Splitting prime divisors at $\sqrt m$
gives at most $\sqrt m$ small ones of exponent $O(m)$ and
total multiplicity $O(m/\log m)$ among larger ones. Shrink
$c,\eta$ so the displayed exponent is negative by order $m$.
This completes (13).

## 7. Reading the local tests

At $q=1$, (13) implies (1). For normalized measures $P,P_*$
both estimates in (13) therefore hold with $M_z$ replaced by
one and $\delta_q$ recomputed with these measures. Indeed for
the model alone the expression defining $D_q$ is one after
normalization, since the $X_p$ remain uniform conditional on
all carries and the word. The normalization error in the sum
costs at most a polynomial by the weight bound in Section 6.

For fixed $\pi,l,b$ the available residue formulas are
$$
 2^m y\equiv 3^r a+lb,\qquad
 2^m L\equiv(D/l)a+b\pmod q.                                    \tag{15}
$$
They hold also in the model. At $p\mid q$, each of $x,y$ has
one root as a function of $a\bmod p$. For $L$ the slope is
a unit when $v_p(l)=v_p(D)$. Otherwise $C/l$ is a unit at
$p$ on this exact atom and $L$ has no root. Thus for squarefree
$q$ there are at most $3^{\omega(q)}$ classes $a$ meeting the
joint condition. Impossible classes $b$ have zero mass on both
sides. Summing the discrepancies over the allowed classes costs
at most $3^{\omega(q)}D_q/q$ in the normalized notation. Use
(13) with $3B$ to get (2).

More generally, for any partition of a retained set of classes
into disjoint outcomes, suppose that given $\pi,l,b$ it retains
at most a fraction $\xi_q$ of all $a$. The sum of absolute
errors over $\pi,l$ and outcomes is at most $\xi_q D_q$ by
the same maximum. For $\log q\le h(m)=o(m)$ this is
$O_F(\xi_q m^{-F})$ by (13), including for prime powers.
Only this last form is needed for the valuation records.
