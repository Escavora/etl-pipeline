import pandas as pd
from utils.transform import transform_data

def test_transform_data():
    # Membuat DataFrame kotor untuk diuji
    dirty_data = pd.DataFrame({
        'Title': ['Baju Normal', 'Unknown Product', 'Celana Jeans'],
        'Price': ['$10.00', 'Price Unavailable', '20.50'],
        'Rating': ['4.5/5', 'Invalid Rating', '5.0/5'],
        'Colors': ['3 Colors', '1 Color', '2 Colors'],
        'Size': ['Size: M', 'L', 'Size: S'],
        'Gender': ['Gender: Men', 'Women', 'Gender: Unisex']
    })
    
    clean_df = transform_data(dirty_data)
    
    # Memastikan baris 'Unknown Product' terhapus (tersisa 2 baris)
    assert len(clean_df) == 2
    
    # Memastikan konversi kurs (10.00 * 16000 = 160000)
    assert clean_df.iloc[0]['Price'] == 160000.0
    
    # Memastikan tipe data float dan int sesuai kriteria
    assert pd.api.types.is_float_dtype(clean_df['Price'])
    assert pd.api.types.is_float_dtype(clean_df['Rating'])
    assert pd.api.types.is_integer_dtype(clean_df['Colors'])
    
    # Memastikan teks yang tidak perlu sudah bersih
    assert clean_df.iloc[0]['Size'] == 'M'
    assert clean_df.iloc[0]['Gender'] == 'Men'

def test_transform_data_error():
    # Memasukkan data list biasa (bukan Pandas DataFrame) untuk memicu error
    result = transform_data(["ini", "bukan", "dataframe"])
    
    # Memastikan fungsi mengembalikan None saat terjadi error
    assert result is None