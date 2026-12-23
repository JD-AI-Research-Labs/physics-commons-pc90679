"""Finite-ring diagnostics for the static trace identity and staggered charge."""
import numpy as np


def main():
    rng = np.random.default_rng(20261223)
    count = 0
    for length in (4, 6, 8, 10, 12):
        stagger = (-1.)**np.arange(length)
        for twist in (-1, 1):
            t = -np.eye(length, k=1) - np.eye(length, k=-1)
            t[-1, 0] = t[0, -1] = -twist
            for a in (.01, .37, 1, 7):
                w, u = np.linalg.eigh(t@t + a*a*np.eye(length))
                b = np.einsum('ij,j,kj->ik', u, np.sqrt(w), u)
                inv = np.linalg.inv(b)
                np.testing.assert_allclose(np.diag(inv), np.trace(inv)/length,
                                           atol=1e-8, rtol=1e-9)
                for case, x in enumerate([a*stagger, rng.standard_normal(length)]):
                    d, q = np.linalg.eigh(t + np.diag(x))
                    p = np.einsum('ij,j,kj->ik', q, np.abs(d), q)
                    r = p - b
                    rhs = (np.trace(b) + .5*np.diag(inv)@(x*x-a*a)
                           - .5*np.trace(inv@r@r))
                    np.testing.assert_allclose(np.trace(p), rhs, atol=1e-8, rtol=1e-9)
                    if case == 0:
                        np.testing.assert_allclose(p, b, atol=1e-8, rtol=1e-9)
                        np.testing.assert_equal(np.count_nonzero(d < 0), length//2)
                        rho = 2*(q[:, d < 0]**2).sum(axis=1)-1
                        np.testing.assert_allclose(rho@stagger, -a*np.trace(inv),
                                                   atol=1e-8, rtol=1e-9)
                    count += 1
    print(count, "static trace checks including both boundary signs")
    print(count//2, "filled-sea charge checks")


if __name__ == "__main__":
    main()
