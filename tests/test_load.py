import pandas as pd
from unittest.mock import patch
from utils.load import load_to_csv, load_data
from utils.load import load_to_google_sheets

@patch('pandas.DataFrame.to_csv')
def test_load_to_csv(mock_to_csv):
    df = pd.DataFrame({'Title': ['T-shirt'], 'Price': [160000]})
    load_to_csv(df, 'test_output.csv')
    
    # Memastikan fungsi pd.to_csv benar-benar dipanggil oleh fungsi kita
    mock_to_csv.assert_called_once_with('test_output.csv', index=False)

@patch('utils.load.load_to_csv')
@patch('utils.load.load_to_google_sheets')
def test_load_data(mock_sheets, mock_csv):
    df = pd.DataFrame({'Title': ['T-shirt']})
    load_data(df)
    
    # Memastikan kedua fungsi penyimpanan dipanggil saat load_data dieksekusi
    mock_csv.assert_called_once()
    mock_sheets.assert_called_once()

@patch('utils.load.build')
@patch('utils.load.service_account.Credentials.from_service_account_file')
def test_load_to_google_sheets(mock_creds, mock_build):
    dummy_df = pd.DataFrame({'Title': ['T-shirt'], 'Price': [160000]})
    
    # Menjalankan fungsi dengan kredensial palsu
    load_to_google_sheets(dummy_df, 'dummy_id', 'Sheet1!A1', 'dummy.json')
    
    # Memastikan fungsi otorisasi API benar-benar dipanggil di dalam kode
    mock_creds.assert_called_once()
    mock_build.assert_called_once()