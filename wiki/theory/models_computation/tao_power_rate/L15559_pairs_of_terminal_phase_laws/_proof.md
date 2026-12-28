---
name: theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/_proof
desc: |
  Average sharp sums at their own logarithmic scales and
  periodize a smooth test. Use two signs on adjacent bands
  to recover a lower bound involving Dawson's integral.
tags: []
sources: []
created: 2026-12-26T12:00:09Z
updated: 2026-12-26T12:03:45Z
---

# theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/_proof

***

For [[theory/models_computation/tao_power_rate/L15559_pairs_of_terminal_phase_laws/_index|L15559]]
assume the energy bound (1) and the smooth mixed limit (2).
The additional decay assumptions enter only in Section 3.
Write $w_H(k)=\sqrt H\langle k\theta\rangle$.

## 1. Averaging the sharp cutoff

The absolute sum of the $c_k$ through $2^H$ is $O(\sqrt H)$
for $H\ge1$, by (1) and $2|uv|\le |u|^2+|v|^2$.
We show that (2) survives insertion of the weight
$(1-|k|/N)_+$, where $N=\lfloor2^H\rfloor$.

The weighted sum is the mean of
$$
 \sum_{0<|k|\le m} c_k\Phi(w_H(k))\qquad(0\le m<N).
$$
The terms with $m<\sqrt N$ contribute $O_\Phi(\sqrt{H/N})$
to the mean. For larger $m$ write $H_m=\log_2 m$. Since
$x\Phi'(x)$ is bounded, integrating in the log of the dilation
gives
$$
 \sup_k|\Phi(w_H(k))-\Phi(w_{H_m}(k))|
 \ll_\Phi \ln(H/H_m)
 \ll \frac{\ln(2^H/m)}{H}.
$$
Here $H_m\ge H/3$ for large $H$. The average of $\ln(2^H/m)$
over $1\le m<N$ is bounded by integral comparison. Thus using
$H_m$ instead of $H$ in the retained terms costs $O_\Phi(H^{-1/2})$
in the mean. Each such sum uses its own sharp cutoff $2^{H_m}$.
Their common limiting value follows from (2), uniformly since
the smallest retained $H_m$ tends to infinity.

## 2. The averages near zero in the rotation index

Choose a nonzero even nonnegative smooth compactly supported
function $\psi$ on $\mathbb R$ and put
$\Phi=(\psi*\psi)/\|\psi\|_2^2$. Then $\Phi(0)=1$, and its
Fourier transform $\widehat\Phi=\widehat\psi^2/\|\psi\|_2^2$
is nonnegative, rapidly decreasing, and positive near zero.

Fix $R\ge1$. Periodize $\Phi(\sqrt H x/R)$ with period one.
For large $H$ this gives $\Phi(\sqrt H\langle x\rangle/R)$,
since the unperiodized support lies inside $(-1/2,1/2)$.
The coefficient at $n$ is
$(R/\sqrt H)\widehat\Phi(Rn/\sqrt H)$. Expand at $x=k\theta$,
multiply by $(1-|k|/N)_+c_k$, and sum, now including $k=0$.
The series is absolutely convergent and the sum over $k$ is
finite. By Section 1 with test $\Phi(\cdot/R)$ we obtain
$$
 \frac{R}{\sqrt H}\sum_{n\in\mathbb Z}
      \widehat\Phi(Rn/\sqrt H)(K_N*\nu)(n\theta)
 \ \longrightarrow\
 pq\left(1-\int_{\mathbb R}\Phi(w/R)D(w)\,dw\right).
$$
Inserting the definition of $D$ and interchanging the integrals
is valid since both $\Phi$ and $E$ are integrable. Fourier
inversion at zero gives $\int\widehat\Phi=1$. The right side is
$$
 pq\int_{\mathbb R}\widehat\Phi(v)(1-E(v/R))\,dv
 \le \frac{2apq}{R\sqrt\pi}
       \int_{\mathbb R}|v|\widehat\Phi(v)\,dv .                  \tag{5}
$$

The kernel is nonnegative with integral one, by
$K_N(x)=N^{-1}|\sum_{j=0}^{N-1}e(jx)|^2$. Pick $b>0$ such
that $\widehat\Phi$ has a positive minimum on $[-b,b]$.
Take $0<\delta\le b$ and $R=b/\delta$. Keep only
$|n|\le\delta\sqrt H$ in the nonnegative sum. The factor
$R(2\lfloor\delta\sqrt H\rfloor+1)/\sqrt H$ tends to $2b$.
Now (5) gives (3).

Suppose $\nu$ dominates $\eta$ times length on some open arc
for $\eta>0$. On a shorter closed subarc of positive length
in its interior, $K_N*\nu\ge\eta/2$ for large $N$. Indeed
the geometric sum formula gives $K_N=O(1/N)$ uniformly away
from zero. For each fixed $\delta>0$, the fraction of the
indices in (3) landing in that subarc tends to its length.
For each nonzero integral frequency the geometric sum over the
indices is bounded since $\theta$ is irrational. This proves
the assertion first for trigonometric polynomials, then for
continuous tests by uniform approximation, and then for an arc
by continuous upper and lower bounds. The resulting positive
lower bound in (3) is independent of $\delta$. Letting $\delta$
decrease to zero gives a contradiction.

## 3. Two factors and three

Group the frequencies with $|k|\ge2$ in shells
$2^{2^j}\le |k|<2^{2^{j+1}}$ for $j\ge0$. Each factor in (1)
has squared mass $O(2^{j/2})$ on the shell. If $\widehat B$
satisfies the stated decay for every power, fix $M>0$ and
choose $s$ with $2s>M+1/2$. Bounding the square of $\widehat B$
by $O_s(2^{-2sj})$ makes the shell contribution to the weighted
square sum for $\nu$ at most
$$
 O_{s,M}\big(2^{j(M+1/2-2s)}\big).
