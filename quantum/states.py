"""Pure single-qubit states |psi> = alpha|0> + beta|1>."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

# Allowed deviation of |alpha|^2 + |beta|^2 from 1 caused by rounding.
NORM_TOLERANCE = 1e-8
# If both amplitudes are smaller than this, treat the input as the zero vector.
ZERO_TOLERANCE = 1e-12


class InvalidStateError(ValueError):
    """Raised when two amplitudes do not describe a valid qubit state."""


@dataclass(frozen=True)
class QubitState:
    """An immutable, normalized qubit state.

    Creating a state directly requires |alpha|^2 + |beta|^2 = 1. Use
    ``QubitState.from_amplitudes(..., normalize=True)`` to rescale others.
    """

    alpha: complex
    beta: complex

    def __post_init__(self) -> None:
        vector = _as_finite_vector(self.alpha, self.beta)
        # hypot avoids overflow when squaring very large numbers.
        norm = float(np.hypot(abs(vector[0]), abs(vector[1])))
        norm_squared = norm * norm if norm < 1e150 else float("inf")
        if not abs(norm_squared - 1.0) <= NORM_TOLERANCE:
            raise InvalidStateError(
                "State is not normalized: |α|² + |β|² = "
                f"{norm_squared:.6g}, but it must equal 1."
            )
        # Remove the remaining rounding error.
        vector = vector / norm
        # The dataclass is frozen, so assign through object.__setattr__.
        object.__setattr__(self, "alpha", complex(vector[0]))
        object.__setattr__(self, "beta", complex(vector[1]))

    @classmethod
    def from_amplitudes(
        cls, alpha: complex, beta: complex, normalize: bool = False
    ) -> QubitState:
        """Build a state, optionally dividing by sqrt(|a|^2 + |b|^2)."""
        if not normalize:
            return cls(alpha, beta)

        vector = _as_finite_vector(alpha, beta)
        largest = float(np.max(np.abs(vector)))
        if largest < ZERO_TOLERANCE:
            raise InvalidStateError(
                "Both amplitudes are zero. The zero vector is not a quantum "
                "state and cannot be normalized."
            )
        # Scale first so that squaring cannot overflow or underflow.
        scaled = vector / largest
        scaled = scaled / np.linalg.norm(scaled)
        return cls(complex(scaled[0]), complex(scaled[1]))

    @property
    def vector(self) -> np.ndarray:
        """Column vector [alpha, beta] in the computational basis."""
        return np.array([self.alpha, self.beta], dtype=complex)

    def probabilities(self) -> tuple[float, float]:
        """Born rule: P(0) = |alpha|^2 and P(1) = |beta|^2."""
        return abs(self.alpha) ** 2, abs(self.beta) ** 2

    def equals_up_to_global_phase(
        self, other: QubitState, tolerance: float = 1e-8
    ) -> bool:
        """True if the states differ only by a factor exp(i*gamma).

        Such states give identical measurement statistics. For unit
        vectors, |<self|other>| = 1 exactly in this case.
        """
        overlap = abs(np.vdot(self.vector, other.vector))
        return bool(abs(overlap - 1.0) <= tolerance)


def _as_finite_vector(alpha: complex, beta: complex) -> np.ndarray:
    """Convert the amplitudes to a complex array, rejecting bad input."""
    try:
        vector = np.array([complex(alpha), complex(beta)], dtype=complex)
    except (TypeError, ValueError, OverflowError) as error:
        raise InvalidStateError("Amplitudes must be numbers.") from error
    if not np.all(np.isfinite(vector)):
        raise InvalidStateError("Amplitudes must be finite (no NaN or inf).")
    return vector
