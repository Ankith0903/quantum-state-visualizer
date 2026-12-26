import numpy as np
import pytest

from quantum.bloch_sphere import bloch_angles, bloch_coordinates
from quantum.states import QubitState

SIX_STATES = [
    ((1, 0), (0, 0, 1)),
    ((0, 1), (0, 0, -1)),
    ((1, 1), (1, 0, 0)),
    ((1, -1), (-1, 0, 0)),
    ((1, 1j), (0, 1, 0)),
    ((1, -1j), (0, -1, 0)),
]


@pytest.mark.parametrize("amplitudes, expected", SIX_STATES)
def test_reference_states(amplitudes, expected):
    state = QubitState.from_amplitudes(*amplitudes, normalize=True)
    assert bloch_coordinates(state) == pytest.approx(expected, abs=1e-12)


def test_angles_reconstruct_coordinates():
    state = QubitState.from_amplitudes(0.3 - 0.4j, -0.2 + 0.7j, True)
    theta, phi = bloch_angles(state)
    expected = (np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi),
                np.cos(theta))
    assert bloch_coordinates(state) == pytest.approx(expected)
    assert np.linalg.norm(expected) == pytest.approx(1)


def test_global_phase_does_not_move_the_point():
    phase = np.exp(1.234j)
    original = QubitState(0.6, 0.8j)
    rotated = QubitState(0.6 * phase, 0.8j * phase)
    assert bloch_coordinates(rotated) == pytest.approx(
        bloch_coordinates(original)
    )


def test_phi_is_zero_at_the_poles():
    assert bloch_angles(QubitState(1j, 0)) == (0.0, 0.0)
    assert bloch_angles(QubitState(0, -1)) == pytest.approx((np.pi, 0.0))
