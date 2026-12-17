"""Exercise the no-key Streamlit entry point with the three bundled datasets."""

from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import pytest
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app.py"


def button(app, label):
    return next(widget for widget in app.button if widget.label == label)


@pytest.mark.parametrize(
    ("sample", "template"),
    [("Sales performance", "sales"), ("Financial summary", "financial"), ("Inventory analysis", "inventory")],
)
def test_bundled_sample_downloads(sample, template, monkeypatch):
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    app = AppTest.from_file(str(APP), default_timeout=30).run()
    assert not app.exception
    assert app.radio[0].value == "Bundled sample"
    app.selectbox[0].set_value(sample).run()
    button(app, "Continue to Configuration").click().run()
    assert not app.exception
    assert app.session_state["selected_template"] == template
    assert app.session_state["data_is_sample"]

    assert not app.checkbox[0].value
    app.multiselect[0].set_value(["pdf", "docx"]).run()
    button(app, "Generate Report").click().run()
    assert not app.exception
    assert not app.error
    assert app.session_state["step"] == 4
    reports = app.session_state["generated_reports"]
    assert reports["pdf"]["data"].startswith(b"%PDF")
    with ZipFile(BytesIO(reports["docx"]["data"])) as document:
        assert document.testzip() is None
        assert "word/document.xml" in document.namelist()


def test_preview_does_not_request_provider_commentary(monkeypatch):
    import pandas as pd
    import app

    class AvailableInsights:
        def calculate_sales_summary(self, df, mapping):
            return {"rows": len(df)}
        calculate_financial_summary = calculate_sales_summary
        calculate_inventory_summary = calculate_sales_summary


        def generate_insights(self, data_summary, template_type, max_insights, use_ai):
            assert not use_ai
            return ["local statistics"]

    monkeypatch.setattr(app, "AIInsights", AvailableInsights)
    assert app.build_statistical_insights_preview(pd.DataFrame({"Revenue": [10]}), "sales", {"revenue": "Revenue"}) == [
        "local statistics"
    ]
