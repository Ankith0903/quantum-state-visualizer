"""Map a qubit state to a point on the Bloch sphere.

Up to an unobservable global phase, every pure state can be written as
    |psi> = cos(theta/2)|0> + exp(i*phi) sin(theta/2)|1>.
"""

from __future__ import annotations

import numpy as np

from quantum.states import QubitState

# Below this distance from the Z axis, the angle phi is not meaningful.
POLE_TOLERANCE = 1e-10


def bloch_coordinates(state: QubitState) -> tuple[float, float, float]:
    """Return (x, y, z), the expectation values of Pauli X, Y and Z.

    x = 2 Re(a* b),  y = 2 Im(a* b),  z = |a|^2 - |b|^2
    """
    overlap = state.alpha.conjugate() * state.beta
    p0, p1 = state.probabilities()
    return 2 * overlap.real, 2 * overlap.imag, p0 - p1


def bloch_angles(state: QubitState) -> tuple[float, float]:
    """Return (theta, phi) in radians.

    theta is in [0, pi] and phi in [0, 2*pi). At the poles phi is
    undefined and is reported as 0.
    """
    # atan2 stays accurate near the poles, unlike arccos(z).
    theta = 2 * np.arctan2(abs(state.beta), abs(state.alpha))
    x, y, _ = bloch_coordinates(state)
    if np.hypot(x, y) < POLE_TOLERANCE:
        return float(theta), 0.0
    phi = np.arctan2(y, x) % (2 * np.pi)
    # A tiny negative angle can wrap to 2*pi itself; report it as 0.
    if np.isclose(phi, 2 * np.pi, rtol=0, atol=1e-12):
        phi = 0.0
    return float(theta), float(phi)
