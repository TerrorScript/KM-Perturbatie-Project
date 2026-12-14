import pathlib

import settings
import calculations.discretization as discretization
import calculations.perturbation as perturbation
import plotting


def printSecondOrderContributions(
    coefficientsGroundSecondOrder: dict[int, float],
    coefficientsExcitedSecondOrder: dict[int, float],
    c2_ground: float,
    c2_excited: float
) -> None:
    print("Ground State (n=1) 2nd-order term contributions (fraction of total):")
    for i, val in coefficientsGroundSecondOrder.items():
        if val != 0:
            print(
                f"  m = {i}: {val / c2_ground * 100:6.2f}%  (coeff ="
                f" {val * settings.unperturbedGroundEnergy / settings.wellWidth**4:.6e})"
            )

    print(
        "\nFirst Excited State (n=2) 2nd-order term contributions (fraction of"
        " total):"
    )
    for i, val in coefficientsExcitedSecondOrder.items():
        if val != 0:
            print(
                f"  m = {i}: {val / c2_excited * 100:6.2f}%  (coeff ="
                f" {val * settings.unperturbedGroundEnergy / settings.wellWidth**4:.6e})"
            )


def runSimulation() -> None:
    (normalizedNumericalGroundShift, normalizedNumericalExcitedShift) = discretization.computeDiscretization(
        settings.wellWidth,
        settings.mass,
        settings.hbar,
        settings.alphaValues,
        settings.unperturbedGroundEnergy,
        settings.wellCenter
    )
    (groundFirstOrderShiftNormalized, normalizedGroundShiftThroughSecondOrder, excitedFirstOrderShiftNormalized, normalizedExcitedShiftThroughSecondOrder,
     coefficientsGroundSecondOrder, coefficientsExcitedSecondOrder, c2_ground, c2_excited) = perturbation.calculatePerturbationCorrections(
        settings.wellWidth,
        settings.mass,
        settings.hbar,
        settings.alphaValues,
        settings.unperturbedGroundEnergy
    )
    printSecondOrderContributions(
        coefficientsGroundSecondOrder,
        coefficientsExcitedSecondOrder,
        c2_ground,
        c2_excited
    )

    pathlib.Path(settings.relativeOutputDirectory).mkdir(
        parents=True, exist_ok=True)

    plotting.plotCombinedNumericalVsPerturbationTheory(
        settings.dimensionlessAlphaValues,
        settings.alphaTildeMax,
        normalizedNumericalGroundShift,
        groundFirstOrderShiftNormalized,
        normalizedGroundShiftThroughSecondOrder,
        normalizedNumericalExcitedShift,
        excitedFirstOrderShiftNormalized,
        normalizedExcitedShiftThroughSecondOrder,
        settings.relativeOutputDirectory
    )
    plotting.plotResidualDifference(
        settings.dimensionlessAlphaValues,
        settings.alphaTildeMax,
        groundFirstOrderShiftNormalized,
        normalizedGroundShiftThroughSecondOrder,
        normalizedNumericalGroundShift,
        excitedFirstOrderShiftNormalized,
        normalizedExcitedShiftThroughSecondOrder,
        normalizedNumericalExcitedShift,
        settings.relativeOutputDirectory
    )
    plotting.plotIndividual2ndOrderContributions(
        coefficientsGroundSecondOrder,
        coefficientsExcitedSecondOrder,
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

    # request input to avoid python immediately terminating
    input()


if __name__ == "__main__":
    runSimulation()
