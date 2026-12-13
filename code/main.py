

import settings
import helpers
import discretization
import perturbation
import plotting


def mainCode():
    (E1_dcorrection, E2_dcorrection) = discretization.computeDiscretization(
        settings.a,
        settings.hbar,
        settings.m,
        settings.alphas,
        settings.x_mid,
        settings.E1_exact
    )
    (E1_1st_pcorrection, E1_2nd_pcorrection, E2_1st_pcorrection, E2_2nd_pcorrection,
     terms_ground, terms_excited, c2_ground, c2_excited) = perturbation.calculatePerturbationCorrections(
        settings.m,
        settings.hbar,
        settings.a,
        settings.E1_exact,
        settings.alphas
    )

    print("Ground State (n=1) 2nd-order term contributions (fraction of total):")
    for i, val in terms_ground.items():
        if val != 0:
            print(
                f"  m = {i}: {val / c2_ground * 100:6.2f}%  (coeff ="
                f" {val * settings.E1_exact / settings.a**4:.6e})"
            )

    print(
        "\nFirst Excited State (n=2) 2nd-order term contributions (fraction of"
        " total):"
    )
    for i, val in terms_excited.items():
        if val != 0:
            print(
                f"  m = {i}: {val / c2_excited * 100:6.2f}%  (coeff ="
                f" {val * settings.E1_exact / settings.a**4:.6e})"
            )

    plotting.plotCombinedNumemricalVsPerturbationTheory(
        settings.alphas_norm,
        settings.alpha_tilde_max,
        E1_dcorrection,
        E1_1st_pcorrection,
        E1_2nd_pcorrection,
        E2_dcorrection,
        E2_1st_pcorrection,
        E2_2nd_pcorrection
    )
    plotting.plotResidualDifference(
        settings.alphas_norm,
        settings.alpha_tilde_max,
        E1_1st_pcorrection,
        E1_2nd_pcorrection,
        E1_dcorrection,
        E2_1st_pcorrection,
        E2_2nd_pcorrection,
        E2_dcorrection
    )
    plotting.plotIndividual2ndOrderContributions(
        terms_ground,
        terms_excited,
        c2_ground,
        c2_excited,
    )
    plotting.plotPotential(
        settings.a,
        settings.E1_exact,
        settings.x_mid
    )


if __name__ == "__main__":
    mainCode()
