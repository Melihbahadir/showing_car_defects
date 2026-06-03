import os
import streamlit as st
from ultralytics import YOLO
import cv2
import numpy as np
from PIL import Image

# 1. SAYFA AYARLARI
st.set_page_config(page_title="Araç Hasar Tespiti", page_icon="🚗", layout="centered")

st.title("🚗 Yapay Zeka Destekli Araç Hasar Tespiti")
st.markdown("Online Sanayi platformu için geliştirilen ön prototiptir. Hasarlı aracın fotoğrafını yükleyin veya kameranızı açarak yapay zekanın anlık analiz etmesini sağlayın.")

# 2. MODEL YÜKLEME
@st.cache_resource
def load_model():
    # app.py dosyasının bulunduğu tam klasör yolunu bul
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # best.pt'nin bu klasörün içinde olduğunu varsay
    model_path = os.path.join(current_dir, 'best.pt')
    
    # Modeli yükle
    return YOLO(model_path)

# Modeli belleğe alıyoruz
try:
    model = load_model()
except Exception as e:
    st.error(f"❌ Model yüklenirken bir hata oluştu! 'best.pt' dosyasının 'app.py' ile aynı klasörde olduğundan emin ol. Detay: {e}")
    st.stop()

# --- SEÇENEKLER ---
option = st.radio("Lütfen bir analiz yöntemi seçin:", ("Fotoğraf Yükle", "Canlı Kamera (Sürekli Kontrol)"))

st.divider()

# --- YÖNTEM 1: FOTOĞRAF YÜKLEME (ESKİ SİSTEM) ---
if option == "Fotoğraf Yükle":
    uploaded_file = st.file_uploader("Lütfen hasarlı araç fotoğrafını yükleyin...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Yüklenen Fotoğraf", use_column_width=True)

        if st.button("🔍 Hasarı Analiz Et", use_container_width=True):
            with st.spinner("Yapay zeka kaportayı inceliyor... ⏳"):
                img_array = np.array(image)
                
                if img_array.shape[-1] == 4: 
                    img_array = cv2.cvtColor(img_array, cv2.COLOR_RGBA2RGB)
                elif len(img_array.shape) == 2: 
                    img_array = cv2.cvtColor(img_array, cv2.COLOR_GRAY2RGB)

                results = model.predict(source=img_array, conf=0.30)
                res_image = results[0].plot()
                res_image_rgb = cv2.cvtColor(res_image, cv2.COLOR_BGR2RGB)
                
                st.success("✅ Analiz Tamamlandı!")
                st.image(res_image_rgb, caption="Yapay Zeka Tespit Sonucu", use_column_width=True)

# --- YÖNTEM 2: CANLI KAMERA (YENİ SİSTEM) ---
elif option == "Canlı Kamera":
    st.write("Kameranıza hasarlı bir araç fotoğrafı gösterin. Yapay zeka sürekli olarak tarama yapacaktır.")
    
    # Kamerayı açıp kapatmak için bir tik kutusu
    run_camera = st.checkbox("📷 Kamerayı Aç")
    
    # Kameradan gelen görüntülerin gösterileceği boş alan
    FRAME_WINDOW = st.image([])

    if run_camera:
        # Kamerayı başlat (0 genelde varsayılan bilgisayar kamerasıdır)
        camera = cv2.VideoCapture(0)
        
        while run_camera:
            success, frame = camera.read()
            if not success:
                st.error("❌ Kamera okunamadı! Lütfen izinleri kontrol edin.")
                break
            
            # YOLO modeline anlık tahmin yaptır (stream=True performansı artırır)
            results = model.predict(source=frame, conf=0.30, show=False)
            
            # Üzerine kutu çizilmiş görseli al
            res_image = results[0].plot()
            
            # OpenCV (BGR) formatından Streamlit (RGB) formatına çevir
            res_image_rgb = cv2.cvtColor(res_image, cv2.COLOR_BGR2RGB)
            
            # Görüntüyü Streamlit ekranında sürekli güncelle
            FRAME_WINDOW.image(res_image_rgb)
            
        # Checkbox kapatıldığında kamerayı serbest bırak
        camera.release()
    else:
        st.info("Kamera şu an kapalı. Başlamak için yukarıdaki kutuyu işaretleyin.")