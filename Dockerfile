FROM python:3.11-slim
WORKDIR /app
RUN apt-get update && apt-get install -y \
    default-mysql-client \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV ENV=docker_settings
EXPOSE 8000
CMD ["python", "web_app.py"]