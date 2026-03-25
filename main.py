from utils.extract import extract_data
from utils.transform import transform_data
from utils.load import load_data

def run_pipeline():
    print("="*50)
    print(" MEMULAI ETL PIPELINE SEDERHANA ".center(50, "="))
    print("="*50)
    
    # Tahap 1: Ekstraksi Data (Extract)
    print("\n[1/3] Memulai Tahap Extract...")
    raw_df = extract_data()
    
    if raw_df is not None and not raw_df.empty:
        # Tahap 2: Transformasi Data (Transform)
        print("\n[2/3] Memulai Tahap Transform...")
        clean_df = transform_data(raw_df)
        
        if clean_df is not None and not clean_df.empty:
            # Tahap 3: Memuat Data (Load)
            print("\n[3/3] Memulai Tahap Load...")
            load_data(clean_df)
            
            print("\n" + "="*50)
            print(" ETL PIPELINE BERHASIL DISELESAIKAN ".center(50, "="))
            print("="*50)
        else:
            print("\n[!] Proses ETL dihentikan: Transformasi gagal atau data kosong.")
    else:
        print("\n[!] Proses ETL dihentikan: Ekstraksi gagal atau tidak ada data.")

if __name__ == "__main__":
    run_pipeline()