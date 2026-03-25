import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def fetch_page(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error saat mengambil data dari {url}: {e}")
        return None

def parse_products(html_content):
    products = []
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        cards = soup.find_all('div', class_='product-details') 
        
        for card in cards:
            # 1. Title
            title_elem = card.find('h3', class_='product-title')
            title = title_elem.text.strip() if title_elem else None
            
            # 2. Price
            price = None
            price_span = card.find('span', class_='price')
            price_p = card.find('p', class_='price')
            
            if price_span:
                price = price_span.text.strip()
            elif price_p:
                price = price_p.text.strip()
            
            # 3. Rating, Colors, Size, Gender 
            rating, colors, size, gender = None, None, None, None
            p_tags = card.find_all('p')
            
            for p in p_tags:
                text = p.text.strip()
                if 'Rating:' in text or 'Not Rated' in text:
                    rating = text
                elif 'Colors' in text or 'Color' in text:
                    colors = text
                elif 'Size:' in text:
                    size = text
                elif 'Gender:' in text:
                    gender = text
            
            products.append({
                'Title': title,
                'Price': price,
                'Rating': rating,
                'Colors': colors,
                'Size': size,
                'Gender': gender
            })
    except Exception as e:
        print(f"Error saat melakukan parsing HTML: {e}")
    
    return products

def extract_data():
    print("Memulai proses ekstraksi data web...")
    all_data = []
    base_url = "https://fashion-studio.dicoding.dev/?page={}"
    
    for page in range(1, 51):
        if page == 1:
            url = "https://fashion-studio.dicoding.dev/"
        else:
            url = f"https://fashion-studio.dicoding.dev/page{page}"
            
        html = fetch_page(url)
        if html:
            page_data = parse_products(html)
            all_data.extend(page_data)
    
    df = pd.DataFrame(all_data)
    df['timestamp'] = datetime.now()
    
    print(f"Ekstraksi selesai! Berhasil mengambil {len(df)} baris data mentah.")
    return df

if __name__ == "__main__":
    raw_df = extract_data()
    print("\nContoh 5 data pertama:")
    print(raw_df.head())