"""Classical simulation of computational-basis measurements."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from quantum.states import QubitState

# Upper limit that keeps memory use and run time small.
MAX_SHOTS = 1_000_000


@dataclass(frozen=True)
class MeasurementResult:
    """Outcome counts from repeatedly measuring identically prepared qubits."""

    count_0: int
    count_1: int

    @property
    def shots(self) -> int:
        return self.count_0 + self.count_1

    @property
    def frequencies(self) -> tuple[float, float]:
        """Observed fraction of each outcome."""
        return self.count_0 / self.shots, self.count_1 / self.shots


def simulate_measurements(
    state: QubitState, shots: int, seed: int | None = None
) -> MeasurementResult:
    """Sample outcomes 0/1 with the Born-rule probabilities.

    Every shot uses a fresh copy of ``state``: a real measurement would
    collapse the qubit, so one qubit cannot be sampled repeatedly.

    Args:
        state: The state prepared before each measurement.
        shots: Number of repetitions, from 1 to ``MAX_SHOTS``.
        seed: Non-negative integer for repeatable results, or None.
    """
    if not _is_integer(shots) or not 1 <= shots <= MAX_SHOTS:
        raise ValueError(f"shots must be an integer from 1 to {MAX_SHOTS}.")
    if seed is not None and (not _is_integer(seed) or seed < 0):
        raise ValueError("seed must be a non-negative integer or None.")

    probabilities = np.array(state.probabilities())
    probabilities /= probabilities.sum()  # guard against rounding
    generator = np.random.default_rng(seed)
    outcomes = generator.choice(2, size=shots, p=probabilities)
    count_1 = int(np.count_nonzero(outcomes))
    return MeasurementResult(count_0=int(shots) - count_1, count_1=count_1)


def _is_integer(value: object) -> bool:
    """True for Python and NumPy integers, but not booleans."""
    return isinstance(value, (int, np.integer)) and not isinstance(value, bool)
