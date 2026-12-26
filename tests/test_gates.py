import numpy as np
import pytest

from quantum.gates import GATES, apply_gate, is_unitary
from quantum.states import QubitState

S = 1 / np.sqrt(2)
ZERO = QubitState(1, 0)
ONE = QubitState(0, 1)
COMPLEX_STATE = QubitState(0.6, 0.8j)


def assert_state(state, alpha, beta):
    np.testing.assert_allclose(state.vector, [alpha, beta], atol=1e-12)


@pytest.mark.parametrize("symbol", GATES)
def test_every_gate_is_unitary(symbol):
    assert is_unitary(GATES[symbol].matrix)


def test_identity():
    assert_state(apply_gate(COMPLEX_STATE, GATES["I"]), 0.6, 0.8j)


def test_pauli_x():
    assert_state(apply_gate(ZERO, GATES["X"]), 0, 1)
    assert_state(apply_gate(COMPLEX_STATE, GATES["X"]), 0.8j, 0.6)


def test_pauli_y_and_z():
    assert_state(apply_gate(ZERO, GATES["Y"]), 0, 1j)
    assert_state(apply_gate(ONE, GATES["Y"]), -1j, 0)
    assert_state(apply_gate(COMPLEX_STATE, GATES["Z"]), 0.6, -0.8j)


def test_hadamard():
    assert_state(apply_gate(ZERO, GATES["H"]), S, S)
    assert_state(apply_gate(ONE, GATES["H"]), S, -S)
    twice = apply_gate(apply_gate(COMPLEX_STATE, GATES["H"]), GATES["H"])
    assert_state(twice, 0.6, 0.8j)


def test_phase_gates():
    once = apply_gate(COMPLEX_STATE, GATES["T"])
    assert_state(apply_gate(once, GATES["T"]), 0.6, -0.8)  # T² = S
    assert_state(apply_gate(COMPLEX_STATE, GATES["S"]), 0.6, -0.8)


@pytest.mark.parametrize(
    "matrix", [np.array([[1, 1], [0, 1]]), np.eye(3), np.zeros((2, 2))]
)
def test_non_unitary_matrix_is_rejected(matrix):
    with pytest.raises(ValueError):
        apply_gate(ZERO, matrix)


def test_gate_matrices_are_read_only():
    with pytest.raises(ValueError):
        GATES["X"].matrix[0, 0] = 5
