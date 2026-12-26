"""Smoke tests that run the real Streamlit script without a browser."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

from components.learn import LESSONS

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def run_app() -> AppTest:
    return AppTest.from_file(APP, default_timeout=60).run()


def test_app_starts():
    app = run_app()
    assert not app.exception
    assert not app.error


def test_unnormalized_state_is_reported():
    app = run_app()
    app.checkbox(key="normalize").uncheck().run()
    assert not app.exception
    assert any("not normalized" in error.value for error in app.error)


def test_preset_measurement_and_gate():
    app = run_app()
    app.button(key="preset_1").click().run()  # |1>
    run_button = next(b for b in app.button if b.label == "Run measurements")
    run_button.click().run()
    assert not app.exception
    assert any("| 1 | 1,000 |" in block.value for block in app.markdown)
    app.selectbox[0].select("X").run()
    assert not app.exception


def test_display_maths_fences_are_on_their_own_lines():
    """Otherwise Streamlit shows the equation as red raw text."""
    for _, body in LESSONS:
        for line in body.splitlines():
            assert "$$" not in line or line.strip() == "$$"
