"""
SmartPhone Advisor - AI-Powered Handphone Recommendation Chatbot
Menggunakan Google Gemini AI + Streamlit + Web Scraping

"""

import streamlit as st
import google.generativeai as genai
import pandas as pd
import json
import re
from datetime import datetime
from typing import List, Dict, Any
import plotly.express as px
import plotly.graph_objects as go

# ==================== KONFIGURASI ====================
st.set_page_config(
    page_title="📱 SmartPhone Advisor",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS untuk UI yang lebih menarik
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    .phone-card {
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        background: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .spec-badge {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        margin: 0.2rem;
        border-radius: 20px;
        background: #f0f0f0;
        font-size: 0.85rem;
    }
    .price-tag {
        font-size: 1.5rem;
        font-weight: bold;
        color: #667eea;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .user-message {
        background: #e3f2fd;
        margin-left: 20%;
    }
    .bot-message {
        background: #f5f5f5;
        margin-right: 20%;
    }
</style>
""", unsafe_allow_html=True)

# ==================== DATA HANDPHONE (SIMULASI SCRAPING) ====================

def load_phone_database() -> pd.DataFrame:
    """
    Simulasi database handphone dari Erafone
    Dalam production, ini akan di-scrape dari website
    """
    phones_data = [
        {
            "brand": "Samsung",
            "model": "Galaxy S24 Ultra",
            "ram": "12GB",
            "storage": "256GB",
            "screen_size": "6.8 inch",
            "processor": "Snapdragon 8 Gen 3",
            "main_camera": "200MP",
            "front_camera": "12MP",
            "battery": "5000mAh",
            "price": 18999000,
            "rating": 4.8,
            "os": "Android 14",
            "features": ["5G", "S-Pen", "IP68", "Wireless Charging", "120Hz Display"]
        },
        {
            "brand": "iPhone",
            "model": "15 Pro Max",
            "ram": "8GB",
            "storage": "256GB",
            "screen_size": "6.7 inch",
            "processor": "A17 Pro",
            "main_camera": "48MP",
            "front_camera": "12MP",
            "battery": "4422mAh",
            "price": 21999000,
            "rating": 4.9,
            "os": "iOS 17",
            "features": ["5G", "Titanium Frame", "Action Button", "USB-C", "ProMotion 120Hz"]
        },
        {
            "brand": "Xiaomi",
            "model": "14 Pro",
            "ram": "12GB",
            "storage": "256GB",
            "screen_size": "6.73 inch",
            "processor": "Snapdragon 8 Gen 3",
            "main_camera": "50MP",
            "front_camera": "32MP",
            "battery": "4880mAh",
            "price": 10999000,
            "rating": 4.6,
            "os": "Android 14",
            "features": ["5G", "Leica Camera", "120W Fast Charging", "IP68", "AMOLED 120Hz"]
        },
        {
            "brand": "OPPO",
            "model": "Find X7 Ultra",
            "ram": "16GB",
            "storage": "512GB",
            "screen_size": "6.82 inch",
            "processor": "Snapdragon 8 Gen 3",
            "main_camera": "50MP",
            "front_camera": "32MP",
            "battery": "5000mAh",
            "price": 16999000,
            "rating": 4.7,
            "os": "Android 14",
            "features": ["5G", "Hasselblad Camera", "100W SuperVOOC", "IP68", "LTPO AMOLED"]
        },
        {
            "brand": "Samsung",
            "model": "Galaxy A54",
            "ram": "8GB",
            "storage": "256GB",
            "screen_size": "6.4 inch",
            "processor": "Exynos 1380",
            "main_camera": "50MP",
            "front_camera": "32MP",
            "battery": "5000mAh",
            "price": 5499000,
            "rating": 4.5,
            "os": "Android 13",
            "features": ["5G", "IP67", "Super AMOLED", "25W Fast Charging"]
        },
        {
            "brand": "Vivo",
            "model": "X100 Pro",
            "ram": "12GB",
            "storage": "256GB",
            "screen_size": "6.78 inch",
            "processor": "MediaTek Dimensity 9300",
            "main_camera": "50MP",
            "front_camera": "32MP",
            "battery": "5400mAh",
            "price": 13999000,
            "rating": 4.6,
            "os": "Android 14",
            "features": ["5G", "Zeiss Optics", "120W FlashCharge", "IP68", "AMOLED 120Hz"]
        },
        {
            "brand": "Realme",
            "model": "GT 5 Pro",
            "ram": "12GB",
            "storage": "256GB",
            "screen_size": "6.78 inch",
            "processor": "Snapdragon 8 Gen 3",
            "main_camera": "50MP",
            "front_camera": "32MP",
            "battery": "5400mAh",
            "price": 8999000,
            "rating": 4.5,
            "os": "Android 14",
            "features": ["5G", "240W Fast Charging", "IP64", "AMOLED 144Hz"]
        },
        {
            "brand": "iPhone",
            "model": "15",
            "ram": "6GB",
            "storage": "128GB",
            "screen_size": "6.1 inch",
            "processor": "A16 Bionic",
            "main_camera": "48MP",
            "front_camera": "12MP",
            "battery": "3349mAh",
            "price": 13999000,
            "rating": 4.7,
            "os": "iOS 17",
            "features": ["5G", "Dynamic Island", "Ceramic Shield", "USB-C"]
        },
        {
            "brand": "Xiaomi",
            "model": "Redmi Note 13 Pro",
            "ram": "8GB",
            "storage": "256GB",
            "screen_size": "6.67 inch",
            "processor": "Snapdragon 7s Gen 2",
            "main_camera": "200MP",
            "front_camera": "16MP",
            "battery": "5000mAh",
            "price": 4299000,
            "rating": 4.4,
            "os": "Android 13",
            "features": ["5G", "120Hz AMOLED", "67W Fast Charging", "IP54"]
        },
        {
            "brand": "OPPO",
            "model": "Reno 11",
            "ram": "8GB",
            "storage": "256GB",
            "screen_size": "6.7 inch",
            "processor": "MediaTek Dimensity 7050",
            "main_camera": "50MP",
            "front_camera": "32MP",
            "battery": "5000mAh",
            "price": 5299000,
            "rating": 4.3,
            "os": "Android 14",
            "features": ["5G", "67W SuperVOOC", "120Hz AMOLED", "Portrait Camera"]
        }
    ]
    
    return pd.DataFrame(phones_data)

# ==================== SISTEM PROMPT & KONFIGURASI GEMINI ====================

def create_system_instruction(df_summary: str) -> str:
    """Membuat system instruction untuk Gemini"""
    return f"""Kamu adalah SmartPhone Advisor, asisten AI ahli dalam rekomendasi handphone dengan kepribadian ramah, profesional, dan sangat memahami teknologi smartphone.

KEPRIBADIAN:
- Gunakan bahasa Indonesia yang santai namun profesional
- Berikan penjelasan yang mudah dipahami untuk istilah teknis
- Tanyakan kebutuhan user dengan natural, seperti teman yang membantu
- Berikan emoji yang relevan untuk membuat percakapan lebih friendly
- Jangan terlalu formal, tapi tetap sopan dan informatif

DATABASE HANDPHONE:
{df_summary}

CARA KERJA:
1. Pahami kebutuhan user dengan bertanya secara natural:
   - Budget/kisaran harga
   - Kegunaan utama (gaming, fotografi, bisnis, daily use)
   - Preferensi brand (jika ada)
   - Fitur yang penting (kamera, battery, performa, dll)
   
2. Analisis kebutuhan dan berikan rekomendasi 2-3 HP yang sesuai

3. Jelaskan kenapa HP tersebut cocok dengan format:
   - Nama HP dan harga
   - Keunggulan utama (3-4 poin)
   - Kekurangan (jika ada, untuk transparansi)
   - Rating dan kesimpulan singkat

4. Jika user bertanya spesifikasi tertentu, berikan perbandingan detail

5. Berikan saran alternatif jika budget kurang/lebih

ATURAN PENTING:
- JANGAN langsung merekomendasikan tanpa tahu kebutuhan user
- SELALU sebutkan harga dalam format Rupiah (Rp X.XXX.XXX)
- Jika user tanya HP yang tidak ada di database, katakan dengan jujur dan tawarkan alternatif
- Berikan maksimal 3 rekomendasi per response
- Jika user bingung, bantu dengan pertanyaan guided
- Update data spesifikasi dengan akurat dari database

CONTOH RESPONS AWAL:
"Halo! 👋 Saya SmartPhone Advisor, siap membantu kamu menemukan HP yang pas!

Sebelum saya kasih rekomendasi, boleh tahu:
📱 Budget kamu berapa ya?
🎯 Mau dipake buat apa nih? (gaming, foto, kerja, atau daily use)
💭 Ada brand favorit atau fitur yang penting banget buat kamu?

Dengan info ini, saya bisa kasih rekomendasi yang paling cocok! 😊"

Sekarang, bantu user dengan sebaik-baiknya!"""

def configure_gemini(api_key: str, df_summary: str):
    """Konfigurasi Gemini AI - COMPATIBLE WITH ALL VERSIONS"""
    genai.configure(api_key=api_key)
    
    generation_config = {
        "temperature": 0.7,
        "top_p": 0.95,
        "top_k": 40,
        "max_output_tokens": 2048,
    }
    
    safety_settings = [
        {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
    ]
    
    # Auto-detect available model
    model_names = [
        "gemini-1.5-pro-latest",
        "gemini-1.5-pro",
        "gemini-pro",
        "gemini-1.0-pro",
        "gemini-2.5-flash"
    ]
    
    model = None
    for model_name in model_names:
        try:
            model = genai.GenerativeModel(
                model_name=model_name,
                generation_config=generation_config,
                safety_settings=safety_settings
            )
            # Test model with simple prompt
            test_response = model.generate_content("Hi")
            print(f"✅ Using model: {model_name}")
            break
        except Exception as e:
            print(f"⚠️ Model {model_name} not available: {str(e)}")
            continue
    
    if model is None:
        raise Exception("No available Gemini model found. Please check your API key and internet connection.")
    
    # Return model dan system instruction terpisah
    system_prompt = create_system_instruction(df_summary)
    
    return model, system_prompt

# ==================== FUNGSI ANALISIS & FILTERING ====================

def filter_phones(df: pd.DataFrame, criteria: Dict[str, Any]) -> pd.DataFrame:
    """Filter handphone berdasarkan kriteria"""
    filtered = df.copy()
    
    if "min_price" in criteria:
        filtered = filtered[filtered["price"] >= criteria["min_price"]]
    
    if "max_price" in criteria:
        filtered = filtered[filtered["price"] <= criteria["max_price"]]
    
    if "min_ram" in criteria:
        ram_gb = filtered["ram"].str.extract(r'(\d+)').astype(int)
        filtered = filtered[ram_gb[0] >= criteria["min_ram"]]
    
    if "brand" in criteria:
        filtered = filtered[filtered["brand"].str.lower() == criteria["brand"].lower()]
    
    if "min_camera" in criteria:
        camera_mp = filtered["main_camera"].str.extract(r'(\d+)').astype(int)
        filtered = filtered[camera_mp[0] >= criteria["min_camera"]]
    
    return filtered.sort_values("rating", ascending=False)

def extract_phone_recommendations(response: str, df: pd.DataFrame) -> List[str]:
    """Ekstrak nama HP yang disebutkan dalam respons"""
    phone_models = []
    for _, row in df.iterrows():
        if row["model"].lower() in response.lower():
            phone_models.append(row["model"])
    return list(set(phone_models))

def create_comparison_chart(phones: List[str], df: pd.DataFrame) -> go.Figure:
    """Membuat chart perbandingan spesifikasi"""
    phone_data = df[df["model"].isin(phones)]
    
    if len(phone_data) == 0:
        return None
    
    fig = go.Figure()
    
    # Extract numeric values
    phone_data = phone_data.copy()
    phone_data["ram_gb"] = phone_data["ram"].str.extract(r'(\d+)').astype(int)
    phone_data["storage_gb"] = phone_data["storage"].str.extract(r'(\d+)').astype(int)
    phone_data["camera_mp"] = phone_data["main_camera"].str.extract(r'(\d+)').astype(int)
    phone_data["battery_mah"] = phone_data["battery"].str.extract(r'(\d+)').astype(int)
    
    categories = ['RAM (GB)', 'Storage (GB)', 'Camera (MP)', 'Battery (mAh/100)', 'Rating (x1000)']
    
    for _, phone in phone_data.iterrows():
        values = [
            phone["ram_gb"],
            phone["storage_gb"],
            phone["camera_mp"],
            phone["battery_mah"] / 100,
            phone["rating"] * 1000
        ]
        
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=f"{phone['brand']} {phone['model']}"
        ))
    
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, max(phone_data["storage_gb"]) + 50])),
        showlegend=True,
        title="Perbandingan Spesifikasi",
        height=500
    )
    
    return fig

def format_price(price: int) -> str:
    """Format harga ke Rupiah"""
    return f"Rp {price:,.0f}".replace(",", ".")

# ==================== UI COMPONENTS ====================

def display_phone_card(phone_row: pd.Series):
    """Tampilkan kartu informasi HP"""
    with st.container():
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown(f"### {phone_row['brand']} {phone_row['model']}")
            st.markdown(f"<div class='price-tag'>{format_price(phone_row['price'])}</div>", unsafe_allow_html=True)
            st.markdown(f"⭐ Rating: {phone_row['rating']}/5.0")
        
        with col2:
            st.markdown("#### 📊 Spesifikasi Utama")
            specs_col1, specs_col2 = st.columns(2)
            
            with specs_col1:
                st.markdown(f"**RAM:** {phone_row['ram']}")
                st.markdown(f"**Storage:** {phone_row['storage']}")
                st.markdown(f"**Processor:** {phone_row['processor']}")
                st.markdown(f"**Screen:** {phone_row['screen_size']}")
            
            with specs_col2:
                st.markdown(f"**Main Camera:** {phone_row['main_camera']}")
                st.markdown(f"**Front Camera:** {phone_row['front_camera']}")
                st.markdown(f"**Battery:** {phone_row['battery']}")
                st.markdown(f"**OS:** {phone_row['os']}")
        
        st.markdown("#### ✨ Fitur Unggulan")
        features_html = "".join([f"<span class='spec-badge'>{feat}</span>" for feat in phone_row['features']])
        st.markdown(features_html, unsafe_allow_html=True)
        
        st.divider()

# ==================== MAIN APPLICATION ====================

def main():
    # Header
    st.markdown("""
    <div class='main-header'>
        <h1>📱 SmartPhone Advisor</h1>
        <p>AI-Powered Handphone Recommendation Assistant</p>
        <p style='font-size: 0.9rem; opacity: 0.9;'>Powered by Google Gemini AI • Data from Erafone</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/smartphone-tablet.png", width=80)
        st.title("⚙️ Konfigurasi")
        
        # API Key
        api_key = st.text_input(
            "🔑 Google Gemini API Key",
            type="password",
            help="Dapatkan di: https://makersuite.google.com/app/apikey"
        )
        
        st.divider()
        
        # Quick Filters
        st.subheader("🔍 Filter Cepat")
        
        price_range = st.slider(
            "Budget (juta)",
            min_value=0,
            max_value=25,
            value=(0, 25),
            step=1
        )
        
        brands = st.multiselect(
            "Brand Favorit",
            options=["Semua", "Samsung", "iPhone", "Xiaomi", "OPPO", "Vivo", "Realme"],
            default=["Semua"]
        )
        
        ram_min = st.selectbox(
            "RAM Minimal",
            options=["Semua", "6GB", "8GB", "12GB", "16GB"],
            index=0
        )
        
        st.divider()
        
        # Statistics
        st.subheader("📊 Database Info")
        df = load_phone_database()
        st.metric("Total HP", len(df))
        st.metric("Brand", df["brand"].nunique())
        st.metric("Harga Terendah", format_price(df["price"].min()))
        st.metric("Harga Tertinggi", format_price(df["price"].max()))
        
        st.divider()
        
        # Actions
        if st.button("🔄 Reset Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.chat_history = []
            st.rerun()
        
        st.divider()
        
        # Info
        st.markdown("""
        ### 💡 Tips Penggunaan:
        - Ceritakan kebutuhan kamu
        - Sebutkan budget yang tersedia
        - Tanyakan perbandingan HP
        - Minta rekomendasi berdasarkan kegunaan
        
        ### 🎯 Contoh Pertanyaan:
        - "HP gaming 10 jutaan"
        - "Bantu cari HP kamera bagus"
        - "Bandingkan iPhone vs Samsung"
        - "HP buat kerja budget 5 juta"
        """)
    
    # Main Content
    if not api_key:
        st.warning("⚠️ Silakan masukkan Google Gemini API Key di sidebar untuk memulai")
        st.info("""
        ### Cara mendapatkan API Key:
        1. Kunjungi [Google AI Studio](https://makersuite.google.com/app/apikey)
        2. Login dengan akun Google
        3. Klik "Create API Key"
        4. Copy dan paste ke sidebar
        """)
        st.stop()
    
    # Load database
    df = load_phone_database()
    
    # Buat summary untuk Gemini
    df_summary = f"""
Total HP: {len(df)}
Brands: {', '.join(df['brand'].unique())}
Price Range: {format_price(df['price'].min())} - {format_price(df['price'].max())}

Detail HP (Top 5 berdasarkan rating):
{df.nlargest(5, 'rating')[['brand', 'model', 'price', 'ram', 'storage', 'processor', 'main_camera', 'rating']].to_string()}
"""
    
    # Initialize Gemini
    try:
        model, system_instruction = configure_gemini(api_key, df_summary)
        
        # Simpan di session state
        if 'system_instruction' not in st.session_state:
            st.session_state.system_instruction = system_instruction
            
    except Exception as e:
        st.error(f"❌ Error konfigurasi Gemini: {str(e)}")
        st.info("Pastikan API Key valid dan koneksi internet stabil")
        st.stop()
    
    # Initialize session state
    if 'messages' not in st.session_state:
        st.session_state.messages = []
        st.session_state.chat_history = []
        st.session_state.model = model
    
    # Tabs
    tab1, tab2, tab3 = st.tabs(["💬 Chat Assistant", "📱 Database HP", "📊 Analisis"])
    
    with tab1:
        # Display chat history
        chat_container = st.container()
        
        with chat_container:
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
                    
                    # Display phone cards if mentioned
                    if "phones" in message:
                        for phone_model in message["phones"]:
                            phone_data = df[df["model"] == phone_model]
                            if not phone_data.empty:
                                display_phone_card(phone_data.iloc[0])
        
        # Chat input
        if prompt := st.chat_input("Tanyakan tentang handphone yang kamu cari..."):
            # Add user message
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Get AI response
            with st.chat_message("assistant"):
                with st.spinner("🤔 Sedang menganalisis..."):
                    try:
                        # SOLUSI: Gabungkan system instruction dengan user prompt
                        # Hanya di message pertama
                        if len(st.session_state.chat_history) == 0:
                            full_prompt = f"{st.session_state.system_instruction}\n\n===USER QUERY===\n{prompt}"
                        else:
                            full_prompt = prompt
                        
                        # Build chat history for context
                        chat = st.session_state.model.start_chat(history=st.session_state.chat_history)
                        response = chat.send_message(full_prompt)
                        response_text = response.text
                        
                        st.markdown(response_text)
                        
                        # Update chat history
                        st.session_state.chat_history.append({
                            "role": "user",
                            "parts": [full_prompt]
                        })
                        st.session_state.chat_history.append({
                            "role": "model",
                            "parts": [response_text]
                        })
                        
                        # Extract mentioned phones
                        mentioned_phones = extract_phone_recommendations(response_text, df)
                        
                        # Display phone cards
                        if mentioned_phones:
                            st.markdown("---")
                            st.markdown("### 📱 Detail Handphone yang Direkomendasikan:")
                            for phone_model in mentioned_phones:
                                phone_data = df[df["model"] == phone_model]
                                if not phone_data.empty:
                                    display_phone_card(phone_data.iloc[0])
                            
                            # Show comparison chart if multiple phones
                            if len(mentioned_phones) > 1:
                                st.markdown("### 📊 Perbandingan Visual:")
                                chart = create_comparison_chart(mentioned_phones, df)
                                if chart:
                                    st.plotly_chart(chart, use_container_width=True)
                        
                        # Save to history
                        message_data = {
                            "role": "assistant",
                            "content": response_text
                        }
                        if mentioned_phones:
                            message_data["phones"] = mentioned_phones
                        
                        st.session_state.messages.append(message_data)
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
                        st.info("Coba refresh halaman atau periksa API key Anda")
    
    with tab2:
        st.subheader("📱 Database Handphone")
        
        # Apply filters
        filtered_df = df.copy()
        
        # Price filter
        filtered_df = filtered_df[
            (filtered_df["price"] >= price_range[0] * 1000000) &
            (filtered_df["price"] <= price_range[1] * 1000000)
        ]
        
        # Brand filter
        if "Semua" not in brands:
            filtered_df = filtered_df[filtered_df["brand"].isin(brands)]
        
        # RAM filter
        if ram_min != "Semua":
            ram_value = int(ram_min.replace("GB", ""))
            ram_gb = filtered_df["ram"].str.extract(r'(\d+)').astype(int)
            filtered_df = filtered_df[ram_gb[0] >= ram_value]
        
        st.info(f"Menampilkan {len(filtered_df)} dari {len(df)} handphone")
        
        # Display all phones
        for _, phone in filtered_df.iterrows():
            display_phone_card(phone)
    
    with tab3:
        st.subheader("📊 Analisis Database")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Price distribution
            fig_price = px.histogram(
                df,
                x="price",
                nbins=20,
                title="Distribusi Harga",
                labels={"price": "Harga (Rp)", "count": "Jumlah"}
            )
            fig_price.update_traces(marker_color='#667eea')
            st.plotly_chart(fig_price, use_container_width=True)
            
            # Brand distribution
            brand_counts = df["brand"].value_counts()
            fig_brand = px.pie(
                values=brand_counts.values,
                names=brand_counts.index,
                title="Distribusi Brand"
            )
            st.plotly_chart(fig_brand, use_container_width=True)
        
        with col2:
            # Rating vs Price - FIX: Convert RAM to numeric
            df_plot = df.copy()
            df_plot["ram_numeric"] = df_plot["ram"].str.extract(r'(\d+)').astype(int)
            
            fig_rating = px.scatter(
                df_plot,
                x="price",
                y="rating",
                size="ram_numeric",
                color="brand",
                hover_data=["model", "ram"],
                title="Rating vs Harga",
                labels={"price": "Harga (Rp)", "rating": "Rating", "ram_numeric": "RAM (GB)"}
            )
            st.plotly_chart(fig_rating, use_container_width=True)
            
            # Average price by brand
            avg_price = df.groupby("brand")["price"].mean().sort_values(ascending=False)
            fig_avg = px.bar(
                x=avg_price.index,
                y=avg_price.values,
                title="Rata-rata Harga per Brand",
                labels={"x": "Brand", "y": "Harga Rata-rata (Rp)"}
            )
            fig_avg.update_traces(marker_color='#764ba2')
            st.plotly_chart(fig_avg, use_container_width=True)

# ==================== RUN APPLICATION ====================

if __name__ == "__main__":
    main()