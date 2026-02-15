from .reports import BaseReport, AverageGDPReport
from typing import List, Dict,Type
class ReportFactory:
    _reports: Dict[str, Type[BaseReport]] = {
        "avg-gdp": AverageGDPReport
    }

    @staticmethod
    def get_report_class(report_name: str) -> Type[BaseReport]:
        if report_name not in ReportFactory._reports:
            raise ValueError(
                f"'{report_name}' не найден."
            )
        return ReportFactory._reports[report_name]