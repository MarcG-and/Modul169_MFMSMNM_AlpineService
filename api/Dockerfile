# ==================================================
# AlpineService Portal - API-Image
# Verantwortlich: Martin Reisbacher
# Flask-Anwendung, betrieben mit Gunicorn (kein Debugmodus)
# ==================================================

FROM python:3.12-slim-bookworm

# Keine .pyc-Dateien schreiben, Logs ungepuffert auf stdout/stderr.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Abhängigkeiten zuerst kopieren, damit der Layer-Cache greift.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Nicht-root-Benutzer gemäss Konzept.
USER 10001:10001

# Nur Dokumentation: API lauscht intern auf 5000, kein Host-Port.
EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "1", "--threads", "2", "--timeout", "15", "app:app"]
