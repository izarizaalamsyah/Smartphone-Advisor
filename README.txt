# 📱 SmartPhone Advisor - AI Chatbot Rekomendasi Handphone

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-red.svg)
![Gemini](https://img.shields.io/badge/Google-Gemini%20AI-yellow.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📖 Deskripsi Project

**SmartPhone Advisor** adalah chatbot berbasis AI yang menggunakan **Google Gemini AI** untuk memberikan rekomendasi handphone yang personal dan akurat berdasarkan kebutuhan pengguna. Aplikasi ini dikembangkan menggunakan **Python** dan **Streamlit** dengan database referensi dari **Erafone.com**.

### 🎯 Use Case
Asisten pintar untuk membantu pengguna menemukan handphone yang sesuai dengan:
- Budget/anggaran
- Kebutuhan (gaming, fotografi, bisnis, daily use)
- Preferensi spesifikasi (RAM, kamera, processor, dll)
- Brand favorit

---

## ✨ Fitur Utama

### 1. 🤖 AI-Powered Conversation
- Menggunakan Google Gemini 1.5 Pro
- Percakapan natural dalam Bahasa Indonesia
- Context-aware (mengingat percakapan sebelumnya)
- Personalisasi rekomendasi berdasarkan kebutuhan

### 2. 📊 Database Lengkap
- Data handphone dari Erafone
- Spesifikasi detail: RAM, Storage, Processor, Kamera, Battery
- Informasi harga real-time
- Rating dan fitur unggulan

### 3. 🎨 User Interface Modern
- Design responsive dan user-friendly
- Card-based layout untuk setiap HP
- Filter cepat di sidebar
- Multiple tabs untuk berbagai fungsi

### 4. 📈 Visualisasi Data
- Chart perbandingan spesifikasi (Radar Chart)
- Analisis distribusi harga
- Statistik per brand
- Rating vs Price scatter plot

### 5. 🔍 Smart Filtering
- Filter berdasarkan budget
- Filter brand favorit
- Filter RAM minimal
- Auto-suggestion berdasarkan kriteria

---

## 🚀 Cara Instalasi & Menjalankan

### Prerequisites
- Python 3.8 atau lebih tinggi
- Google Gemini API Key (gratis)

### Step 1: Clone Repository
```bash
git clone https://github.com/username/smartphone-advisor.git
cd smartphone-advisor
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Dapatkan API Key
1. Kunjungi [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Login dengan akun Google
3. Klik "Create API Key"
4. Copy API Key yang dihasilkan

### Step 4: Jalankan Aplikasi
```bash
streamlit run handphone_recommendation_bot.py```

### Step 5: Akses Aplikasi
Buka browser dan akses: `http://localhost:8501`

---

## 📱 Parameter & Spesifikasi HP

Aplikasi ini mempertimbangkan parameter berikut:

| Parameter | Deskripsi | Contoh |
|-----------|-----------|--------|
| **Brand** | Merek handphone | Samsung, iPhone, Xiaomi, OPPO, Vivo, Realme |
| **RAM** | Memori RAM | 6GB, 8GB, 12GB, 16GB |
| **Storage** | Memori Internal | 128GB, 256GB, 512GB |
| **Processor** | Chipset/CPU | Snapdragon 8 Gen 3, A17 Pro, Dimensity 9300 |
| **Screen Size** | Ukuran Layar | 6.1", 6.7", 6.8" |
| **Main Camera** | Kamera Utama | 48MP, 50MP, 200MP |
| **Front Camera** | Kamera Depan | 12MP, 16MP, 32MP |
| **Battery** | Kapasitas Baterai | 3349mAh, 5000mAh, 5400mAh |
| **Price** | Harga | Rp 4.000.000 - Rp 22.000.000 |
| **Rating** | Rating Pengguna | 4.3 - 4.9 / 5.0 |
| **Features** | Fitur Unggulan | 5G, Fast Charging, IP68, dll |

---

## 💡 Contoh Penggunaan

### Contoh Dialog 1: Budget-Based
```
User: "Hai, saya cari HP gaming budget 10 jutaan"

Bot: "Halo! 🎮 Untuk gaming di budget 10 juta, saya rekomendasikan:

1. Xiaomi 14 Pro - Rp 10.999.000
   ✅ Snapdragon 8 Gen 3 (powerful!)
   ✅ 12GB RAM untuk multitasking smooth
   ✅ 120Hz AMOLED display
   ✅ 120W fast charging

2. Realme GT 5 Pro - Rp 8.999.000
   ✅ Snapdragon 8 Gen 3
   ✅ 144Hz refresh rate (super smooth)
   ✅ 240W charging (tercepat!)
   ✅ Lebih hemat 2 juta

Keduanya sangat cocok untuk gaming berat seperti Genshin Impact atau COD Mobile! 🎯"
```

### Contoh Dialog 2: Photography Focus
```
User: "HP untuk fotografi, kamera harus bagus banget"

Bot: "📸 Untuk fotografi, ini rekomendasi terbaik:

1. Samsung Galaxy S24 Ultra - Rp 18.999.000
   ✅ Kamera 200MP (resolusi tertinggi!)
   ✅ Zoom optik hingga 10x
   ✅ Night mode exceptional
   
2. iPhone 15 Pro Max - Rp 21.999.000
   ✅ Kamera 48MP dengan computational photography
   ✅ ProRAW untuk editing maksimal
   ✅ Video quality terbaik di kelasnya

Budget berapa ya? Bisa saya carikan alternatif lebih terjangkau juga 😊"
```

### Contoh Dialog 3: Comparison
```
User: "Bandingkan iPhone 15 Pro Max vs Samsung S24 Ultra"

Bot: "Perbandingan detail:

📱 iPhone 15 Pro Max (Rp 21.999.000)
✅ Ekosistem Apple yang seamless
✅ Video quality superior
✅ Resale value tinggi
❌ Customization terbatas
❌ Harga lebih mahal

📱 Samsung S24 Ultra (Rp 18.999.000)
✅ Kamera 200MP lebih versatile
✅ S-Pen untuk productivity
✅ Customization Android penuh
❌ Software update lebih lambat

Kesimpulan:
- Pilih iPhone: jika prioritas video & ekosistem Apple
- Pilih Samsung: jika suka foto & butuh S-Pen

[Chart perbandingan ditampilkan]"
```

---

## 🏗️ Arsitektur Sistem

```
smartphone-advisor/
│
├── handphone_recommendation_bot.py.py                 # Main application file
├── requirements.txt       				# Python dependencies
├── README.md             				# Documentation
├── .gitignore            				# Git ignore file
│
├── data/
│   └── phones_db.py      # Phone database (extensible)
│
├── screenshots/          # UI screenshots
│   ├── chat_interface.png
│   ├── database_view.png
│   └── analytics.png
│
└── docs/
    └── DEPLOYMENT.md     # Deployment guide
```

---

## 🎨 Screenshots User Interface

### 1. Chat Interface
![Chat Interface](screenshots/chat_interface.png)
*Tampilan utama chatbot dengan rekomendasi personal*

### 2. Database View
![Database View](screenshots/database_view.png)
*Katalog lengkap handphone dengan filter*

### 3. Analytics Dashboard
![Analytics](screenshots/analytics.png)
*Visualisasi data dan perbandingan spesifikasi*

---

## 🔧 Konfigurasi Parameter AI

### Gemini AI Configuration
```python
generation_config = {
    "temperature": 0.7,      # Kreativitas respons (0-1)
    "top_p": 0.95,           # Nucleus sampling
    "top_k": 40,             # Token diversity
    "max_output_tokens": 2048  # Panjang maksimal respons
}
```

### Personality Settings
- **Gaya Bahasa**: Santai tapi profesional
- **Bahasa**: Indonesia
- **Tone**: Friendly & helpful
- **Emoji**: Moderate usage untuk engagement

---

## 📊 Database HP (Sample)

| Brand | Model | RAM | Storage | Processor | Camera | Price |
|-------|-------|-----|---------|-----------|--------|-------|
| Samsung | Galaxy S24 Ultra | 12GB | 256GB | Snapdragon 8 Gen 3 | 200MP | Rp 18.999.000 |
| iPhone | 15 Pro Max | 8GB | 256GB | A17 Pro | 48MP | Rp 21.999.000 |
| Xiaomi | 14 Pro | 12GB | 256GB | Snapdragon 8 Gen 3 | 50MP | Rp 10.999.000 |
| OPPO | Find X7 Ultra | 16GB | 512GB | Snapdragon 8 Gen 3 | 50MP | Rp 16.999.000 |
| Vivo | X100 Pro | 12GB | 256GB | Dimensity 9300 | 50MP | Rp 13.999.000 |

*Database lengkap tersedia di aplikasi*

---

## 🚀 Deployment

### Deploy ke Streamlit Cloud

1. Push code ke GitHub
2. Kunjungi [Streamlit Cloud](https://share.streamlit.io/)
3. Connect repository
4. Add secrets (API_KEY)
5. Deploy!

### Deploy ke Heroku

```bash
# Install Heroku CLI
heroku login
heroku create smartphone-advisor
git push heroku main
```

---

## 🤝 Kontribusi

Kontribusi sangat welcome! Silakan:

1. Fork repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📝 TODO / Roadmap

- [ ] Web scraping real-time dari Erafone
- [ ] Integrasi dengan API marketplace (Tokopedia, Shopee)
- [ ] Fitur perbandingan side-by-side
- [ ] Notifikasi promo/diskon
- [ ] User authentication & saved preferences
- [ ] Multi-language support
- [ ] Mobile app version

---

## 🐛 Known Issues

- Database masih static (belum real-time scraping)
- Perlu internet untuk akses Gemini API
- Rate limiting pada API gratis

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👨‍💻 Author

- GitHub: [@izarizaalamsyah](https://github.com/izarizaalamsyah)
- LinkedIn: [Riza Alamsyah](https://linkedin.com/in/riza-alamsyah-414467140)
- Email: izarizaalamsyah@gmail.com

---

## 🙏 Acknowledgments

- [Google Gemini AI](https://ai.google.dev/) - AI Engine
- [Streamlit](https://streamlit.io/) - Web Framework
- [Erafone](https://erafone.com/) - Data Reference
- [Plotly](https://plotly.com/) - Data Visualization

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=username/smartphone-advisor&type=Date)](https://star-history.com/#username/smartphone-advisor&Date)

---


*Last Updated: October 2025*