import pytest
from unittest.mock import patch, Mock
import requests
from utils.extract import fetch_page, parse_products
from utils.extract import extract_data

@patch('utils.extract.requests.get')
def test_fetch_page_success(mock_get):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = "<html><body>Sukses</body></html>"
    mock_get.return_value = mock_response
    
    result = fetch_page("https://fashion-studio.dicoding.dev/")
    assert result == "<html><body>Sukses</body></html>"

@patch('utils.extract.requests.get')
def test_fetch_page_error(mock_get):
    mock_get.side_effect = requests.exceptions.RequestException("Koneksi terputus")
    result = fetch_page("https://fashion-studio.dicoding.dev/")
    assert result is None

def test_parse_products():
    dummy_html = '''
    <div class="product-details">
        <h3 class="product-title">T-shirt Keren</h3>
        <span class="price">$15.50</span>
        <p>Rating: 4.8/5</p>
        <p>3 Colors</p>
        <p>Size: L</p>
        <p>Gender: Men</p>
    </div>
    <div class="product-details">
        <h3 class="product-title">Unknown Product</h3>
        <p class="price">Price Unavailable</p>
    </div>
    '''
    result = parse_products(dummy_html)
    
    assert len(result) == 2
    assert result[0]['Title'] == 'T-shirt Keren'
    assert result[0]['Price'] == '$15.50'
    assert result[1]['Price'] == 'Price Unavailable'
    
@patch('utils.extract.fetch_page')
def test_extract_data(mock_fetch):
    mock_fetch.return_value = '<div class="product-details"><h3 class="product-title">Test Product</h3><span class="price">$10.00</span></div>'
    
    df = extract_data()
    
    assert not df.empty
    assert 'timestamp' in df.columns
    assert len(df) == 50