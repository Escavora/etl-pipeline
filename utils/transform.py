import pandas as pd
import numpy as np

def transform_data(df):
    print("Memulai proses transformasi data...")
    try:
    
        df_clean = df.copy()
        df_clean = df_clean.drop_duplicates()
        df_clean = df_clean.dropna()

        df_clean = df_clean[~df_clean['Title'].str.contains("Unknown Product", case=False, na=False)]

        df_clean = df_clean[~df_clean['Price'].str.contains("Unavailable", case=False, na=False)]
        df_clean['Price'] = df_clean['Price'].str.extract(r'(\d+\.\d+|\d+)').astype(float)
        df_clean['Price'] = df_clean['Price'] * 16000

        df_clean = df_clean[~df_clean['Rating'].str.contains("Invalid|Not Rated", case=False, na=False)]
        df_clean['Rating'] = df_clean['Rating'].str.extract(r'(\d+\.\d+|\d+)').astype(float)

        df_clean['Colors'] = df_clean['Colors'].str.extract(r'(\d+)').astype(int)

        df_clean['Size'] = df_clean['Size'].str.replace('Size:', '', regex=False).str.strip()
    
        df_clean = df_clean[df_clean['Size'] != '']

        df_clean['Gender'] = df_clean['Gender'].str.replace('Gender:', '', regex=False).str.strip()

        df_clean = df_clean.dropna()

        df_clean = df_clean.reset_index(drop=True)
        df_clean.index = df_clean.index + 1

        print(f"Transformasi selesai! Data berhasil dirampingkan menjadi {len(df_clean)} baris yang bersih.")
        return df_clean

    except Exception as e:
        print(f"Terjadi error saat melakukan transformasi data: {e}")
        return None

if __name__ == "__main__":
    from extract import extract_data
    
    raw_data = extract_data()
    
    if raw_data is not None:
        clean_data = transform_data(raw_data)
        
        print("\n=== INFORMASI TIPE DATA ===")
        print(clean_data.info())
        
        print("\n=== CONTOH 5 DATA BERSIH ===")
        print(clean_data.head())