$$
This is summable. The trigonometric partial sums with coefficients
$c_k$ are Cauchy in $L^2$ by orthogonality. Their limit represents
$\nu$ since the two measures agree against trigonometric polynomials
and hence against all continuous tests. The density is nonnegative
almost everywhere. A positive essential lower bound on any open arc
would contradict Section 2.

Separately, (1) gives $\sum |c_k|\ll 2^{j/2}$ on the shell.
The additional factor $\widehat C$ costs $O(2^{-sj})$ in
supremum for some $s>1/2$. Thus the series for $\nu*C$
converges absolutely and uniformly. Its continuous sum is the
density by the same uniqueness argument and has positive integral.

## 4. A signed test on successive shells

Fix $0<R<M$ and $h>0$. Write $\beta=\exp(-h)$,
$H_i=\exp(hi)$, and $G(r)=\int_{-r}^r D(w)\,dw$.
For any test $\Phi$ of (2) bounded in modulus by one, consider
$$
 \sum_{2^{H_{i-1}}<|k|\le 2^{H_i}} c_k\Phi(w_{H_i}(k)).
$$
Its limit is
$$
 -pq\int_{\mathbb R}\Phi(w)
   \big(D(w)-\sqrt\beta D(\sqrt\beta w)\big)\,dw.                 \tag{6}
$$
Indeed subtract the sharp sums at $H_i$ and $H_{i-1}$, using
$\Phi(\cdot/\sqrt\beta)$ at the smaller height. The tests are
fixed while $i$ increases.

The lower limit of the absolute sum on the shell dominates
the absolute value of (6) for every such test. Approximate
$2\mathbf1_{[-R,R]}-\mathbf1_{[-M,M]}$ by convolution with even
nonnegative smooth kernels of integral one supported on shrinking
intervals. The tests remain bounded in modulus by one and have a
common compact support. Apply dominated convergence in (6) since
$D$ is continuous and bounded. The lower limit is at least
$$
 pq\left|2(G(R)-G(\sqrt\beta R))-(G(M)-G(\sqrt\beta M))\right|.
$$
There are $(\ln\ln K)/h+O_h(1)$ complete shells with $i\ge1$
through $K$. Summing the bound with an arbitrary fixed loss on
all sufficiently late shells, then sending that loss to zero,
gives a lower bound for the left side of (4) equal to the last
display divided by $h$. Since $D$ is even, $G'=2D$. As $h$ tends
to zero this bound tends to $pq|2R D(R)-M D(M)|$.

For $w>0$, integrate the cosine transform of $E$ by parts to get
$$
 D(w)=\frac{2}{\pi^{3/2}w}
        \int_0^\infty \exp(-s^2)\sin(2\pi ws/a)\,ds
     =\frac{2}{\pi^{3/2}w}\mathcal D(\pi w/a).
$$
Indeed the sine integral with argument $2vs$ vanishes at $v=0$
and has derivative one minus $2v$ times the integral, by
differentiating under the integrable majorant $2s\exp(-s^2)$
and integrating by parts. This gives Dawson's integral.
A further integration by parts bounds it by $O(1/v)$ for $v>0$.
Send $M$ to infinity and take the supremum over $R>0$ to obtain
the first inequality in (4).

For the rational comparison,
$$
 \mathcal D(1)>
 \frac{1+1/3+1/10+1/42}{11/4}=\frac{204}{385}.
$$
Use the first four terms of $\exp(s^2)$ in the integral and
$\exp(1)\le 8/3+5/96<11/4$ by a geometric bound starting with
$1/24$. Polynomial division gives
$$
 \frac{22}{7}-\pi=\int_0^1 \frac{x^4(1-x)^4}{1+x^2}\,dx>0 .
$$
Now $16(204/385)^2/(22/7)^3>(19/50)^2$, as required.

## 5. Checking the hypotheses for disjoint labels

Use the shortcut notation on the card. The following are
sufficient **assumptions** on its two limiting measures.
For $P=A,B,A+B$ let $m_P$ be its mass. Put
$C_0=2/(a\sqrt\pi)$. Suppose the sums
$$
 \sum_{0<|k|\le 2^H} |\widehat P(k)|^2\Phi(w_H(k))
$$
tend, for the tests of (2), to
$$
 \int_{\mathbb R}\Phi(w)
 \big(C_0m_P-m_P^2D(w)\big)\,dw.                                \tag{7}
$$
Disjointness makes $A+B$ the law restricted to the union.
Subtract the two single limits from the union limit. The linear
terms cancel and the quadratic terms give $-2pq\int\Phi D$.
In the finite sums the difference has coefficients $2\Re c_k$.
Pairing $k$ with $-k$ cancels the imaginary parts for an even
test. Thus (7) implies (2). The ordinary untwisted energy bound
(1) is still required and is used separately.

For the extra decay assumption on $B$, put
$Y=x3^j/(2^t z)>0$ at the stop. Suppose for every $M>0$ the
limiting means of $g(z)Y^{i\tau}$ exist and are
$O_M((\ln|\tau|)^{-M})$ for $|\tau|\ge2$, uniformly in
$|g|\le1$. Take $\tau=-2\pi k/\ln2$ and
$g(z)=\mathbf1_V(z)e(-k\log_2 z)$. The product is exactly
$\mathbf1_V(z)e(-k(\log_2 x-t+\theta j))$.
This gives the required bound on $\widehat B(k)$. Conjugation
suffices if the estimate is supplied only for positive $\tau$.
