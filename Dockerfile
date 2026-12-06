
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONPATH=/app/src \
    CMAKE_ARGS="-DGGML_BLAS=ON -DGGML_BLAS_VENDOR=OpenBLAS" \
    CMAKE_BUILD_PARALLEL_LEVEL=2

WORKDIR /app

# llama-cpp-python için Linux derleme araçları
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    pkg-config \
    libopenblas-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./requirements.txt

# Python paketlerini kur
RUN python -m pip install --upgrade pip \
    && python -m pip install -r requirements.txt

# 3B GGUF modelini imajın içine ekle
COPY models/ ./models/

# Uygulama kaynak kodları
COPY src/ ./src/

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=5s --start-period=60s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8501/_stcore/health', timeout=3)" || exit 1

CMD ["streamlit", "run", "src/yzo205_chat/app.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true", "--browser.gatherUsageStats=false"]
