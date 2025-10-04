"""
Web Scraper untuk Erafone.com
Module untuk scraping data handphone real-time

Note: Ini adalah template. Sesuaikan dengan struktur HTML actual Erafone
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import re
from typing import List, Dict, Optional
import time
from datetime import datetime

class ErafoneScr aper:
    """Web scraper untuk mengambil data handphone dari Erafone.com"""
    
    def __init__(self):
        self.base_url = "https://www.erafone.com"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml',
            'Accept-Language': 'id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
    
    def get_phone_categories(self) -> List[str]:
        """Ambil kategori handphone yang tersedia"""
        try:
            url = f"{self.base_url}/products/handphone"
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Sesuaikan selector dengan struktur HTML actual
            categories = []
            category_elements = soup.find_all('a', class_='category-link')
            
            for cat in category_elements:
                categories.append(cat.get('href'))
            
            return categories
        
        except Exception as e:
            print(f"Error fetching categories: {str(e)}")
            return []
    
    def scrape_phone_list(self, category_url: str, max_pages: int = 5) -> List[Dict]:
        """Scrape daftar handphone dari kategori tertentu"""
        phones = []
        
        for page in range(1, max_pages + 1):
            try:
                url = f"{self.base_url}{category_url}?page={page}"
                response = self.session.get(url, timeout=10)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Sesuaikan selector dengan struktur HTML actual
                phone_cards = soup.find_all('div', class_='product-card')
                
                if not phone_cards:
                    break  # No more products
                
                for card in phone_cards:
                    phone_data = self._parse_phone_card(card)
                    if phone_data:
                        phones.append(phone_data)
                
                # Rate limiting
                time.sleep(1)
                
            except Exception as e:
                print(f"Error scraping page {page}: {str(e)}")
                continue
        
        return phones
    
    def _parse_phone_card(self, card) -> Optional[Dict]:
        """Parse informasi dari card produk"""
        try:
            # Ekstrak informasi basic
            name = card.find('h3', class_='product-name')
            price = card.find('span', class_='price')
            link = card.find('a', class_='product-link')
            
            if not all([name, price, link]):
                return None
            
            phone_data = {
                'name': name.text.strip(),
                'price': self._parse_price(price.text),
                'url': f"{self.base_url}{link.get('href')}",
                'scraped_at': datetime.now().isoformat()
            }
            
            return phone_data
        
        except Exception as e:
            print(f"Error parsing card: {str(e)}")
            return None
    
    def scrape_phone_details(self, phone_url: str) -> Dict:
        """Scrape detail lengkap dari halaman produk"""
        try:
            response = self.session.get(phone_url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Parse spesifikasi
            specs = {}
            spec_table = soup.find('table', class_='specifications')
            
            if spec_table:
                rows = spec_table.find_all('tr')
                for row in rows:
                    label = row.find('td', class_='spec-label')
                    value = row.find('td', class_='spec-value')
                    
                    if label and value:
                        key = label.text.strip().lower().replace(' ', '_')
                        specs[key] = value.text.strip()
            
            # Parse harga
            price_element = soup.find('span', class_='product-price')
            price = self._parse_price(price_element.text) if price_element else None
            
            # Parse rating
            rating_element = soup.find('span', class_='rating-value')
            rating = float(rating_element.text) if rating_element else None
            
            # Parse images
            images = []
            image_elements = soup.find_all('img', class_='product-image')
            for img in image_elements:
                src = img.get('src') or img.get('data-src')
                if src:
                    images.append(src)
            
            details = {
                'url': phone_url,
                'price': price,
                'rating': rating,
                'images': images,
                'specifications': specs,
                'scraped_at': datetime.now().isoformat()
            }
            
            return details
        
        except Exception as e:
            print(f"Error scraping details: {str(e)}")
            return {}
    
    def _parse_price(self, price_text: str) -> int:
        """Parse harga dari text ke integer"""
        try:
            # Remove Rp, dots, commas, spaces
            clean_price = re.sub(r'[Rp\.\s,]', '', price_text)
            return int(clean_price)
        except:
            return 0
    
    def _normalize_specs(self, specs: Dict) -> Dict:
        """Normalisasi spesifikasi ke format standar"""
        normalized = {
            'brand': '',
            'model': '',
            'ram': '',
            'storage': '',
            'screen_size': '',
            'processor': '',
            'main_camera': '',
            'front_camera': '',
            'battery': '',
            'os': '',
            'features': []
        }
        
        # Mapping keys yang umum
        mapping = {
            'memory': 'ram',
            'internal_memory': 'storage',
            'display_size': 'screen_size',
            'chipset': 'processor',
            'rear_camera': 'main_camera',
            'selfie_camera': 'front_camera',
            'battery_capacity': 'battery',
            'operating_system': 'os'
        }
        
        for key, value in specs.items():
            mapped_key = mapping.get(key, key)
            if mapped_key in normalized:
                normalized[mapped_key] = value
        
        return normalized
    
    def scrape_all_phones(self, max_phones: int = 50) -> pd.DataFrame:
        """Scrape semua handphone (main function)"""
        print("🚀 Starting Erafone scraper...")
        
        all_phones = []
        phone_count = 0
        
        # Get categories
        categories = self.get_phone_categories()
        
        if not categories:
            # Fallback: use direct URLs
            categories = [
                '/products/handphone/samsung',
                '/products/handphone/iphone',
                '/products/handphone/xiaomi',
                '/products/handphone/oppo',
                '/products/handphone/vivo',
                '/products/handphone/realme'
            ]
        
        print(f"📱 Found {len(categories)} categories")
        
        for category in categories:
            if phone_count >= max_phones:
                break
            
            print(f"🔍 Scraping category: {category}")
            
            # Get phone list from category
            phones = self.scrape_phone_list(category, max_pages=3)
            
            for phone in phones:
                if phone_count >= max_phones:
                    break
                
                print(f"  📲 Scraping: {phone['name']}")
                
                # Get detailed specs
                details = self.scrape_phone_details(phone['url'])
                
                if details and details.get('specifications'):
                    # Merge data
                    full_data = {**phone, **details}
                    full_data['specifications'] = self._normalize_specs(
                        details['specifications']
                    )
                    
                    all_phones.append(full_data)
                    phone_count += 1
                
                # Rate limiting
                time.sleep(2)
        
        print(f"✅ Scraped {len(all_phones)} phones successfully!")
        
        # Convert to DataFrame
        df = self._create_dataframe(all_phones)
        
        return df
    
    def _create_dataframe(self, phones: List[Dict]) -> pd.DataFrame:
        """Convert scraped data to DataFrame"""
        processed_phones = []
        
        for phone in phones:
            specs = phone.get('specifications', {})
            
            processed = {
                'brand': self._extract_brand(phone['name']),
                'model': phone['name'],
                'ram': specs.get('ram', 'N/A'),
                'storage': specs.get('storage', 'N/A'),
                'screen_size': specs.get('screen_size', 'N/A'),
                'processor': specs.get('processor', 'N/A'),
                'main_camera': specs.get('main_camera', 'N/A'),
                'front_camera': specs.get('front_camera', 'N/A'),
                'battery': specs.get('battery', 'N/A'),
                'price': phone.get('price', 0),
                'rating': phone.get('rating', 0.0),
                'os': specs.get('os', 'N/A'),
                'url': phone.get('url', ''),
                'images': json.dumps(phone.get('images', [])),
                'scraped_at': phone.get('scraped_at', '')
            }
            
            processed_phones.append(processed)
        
        return pd.DataFrame(processed_phones)
    
    def _extract_brand(self, name: str) -> str:
        """Extract brand from product name"""
        brands = ['Samsung', 'iPhone', 'Xiaomi', 'OPPO', 'Vivo', 
                  'Realme', 'Infinix', 'Tecno', 'Nokia', 'Motorola']
        
        name_lower = name.lower()
        for brand in brands:
            if brand.lower() in name_lower:
                return brand
        
        return 'Unknown'
    
    def save_to_csv(self, df: pd.DataFrame, filename: str = 'erafone_phones.csv'):
        """Save DataFrame to CSV"""
        df.to_csv(filename, index=False, encoding='utf-8')
        print(f"💾 Saved to {filename}")
    
    def save_to_json(self, df: pd.DataFrame, filename: str = 'erafone_phones.json'):
        """Save DataFrame to JSON"""
        df.to_json(filename, orient='records', indent=2, force_ascii=False)
        print(f"💾 Saved to {filename}")


# ==================== USAGE EXAMPLE ====================

def main():
    """Example usage of the scraper"""
    
    print("=" * 60)
    print("  ERAFONE WEB SCRAPER")
    print("  Handphone Data Collection Tool")
    print("=" * 60)
    print()
    
    # Initialize scraper
    scraper = ErafoneScraper()
    
    # Scrape phones
    df = scraper.scrape_all_phones(max_phones=30)
    
    # Display summary
    print("\n" + "=" * 60)
    print("SCRAPING SUMMARY")
    print("=" * 60)
    print(f"Total phones scraped: {len(df)}")
    print(f"Brands found: {df['brand'].unique()}")
    print(f"Price range: Rp {df['price'].min():,.0f} - Rp {df['price'].max():,.0f}")
    print(f"Average price: Rp {df['price'].mean():,.0f}")
    print()
    
    # Display sample data
    print("Sample data:")
    print(df[['brand', 'model', 'ram', 'storage', 'price']].head())
    print()
    
    # Save to files
    scraper.save_to_csv(df, 'data/erafone_phones.csv')
    scraper.save_to_json(df, 'data/erafone_phones.json')
    
    print("\n✅ Scraping completed successfully!")
    print("=" * 60)
    
    return df


# ==================== ALTERNATIVE: API APPROACH ====================

class ErafoneAPI:
    """
    Alternative approach using API if Erafone has public API
    (Check network tab di browser untuk menemukan API endpoints)
    """
    
    def __init__(self):
        self.base_url = "https://api.erafone.com/v1"  # Example
        self.headers = {
            'User-Agent': 'Mozilla/5.0',
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
    
    def get_products(self, category: str = 'smartphone', 
                     page: int = 1, limit: int = 20) -> Dict:
        """Fetch products via API"""
        try:
            url = f"{self.base_url}/products"
            params = {
                'category': category,
                'page': page,
                'limit': limit
            }
            
            response = requests.get(url, headers=self.headers, 
                                   params=params, timeout=10)
            response.raise_for_status()
            
            return response.json()
        
        except Exception as e:
            print(f"API Error: {str(e)}")
            return {}
    
    def get_product_detail(self, product_id: str) -> Dict:
        """Get product detail by ID"""
        try:
            url = f"{self.base_url}/products/{product_id}"
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            return response.json()
        
        except Exception as e:
            print(f"API Error: {str(e)}")
            return {}


# ==================== SCHEDULED SCRAPING ====================

def scheduled_scrape():
    """
    Function untuk scraping terjadwal
    Bisa dijalankan dengan cron job atau scheduler
    """
    import schedule
    
    def job():
        print(f"\n[{datetime.now()}] Running scheduled scrape...")
        scraper = ErafoneScraper()
        df = scraper.scrape_all_phones(max_phones=50)
        
        # Save with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        scraper.save_to_csv(df, f'data/erafone_{timestamp}.csv')
        
        print(f"[{datetime.now()}] Scrape completed!\n")
    
    # Schedule: Run every day at 2 AM
    schedule.every().day.at("02:00").do(job)
    
    print("⏰ Scheduler started. Waiting for jobs...")
    
    while True:
        schedule.run_pending()
        time.sleep(60)


# ==================== MAIN EXECUTION ====================

if __name__ == "__main__":
    # Run scraper
    df = main()
    
    # Optional: Start scheduler
    # scheduled_scrape()
    
    """
    CATATAN PENTING:
    
    1. Web Scraping Ethics:
       - Respect robots.txt
       - Use rate limiting
       - Don't overload servers
       - Check terms of service
    
    2. Legal Considerations:
       - Scraping may violate ToS
       - Use for educational purposes only
       - Consider using official API if available
    
    3. Technical Notes:
       - Sesuaikan selectors dengan HTML actual
       - Handle dynamic content (may need Selenium)
       - Implement error handling & retry logic
       - Use proxy rotation if needed
    
    4. Best Practices:
       - Cache hasil scraping
       - Update data secara periodic
       - Validate data quality
       - Monitor for structure changes
    """