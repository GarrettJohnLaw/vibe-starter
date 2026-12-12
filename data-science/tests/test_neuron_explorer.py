"""Smoke test: run the whole dashboard with the real data and click around."""

from streamlit.testing.v1 import AppTest


def run_app() -> AppTest:
    app = AppTest.from_file("../neuron_explorer.py", default_timeout=60)
    return app.run()


def test_dashboard_loads_with_real_data():
    app = run_app()
    assert not app.exception
    assert app.metric[0].value == "2,333"


def test_compare_groups_flags_few_donors():
    app = run_app()
    app.selectbox(key="compare_by").select("condition").run()
    assert not app.exception
    # The tumor group has only 8 patients, so the dashboard must warn about it.
    assert any("tumor" in w.value for w in app.warning)


def test_filters_down_to_nothing_shows_a_message():
    app = run_app()
    app.sidebar.multiselect[0].set_value([]).run()
    assert not app.exception
    assert "No neurons match" in app.warning[0].value
