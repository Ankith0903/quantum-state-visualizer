"""Turn numbers and states into LaTeX strings."""

from __future__ import annotations

from quantum.states import QubitState


def format_complex(value: complex, places: int = 4) -> str:
    """Format a complex number, e.g. 0.5 - 0.5i, hiding zero parts."""
    # Adding 0.0 turns -0.0 into 0.0.
    real = round(value.real, places) + 0.0
    imag = round(value.imag, places) + 0.0
    if imag == 0:
        return f"{real:.{places}f}"
    if real == 0:
        return f"{imag:.{places}f}i"
    sign = "+" if imag > 0 else "-"
    return f"{real:.{places}f} {sign} {abs(imag):.{places}f}i"


def state_latex(state: QubitState, name: str = r"\psi") -> str:
    """LaTeX for |name> = alpha|0> + beta|1>."""
    alpha = format_complex(state.alpha)
    beta = format_complex(state.beta)
    return (
        rf"|{name}\rangle = \left({alpha}\right)|0\rangle"
        rf" + \left({beta}\right)|1\rangle"
    )
