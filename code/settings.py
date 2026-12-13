import numpy as np

# %%
### PARAMETERS & EXACT UNPERTURBED QUANTITIES ###
m = 1.0
hbar = 1.0
a = 1.0  # Well width (all normalized plots are independent of a)
x_mid = a / 2.0  # Center of the infinite square well

# Exact unperturbed energies and level spacing
E1_exact = (np.pi**2 * hbar**2) / (2 * m * a**2)
E2_exact = 4 * E1_exact
level_spacing = E2_exact - E1_exact  # = 3 * E1_exact



### ALPHA RANGE SETTINGS ###
# Dimensionless coupling: alpha_tilde = alpha * a^2 / E1^(0)
# alpha_tilde_max = 60 sweeps Delta_E2 from 0 up to ~3.7 * E1^(0) (past the level spacing 3 * E1^(0)).
# (Set alpha_tilde_max = 150.0 if you also want Delta_E1 itself to reach 3 * E1^(0).)
alpha_tilde_min = 0.0
alpha_tilde_max = 60.0

alpha_min = alpha_tilde_min * E1_exact / (a**2)
alpha_max = alpha_tilde_max * E1_exact / (a**2)

alphas = np.linspace(alpha_min, alpha_max, 100)
alphas_norm = alphas * (a**2) / E1_exact  # Dimensionless x-axis: alpha_tilde
