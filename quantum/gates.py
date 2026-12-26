"""Single-qubit gates as 2x2 unitary matrices."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from quantum.states import QubitState


@dataclass(frozen=True, eq=False)
class Gate:
    """A named quantum gate and the text used to display it."""

    name: str
    symbol: str
    matrix: np.ndarray
    latex: str
    description: str


def _matrix(rows: list[list[complex]]) -> np.ndarray:
    """Create a read-only complex matrix so a gate cannot be changed."""
    matrix = np.array(rows, dtype=complex)
    matrix.setflags(write=False)
    return matrix


_H = 1 / np.sqrt(2)

GATES: dict[str, Gate] = {
    gate.symbol: gate
    for gate in (
        Gate(
            "Identity", "I", _matrix([[1, 0], [0, 1]]),
            r"\begin{pmatrix}1&0\\0&1\end{pmatrix}",
            "Leaves every state unchanged.",
        ),
        Gate(
            "Pauli-X", "X", _matrix([[0, 1], [1, 0]]),
            r"\begin{pmatrix}0&1\\1&0\end{pmatrix}",
            "Swaps the two amplitudes (quantum NOT). On the Bloch sphere "
            "it is a 180° rotation about the X axis.",
        ),
        Gate(
            "Pauli-Y", "Y", _matrix([[0, -1j], [1j, 0]]),
            r"\begin{pmatrix}0&-i\\i&0\end{pmatrix}",
            "A 180° rotation about the Y axis.",
        ),
        Gate(
            "Pauli-Z", "Z", _matrix([[1, 0], [0, -1]]),
            r"\begin{pmatrix}1&0\\0&-1\end{pmatrix}",
            "Flips the sign of β: a 180° rotation about the Z axis.",
        ),
        Gate(
            "Hadamard", "H", _matrix([[_H, _H], [_H, -_H]]),
            r"\frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix}",
            "Maps |0⟩ to |+⟩ and |1⟩ to |−⟩: a 180° rotation about the "
            "axis halfway between X and Z.",
        ),
        Gate(
            "Phase", "S", _matrix([[1, 0], [0, 1j]]),
            r"\begin{pmatrix}1&0\\0&i\end{pmatrix}",
            "Multiplies β by i: a 90° rotation about the Z axis.",
        ),
        Gate(
            "T gate", "T", _matrix([[1, 0], [0, np.exp(1j * np.pi / 4)]]),
            r"\begin{pmatrix}1&0\\0&e^{i\pi/4}\end{pmatrix}",
            "Multiplies β by e^(iπ/4): a 45° rotation about the Z axis.",
        ),
    )
}


def is_unitary(matrix: np.ndarray, tolerance: float = 1e-10) -> bool:
    """Check that the matrix is 2x2 and satisfies U†U = I."""
    if matrix.shape != (2, 2):
        return False
    product = matrix.conj().T @ matrix
    return bool(np.allclose(product, np.eye(2), rtol=0, atol=tolerance))


def apply_gate(state: QubitState, gate: Gate | np.ndarray) -> QubitState:
    """Return |psi'> = U|psi>, computed by matrix multiplication."""
    matrix = np.asarray(
        gate.matrix if isinstance(gate, Gate) else gate, dtype=complex
    )
    if not is_unitary(matrix):
        raise ValueError("A quantum gate must be a 2x2 unitary matrix.")
    alpha, beta = matrix @ state.vector
    # Unitaries preserve the norm; normalize=True only removes rounding.
    return QubitState.from_amplitudes(alpha, beta, normalize=True)
