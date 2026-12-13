import numpy as np
from scipy.linalg import eigh_tridiagonal

def computeDiscretization(a, hbar, m, alphas, x_mid, E1_exact):
    ### DISCRETIZATION (FINITE DIFFERENCE METHOD) ###
    N = 1000  # Number of interior grid points
    x_grid = np.linspace(0, a, N + 2)[1:-1]  # Strictly inside (0, a)
    dx = x_grid[1] - x_grid[0]
    J = hbar**2 / (2 * m * dx**2)

    # Unperturbed Hamiltonian H0
    diagonal_0 = 2 * J * np.ones(N)
    off_diagonal = -J * np.ones(N - 1)

    energies_0 = eigh_tridiagonal(
        diagonal_0, off_diagonal, eigvals_only=True, select="i", select_range=(0, 1)
    )
    E1_unperturbed, E2_unperturbed = energies_0

    # Perturbed eigenvalues across alpha range
    E1_numerical, E2_numerical = [], []
    for alpha in alphas:
        V = alpha * (x_grid - x_mid) ** 2
        energies_pert = eigh_tridiagonal(
            diagonal_0 + V,
            off_diagonal,
            eigvals_only=True,
            select="i",
            select_range=(0, 1),
        )
        E1_numerical.append(energies_pert[0])
        E2_numerical.append(energies_pert[1])

    # Normalize energy shifts to E1_exact
    E1_dcorrection = (np.array(E1_numerical) - E1_unperturbed) / E1_exact
    E2_dcorrection = (np.array(E2_numerical) - E2_unperturbed) / E1_exact

    return (E1_dcorrection, E2_dcorrection)