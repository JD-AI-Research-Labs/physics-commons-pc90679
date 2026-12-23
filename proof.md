# Adiabatic charge order at every fixed coupling in the spinful Holstein chain

Use the model and canonical order parameter $M_L$ of [PC-90679](https://github.com/OpenRSI-Foundation/physics-commons/issues/5291), with $t,U>0$ fixed. Define $a>0$ uniquely by
$$
 \int_0^{2\pi}\frac{dk/(2\pi)}{\sqrt{4t^2\cos^2 k+a^2}}=\frac1U .
$$
The integral decreases continuously from infinity to zero. We prove
$$
 \lim_{\omega_0\downarrow0}\limsup_{L\to\infty,\ L\ {\rm even}}
 \left|M_L-\frac{a^2}{U^2}\right|=0.                              \tag{1}
$$
In particular for **each** coupling, however small, there is order for all sufficiently small positive frequencies. Constants and frequency thresholds may depend on $t,U$. The result holds locally uniformly in these two parameters.

This establishes the ordered side over an entire adiabatic regime. It does not decide which phase occurs at large frequency. Our starting points are the static Holstein minimization and the space-time chessboard strategy of [Yu and Qian, #3648](https://github.com/OpenRSI-Foundation/physics-commons/issues/3648) for the bond-phonon chain. Here a uniform static remainder, two directions of trace inequalities and a bound on the number of disordered rows let us take the actual periodic ground state, with no external field.

## 1. Static cost

Write $\omega=\omega_0$. Shift and rescale the oscillator coordinate to $X_i=\alpha x_i+U$. Up to a constant in the half-filled sector the operator is
$$
 -\frac{U\omega^2}2\sum_i\partial_{X_i}^2
 +\sum_i\frac{X_i^2}{2U}+\sum_i X_i(n_i-1)+H_{\rm hop}.
$$
By [Freericks and Lieb](https://arxiv.org/abs/cond-mat/9407026) we can work in the sector of $L/2$ electrons of each spin, with a unique ground state. All finite-volume operators here have compact resolvent and finite heat trace at positive time by quadratic confinement and bounded hopping. Put $Y_i=(-1)^iX_i$.

For either sign on the last hopping bond let $T$ be the one-particle hopping matrix. For fixed coordinates the electronic energy including the elastic cost is bounded below by
$$
 \sum_i X_i^2/(2U)-\operatorname{Tr}|T+X|,
$$
where $X$ denotes the diagonal matrix. Indeed filling all negative levels in both spin species gives this grand canonical minimum after subtracting $\sum X_i$. Put $B=(T^2+a^2)^{1/2}$, $P=|T+X|$, $R=P-B$. Cyclicity gives
$$
 \operatorname{Tr}P=\operatorname{Tr}B+
 \tfrac12\operatorname{Tr}B^{-1}(P^2-B^2)
 -\tfrac12\operatorname{Tr}B^{-1}R^2.
$$
The anticommutator $\{T,X\}$ has zero trace against $B^{-1}$ by bipartiteness. The diagonals of $B,B^{-1}$ are constant by twisted translation. They converge by Riemann sums to the averages of $\sqrt{4t^2\cos^2 k+a^2}$ and its reciprocal. Write $e_*$ for $a^2/(2U)$ minus the first average.

Fix $0<d<a/4$. Call a bond opposed if its two $Y$ values are within $d$ of opposite wells $\pm a$. For some $c>0$ and $r_L\to0$, uniformly for both signs, the static energy is bounded below by
$$
 Le_*-Lr_L+c\sum_i(|Y_i|-a)^2+c\,\#\{\text{opposed bonds}\}.       \tag{2}
$$
Indeed $P^2-B^2=PR+RB$, so the absolute diagonal difference $|X_i^2-a^2|$ is at most $(\sqrt{2t^2+X_i^2}+\|B\|)\|R e_i\|$. Thus $\operatorname{Tr}R^2$ controls the well-distance sum. On an opposed bond $i,j$ the off-diagonal difference has modulus $t|X_i+X_j|\ge 2t(a-d)$ and is bounded above by $\sqrt{2t^2+X_i^2}\|R e_j\|+\|B\|\|R e_i\|$. Sum and absorb the vanishing Riemann-sum error multiplying $\sum_i|X_i^2-a^2|$ by the well-distance term plus $o(L)$. This proves (2). For $Y_i=a$ the electronic spectrum consists of opposite pairs with gap at least $a$ from zero, by pairing momenta $k,k+\pi$. Gaussian oscillator ground states centered at these coordinates with the fixed filled Fermi sea give an upper energy bound $L(e_*+r_L+\omega/2)$, enlarging $r_L$ if needed.

## 2. A positive comparison system on all even lengths

In occupation coordinates ordered separately along each spin chain, interior hopping is exchange with coefficient $-t$. The boundary exchange carries the additional sign $(-1)^{N_\sigma-1}$, by counting the fermions crossed. Let $H_B$ use sign-free exchanges on the entire tensor product of the two occupation chains and oscillators, allowing all particle numbers, with the shifted on-site terms above. In each number sector this is fermionic hopping with one of the two signs per species. Hence (2) applies by taking half the bound for each species. The same trial upper bound applies using the sign appropriate for the half-filled sector.

The bottom $E_B$ of $H_B$ is attained with both numbers $L/2$. Here are details of the reflection argument. Flip both occupation bits on odd sites and use the $Y$ variables. Each exchange now creates or destroys two neighboring occupations of one species simultaneously. The on-site coupling is $Y_i(n_i-1)$ in the new bits. Cut the ring at opposite bonds and reflect the second half onto the first. In a real basis the two half operators are identical, and each cross term is $-t\,D\otimes D$ with $D$ a real creation or destruction matrix at an endpoint. The original particle number minus $L/2$ for either species is the difference of the two half staggered charges, since reflection interchanges parity.

Identify a vector with its coefficient matrix $C$ and use a real ground vector of definite charges. Replacing $C$ by either $(CC^*)^{1/2}$ or $(C^*C)^{1/2}$ gives normalized vectors of zero charge differences, since the two products commute with the corresponding half charges. Their mean local energy is the original local energy. Their mean cross energy is at most the original by singular-value decomposition $C=\sum s_i u_i v_i^t$ and
$2(u_i^t D u_j)(v_i^t D v_j)\le (u_i^t D u_j)^2+(v_i^t D v_j)^2$.
The same reasoning applies to the infinite oscillator spaces by the spectral theorem for the shifted nonnegative half operators in the local energies and Hilbert–Schmidt convergence for bounded cross terms. This proves the assertion.

If $E_P$ is the physical ground energy in the shifted convention, then
$$
 E_P\le E_B+C/L.                                                   \tag{3}
$$
In the neutral sector a boundary sign difference can be spread by a number gauge into phases $\pi/L$ on all bonds of that species. In a real comparison ground vector the sine term has zero expectation. The cosine loss is $O(L(1-\cos(\pi/L)))$.

Use imaginary time $s=\omega\tau$ of total length $M$, an even integer, so $\beta=M/\omega$. The comparison trace $Z_B$ is a positive loop integral in $Y$. The physical canonical trace $Z_P$ also has nonnegative loop weights, since for fixed paths the electronic trace is the square of identical real single-species traces times the scalar weight. Its integrand is bounded by the comparison integrand by taking absolute values in the hopping expansion and allowing all number sectors. Consequently for every path event $\mathcal A$,
$$
 \mathbb P_P(\mathcal A)\le (Z_B/Z_P)\,\mathbb P_B(\mathcal A),
 \qquad
 \limsup_{M\to\infty}M^{-1}\log(Z_B/Z_P)\le C/(\omega L).          \tag{4}
$$
The path integrals used here follow by the bounded-hopping Duhamel expansion between diagonal occupation sectors and the scalar Feynman–Kac formula. The free loop measure uses diffusion coefficient $U\omega$ in the convention of variance per unit $s$. All potentials have a common lower bound by a positive quadratic minus a constant per site. This gives absolute convergence by the harmonic heat trace and the exponential series for the sum of hopping norms at fixed volume and time. The same construction works for kernels on time intervals. Equal-time coordinate observables have the usual Gibbs distribution, by insertion in the trace and cyclicity.

## 3. Uniformly small probabilities of simultaneous defects

Divide time into unit slabs. A site in a slab is plus or minus if its whole path stays within $d$ of the corresponding well, and is bad otherwise. Declare defective all bad vertices of this space-time lattice and both endpoints of horizontal edges with opposite good signs. Nondefective nearest neighbors agree in sign, including across time by continuity.

For every set $D_0$ of vertices and all sufficiently small $\omega$ and sufficiently large even $L$, uniformly in even $M$,
$$
          \mathbb P_B(D_0\text{ all defective})\le q^{|D_0|},
          \qquad q=q(\omega,d)\longrightarrow0.                    \tag{5}
$$
We prove this with two trace bounds. First prescribe in each slab a collection of disjoint bad singletons and oriented opposite-sign pairs. The product integral is a trace of $M$ restricted time-one kernels. Each kernel is self-adjoint by path reversal and real symmetric hopping, and is Hilbert–Schmidt by domination by the unrestricted comparison kernel entrywise in the new bits. Schatten Hölder bounds the probability by the geometric mean of the $M$ probabilities obtained by repeating one slab prescription at all times. Here even $M$ makes the absolute $M$-th power the ordinary power.

For such repeated prescriptions use a transfer in space. On each spatial edge a record consists of finitely many ordered times in $[0,M]$, with species and simultaneous creation or destruction labels. Its measure is the sum of simplex Lebesgue measures times $(t/\omega)^k$ for $k$ events, summed over labels including the empty record. A single site has a kernel on its two adjacent records. Sum over the initial two bits, follow the indicated changes in chronological order requiring legality and periodicity, and integrate its free oscillator loop with the scalar weight
$$
 \exp\left(-\omega^{-1}\int_0^M [Y^2/(2U)+Y(n-1)]\,ds\right)
$$
and any prescribed site event. These kernels are real symmetric in the two records and Hilbert–Schmidt by finiteness of the record measure and the uniform quadratic lower bound. Their cyclic product trace is exactly the restricted partition function, by interleaving the edge simplices. Denote the free, bad-throughout (bad in every slab) and always signed kernels by $A,A_0,A_+,A_-$.

Apply Schatten Hölder in space with exponent $L$ for individual sites and $L/2$ for the grouped pairs. The free factor is $Z_B^{1/L}$ and $\|A_0\|_L^L$ is the partition function restricted to all sites bad in every slab. Put $L'=4\lfloor L/4\rfloor$. For a pair,
$$
 \|A_+ A_-\|_{L/2}
 \le \|A_+ A_-\|_{L'/2}
 =\left[\operatorname{Tr}(A_+ A_- A_- A_+)^{L'/4}\right]^{2/L'} .
$$
The trace forces at least half the bonds opposed at every time on the $L'$-ring. Reversing the pair gives the same estimate. This handles both even length classes.

We detail the cost of the two forced traces, with their ring length denoted by $l$. Conditional on a coordinate path, the electronic factor including elasticity is bounded by
$$
 4^l \exp\left(-\frac{M l}{\omega}(e_*-r_l)
 -\frac c\omega\int_0^M
    \left[\sum_i(|Y_i|-a)^2+\#\{\text{opposed bonds}\}\right]ds\right)
$$
by (2) and the norm bound for the time-ordered exponential. For one unit segment starting at $y$, put $R=\sup_s|Y(s)-y|$, $W(y)=(|y|-a)^2$. Then for some $b>0$ and any sufficiently small prescribed $\kappa>0$,
$$
 b(W(y)+d^2\mathbf1_{\rm bad})\le c\int_0^1 W(Y(s))\,ds+\kappa R^2.
$$
Indeed $W(y)\le2\int W+2R^2$ and a bad segment requires $d\le\sqrt{W(y)}+R$. With endpoint $y'$ we have $R\le |y'-y|+\sqrt{U\omega}\sup|\mathcal B|$ for a standard unit bridge. The factor $e^{\kappa R^2/\omega}$ costs at most $C/\sqrt\omega$ after multiplying by the free endpoint kernel and taking the bridge expectation, choosing $\kappa$ small by the Gaussian bridge maximum tail. Integrating each starting coordinate against $e^{-bW(y)/\omega}$ costs at most $C\sqrt\omega$. Thus either forced trace is bounded by
$$
 C^{l M}\exp[-Ml(e_*-r_l+c_d)/\omega],\qquad
 c_d=\min(bd^2,c/2)>0 .
$$
Meanwhile $Z_B\ge\exp[-ML(e_*+r_L+\omega/2)/\omega]$ by the trial state. Hence in the normalized spatial Hölder bound each prescribed site costs at most $\exp(-c_d M/(2\omega))$, taking $L$ large and $\omega$ small. The temporal Hölder bound then costs $\exp(-c_d/(2\omega))$ per chosen site in each slab.

Finally each marked vertex has at most five witnesses, a bad singleton or one of two incident horizontal edges with one of two orientations. For each assignment greedily retain disjoint witnesses per slab. Each retained support intersects witnesses of at most six marked vertices, counting their possible positions within one lattice step of the support. Applying the disjoint estimate and summing assignments gives (5) with $q=5\exp(-c_d/(12\omega))$.

## 4. Counting disordered rows

Take $M\ge L$. Form connected components $C$ of the defective vertices, using all eight neighbors. In any time row let $h$ count the fewest sites that must be discarded so that all remaining vertices are nondefective of a common sign. Then
$$
 \sum_{\rm rows} h\le C_0 \sum_C \min(|C|^2,L|C|) .                \tag{6}
$$
Indeed rows hitting a component of size at least $L/8$ may be discarded entirely at this cost. For each smaller component choose a lift to a planar box of side at most its size in lattice sites. This exists by lifting a spanning tree, since no closed walk of length less than $L$ can wind. In each row meeting it discard its horizontal projection interval. Remaining points in that row have the same sign. To verify this, follow the row between any two such points. On hitting a component detour from just before this encounter to just after its last encounter on the remaining row, along the external boundary in the lift. The two sites are on the outside. Indeed the starting and ending points are outside its projection interval, and the walk already constructed from the start as well as the straight suffix to the end avoid this component. In the lift, line segments between consecutive lattice neighbors avoiding its sites also avoid the squares below. This reasoning allows overlapping projections of disjoint components. A nearest-neighbor nondefective detour exists by surrounding the centers of that component by closed squares of radius $3/5$ in supremum norm. The outer polygon is connected, with no corner-only contacts. Rounding its points to the nearest lattice sites gives a nearest-neighbor walk, since each segment has one coordinate at an integer plus or minus $3/5$. These sites are outside the component and within one diagonal step of it, hence nondefective. The horizontal entry and exit points on the polygon round to the indicated sites. Repeating the detour rule as needed proves (6).

Write $F$ for the sum on the right without $C_0$. By (5),
$$
 \mathbb E_B e^{F/L}\le
 \exp\left(LM\sum_{k\ge1}64^k q^k
     (e^{\min(k^2/L,k)}-1)\right)\le e^{M\chi(q)},\qquad
 \chi(q)=\sum_{k\ge1}(64e q)^k k^2 .
$$
Expand the product of $1+(e^{\min(k^2/L,k)}-1)$ over actual components. The selected components are disjoint, so (5) pays for their union. At most $LM\,64^k$ connected sets of size $k$ occur as candidates by a doubled spanning-tree walk. Discarding compatibility in the exponential upper bound gives the first inequality. The second uses $e^x-1\le xe^x$.

For any $\epsilon>0$ take $\omega$ small enough that $\chi(q)<\epsilon/(3C_0)$ and then $L$ sufficiently large. Equations (4) and (6) imply
$$
 \mathbb P_P\left(\sum h\ge\epsilon LM\right)\longrightarrow0
 \quad(M\to\infty\text{ even}).
$$
Indeed the adverse rate $C/(\omega L)$ is then below $\epsilon/(3C_0)$. Thus by time translation the physical expected fraction discarded in one row has upper limit at most $\epsilon$. In particular, for a single instantaneous coordinate configuration let $\sigma_d=\pm1$ minimize the number outside the wells $|Y_i-\sigma_d a|\le d$, resolving ties consistently. The expected fraction outside tends to at most $\epsilon$ in the ground state, since this fraction is bounded by the row discard fraction and is a bounded coordinate observable. The fixed-$L$ Gibbs state converges in trace norm to the unique ground state.

## 5. Recovering electronic charge

Take ground-state expectations and choose $\sigma=\pm1$ pointwise to minimize $\sum_i|Y_i-\sigma a|^2$, resolving ties consistently. By (2) and the upper trial bound,
$L^{-1}\sum_i\langle W(Y_i)\rangle\le C(\omega+r_L)$. Since $d,\epsilon$ in §4 can be arbitrarily small, we have
$$
 \frac1L\sum_i\langle |Y_i-\sigma a|^2\rangle\longrightarrow0       \tag{7}
$$
in the order of (1). Indeed comparison with $\sigma_d$ bounds the mean square by $d^2$ plus the mean over the lattice of the discarded terms, each bounded by $2W(Y_i)+8a^2$.

In the coordinate representation compare the conditional electronic state with the free Hamiltonian at the alternating potential $X_i^\sigma=(-1)^i\sigma a$ including the elastic constant, using the physical periodic hopping. Replacing the actual on-site terms by these changes the energy per site by $o(1)$ in the same limits by (7), Cauchy–Schwarz and $|n_i-1|\le1$. Dropping the nonnegative oscillator kinetic energy and using the upper trial bound shows that the mean electronic excess energy per site above the corresponding filled negative sea tends to zero. This argument integrates the electronic quadratic form pointwise, without differentiating $\sigma$. Each particle above or hole below zero costs at least $a$. Hence the expected number $D_{\rm ex}$ of such excitations is $o(L)$.

For clarity, let $Q=\sum_i(-1)^i(n_i-1)$, with sea expectation $Q_\sigma$. For either sign, as quadratic forms,
$$
               (Q-Q_\sigma)^2\le C L(D_{\rm ex}+1).
$$
Indeed second-quantize the staggered diagonal matrix of norm one in the positive and negative one-particle subspaces including both spins. After normal ordering relative to the filled sea, the diagonal blocks are bounded in magnitude by the excitation number, at most $2L$. The off-diagonal blocks are pair creation and annihilation of particles and holes. By singular-value decomposition each is a sum of at most $2L$ orthogonal-mode terms with coefficients of modulus at most one. For annihilation the squared norm on a vector is bounded by $2L$ times its expected particle count by Cauchy–Schwarz. For creation use the same estimate plus the commutator with its adjoint, of norm at most $2L$ since different mode pairs commute. This proves the bound.

Differentiating the filled electronic energy $-\operatorname{Tr}\sqrt{T^2+a^2}$ in the signed staggered amplitude gives $Q_\sigma/L=-\sigma a\operatorname{Tr}B^{-1}/L\to-\sigma a/U$. The quadratic estimate integrated in the ground state proves (1). The argument is uniform locally in $t,U$ because $a$ is continuous and positive, all Riemann sums converge uniformly on compact parameter sets, and the static and bridge bounds then have uniform constants.
