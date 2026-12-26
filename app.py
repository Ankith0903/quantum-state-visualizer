"""Streamlit interface. Run with: streamlit run app.py"""

from __future__ import annotations

import numpy as np
import streamlit as st

from components.formatting import state_latex
from components.learn import LESSONS
from components.visualizations import (
    bloch_sphere_figure,
    measurement_histogram,
    probability_chart,
)
from quantum.bloch_sphere import bloch_angles, bloch_coordinates
from quantum.gates import GATES, apply_gate
from quantum.measurements import MAX_SHOTS, simulate_measurements
from quantum.states import InvalidStateError, QubitState

SLIDER_KEYS = ("alpha_re", "alpha_im", "beta_re", "beta_im")

# Slider values (Re α, Im α, Re β, Im β); normalization does the rest.
PRESETS = {
    "|0⟩": (1.0, 0.0, 0.0, 0.0),
    "|1⟩": (0.0, 0.0, 1.0, 0.0),
    "|+⟩": (1.0, 0.0, 1.0, 0.0),
    "|−⟩": (1.0, 0.0, -1.0, 0.0),
    "|+i⟩": (1.0, 0.0, 0.0, 1.0),
    "|−i⟩": (1.0, 0.0, 0.0, -1.0),
}


def load_preset(values: tuple[float, ...]) -> None:
    """Button callback: runs before the sliders are redrawn."""
    for key, value in zip(SLIDER_KEYS, values):
        st.session_state[key] = value
    st.session_state["normalize"] = True


def sidebar_state() -> tuple[QubitState | None, str]:
    """Draw the state controls. Return (state, error message)."""
    for key, value in zip(SLIDER_KEYS, PRESETS["|+⟩"]):
        st.session_state.setdefault(key, value)
    st.session_state.setdefault("normalize", True)

    with st.sidebar:
        st.header("Define your qubit")
        st.latex(r"|\psi\rangle = \alpha|0\rangle + \beta|1\rangle")

        st.caption("Presets")
        columns = st.columns(3)
        for index, (label, values) in enumerate(PRESETS.items()):
            columns[index % 3].button(
                label, key=f"preset_{index}",
                on_click=load_preset, args=(values,),
            )

        labels = ("Re(α)", "Im(α)", "Re(β)", "Im(β)")
        for key, label in zip(SLIDER_KEYS, labels):
            st.slider(label, -1.0, 1.0, step=0.01, key=key)
        normalize = st.checkbox("Normalize automatically", key="normalize")

        st.header("Bloch sphere view")
        st.slider("Elevation (°)", -90, 90, 20, key="elevation")
        st.slider("Azimuth (°)", -180, 180, 30, key="azimuth")

    alpha = complex(st.session_state.alpha_re, st.session_state.alpha_im)
    beta = complex(st.session_state.beta_re, st.session_state.beta_im)
    try:
        return QubitState.from_amplitudes(alpha, beta, normalize), ""
    except InvalidStateError as error:
        return None, str(error)


def show_sphere(*states: tuple[str, QubitState]) -> None:
    """Render a Bloch sphere using the viewing angles from the sidebar."""
    st.pyplot(bloch_sphere_figure(
        states, st.session_state.elevation, st.session_state.azimuth
    ))


def state_tab(state: QubitState) -> None:
    """Normalized state, probabilities and Bloch sphere."""
    st.latex(state_latex(state))
    left, right = st.columns(2)

    with left:
        st.subheader("Measurement probabilities")
        p0, p1 = state.probabilities()
        first, second = st.columns(2)
        first.metric("P(0) = |α|²", f"{p0:.2%}")
        second.metric("P(1) = |β|²", f"{p1:.2%}")
        st.pyplot(probability_chart(state))
        total = p0 + p1
        if np.isclose(total, 1.0, rtol=0, atol=1e-12):
            st.success(f"Check: P(0) + P(1) = {total:.12f}")
        else:  # unreachable for a valid QubitState
            st.error(f"Probabilities sum to {total}, not 1.")

    with right:
        st.subheader("Bloch sphere")
        show_sphere(("|ψ⟩", state))
        x, y, z = bloch_coordinates(state)
        theta, phi = bloch_angles(state)
        st.markdown(
            f"**(x, y, z)** = ({x:.4f}, {y:.4f}, {z:.4f})  \n"
            f"**θ** = {np.degrees(theta):.2f}°, "
            f"**φ** = {np.degrees(phi):.2f}°"
        )
        st.caption("Rotate the view with the sliders in the sidebar.")


