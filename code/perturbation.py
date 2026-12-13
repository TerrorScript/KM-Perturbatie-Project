import helpers


def calculatePerturbationCorrections(
        m,
        hbar,
        a,
        E1_exact,
        alphas
):
    ### COMPUTE PERTURBATION COEFFICIENTS & CHECK SERIES CONVERGENCE ###
    c1_ground = helpers.first_order_coeff(1, a)
    terms_ground = helpers.second_order_terms(m, hbar, 1, a, max_state=10)
    c2_ground = sum(terms_ground.values())

    c1_excited = helpers.first_order_coeff(2, a)
    terms_excited = helpers.second_order_terms(m, hbar, 2, a, max_state=10)
    c2_excited = sum(terms_excited.values())

    E1_1st_pcorrection = (c1_ground * alphas) / E1_exact
    E1_2nd_pcorrection = (c1_ground * alphas +
                          c2_ground * alphas**2) / E1_exact

    E2_1st_pcorrection = (c1_excited * alphas) / E1_exact
    E2_2nd_pcorrection = (c1_excited * alphas +
                          c2_excited * alphas**2) / E1_exact

    return (E1_1st_pcorrection, E1_2nd_pcorrection, E2_1st_pcorrection, E2_2nd_pcorrection,
            terms_ground, terms_excited, c2_ground, c2_excited)
