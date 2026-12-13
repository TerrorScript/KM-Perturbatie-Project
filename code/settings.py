import numpy as np

# Parameters and exact unperturbed quantitites
mass = 1.0 # Also known as variable "m"
hbar = 1.0
wellWidth = 1.0  # Well width, also known as variable "a" (all normalized plots are independent of a)
wellCenter = wellWidth / 2.0  # Center of the infinite square well

# Exact unperturbed energies and level spacing
unperturbedGroundEnergy = (np.pi**2 * hbar**2) / (2 * mass * wellWidth**2)
E2_exact = 4 * unperturbedGroundEnergy
level_spacing = E2_exact - unperturbedGroundEnergy  # = 3 * E1_exact


# Alpha range setting,
# Dimensionless coupling: alpha_tilde = alpha * a^2 / E1^(0)
# alpha_tilde_max = 60 sweeps Delta_E2 from 0 up to ~3.7 * E1^(0) (past the level spacing 3 * E1^(0)).
# (Set alpha_tilde_max = 150.0 if you also want Delta_E1 itself to reach 3 * E1^(0).)
alpha_tilde_min = 0.0
alpha_tilde_max = 60.0

alpha_min = alpha_tilde_min * unperturbedGroundEnergy / (wellWidth**2)
alpha_max = alpha_tilde_max * unperturbedGroundEnergy / (wellWidth**2)

alphaValues = np.linspace(alpha_min, alpha_max, 100)
dimensionlessAlphaValues = alphaValues * (wellWidth**2) / unperturbedGroundEnergy  # Dimensionless x-axis: alpha_tilde

relativeOutputDirectory = "resultImages/"