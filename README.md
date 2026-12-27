# ⚛️ Quantum State Visualizer

An interactive educational application for exploring single-qubit quantum states, quantum gates, Bloch sphere visualization, and quantum measurement using Python and Streamlit.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![NumPy](https://img.shields.io/badge/Library-NumPy-013243)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

## ✨ Features

- **Qubit State Configuration:** Adjust the real and imaginary components of the complex amplitudes α and β.
- **State Presets:** Quickly explore common quantum states such as |0⟩, |1⟩, |+⟩, and |−⟩.
- **Automatic Normalization:** Normalize valid quantum states automatically.
- **Measurement Probabilities:** Calculate outcome probabilities using the Born rule.
- **Bloch Sphere Visualization:** Explore the geometric representation of a single-qubit state.
- **Quantum Gates:** Apply I, X, Y, Z, H, S, and T gates.
- **Measurement Simulator:** Run repeated measurements and compare simulated frequencies with theoretical probabilities.
- **Learning Section:** Explore introductory concepts in single-qubit quantum mechanics.

## 🧮 Mathematical Background

A single-qubit pure state is represented as:

\[
|\psi\rangle = \alpha|0\rangle+\beta|1\rangle
\]

Where α and β are complex probability amplitudes.

**Normalization condition:**

\[
|\alpha|^2+|\beta|^2=1
\]

**Born rule:**

\[
P(0)=|\alpha|^2
\]

\[
P(1)=|\beta|^2
\]

**Quantum gate operation:**

\[
|\psi'\rangle=U|\psi\rangle
\]

**Bloch sphere coordinates:**

\[
x=2\operatorname{Re}(\alpha^*\beta)
\]

\[
y=2\operatorname{Im}(\alpha^*\beta)
\]

\[
z=|\alpha|^2-|\beta|^2
\]
## 🖥️ Screenshots

### 1. Qubit State Configuration and Bloch Sphere

![Qubit State View](screenshots/state-view.png)

### 2. Quantum Gate Operations

![Quantum Gate Graph](screenshots/gates-graph%20output-view.png)

![Gate Input and Output Values](screenshots/gates-input-output-values--view.png)

### 3. Measurement Simulation

![Measurement Input](screenshots/measurement-input-view.png)

![Measurement Output](screenshots/measurement-output%20graph-view.png)

## 🏗️ Project Architecture

The application is organized into modular components to separate quantum computation logic from the user interface.

```text
quantum-state-visualizer/
│
├── app.py
├── quantum/
│   ├── states.py
│   ├── gates.py
│   ├── measurements.py
│   └── bloch_sphere.py
│
├── components/
│   ├── visualizations.py
│   ├── formatting.py
│   ├── learn.py
│   └── theme.py
│
├── tests/
│   ├── test_states.py
│   ├── test_gates.py
│   ├── test_measurements.py
│   └── test_bloch_sphere.py
│
├── screenshots/
├── requirements.txt
└── README.md
```

### Core Modules

- **states.py:** Handles quantum state representation and normalization.
- **gates.py:** Implements single-qubit quantum gates.
- **measurements.py:** Simulates quantum measurement and probabilities.
- **bloch_sphere.py:** Converts quantum states into Bloch sphere coordinates.
- **components/:** Contains the application's user-interface and visualization components.
- **tests/:** Contains automated tests for the quantum computation modules.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Quantum state mathematics and simulation |
| Matplotlib | Data visualization |
| Streamlit | Interactive web interface |
| pytest | Automated testing |
| flake8 | Code quality and style checks |

## 🚀 Installation and Setup

**Requirements:** Python 3.11 or newer.

Clone the repository:

```bash
git clone https://github.com/Ankith0903/quantum-state-visualizer.git
```

Navigate into the project:

```bash
cd quantum-state-visualizer
```

Create a virtual environment:

```bash
py -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local address displayed in your terminal, usually:

```text
http://localhost:8501
```

## 🧪 Testing

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run automated tests:

```bash
pytest
```

Check code style:

```bash
flake8
```
## 🧪 Testing

The project includes automated tests using `pytest` to verify the core quantum simulation functionality.

Run the test suite:

```bash
pytest
```

**Latest test results:**
- 56 tests passed
- 0 test failures

Check code quality using Flake8:

```bash
flake8
```

The project currently passes all Flake8 checks without reported issues.

## 📁 Project Structure

```text
quantum-state-visualizer/
│
├── app.py
│
├── quantum/
│   ├── states.py
│   ├── gates.py
│   ├── measurements.py
│   └── bloch_sphere.py
│
├── components/
│   ├── visualizations.py
│   ├── formatting.py
│   ├── learn.py
│   └── theme.py
│
├── tests/
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── requirements-dev.txt
├── pytest.ini
├── README.md
└── LICENSE
```

## ⚠️ Current Limitations

- Supports single-qubit pure states only.
- Does not currently support entanglement or mixed states.
- Does not simulate quantum noise.
- Bloch sphere rotation is controlled using sliders rather than direct dragging.
- Measurement is simulated using classical pseudo-random sampling.

## 🔭 Future Improvements

- Support for multiple consecutive quantum gates.
- Arbitrary rotation gates (Rx, Ry, Rz).
- Measurement in X and Y bases.
- Two-qubit systems and entanglement visualization.
- Quantum noise simulation.
- Integration with quantum computing frameworks.

## 📜 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

**Built as an educational project exploring the foundations of quantum computing.**
