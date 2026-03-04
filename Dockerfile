# Imagem base oficial do Python
FROM python:3.12-slim

# Diretório dentro do container
WORKDIR /app

# Copia requirements primeiro (melhor cache)
COPY requirements.txt .

# Instala dependências
RUN pip install --no-cache-dir -r requirements.txt


# Copia o restante da aplicação
COPY . .

# Expõe a porta da aplicação
EXPOSE 5000

# Comando para iniciar a aplicação
CMD ["python", "run.py"]