def measurement_tab(state: QubitState) -> None:
    """Run and display repeated simulated measurements."""
    st.info(
        "This is a **classical simulation**: NumPy draws pseudo-random bits "
        "using the Born-rule probabilities. No quantum hardware is used. "
        "Each shot measures a freshly prepared copy of |ψ⟩."
    )
    with st.form("measurement_form"):
        shots = st.number_input(
            "Number of shots", 1, MAX_SHOTS, 1000, step=100
        )
        use_seed = st.checkbox("Use a fixed seed (reproducible)", value=True)
        seed = st.number_input(
            "Seed (used only if the box is ticked)", 0, 2**32 - 1, 42, step=1
        )
        run = st.form_submit_button("Run measurements", type="primary")

    if run:
        used_seed = int(seed) if use_seed else None
        result = simulate_measurements(state, int(shots), used_seed)
        st.session_state["measurement"] = (state, used_seed, result)

    saved = st.session_state.get("measurement")
    # Never show old counts next to a different state.
    if saved is None or saved[0] != state:
        st.write("Press **Run measurements** to sample the current state.")
        return

    _, used_seed, result = saved
    seed_text = "random" if used_seed is None else used_seed
    st.caption(f"Last run: {result.shots:,} shots, seed: {seed_text}")
    left, right = st.columns(2)
    with left:
        st.pyplot(measurement_histogram(state, result))
    with right:
        rows = [
            "| Outcome | Count | Frequency | Theory | Difference |",
            "|:--:|--:|--:|--:|--:|",
        ]
        for outcome, count, frequency, probability in zip(
            (0, 1),
            (result.count_0, result.count_1),
            result.frequencies,
            state.probabilities(),
        ):
            rows.append(
                f"| {outcome} | {count:,} | {frequency:.2%} | "
                f"{probability:.2%} | {100 * (frequency - probability):+.2f}"
                " pp |"
            )
        st.markdown("\n".join(rows))
        p0 = state.probabilities()[0]
        error = np.sqrt(max(p0 * (1 - p0), 0) / result.shots)
        st.caption(
            f"Typical statistical fluctuation (1 standard deviation): "
            f"{100 * error:.2f} percentage points."
        )


def gates_tab(state: QubitState) -> None:
    """Apply one gate to the current state."""
    symbol = st.selectbox(
        "Gate", list(GATES), index=list(GATES).index("H"),
        format_func=lambda key: f"{GATES[key].name} ({key})",
    )
    gate = GATES[symbol]
    output = apply_gate(state, gate)

    st.write(gate.description)
    st.latex(rf"{gate.symbol} = {gate.latex}")
    st.markdown("**Input state**")
    st.latex(state_latex(state))
    st.markdown(rf"**Output state** $|\psi'\rangle = {symbol}|\psi\rangle$")
    st.latex(state_latex(output, r"\psi'"))
    if output.equals_up_to_global_phase(state):
        st.caption(
            "Input and output differ at most by a global phase, so they are "
            "physically the same state."
        )

    left, right = st.columns(2)
    with left:
        st.subheader("Output probabilities")
        st.pyplot(probability_chart(output))
        for label, before, after in zip(
            ("P(0)", "P(1)"), state.probabilities(), output.probabilities()
        ):
            st.write(f"{label}: {before:.2%} → {after:.2%}")
    with right:
        st.subheader("Bloch sphere")
        show_sphere(("input", state), ("output", output))


def learn_tab() -> None:
    """Short lessons; available even when the state is invalid."""
    for index, (title, body) in enumerate(LESSONS):
        with st.expander(title, expanded=index == 0):
            st.markdown(body)


def main() -> None:
    st.set_page_config(
        page_title="Quantum State Visualizer", page_icon="⚛️", layout="wide"
    )
    st.title("Quantum State Visualizer")
    st.caption(
        "Explore a single qubit: amplitudes, probabilities, the Bloch "
        "sphere, gates and simulated measurement."
    )
    state, error = sidebar_state()
    tabs = st.tabs(["State", "Measurement", "Gates", "Learn"])
    renderers = (state_tab, measurement_tab, gates_tab)
    for tab, render in zip(tabs, renderers):
        with tab:
            if state is None:
                st.error(f"Invalid state. {error}")
            else:
                render(state)
    with tabs[3]:
        learn_tab()


main()
