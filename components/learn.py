"""Lesson text for the Learn tab. Each lesson is (title, Markdown)."""

LESSONS: tuple[tuple[str, str], ...] = (
    (
        "1. What is a qubit?",
        r"""
A classical bit is either 0 or 1. A **qubit** is a two-level quantum system
whose pure state is a unit vector in a two-dimensional complex vector space:

$$
|\psi\rangle = \alpha|0\rangle + \beta|1\rangle
= \begin{pmatrix}\alpha\\ \beta\end{pmatrix},
\qquad |\alpha|^2 + |\beta|^2 = 1
$$

$|0\rangle = (1, 0)^T$ and $|1\rangle = (0, 1)^T$ form the *computational
basis*. Physical qubits can be built from electron spins, photon
polarization or superconducting circuits.
""",
    ),
    (
        "2. What is superposition?",
        r"""
A state with both $\alpha \neq 0$ and $\beta \neq 0$ is a **superposition**
of $|0\rangle$ and $|1\rangle$. For example:

$$
|+\rangle = \tfrac{1}{\sqrt2}\left(|0\rangle + |1\rangle\right)
$$

This is *not* the same as a bit that is secretly 0 or 1. Applying a Hadamard
gate to $|+\rangle$ gives $|0\rangle$ with certainty, while applying it to a
random mixture of 0 and 1 still gives 50/50 results. The difference is
**interference**: amplitudes can add or cancel.

Superposition depends on the basis: $|+\rangle$ is a superposition in the
computational basis, but a basis state in the $\{|+\rangle, |-\rangle\}$
basis.
""",
    ),
    (
        "3. What is a probability amplitude?",
        r"""
$\alpha$ and $\beta$ are **probability amplitudes**: complex numbers
$a + bi$, where $i^2 = -1$. They are not probabilities. A probability is the
squared magnitude:

$$
|a + bi|^2 = a^2 + b^2
$$

In polar form $\alpha = r e^{i\varphi}$, with magnitude $r$ and phase
$\varphi$.

* A **global phase** (multiplying both amplitudes by $e^{i\gamma}$) has no
  observable effect.
* A **relative phase** between $\alpha$ and $\beta$ matters: $|+\rangle$ and
  $|-\rangle$ both give 50/50 results, yet H maps them to different states.

**Normalization** makes the probabilities add to 1:

$$
|\psi\rangle \rightarrow
\frac{\alpha|0\rangle+\beta|1\rangle}{\sqrt{|\alpha|^2+|\beta|^2}}
$$
""",
    ),
    (
        "4. How does quantum measurement work?",
        r"""
Measuring in the computational basis gives one classical bit, according to
the **Born rule**:

$$
P(0) = |\alpha|^2, \qquad P(1) = |\beta|^2
$$

In an ideal projective measurement the state then **collapses** to the basis
state that was observed, so measuring again immediately gives the same
result. One measurement cannot reveal $\alpha$ and $\beta$. To estimate the
probabilities you prepare the same state many times and count outcomes.

The observed frequencies fluctuate around the theory, with standard
deviation $\sqrt{p(1-p)/N}$ for $N$ shots. This app *simulates* that process
with a classical pseudo-random number generator.
""",
    ),
    (
        "5. What is the Bloch sphere?",
        r"""
Ignoring global phase, every pure qubit state can be written as

$$
|\psi\rangle = \cos\tfrac{\theta}{2}|0\rangle
+ e^{i\phi}\sin\tfrac{\theta}{2}|1\rangle
$$

which is a point on a unit sphere with

$$
\begin{aligned}
x &= \sin\theta\cos\phi = 2\,\mathrm{Re}(\alpha^*\beta)\\
y &= \sin\theta\sin\phi = 2\,\mathrm{Im}(\alpha^*\beta)\\
z &= \cos\theta = |\alpha|^2-|\beta|^2
\end{aligned}
$$

$|0\rangle$ is the north pole and $|1\rangle$ the south pole. Orthogonal
states sit at *opposite* points, not at right angles, which is why the half
angle $\theta/2$ appears. Mixed states (not covered here) lie inside the
sphere.
""",
    ),
    (
        "6. How do quantum gates transform states?",
        r"""
A gate is a **unitary** matrix $U$ (meaning $U^\dagger U = I$):

$$
|\psi'\rangle = U|\psi\rangle
$$

Unitarity keeps the state normalized and makes every gate reversible. On the
Bloch sphere, each single-qubit gate is a rotation (up to global phase).
For example, H applied to $|0\rangle$:

$$
\frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}
\begin{pmatrix}1\\0\end{pmatrix}
= \frac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix} = |+\rangle
$$

Measurement is not unitary and cannot be reversed.
""",
    ),
)
