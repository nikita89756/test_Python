from data_loader.data_loader import DataLoader
def test_read_csv(tmp_path):
    csv_content = "country,gdp\nCountryA,1000\nCountryB,2000\n"
    csv_file = tmp_path / "test.csv"
    csv_file.write_text(csv_content)

    data = DataLoader.load([str(csv_file)])
    assert len(data) == 2
    assert data[0]['country'] == 'CountryA'
    assert data[0]['gdp'] == '1000'
    assert data[1]['country'] == 'CountryB'
    assert data[1]['gdp'] == '2000'
    
def test_dataloader_multiple_files(tmp_path):
    f1 = tmp_path / "file1.csv"
    f1.write_text("country,gdp\nA,1", encoding='utf-8')
    
    f2 = tmp_path / "file2.csv"
    f2.write_text("country,gdp\nB,2", encoding='utf-8')
    
    data = DataLoader.load([str(f1), str(f2)])
    assert len(data) == 2
    assert data[0]['country'] == 'A'
    assert data[1]['country'] == 'B'
    
def test_dataloader_empty_file(tmp_path):
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("", encoding='utf-8')
    
    data = DataLoader.load([str(empty_file)])
    
    assert isinstance(data, list)
    assert len(data) == 0
