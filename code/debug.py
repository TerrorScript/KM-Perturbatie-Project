def printSecondOrderContributions(
    unperturbedGroundEnergy: float,
    wellWidth: float,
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
                f" {val * unperturbedGroundEnergy / wellWidth**4:.6e})"
            )

    print(
        "\nFirst Excited State (n=2) 2nd-order term contributions (fraction of"
        " total):"
    )
    for i, val in coefficientsExcitedSecondOrder.items():
        if val != 0:
            print(
                f"  m = {i}: {val / c2_excited * 100:6.2f}%  (coeff ="
                f" {val * unperturbedGroundEnergy / wellWidth**4:.6e})"
            )
