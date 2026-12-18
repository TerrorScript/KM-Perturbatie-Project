# pyright: reportUnknownMemberType=false

from pathlib import Path
from typing import NamedTuple

from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np


def attemptSetPlotWindowTitle(fig: Figure, newWindowTitle: str) -> None:
    """
    Will ... **attempt** to **set** the **plot** **window**'s **title**, if the figure has a canvas manager to begin with.
    """
    manager = fig.canvas.manager
    if manager is not None:
        manager.set_window_title(newWindowTitle)


AxisBounds = NamedTuple('AxisBounds', [("min", float), ("max", float)])
DataBounds = NamedTuple(
    "DataBounds", [("xBounds", AxisBounds), ("yBounds", AxisBounds)])


def computeDataBounds(xRange: np.typing.NDArray[np.float64], yValueArrays: list[np.typing.NDArray[np.float64]]) -> DataBounds:
    xMin = float(np.min(xRange))
    xMax = float(np.max(xRange))

    combinedYValues = np.concatenate(yValueArrays)
    yMin = float(combinedYValues.min())
    yMax = float(combinedYValues.max())

    return DataBounds(
        xBounds=AxisBounds(xMin, xMax),
        yBounds=AxisBounds(yMin, yMax)
    )


def plotCombinedNumericalVsPerturbationTheory(
    dimensionlessAlphaValues: np.typing.NDArray[np.float64],
    alphaTildeMax: float,

    normalizedNumericalGroundShift: np.typing.NDArray[np.float64],
    groundFirstOrderShiftNormalized: np.typing.NDArray[np.float64],
    normalizedGroundShiftThroughSecondOrder: np.typing.NDArray[np.float64],
    normalizedNumericalExcitedShift: np.typing.NDArray[np.float64],
    excitedFirstOrderShiftNormalized: np.typing.NDArray[np.float64],
    normalizedExcitedShiftThroughSecondOrder: np.typing.NDArray[np.float64],

    relativeOutputDirectory: Path
) -> None:
    # Ground state
    fig = plt.figure(figsize=(7, 5))
    attemptSetPlotWindowTitle(fig, "Technique comparison, ground state")

    dataBounds = computeDataBounds(
        dimensionlessAlphaValues,
        [
            normalizedNumericalGroundShift,
            groundFirstOrderShiftNormalized,
            normalizedGroundShiftThroughSecondOrder,
            normalizedNumericalExcitedShift,
            excitedFirstOrderShiftNormalized,
            normalizedExcitedShiftThroughSecondOrder
        ]
    )

    plt.plot(
        dimensionlessAlphaValues,
        normalizedNumericalGroundShift,
        ".",
        color="b",
        markersize=4,
        label="Finite Difference (Numerical)",
    )
    plt.plot(
        dimensionlessAlphaValues, groundFirstOrderShiftNormalized, "--", color="g", label="1st-Order PT"
    )
    plt.plot(dimensionlessAlphaValues, normalizedGroundShiftThroughSecondOrder,
             "-", color="r", label="2nd-Order PT")
    plt.axhline(
        3.00,
        color="gray",
        linestyle=":",
        label=r"Unperturbed Level Spacing ($3E_1^{(0)}$)",
    )
    plt.xlabel(
        r"Dimensionless Perturbation $\tilde{\alpha} = \alpha a^2 / E_1^{(0)}$")
    plt.ylabel(r"Energy Shift $\Delta E_1 / E_1^{(0)}$")
    plt.title("Ground State ($n=1$): Numerical vs. Perturbation Theory")
    plt.xlim(dataBounds.xBounds.min, dataBounds.xBounds.max)
    plt.ylim(dataBounds.yBounds.min, dataBounds.yBounds.max)
    plt.legend(loc="upper left")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(relativeOutputDirectory / "1_ground_state_comparison.png",
                dpi=300, bbox_inches="tight")

    # First excited state
    fig = plt.figure(figsize=(7, 5))
    attemptSetPlotWindowTitle(fig, "Technique comparison, 1st excited state")

    plt.plot(
        dimensionlessAlphaValues,
        normalizedNumericalExcitedShift,
        ".",
        color="b",
        markersize=4,
        label="Finite Difference (Numerical)",
    )
    plt.plot(
        dimensionlessAlphaValues, excitedFirstOrderShiftNormalized, "--", color="g", label="1st-Order PT"
    )
    plt.plot(dimensionlessAlphaValues, normalizedExcitedShiftThroughSecondOrder,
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
    plt.xlim(dataBounds.xBounds.min, dataBounds.xBounds.max)
    plt.ylim(dataBounds.yBounds.min, dataBounds.yBounds.max)
    plt.legend(loc="upper left")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(
        relativeOutputDirectory / "2_first_excited_state_comparison.png", dpi=300, bbox_inches="tight"
    )


def plotResidualDifference(
    dimensionlessAlphaValues: np.typing.NDArray[np.float64],
    alphaTildeMax: float,
    groundFirstOrderShiftNormalized: np.typing.NDArray[np.float64],
    normalizedGroundShiftThroughSecondOrder: np.typing.NDArray[np.float64],
    normalizedNumericalGroundShift: np.typing.NDArray[np.float64],
    excitedFirstOrderShiftNormalized: np.typing.NDArray[np.float64],
    normalizedExcitedShiftThroughSecondOrder: np.typing.NDArray[np.float64],
    normalizedNumericalExcitedShift: np.typing.NDArray[np.float64],

    relativeOutputDirectory: Path
) -> None:
    """
    Plots residual difference (which is perturbation results - numerical results)
    """

    fig = plt.figure(figsize=(7, 5))
    attemptSetPlotWindowTitle(fig, "Residual differences")

    plt.plot(
        dimensionlessAlphaValues,
        groundFirstOrderShiftNormalized - normalizedNumericalGroundShift,
        "--",
        color="tab:orange",
        label="Ground State (1st-Order - Num)",
    )
    plt.plot(
        dimensionlessAlphaValues,
        normalizedGroundShiftThroughSecondOrder - normalizedNumericalGroundShift,
        "-",
        color="tab:blue",
        label="Ground State (2nd-Order - Num)",
    )
    plt.plot(
        dimensionlessAlphaValues,
        excitedFirstOrderShiftNormalized - normalizedNumericalExcitedShift,
        "--",
        color="tab:red",
        label="1st Excited (1st-Order - Num)",
    )
    plt.plot(
        dimensionlessAlphaValues,
        normalizedExcitedShiftThroughSecondOrder - normalizedNumericalExcitedShift,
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
    plt.xlim(0, alphaTildeMax)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(
        relativeOutputDirectory / "3_perturbation_approximation_error.png", dpi=300, bbox_inches="tight"
    )


def plotIndividual2ndOrderContributions(
    coefficientsGroundSecondOrder: dict[int, float],
    coefficientsExcitedSecondOrder: dict[int, float],
    c2_ground: float,
    c2_excited: float,

    relativeOutputDirectory: Path
) -> None:
    """
    Plots the individual second-order contributions.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4)
                                   )  # pyright: ignore[reportUnusedVariable]
    attemptSetPlotWindowTitle(fig, "Second-Order contributions")

    states_g = [i for i, v in coefficientsGroundSecondOrder.items() if v != 0]
    vals_g = [abs(coefficientsGroundSecondOrder[i] / c2_ground)
              * 100 for i in states_g]
    ax1.bar([str(i) for i in states_g], vals_g, color="steelblue")
    ax1.set_yscale("log")
    ax1.set_xlabel("Coupled Intermediate State $m$")
    ax1.set_ylabel("Contribution to $E_1^{(2)}$ (%)")
    ax1.set_title("Ground State ($n=1$) 2nd-Order Terms")
    ax1.grid(True, which="both", linestyle="--", alpha=0.5)

    states_e = [i for i, v in coefficientsExcitedSecondOrder.items() if v != 0]
    vals_e = [abs(coefficientsExcitedSecondOrder[i] /
                  c2_excited) * 100 for i in states_e]
    ax2.bar([str(i) for i in states_e], vals_e, color="indianred")
    ax2.set_yscale("log")
    ax2.set_xlabel("Coupled Intermediate State $m$")
    ax2.set_ylabel("Contribution to $E_2^{(2)}$ (%)")
    ax2.set_title("First Excited State ($n=2$) 2nd-Order Terms")
    ax2.grid(True, which="both", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(
        relativeOutputDirectory / "4_second_order_term_contributions.png", dpi=300, bbox_inches="tight"
    )


def plotPotential(
    wellWidth: float,
    unperturbedGroundEnergy: float,
    wellCenter: float,

    relativeOutputDirectory: Path
) -> None:
    """
    Sketches the potential energy
    """
    x_plot = np.linspace(0, wellWidth, 200)
    fig = plt.figure(figsize=(6.5, 4.5))
    attemptSetPlotWindowTitle(fig, "Potential energy")

    for a_tilde in [0, 20, 40]:
        alpha_val = a_tilde * unperturbedGroundEnergy / (wellWidth**2)
        V_plot = alpha_val * (x_plot - wellCenter) ** 2 / \
            unperturbedGroundEnergy
        label = (
            r"Unperturbed ($\tilde{\alpha} = 0$)"
            if a_tilde == 0
            else rf"$\tilde{{\alpha}} = {a_tilde}$"
        )
        plt.plot(x_plot / wellWidth, V_plot, label=label)

    # Draw infinite walls cleanly at x = 0 and x = wellWidth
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
    plt.savefig(relativeOutputDirectory / "5_potential_sketch.png",
                dpi=300, bbox_inches="tight")
