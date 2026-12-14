from pathlib import Path

import numpy as np

# Parameters and exact unperturbed quantitites
mass: float = 1.0 # Also known as variable "m"
hbar: float = 1.0
wellWidth: float = 1.0  # Well width, also known as variable "a" (all normalized plots are independent of a)
wellCenter: float = wellWidth / 2.0  # Center of the infinite square well

# Exact unperturbed energies and level spacing
unperturbedGroundEnergy: float = (np.pi**2 * hbar**2) / (2 * mass * wellWidth**2)
# E2_exact: float = 4 * unperturbedGroundEnergy
# level_spacing: float = E2_exact - unperturbedGroundEnergy  # = 3 * E1_exact


# Alpha range setting,
# Dimensionless coupling: alpha_tilde = alpha * a^2 / E1^(0)
# alphaTildeMax = 60 sweeps Delta_E2 from 0 up to ~3.7 * E1^(0) (past the level spacing 3 * E1^(0)).
# (Set alphaTildeMax = 150.0 if you also want Delta_E1 itself to reach 3 * E1^(0).)
alphaTildeMin: float = 0.0
alphaTildeMax: float = 60.0

alpha_min: float = alphaTildeMin * unperturbedGroundEnergy / (wellWidth**2)
alpha_max: float = alphaTildeMax * unperturbedGroundEnergy / (wellWidth**2)

alphaValues: np.typing.NDArray[np.float64] = np.linspace(alpha_min, alpha_max, 100)
dimensionlessAlphaValues: np.typing.NDArray[np.float64] = alphaValues * (wellWidth**2) / unperturbedGroundEnergy  # Dimensionless x-axis: alpha_tilde

relativeOutputDirectory: Path = Path(__file__).resolve().parent.parent / "resultImages/"