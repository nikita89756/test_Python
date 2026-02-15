import csv
from typing import List, Dict
class DataLoader:
    @staticmethod
    def load(file_paths: List[str]) -> List[Dict[str, str]]:
        data = []
        for path in file_paths:
            with open(path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data.extend(list(reader))
        return data