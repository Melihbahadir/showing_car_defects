# 🚗 Araç Kusur Tespiti Yapay Zekası (showing_car_defects)

Bu proje, araç fotoğraflarını analiz ederek kaporta üzerindeki çizik, göçük, pas veya kırık gibi kusurları otomatik olarak tespit eden bir **Derin Öğrenme / Görüntü İşleme** uygulamasıdır. 

Amacımız, araç ekspertiz süreçlerini, sigorta hasar tespitlerini ve araç kiralama kontrollerini yapay zeka desteğiyle hızlandırmak ve insan hatasını en aza indirmektir.

---

## 📂 Proje Dosya Yapısı

* **`app.py`**: Modelimizi çalıştıran ve kullanıcı arayüzünü / API'yi başlatan ana uygulama dosyası.
* **`best.pt`**: Önceden eğitilmiş yapay zeka modelimizin ağırlık (weights) dosyası. Doğrudan kullanıma hazırdır.
* **`arac_hasar_tespiti_model_incelemesi.docx`**: Modelin mimarisi, veri seti dağılımı, eğitim parametreleri ve test sonuçlarını (metrikleri) içeren kapsamlı inceleme ve dokümantasyon raporu.
* **`README.md`**: Projenin genel tanıtım dosyası.

---

## ✨ Özellikler

* **Otomatik Hasar Tespiti:** Araç üzerindeki farklı tipteki kusurları hızlıca algılama.
* **Kullanıma Hazır Model:** Depo içerisinde yer alan `best.pt` dosyası ile anında çıkarım (inference) yapabilme yeteneği.
* **Kapsamlı Dokümantasyon:** Proje detayları ve model analizleri için hazırlanan `.docx` raporu.

---

## 🚀 Kurulum ve Kullanım

Projeyi kendi bilgisayarında çalıştırmak için aşağıdaki adımları izleyebilirsin.

**1. Depoyu Klonlayın:**
```bash
git clone [https://github.com/Melihbahadir/showing_car_defects.git](https://github.com/Melihbahadir/showing_car_defects.git)
cd showing_car_defects
