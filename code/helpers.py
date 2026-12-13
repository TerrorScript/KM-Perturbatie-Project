import numpy as np
from scipy.integrate import quad

# Unperturbed eigenstate psi_n of the infinite square well on [0, a]


def psi_n(x: float, n: int, a: float):
    return np.sqrt(2 / a) * np.sin(n * np.pi * x / a)


# Dimensionless 1st-order coefficient: E_n^(1) = alpha * c1
def first_order_coeff(n: int, a: float):
    def integrand(x): return psi_n(x, n, a) ** 2 * (x - a / 2.0) ** 2
    return quad(integrand, 0, a)[0]


# Individual 2nd-order terms: E_n^(2) = alpha^2 * sum_{i != n} terms[i]
def second_order_terms(
    m,
    hbar,
    n,
    a,
    max_state=10
):
    terms = {}
    prefactor = 2 * m * a**2 / (np.pi**2 * hbar**2)
    for i in range(1, max_state + 1):
        if i != n:
            # Parity selection rule: (x - a/2)^2 is even, so odd (i - n) terms vanish
            if (i - n) % 2 != 0:
                terms[i] = 0.0
            else:
                integrand = (
                    lambda x: psi_n(x, i, a) *
                    (x - a / 2.0) ** 2 * psi_n(x, n, a)
                )
                matrix_elem = quad(integrand, 0, a)[0]
                terms[i] = prefactor * (matrix_elem**2) / (n**2 - i**2)
    return terms
