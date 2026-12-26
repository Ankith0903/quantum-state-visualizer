import numpy as np
import pytest

from quantum.measurements import MAX_SHOTS, simulate_measurements
from quantum.states import QubitState

PLUS = QubitState.from_amplitudes(1, 1, normalize=True)


def test_basis_states_are_deterministic():
    assert simulate_measurements(QubitState(1, 0), 500).count_0 == 500
    assert simulate_measurements(QubitState(0, 1j), 500).count_1 == 500


def test_counts_add_to_shots():
    result = simulate_measurements(PLUS, 1234, seed=1)
    assert result.count_0 + result.count_1 == 1234
    assert sum(result.frequencies) == pytest.approx(1)


def test_seed_is_reproducible():
    first = simulate_measurements(PLUS, 1000, seed=7)
    assert first == simulate_measurements(PLUS, 1000, seed=7)


def test_frequencies_approach_probabilities():
    state = QubitState(0.6, 0.8j)
    result = simulate_measurements(state, 200_000, seed=123)
    # Five standard deviations is about 0.0054.
    np.testing.assert_allclose(result.frequencies, [0.36, 0.64], atol=0.0054)


@pytest.mark.parametrize("shots", [0, -1, 2.5, True, MAX_SHOTS + 1])
def test_invalid_shots(shots):
    with pytest.raises(ValueError):
        simulate_measurements(PLUS, shots)


@pytest.mark.parametrize("seed", [-1, 1.5])
def test_invalid_seed(seed):
    with pytest.raises(ValueError):
        simulate_measurements(PLUS, 10, seed=seed)
