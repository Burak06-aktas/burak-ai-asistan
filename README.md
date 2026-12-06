# Burak AI Asistan

Türk Hava Kurumu Üniversitesi YZO205 Operasyonel Yapay Zekâ dersi dönem projesi kapsamında geliştirilen Türkçe yapay zekâ sohbet asistanı.

## Proje Özellikleri

- Python 3.11
- Streamlit tabanlı sohbet arayüzü
- Qwen2.5-3B-Instruct dil modeli
- GGUF Q4_K_M kuantizasyonu
- llama.cpp ve llama-cpp-python ile CPU üzerinde çıkarım
- Docker ile konteynerleştirme
- AWS EC2 üzerinde canlı dağıtım
- Apache reverse proxy

## Kullanılan Teknolojiler

| Teknoloji | Kullanım |
|---|---|
| Python 3.11 | Uygulama dili |
| Streamlit | Kullanıcı arayüzü |
| Qwen2.5-3B-Instruct | Dil modeli |
| GGUF Q4_K_M | Model biçimi ve kuantizasyon |
| llama-cpp-python | Model çıkarımı |
| Docker | Konteynerleştirme |
| AWS EC2 | Sunucu altyapısı |
| Apache | Reverse proxy |

## Yerel Kurulum

Python 3.11 ve Docker Desktop kurulu olmalıdır.

Bağımlılıkları kurmak için:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Uygulamayı Çalıştırma

Proje kök dizininde:

```powershell
streamlit run src/yzo205_chat/app.py
```

Model dosyası `models/` klasöründe bulunmalıdır.

## Docker ile Çalıştırma

Docker imajını oluşturmak için:

```powershell
docker build -t burakaktas06/yzo205-llm-chat:2.2 .
```

Uygulamayı başlatmak için:

```powershell
docker run -d --name burak-ai-asistan -p 8501:8501 burakaktas06/yzo205-llm-chat:2.2
```

Uygulama varsayılan olarak `http://localhost:8501` adresinde çalışır.

## Testler

```powershell
python -m pytest
```

## Canlı Dağıtım

Projenin 2.2 sürümü Docker Hub üzerinden AWS EC2 sunucusuna dağıtılmıştır.

Canlı uygulama:

http://13.61.164.190

Docker Hub imajı:

`burakaktas06/yzo205-llm-chat:2.2`

## Proje Yapısı

```text
YZO205-LLM-Deployment/
├── src/
│   └── yzo205_chat/
│       ├── __init__.py
│       ├── app.py
│       └── model.py
├── tests/
├── models/                 # GitHub dışında tutulur
├── Dockerfile
├── .dockerignore
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Güvenlik ve Dosya Yönetimi

Büyük GGUF model dosyaları, sanal ortamlar, önbellekler, geçici dosyalar ve gizli bilgiler GitHub deposuna eklenmez.

Model dosyası Docker imajına dahil edilir.

## Sürüm

**Burak AI Asistan 2.2**