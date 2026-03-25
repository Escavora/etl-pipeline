import pandas as pd
from google.oauth2 import service_account
from googleapiclient.discovery import build

def load_to_csv(df, filename="products.csv"):
    print(f"\nMemulai penyimpanan data ke {filename}...")
    try:
        df.to_csv(filename, index=False)
        print(f"Sukses! Berhasil menyimpan {len(df)} baris data ke {filename}")
    except Exception as e:
        print(f"Error saat menyimpan ke CSV: {e}")

def load_to_google_sheets(df, spreadsheet_id, range_name="Sheet1!A1", credentials_file="google-sheets-api.json"):
    print("\nMemulai penyimpanan data ke Google Sheets...")
    try:
        SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
        creds = service_account.Credentials.from_service_account_file(
            credentials_file, scopes=SCOPES)
        
        service = build('sheets', 'v4', credentials=creds)
        
        values = [df.columns.tolist()] + df.astype(str).values.tolist()
        body = {'values': values}
        
        service.spreadsheets().values().clear(
            spreadsheetId=spreadsheet_id, range=range_name).execute()
            
        result = service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id, range=range_name,
            valueInputOption="USER_ENTERED", body=body).execute()
            
        print(f"Sukses! Berhasil mengunggah data ke Google Sheets. {result.get('updatedCells')} sel terupdate.")
        
    except FileNotFoundError:
        print(f"Error: File kredensial '{credentials_file}' tidak ditemukan. Pastikan file JSON ada di folder utama.")
    except Exception as e:
        print(f"Error saat menyimpan ke Google Sheets: {e}")

def load_data(df):
    if df is None or df.empty:
        print("Peringatan: Tidak ada data yang bisa disimpan.")
        return
        
    load_to_csv(df, filename="products.csv")
    
    SPREADSHEET_ID_ANDA = "1qyCUfVxGEr-RyvnWCbhN5NBJKoyxw_ip2CXaIFy3HRk"
    load_to_google_sheets(df, spreadsheet_id=SPREADSHEET_ID_ANDA)

if __name__ == "__main__":
    dummy_data = pd.DataFrame({
        'Title': ['Baju A', 'Celana B'], 
        'Price': [100000, 200000]
    })
    load_data(dummy_data)