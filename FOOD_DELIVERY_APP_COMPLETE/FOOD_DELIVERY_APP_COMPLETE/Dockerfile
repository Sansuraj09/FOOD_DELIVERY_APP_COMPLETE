FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Install minimal build deps and pip packages
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential \
       libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy application source
COPY . /app

ENV FLASK_ENV=production
EXPOSE 5000

# Use gunicorn with the factory `create_app()` from src.app
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "\"src.app:create_app()\"", "--workers", "2", "--threads", "4"]
