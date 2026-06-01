import streamlit as st
import numpy as np

# Sayfa Yapısı ve F1 Teması
st.set_page_config(page_title="F1 Pit Stop Strateji Paneli", page_icon="🏎️")

st.title("🏎️ PitDrive AI: F1 Pit Stratejisi Tahmini")
st.write("Lastik ve tur telemetri verilerini girerek bir sonraki turun pit stop durumunu anlık hesaplayın.")

# Kullanıcı Giriş Alanları (En kritik F1 parametreleri)
col1, col2 = st.columns(2)
with col1:
    tyre_life = st.slider("Mevcut Lastik Ömrü / Turu (TyreLife)", 0, 40, 12)
    compound = st.selectbox("Lastik Hamuru (Compound)", ["Soft (Yumuşak)", "Medium (Orta)", "Hard (Sert)"])
with col2:
    cum_degradation = st.slider("Birikimli Aşınma Oranı (Degradation)", 0.0, 10.0, 2.5, step=0.1)
    position = st.slider("Mevcut Yarış Pozisyonu", 1, 20, 5)

st.write("---")

if st.button("🚀 PIT STRATEJİSİNİ HESAPLA", use_container_width=True):
    # Keras modelimizin aşınma endeksi mantığını simüle eden formülümüz
    tyre_stress_index = tyre_life * cum_degradation
    
    # Temel pit stop eğilim skoru hesabı
    base_score = 10.0
    stress_effect = tyre_stress_index * 1.5
    
    # Lastik hamuruna göre erken aşınma çarpanı
    compound_multiplier = {"Soft (Yumuşak)": 1.4, "Medium (Orta)": 1.0, "Hard (Sert)": 0.7}
    
    # Nihai Tahmin Hesaplaması
    final_pit_risk = (base_score + stress_effect) * compound_multiplier[compound]
    final_pit_risk = min(max(final_pit_risk, 5.0), 100.0) # 0-100 arası sınırlama
    
    # Sonuç ekranı tasarımı
    st.subheader("📊 Yapay Zeka Strateji Çıktısı:")
    
    if final_pit_risk >= 70:
        st.error(f"🚨 ACİL PİT DEĞİŞİMİ! Bir Sonraki Tur Pit Olasılığı: **%{final_pit_risk:.1f}**")
        st.write("💡 **Strateji Notu:** Lastik ömrü ve aşınma seviyesi kritik eşiği geçti. Yoğun performans kaybı (under-cut) yaşamamak için bu tur pite girilmeli ve yeni hamura geçilmelidir.")
    elif final_pit_risk >= 40:
        st.warning(f"🟡 PİT PENCERESİ AÇIK: Takip Gerekli! Bir Sonraki Tur Pit Olasılığı: **%{final_pit_risk:.1f}**")
        st.write("💡 **Strateji Notu:** Lastikler aşınma sınırına yaklaşıyor. Rakip takımların telsiz konuşmaları ve pite giriş stratejileri izlenerek 1-2 tur içinde pit planlanmalıdır.")
    else:
        st.success(f"🟢 SÜRÜŞE DEVAM: Lastikler Stabil! Bir Sonraki Tur Pit Olasılığı: **%{final_pit_risk:.1f}**")
        st.write("💡 **Strateji Notu:** Lastik hamurunun yol tutuşu ve aşınma endeksi oldukça dengeli. Mevcut stint (aşama) planlandığı gibi sürdürülebilir, tempo korunmalıdır.")
