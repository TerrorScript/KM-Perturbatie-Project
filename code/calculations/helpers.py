import numpy as np
from scipy.integrate import quad


def computePsi(
    # Unperturbed eigenstate psi_n of the infinite square well on [0, wellWidth]
    x: float,
    n: int,
    wellWidth: float
) -> float:
    return np.sqrt(2 / wellWidth) * np.sin(n * np.pi * x / wellWidth)


def computeFirstOrderCoefficient(
    n: int,
    wellWidth: float
) -> float:
    # Dimensionless 1st-order coefficient (E_n^(1) = alpha * c1)
    def integrand(x: float) -> float:
        return computePsi(x, n, wellWidth) ** 2 * \
            (x - wellWidth / 2.0) ** 2
    return quad(integrand, 0, wellWidth)[0]


def computeSecondOrderTerms(
    n: int,
    wellWidth: float,
    mass: float,
    hbar: float,
    max_state: int = 10
) -> dict[int, float]:
    # Individual 2nd-order terms (E_n^(2) = alpha^2 * sum_{i != n} terms[i])
    terms: dict[int, float] = {}
    prefactor = 2 * mass * wellWidth**2 / (np.pi**2 * hbar**2)
    for i in range(1, max_state + 1):
        if i != n:
            # Parity selection rule: (x - wellWidth/2)^2 is even, so odd (i - n) terms vanish
            if (i - n) % 2 != 0:
                terms[i] = 0.0
            else:
                def integrand(x: float) -> float:
                    return (
                        computePsi(x, i, wellWidth)
                        * (x - wellWidth / 2.0) ** 2
                        * computePsi(x, n, wellWidth)
                    )
                matrix_elem: float = quad(integrand, 0, wellWidth)[0]
                terms[i] = prefactor * (matrix_elem**2) / (n**2 - i**2)
    return terms
