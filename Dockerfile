FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
COPY templates ./templates
COPY static ./static

EXPOSE 5000
# Intentionally runs as root for Checkov training: add a non-root USER in production.
CMD ["python", "app.py"]
