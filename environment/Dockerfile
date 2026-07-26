FROM python:3.11-slim

RUN apt-get update && apt-get install -y redis-server curl && rm -rf /var/lib/apt-get/lists/*

WORKDIR /app

COPY app/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY app/ /app/

EXPOSE 8000