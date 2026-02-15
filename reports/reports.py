from abc import ABC, abstractmethod
from collections import defaultdict
from typing import List, Dict, Any, Tuple
class BaseReport(ABC):
    @abstractmethod
    def generate(self, data: List[Dict[str, str]]) -> Tuple[List[str], List[List[Any]]]:
        pass

class AverageGDPReport(BaseReport):

    def generate(self, data: List[Dict[str, str]]) -> Tuple[List[str], List[List[Any]]]:
        country_gdp = defaultdict(list)

        for row in data:
            try:
                gdp = float(row['gdp'])
                country_gdp[row['country']].append(gdp)
            except (ValueError, KeyError):
                continue

        report= []
        for country, gdp in country_gdp.items():
            avg_gdp = sum(gdp) / len(gdp)
            report.append((country, avg_gdp))
        report.sort(key=lambda x: x[1], reverse=True)

        freport = []
        for country, val in report:
            freport.append([country, f"{val:.2f}"])

        headers = ["country", "avg_gdp"]
        return headers, freport
