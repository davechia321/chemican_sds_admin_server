FROM python:3.9

RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get install -y poppler-utils \
    tesseract-ocr \
    libtesseract-dev \
    libgl1-mesa-dev

COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install -r requirements.txt && \
    rm requirements.txt

RUN rm -rf /app && \
    mkdir -p /app/data/

EXPOSE 8000

WORKDIR /app
COPY . /app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]