import pathlib

import settings
import calculations.discretization as discretization
import calculations.perturbation as perturbation
import plotting


def debugPrints(
    coefficientGroundSecondOrder,
    coefficientExcitedSecondOrder,
    c2_ground,
    c2_excited
):
    print("Ground State (n=1) 2nd-order term contributions (fraction of total):")
    for i, val in coefficientGroundSecondOrder.items():
        if val != 0:
            print(
                f"  m = {i}: {val / c2_ground * 100:6.2f}%  (coeff ="
                f" {val * settings.unperturbedGroundEnergy / settings.wellWidth**4:.6e})"
            )

    print(
        "\nFirst Excited State (n=2) 2nd-order term contributions (fraction of"
        " total):"
    )
    for i, val in coefficientExcitedSecondOrder.items():
        if val != 0:
            print(
                f"  m = {i}: {val / c2_excited * 100:6.2f}%  (coeff ="
                f" {val * settings.unperturbedGroundEnergy / settings.wellWidth**4:.6e})"
            )


def mainCode():
    (NormalizedNumericalGroundShift, NormalizedNumericalExcitedShift) = discretization.computeDiscretization(
        wellWidth=settings.wellWidth,
        mass=settings.mass,
        hbar=settings.hbar,
        alphaValues=settings.alphaValues,
        unperturbedGroundEnergy=settings.unperturbedGroundEnergy,
        wellCenter=settings.wellCenter
    )
    (E1_1st_pcorrection, normalizedGroundShiftThroughSecondOrder, E2_1st_pcorrection, normalizedExcitedShiftThroughSecondOrder,
     coefficientGroundSecondOrder, coefficientExcitedSecondOrder, c2_ground, c2_excited) = perturbation.calculatePerturbationCorrections(
        wellWidth=settings.wellWidth,
        mass=settings.mass,
        hbar=settings.hbar,
        alphaValues=settings.alphaValues,
        unperturbedGroundEnergy=settings.unperturbedGroundEnergy
    )
    debugPrints(
        coefficientGroundSecondOrder=coefficientGroundSecondOrder,
        coefficientExcitedSecondOrder=coefficientExcitedSecondOrder,
        c2_ground=c2_ground,
        c2_excited=c2_excited
    )

    pathlib.Path(settings.relativeOutputDirectory).mkdir(parents=True, exist_ok=True)

    plotting.plotCombinedNumemricalVsPerturbationTheory(
        dimensionlessAlphaValues=settings.dimensionlessAlphaValues,
        alpha_tilde_max=settings.alpha_tilde_max,
        NormalizedNumericalGroundShift=NormalizedNumericalGroundShift,
        E1_1st_pcorrection=E1_1st_pcorrection,
        normalizedGroundShiftThroughSecondOrder=normalizedGroundShiftThroughSecondOrder,
        NormalizedNumericalExcitedShift=NormalizedNumericalExcitedShift,
        E2_1st_pcorrection=E2_1st_pcorrection,
        normalizedExcitedShiftThroughSecondOrder=normalizedExcitedShiftThroughSecondOrder,
        relativeOutputDirectory=settings.relativeOutputDirectory
    )
    plotting.plotResidualDifference(
        dimensionlessAlphaValues=settings.dimensionlessAlphaValues,
        alpha_tilde_max=settings.alpha_tilde_max,
        E1_1st_pcorrection=E1_1st_pcorrection,
        normalizedGroundShiftThroughSecondOrder=normalizedGroundShiftThroughSecondOrder,
        NormalizedNumericalGroundShift=NormalizedNumericalGroundShift,
        E2_1st_pcorrection=E2_1st_pcorrection,
        normalizedExcitedShiftThroughSecondOrder=normalizedExcitedShiftThroughSecondOrder,
        NormalizedNumericalExcitedShift=NormalizedNumericalExcitedShift,
        relativeOutputDirectory=settings.relativeOutputDirectory
    )
    plotting.plotIndividual2ndOrderContributions(
        coefficientGroundSecondOrder,
        coefficientExcitedSecondOrder,
        c2_ground,
        c2_excited,
        settings.relativeOutputDirectory
    )
    plotting.plotPotential(
        settings.wellWidth,
        settings.unperturbedGroundEnergy,
        settings.wellCenter,
        settings.relativeOutputDirectory
    )

    input("Input to exit program")


if __name__ == "__main__":
    mainCode()
