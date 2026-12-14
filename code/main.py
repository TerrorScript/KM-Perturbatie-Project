from matplotlib import pyplot as plt

import settings
import calculations.discretization as discretization
import calculations.perturbation as perturbation
import plotting
import debug


def runSimulation() -> None:
    """
    Runs the perturbation simulation and then creates visual plots.
    """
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
    debug.printSecondOrderContributions(
        settings.unperturbedGroundEnergy,
        settings.wellWidth,
        coefficientsGroundSecondOrder,
        coefficientsExcitedSecondOrder,
        c2_ground,
        c2_excited
    )

    settings.relativeOutputDirectory.mkdir(
        parents=True,
        exist_ok=True
    )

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

    plt.show()  # type: ignore


if __name__ == "__main__":
    runSimulation()
