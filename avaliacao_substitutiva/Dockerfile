# Imagem base oficial do Python 3.12 enxuta
FROM python:3.12-slim

# Define o diretorio de trabalho dentro do container
WORKDIR /app

# Copia e instala as dependencias do projeto
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante dos arquivos do projeto para /app
COPY . .
