---
name: theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/shifts
desc: |
  A diagonal change makes the unit block of the adjoint an
  isometry. A convergent operator series separates it from
  doubling on multiples of three. Both shifts have countably
  infinite multiplicity on every component.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/shifts

***

We complete the sufficiency argument in
[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_proof|the proof of L15475]].
Keep the notation there. We have $p<1/3$, $D=R>1$, bounded
$C_n$ uniformly in $n,y$, and a bounded $h$ with $A'_\alpha h=h$,
zero on $M$ and uniformly positive on $U$.

## 1. Decay of the normalized forward powers

On a monomial the normalized image vanishes if it leaves the
domain. Otherwise
$$
       \|(P/R)^n e_x\|^2
          =R^{-2n}\left(\frac{x+1}{T^n x+1}\right)^\alpha .
$$
For $\alpha\ge0$ this tends to zero at every fixed $x$.
For $\alpha<0$ use $Tx+1\le(3/2)(x+1)$ and
$(3/2)^{-\alpha}<R^2$. The latter reduces to
$1<3^\alpha+1/3$, true since $\alpha>\log_3(2/3)$.
The uniform bound on $C_n$ gives power boundedness of $P/R$,
so convergence to zero extends by density to every vector.

## 2. Two isometries

With coordinates ordered as $U,M$, define the positive bounded
invertible diagonal $H$ by
$$
 H_{xx}=\begin{cases}
      \sqrt{h(x)} & x\in U,\\
      (x/(x+1))^{\alpha/2} & x\in M .
     \end{cases}
$$
Since the only predecessor of a multiple of three is its double,
$$
           H B H^{-1}=\begin{pmatrix} V&0\\ C&W\end{pmatrix},
             \qquad B=P^*/R.
$$
The columns of $V$ have disjoint supports and squared norms
$A'_\alpha h(y)/h(y)=1$ for $y\in U$, using $h=0$ on $M$.
Hence $V$ is an isometry. Its adjoint powers tend strongly to
zero, since the adjoint of the displayed matrix preserves the
first summand and is similar to $P/R$. The translates
$V^j\ker V^*$ for $j\ge0$ are mutually orthogonal and span a
dense subspace. Indeed
$$
        I-V^n(V^*)^n=\sum_{j=0}^{n-1} V^j(I-VV^*)(V^*)^j
$$
converges strongly to $I$. This identifies $V$ with a forward
shift. Each $y\equiv2\bmod9$ has two unit predecessors, so a
nonzero vector on that pair perpendicular to the column lies in
$\ker V^*$. The pairs are disjoint, and there are infinitely many
such $y$ in any component by doubling. The multiplicity is
countably infinite.

On $M$ the change of diagonal gives exactly
$W e_y=(r/R)e_{2y}$. Every odd multiple of three starts one
doubling chain, and every site of $M$ lies on one chain. The
targets $y\equiv5\bmod9$ give infinitely many different such
starts in each component, again giving countably infinite
multiplicity.

## 3. Removing the off-diagonal block

Since $\|W\|=r/R<1$, the series
$$
                    X=\sum_{j\ge0} W^j C(V^*)^{j+1}
$$
converges in operator norm. The isometry identity gives
$XV=C+WX$, and therefore
$$
 \begin{pmatrix} V&0\\ C&W\end{pmatrix}
 \begin{pmatrix} I&0\\ X&I\end{pmatrix}
 =
 \begin{pmatrix} I&0\\ X&I\end{pmatrix}
 \begin{pmatrix} V&0\\ 0&W\end{pmatrix}.
$$
Replace $X$ by $-X$ to invert the middle change of coordinates.
Taking adjoints and restoring the scalar proves
$P\sim R S_\infty^*\oplus r S_\infty^*$.

## 4. Spectral consequences

For $a>0$ the eigenvectors of $a S_\infty^*$ have entries
$(\lambda/a)^j v$ for $j\ge0$ with a common multiplicity vector
$v\ne0$. They are square summable exactly when $|\lambda|<a$.
The corresponding forward shift has no eigenvectors, as is seen
by starting at coordinate zero. Its approximate point spectrum
is the circle of radius $a$ by the argument in
[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_proof|Section 3 of the proof]].

The direct sum has infinite-dimensional kernel after subtracting
$\lambda I$ throughout $|\lambda|<R$. At $|\lambda|=R$ this
difference is injective but has nonclosed range. Truncate the
geometric string in the larger summand at length $n$ and
normalize it. The residual has norm $R/\sqrt n$, whereas an
injective bounded operator with closed range is bounded below.
Outside the closed disk the Neumann series gives an inverse.
Thus the spectrum and the Fredholm essential spectrum, defined
by failure of Fredholmness, are both the closed disk. Bounded
invertible similarity preserves these conclusions.
