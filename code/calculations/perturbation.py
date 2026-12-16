import calculations.helpers as helpers
import numpy as np


def calculatePerturbationCorrections(
    wellWidth: float,
    mass: float,
    hbar: float,
    alphaValues: np.typing.NDArray[np.float64],
    unperturbedGroundEnergy: float
) -> tuple[
    np.typing.NDArray[np.float64],
    np.typing.NDArray[np.float64],
    np.typing.NDArray[np.float64],
    np.typing.NDArray[np.float64],
    dict[int, float],
    dict[int, float],
    float,
    float
]:
    # Compute the perturbation coefficients and also check series convergence
    c1_ground = helpers.computeFirstOrderCoefficient(1, wellWidth)
    coefficientsGroundSecondOrder = helpers.computeSecondOrderTerms(
        1, wellWidth, mass, hbar, max_state=10)
    c2_ground = sum(coefficientsGroundSecondOrder.values(), 0.0)

    c1_excited = helpers.computeFirstOrderCoefficient(2, wellWidth)
    coefficientsExcitedSecondOrder = helpers.computeSecondOrderTerms(
        2, wellWidth, mass, hbar, max_state=10)
    c2_excited = sum(coefficientsExcitedSecondOrder.values(), 0.0)

    groundFirstOrderShiftNormalized = (
        c1_ground * alphaValues) / unperturbedGroundEnergy
    normalizedGroundShiftThroughSecondOrder = (c1_ground * alphaValues +
                                               c2_ground * alphaValues**2) / unperturbedGroundEnergy

    excitedFirstOrderShiftNormalized = (
        c1_excited * alphaValues) / unperturbedGroundEnergy
    normalizedExcitedShiftThroughSecondOrder = (c1_excited * alphaValues +
                                                c2_excited * alphaValues**2) / unperturbedGroundEnergy

    return (
        groundFirstOrderShiftNormalized,
        normalizedGroundShiftThroughSecondOrder,
        excitedFirstOrderShiftNormalized,
        normalizedExcitedShiftThroughSecondOrder,
        coefficientsGroundSecondOrder,
        coefficientsExcitedSecondOrder,
        c2_ground,
        c2_excited
    )
