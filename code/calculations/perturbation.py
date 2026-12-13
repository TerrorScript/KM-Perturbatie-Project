import calculations.helpers as helpers


def calculatePerturbationCorrections(
    wellWidth,
    mass,
    hbar,
    alphaValues,
    unperturbedGroundEnergy
):
    # Compute the perturbation coefficients and also check series convergence
    c1_ground = helpers.first_order_coeff(1, wellWidth)
    coefficientGroundSecondOrder = helpers.second_order_terms(
        mass, hbar, 1, wellWidth, max_state=10)
    c2_ground = sum(coefficientGroundSecondOrder.values())

    c1_excited = helpers.first_order_coeff(2, wellWidth)
    coefficientExcitedSecondOrder = helpers.second_order_terms(
        mass, hbar, 2, wellWidth, max_state=10)
    c2_excited = sum(coefficientExcitedSecondOrder.values())

    E1_1st_pcorrection = (c1_ground * alphaValues) / unperturbedGroundEnergy
    normalizedGroundShiftThroughSecondOrder = (c1_ground * alphaValues +
                                               c2_ground * alphaValues**2) / unperturbedGroundEnergy

    E2_1st_pcorrection = (c1_excited * alphaValues) / unperturbedGroundEnergy
    normalizedExcitedShiftThroughSecondOrder = (c1_excited * alphaValues +
                                                c2_excited * alphaValues**2) / unperturbedGroundEnergy

    return (E1_1st_pcorrection, normalizedGroundShiftThroughSecondOrder, E2_1st_pcorrection, normalizedExcitedShiftThroughSecondOrder,
            coefficientGroundSecondOrder, coefficientExcitedSecondOrder, c2_ground, c2_excited)
