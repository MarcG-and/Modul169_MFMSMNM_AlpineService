# ==================================================
# AlpineService Portal
# Modul 169 - LB3
# Ticket-API (Flask + Gunicorn + PostgreSQL)
# Verantwortlich: Martin Reisbacher
#
# Endpunkte gemaess API-Vertrag (Konzept Kap. 5):
#   GET  /api/tickets  -> 200, alle Tickets nach id aufsteigend
#   POST /api/tickets  -> 201, gespeichertes Ticket
#   GET  /api/health   -> 200 {"status":"ok"} (SELECT 1 via alpineuser)
# ==================================================

import json
import logging
import os
from datetime import timezone

import psycopg
from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException, RequestEntityTooLarge


# ==================================================
# 1. Konfiguration
# ==================================================

# Request-Limit laut Vertrag: 16 KiB.
MAX_BODY_SIZE = 16 * 1024

TITLE_MAX = 150
DESCRIPTION_MAX = 2000

# Verbindungsdaten nur aus Umgebungsvariablen (Werte siehe Konzept Kap. 6).
DB_HOST = os.environ.get("DB_HOST", "db")
DB_PORT = int(os.environ.get("DB_PORT", "5432"))
DB_NAME = os.environ.get("DB_NAME", "alpineservice")
DB_USER = os.environ.get("DB_USER", "alpineuser")
DB_PASSWORD_FILE = os.environ.get(
    "DB_PASSWORD_FILE", "/run/secrets/db_app_password"
)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_BODY_SIZE

# Umlaute unveraendert ausgeben, Feldreihenfolge wie im Vertrag.
app.json.ensure_ascii = False
app.json.sort_keys = False

# Logs gehen ueber Gunicorn auf stderr (docker logs).
gunicorn_logger = logging.getLogger("gunicorn.error")
if gunicorn_logger.handlers:
    app.logger.handlers = gunicorn_logger.handlers
    app.logger.setLevel(gunicorn_logger.level)


# ==================================================
# 2. Einheitliche Fehlerantworten
# ==================================================

class DatabaseUnavailable(Exception):
    """DB nicht erreichbar oder Secret nicht lesbar -> 503."""


def error(status, code):
    return jsonify({"error": code}), status


@app.errorhandler(400)
def handle_400(_e):
    return error(400, "invalid_input")


@app.errorhandler(404)
def handle_404(_e):
    return error(404, "not_found")


@app.errorhandler(405)
def handle_405(e):
    # Allow-Header von Flask beibehalten.
    response, status = error(405, "method_not_allowed")
    response.headers["Allow"] = ", ".join(e.valid_methods or [])
    return response, status


@app.errorhandler(RequestEntityTooLarge)
def handle_413(_e):
    return error(413, "payload_too_large")


@app.errorhandler(DatabaseUnavailable)
def handle_db_unavailable(_e):
    return error(503, "database_unavailable")


@app.errorhandler(Exception)
def handle_unexpected(e):
    # Andere HTTP-Fehler (z. B. 415) neutral als invalid_input/not_found
    # behandeln; alles andere ist ein interner Fehler ohne Details.
    if isinstance(e, HTTPException):
        if 400 <= (e.code or 500) < 500:
            return error(e.code, "invalid_input")
    app.logger.exception("Unerwarteter Fehler")
    return error(500, "internal_error")


# ==================================================
# 3. Datenbankzugriff
# ==================================================

def read_password():
    # Secret bei jeder Verbindung lesen, niemals loggen.
    try:
        with open(DB_PASSWORD_FILE, encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError as e:
        app.logger.error("DB-Secret nicht lesbar: %s", type(e).__name__)
        raise DatabaseUnavailable() from None


def connect():
    try:
        return psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=read_password(),
            connect_timeout=3,
            application_name="alpineservice-api",
        )
    except psycopg.OperationalError as e:
        app.logger.error("DB-Verbindung fehlgeschlagen: %s", e)
        raise DatabaseUnavailable() from None


def run_query(sql, params=None, fetch="all"):
    """Fuehrt eine parametrisierte Abfrage in einer Transaktion aus.

    commit bei Erfolg, rollback bei Fehler, Verbindung wird immer
    geschlossen.
    """
    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            result = cur.fetchone() if fetch == "one" else cur.fetchall()
        conn.commit()
        return result
    except psycopg.OperationalError as e:
        conn.rollback()
        app.logger.error("DB-Fehler: %s", e)
        raise DatabaseUnavailable() from None
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def to_ticket(row):
    ticket_id, title, description, status, created_at = row
    return {
        "id": ticket_id,
        "title": title,
        "description": description,
        "status": status,
        # UTC, ISO 8601 mit Sekunden und Z, z. B. 2026-12-05T12:00:00Z
        "created_at": created_at.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


# ==================================================
# 4. Eingabevalidierung
# ==================================================

def parse_ticket_input():
    """Gibt (title, description) zurueck oder None bei ungueltiger Eingabe."""
    body = request.get_data(cache=False)  # loest bei >16 KiB 413 aus
    try:
        data = json.loads(body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return None

    # Nur ein Objekt mit genau title und description.
    if not isinstance(data, dict) or set(data) != {"title", "description"}:
        return None

    title = data["title"]
    description = data["description"]
    if not isinstance(title, str) or not isinstance(description, str):
        return None

    # Vor Speicherung trimmen.
    title = title.strip()
    description = description.strip()

    # PostgreSQL akzeptiert kein NUL-Zeichen in Text.
    if "\x00" in title or "\x00" in description:
        return None

    if not (1 <= len(title) <= TITLE_MAX):
        return None
    if not (1 <= len(description) <= DESCRIPTION_MAX):
        return None

    return title, description


# ==================================================
# 5. Endpunkte
# ==================================================

SELECT_COLUMNS = "id, title, description, status, created_at"


@app.get("/api/tickets")
def list_tickets():
    rows = run_query(
        f"SELECT {SELECT_COLUMNS} FROM public.tickets ORDER BY id ASC"
    )
    return jsonify([to_ticket(r) for r in rows]), 200


@app.post("/api/tickets")
def create_ticket():
    parsed = parse_ticket_input()
    if parsed is None:
        return error(400, "invalid_input")

    title, description = parsed
    # Nur title/description uebergeben; id, status, created_at erzeugt die DB.
    row = run_query(
        "INSERT INTO public.tickets (title, description) "
        f"VALUES (%s, %s) RETURNING {SELECT_COLUMNS}",
        (title, description),
        fetch="one",
    )
    return jsonify(to_ticket(row)), 201


@app.get("/api/health")
def health():
    run_query("SELECT 1", fetch="one")
    return jsonify({"status": "ok"}), 200
