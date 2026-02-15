from reports.factory import ReportFactory
from reports.reports import AverageGDPReport
import pytest

def test_factory_returns_correct_class():
    report_class = ReportFactory.get_report_class("avg-gdp")
    assert report_class == AverageGDPReport

def test_factory_raises_error_on_unknown_report():
    with pytest.raises(ValueError, match="'unknown' не найден."):
        ReportFactory.get_report_class("unknown")