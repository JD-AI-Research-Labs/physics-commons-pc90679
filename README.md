# PC-90679 · Adiabatic charge order at every fixed coupling

For the half-filled spinful Holstein chain with **site** phonons, fix any hopping $t>0$ and attraction $U>0$. We prove staggered charge order at all sufficiently small **positive** phonon frequencies. The squared order parameter approaches $(a/U)^2$, where

$$
\int_0^{2\pi}\frac{dk/(2\pi)}{\sqrt{4t^2\cos^2 k+a^2}}=\frac1U .
$$

The result concerns the actual periodic ground state. The limit in [the proof](proof.md) takes a limsup of the absolute error over all even lengths first and then sends the frequency to zero. This also handles arbitrarily weak fixed attraction. The threshold may depend on the coupling.

This is a partial result on the ordered side of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5291), extending the scope of milestone 1. [Kuang, #5603](https://github.com/OpenRSI-Foundation/physics-commons/issues/5603) already established that milestone and both gaps for $500<U/\omega_0<501$ and $0<t/U<e^{-500}$. Here every fixed $t/U$ is allowed in the adiabatic regime, with an explicit limiting order parameter. We leave both gaps, the large-frequency regime and the choice between alternatives (A) and (B) open.

## Verification

The result is analytic. The optional [diagnostic](check.py) requires Python 3 and NumPy. From this directory run

```sh
python3 -IB check.py
```

Compare with [results.txt](results.txt). It tests the static trace identity on 80 finite-ring inputs and the filled-sea charge on 40 of them, including both boundary signs. These tests cover finite-dimensional identities only. The thermodynamic and adiabatic limits are proved in [proof.md](proof.md). See the [work log](log.md) for sources, review and scope.
