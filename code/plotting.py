import matplotlib.pyplot as plt
import numpy as np

# %%
### PLOT 1 & 2: COMBINED COMPARISON (NUMERICAL VS PERTURBATION THEORY) ###


def plotCombinedNumemricalVsPerturbationTheory(
    alphas_norm,
    alpha_tilde_max,
    
    E1_dcorrection,
    E1_1st_pcorrection,
    E1_2nd_pcorrection,
    E2_dcorrection,
    E2_1st_pcorrection,
    E2_2nd_pcorrection
):
    # Ground state
    plt.figure(figsize=(7, 5))
    plt.plot(
        alphas_norm,
        E1_dcorrection,
        ".",
        color="b",
        markersize=4,
        label="Finite Difference (Numerical)",
    )
    plt.plot(
        alphas_norm, E1_1st_pcorrection, "--", color="g", label="1st-Order PT"
    )
    plt.plot(alphas_norm, E1_2nd_pcorrection,
             "-", color="r", label="2nd-Order PT")
    plt.axhline(
        3.0,
        color="gray",
        linestyle=":",
        label=r"Unperturbed Level Spacing ($3E_1^{(0)}$)",
    )
    plt.xlabel(
        r"Dimensionless Perturbation $\tilde{\alpha} = \alpha a^2 / E_1^{(0)}$")
    plt.ylabel(r"Energy Shift $\Delta E_1 / E_1^{(0)}$")
    plt.title("Ground State ($n=1$): Numerical vs. Perturbation Theory")
    plt.xlim(0, alpha_tilde_max)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("1_ground_state_comparison.png", dpi=300, bbox_inches="tight")
    plt.show()

    # First excited state
    plt.figure(figsize=(7, 5))
    plt.plot(
        alphas_norm,
        E2_dcorrection,
        ".",
        color="b",
        markersize=4,
        label="Finite Difference (Numerical)",
    )
    plt.plot(
        alphas_norm, E2_1st_pcorrection, "--", color="g", label="1st-Order PT"
    )
    plt.plot(alphas_norm, E2_2nd_pcorrection,
             "-", color="r", label="2nd-Order PT")
    plt.axhline(
        3.0,
        color="gray",
        linestyle=":",
        label=r"Unperturbed Level Spacing ($3E_1^{(0)}$)",
    )
    plt.xlabel(
        r"Dimensionless Perturbation $\tilde{\alpha} = \alpha a^2 / E_1^{(0)}$")
    plt.ylabel(r"Energy Shift $\Delta E_2 / E_1^{(0)}$")
    plt.title("First Excited State ($n=2$): Numerical vs. Perturbation Theory")
    plt.xlim(0, alpha_tilde_max)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(
        "2_first_excited_state_comparison.png", dpi=300, bbox_inches="tight"
    )
    plt.show()

def plotResidualDifference(
        alphas_norm,
        alpha_tilde_max,
        E1_1st_pcorrection,
        E1_2nd_pcorrection,
        E1_dcorrection,
        E2_1st_pcorrection,
        E2_2nd_pcorrection,
        E2_dcorrection
):
    # %%
    ### PLOT 3: RESIDUAL DIFFERENCE (PERTURBATION - NUMERICAL) ###
    plt.figure(figsize=(7, 5))
    plt.plot(
        alphas_norm,
        E1_1st_pcorrection - E1_dcorrection,
        "--",
        color="tab:orange",
        label="Ground State (1st-Order - Num)",
    )
    plt.plot(
        alphas_norm,
        E1_2nd_pcorrection - E1_dcorrection,
        "-",
        color="tab:blue",
        label="Ground State (2nd-Order - Num)",
    )
    plt.plot(
        alphas_norm,
        E2_1st_pcorrection - E2_dcorrection,
        "--",
        color="tab:red",
        label="1st Excited (1st-Order - Num)",
    )
    plt.plot(
        alphas_norm,
        E2_2nd_pcorrection - E2_dcorrection,
        "-",
        color="tab:green",
        label="1st Excited (2nd-Order - Num)",
    )
    plt.axhline(0, color="black", linewidth=0.8)
    plt.xlabel(
        r"Dimensionless Perturbation $\tilde{\alpha} = \alpha a^2 / E_1^{(0)}$")
    plt.ylabel(
        r"Approximation Error $(\Delta E_{\mathrm{PT}} - \Delta E_{\mathrm{num}}) /"
        r" E_1^{(0)}$"
    )
    plt.title("Perturbation Approximation Error vs. Coupling Strength")
    plt.xlim(0, alpha_tilde_max)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(
        "3_perturbation_approximation_error.png", dpi=300, bbox_inches="tight"
    )
    plt.show()

def plotIndividual2ndOrderContributions(
        terms_ground,
        terms_excited,
        c2_ground,
        c2_excited,
):
    # %%
    ### PLOT 4: INDIVIDUAL 2ND-ORDER SERIES CONTRIBUTIONS ###
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    states_g = [i for i, v in terms_ground.items() if v != 0]
    vals_g = [abs(terms_ground[i] / c2_ground) * 100 for i in states_g]
    ax1.bar([str(i) for i in states_g], vals_g, color="steelblue")
    ax1.set_yscale("log")
    ax1.set_xlabel("Coupled Intermediate State $m$")
    ax1.set_ylabel("Contribution to $E_1^{(2)}$ (%)")
    ax1.set_title("Ground State ($n=1$) 2nd-Order Terms")
    ax1.grid(True, which="both", linestyle="--", alpha=0.5)

    states_e = [i for i, v in terms_excited.items() if v != 0]
    vals_e = [abs(terms_excited[i] / c2_excited) * 100 for i in states_e]
    ax2.bar([str(i) for i in states_e], vals_e, color="indianred")
    ax2.set_yscale("log")
    ax2.set_xlabel("Coupled Intermediate State $m$")
    ax2.set_ylabel("Contribution to $E_2^{(2)}$ (%)")
    ax2.set_title("First Excited State ($n=2$) 2nd-Order Terms")
    ax2.grid(True, which="both", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(
        "4_second_order_term_contributions.png", dpi=300, bbox_inches="tight"
    )
    plt.show()

def plotPotential(
        a,
        E1_exact,
        x_mid
):
    # %%
    ### PLOT 5: POTENTIAL SKETCH ###
    x_plot = np.linspace(0, a, 200)
    plt.figure(figsize=(6.5, 4.5))

    for a_tilde in [0, 20, 40]:
        alpha_val = a_tilde * E1_exact / (a**2)
        V_plot = alpha_val * (x_plot - x_mid) ** 2 / E1_exact
        label = (
            r"Unperturbed ($\tilde{\alpha} = 0$)"
            if a_tilde == 0
            else rf"$\tilde{{\alpha}} = {a_tilde}$"
        )
        plt.plot(x_plot / a, V_plot, label=label)

    # Draw infinite walls cleanly at x = 0 and x = a
    plt.axvline(0, color="black", linewidth=2)
    plt.axvline(1, color="black", linewidth=2)
    plt.xlabel(r"Normalized Position $x / a$")
    plt.ylabel(r"Potential $V(x) / E_1^{(0)}$")
    plt.title(
        r"Infinite Square Well with Harmonic Perturbation $V'(x) = \alpha(x -"
        r" a/2)^2$"
    )
    plt.xlim(-0.05, 1.05)
    plt.ylim(-0.2, 12)
    plt.legend(loc="upper center")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("5_potential_sketch.png", dpi=300, bbox_inches="tight")
    plt.show()