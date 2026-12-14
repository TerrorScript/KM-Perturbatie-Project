import numpy as np
from scipy.linalg import eigh_tridiagonal


def computeDiscretization(
    wellWidth: float,
    mass: float,
    hbar: float,
    alphaValues: np.typing.NDArray[np.float64],
    unperturbedGroundEnergy: float,
    wellCenter: float
) -> tuple[np.typing.NDArray[np.float64], np.typing.NDArray[np.float64]]:
    # Discretization, using the finite difference method

    interiorGridPointCount = 1000  # Number of interior grid points
    # Strictly inside (0, wellWidth)
    x_grid = np.linspace(0, wellWidth, interiorGridPointCount + 2, dtype=np.float64)[1:-1]
    dx = x_grid[1] - x_grid[0]
    kineticCoupling = hbar**2 / (2 * mass * dx**2)

    # Unperturbed Hamiltonian H0
    diagonal_0: np.typing.NDArray[np.float64] = 2 * kineticCoupling * np.ones(interiorGridPointCount)
    off_diagonal: np.typing.NDArray[np.float64] = -kineticCoupling * np.ones(interiorGridPointCount - 1)

    energies_0: np.typing.NDArray[np.float64] = eigh_tridiagonal(
        diagonal_0, off_diagonal, eigvals_only=True, select="i", select_range=(0, 1)
    )
    E1_unperturbed, E2_unperturbed = energies_0

    # Perturbed eigenvalues across alpha range
    E1_numerical: list[float] = []
    E2_numerical: list[float] = []
    for alpha in alphaValues:
        V = alpha * (x_grid - wellCenter) ** 2
        perturbedDiagonal: np.typing.NDArray[np.float64] = diagonal_0 + V
        energies_pert = eigh_tridiagonal(
            perturbedDiagonal,
            off_diagonal,
            eigvals_only=True,
            select="i",
            select_range=(0, 1),
        )
        E1_numerical.append(energies_pert[0])
        E2_numerical.append(energies_pert[1])

    # Normalize energy shifts to E1_exact
    normalizedNumericalGroundShift = (
        np.array(E1_numerical) - E1_unperturbed) / unperturbedGroundEnergy
    normalizedNumericalExcitedShift = (
        np.array(E2_numerical) - E2_unperturbed) / unperturbedGroundEnergy

    return (normalizedNumericalGroundShift, normalizedNumericalExcitedShift)
