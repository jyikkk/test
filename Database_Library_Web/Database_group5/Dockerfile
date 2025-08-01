FROM python:3.10-slim

WORKDIR /app

# Add system dependencies for cryptography
RUN apt-get update && apt-get install -y libssl-dev gcc

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
ENV FLASK_ENV=production

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:create_app()"]

