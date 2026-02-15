import pytest
from reports.reports import AverageGDPReport
@pytest.fixture
def gdp_report():
    return AverageGDPReport()

def test_average_gdp_calculation(gdp_report):

    data = [
        {'country': 'USA', 'gdp': '100'},
        {'country': 'USA', 'gdp': '200'},
        {'country': 'China', 'gdp': '300'},
    ]
    
    headers, rows = gdp_report.generate(data)
    
    assert headers == ["country", "avg_gdp"]
    assert len(rows) == 2

    usa_row = next(row for row in rows if row[0] == 'USA')
    china_row = next(row for row in rows if row[0] == 'China')
    
    assert usa_row[1] == "150.00"
    assert china_row[1] == "300.00"

def test_average_gdp_sorting(gdp_report):
    data = [
        {'country': 'PoorCountry', 'gdp': '10'},
        {'country': 'RichCountry', 'gdp': '1000'},
        {'country': 'MiddleCountry', 'gdp': '500'},
    ]
    
    _, rows = gdp_report.generate(data)

    assert rows[0][0] == 'RichCountry'
    assert rows[1][0] == 'MiddleCountry'
    assert rows[2][0] == 'PoorCountry'

def test_average_gdp_formatting_precision(gdp_report):

    data = [
        {'country': 'TestLand', 'gdp': '23923.666666'}
    ]
    
    _, rows = gdp_report.generate(data)

    value = rows[0][1]
    assert isinstance(value, str)
    assert value == "23923.67"

def test_average_gdp_bad_data(gdp_report):
    data = [
        {'country': 'USA', 'gdp': '100'},
        {'country': 'USA', 'gdp': 'bad_value'}, 
        {'country': 'USA', 'gdp': ''},            
        {'no_gdp_key': 'oops'}                    
    ]
    
    _, rows = gdp_report.generate(data)
    assert len(rows) == 1
    assert rows[0][0] == 'USA'
    assert rows[0][1] == "100.00"

def test_average_gdp_empty_input(gdp_report):
    headers, rows = gdp_report.generate([])
    assert headers == ["country", "avg_gdp"]
    assert rows == []