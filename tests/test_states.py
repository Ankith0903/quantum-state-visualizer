import numpy as np
import pytest

from quantum.states import InvalidStateError, QubitState

S = 1 / np.sqrt(2)


def test_normalization():
    state = QubitState.from_amplitudes(3, 4, normalize=True)
    assert state.alpha == pytest.approx(0.6)
    assert state.beta == pytest.approx(0.8)


def test_complex_normalization_keeps_phases():
    state = QubitState.from_amplitudes(1 + 1j, 1 - 1j, normalize=True)
    assert state.alpha == pytest.approx(0.5 + 0.5j)
    assert state.beta == pytest.approx(0.5 - 0.5j)


def test_probabilities_with_complex_amplitudes():
    state = QubitState(0.6j, -0.8)
    assert state.probabilities() == pytest.approx((0.36, 0.64))


@pytest.mark.parametrize("scale", [1e-9, 1.0, 1e200])
def test_extreme_magnitudes_normalize(scale):
    state = QubitState.from_amplitudes(scale, scale * 1j, normalize=True)
    assert state.probabilities() == pytest.approx((0.5, 0.5))


@pytest.mark.parametrize(
    "alpha, beta",
    [(1, 1), (0.707, 0.707), (0, 0), (np.nan, 0), (np.inf, 0),
     (1e200, 0), ("abc", 0), (None, 1)],
)
def test_invalid_states_are_rejected(alpha, beta):
    with pytest.raises(InvalidStateError):
        QubitState(alpha, beta)


def test_zero_vector_cannot_be_normalized():
    with pytest.raises(InvalidStateError, match="zero"):
        QubitState.from_amplitudes(0, 0, normalize=True)


def test_global_phase():
    state = QubitState(S, S)
    rotated = QubitState(S * 1j, S * 1j)
    assert state.equals_up_to_global_phase(rotated)
    assert not state.equals_up_to_global_phase(QubitState(S, -S))
