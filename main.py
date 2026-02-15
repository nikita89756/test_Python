import argparse
from tabulate import tabulate
from data_loader.data_loader import DataLoader
from reports.factory import ReportFactory

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--files', nargs='+', required=True)
    parser.add_argument('--report', required=True)
    args = parser.parse_args()

    try:
        data = DataLoader.load(args.files)
        report = ReportFactory.get_report_class(args.report)
        report_instance = report()
        headers, table_data = report_instance.generate(data)
        print(tabulate(table_data, headers=headers, tablefmt="grid",disable_numparse=True))

    except ValueError as e:
        print(f"Ошибка логики: {e}")
    except FileNotFoundError:
        print("Ошибка: Файл не найден.")
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")

if __name__ == "__main__":
    main()