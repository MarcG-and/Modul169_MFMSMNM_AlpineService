
# ==================================================
# AlpineService Portal
# Modul 169 - LB3
# Temporäre Test-API (Mock API)
# Verantwortlich: Francesco Messina
#
# Zweck:
# Unabhängiger Funktionstest von Frontend und NGINX.
# Diese API wird später durch die echte Flask-API ersetzt.
# ==================================================


# ==================================================
# 1. Benötigte Python-Module importieren
# ==================================================

# HTTPServer stellt einen einfachen HTTP-Server bereit.
from http.server import HTTPServer, BaseHTTPRequestHandler

# JSON wird für den Datenaustausch mit dem Frontend benötigt.
import json

# Datum und Uhrzeit für den Erstellungszeitpunkt.
from datetime import datetime, timezone

# Ermöglicht das Auslesen des HTTP-Anfragepfades.
from urllib.parse import urlsplit


# ==================================================
# 2. Temporärer Datenspeicher
# ==================================================

# Tickets werden ausschliesslich im Arbeitsspeicher gehalten.
# Es besteht keine Verbindung zu einer Datenbank.
tickets = []

# Maximale Grösse einer HTTP-Anfrage: 16 KiB.
MAX_BODY_SIZE = 16 * 1024


# ==================================================
# 3. HTTP-Anfragen verarbeiten
# ==================================================

class TicketHandler(BaseHTTPRequestHandler):

    # Hilfsfunktion für einheitliche JSON-Antworten.
    # HTTP-Statuscode und Content-Type werden gesetzt.
    def send_json(self, status_code, data):

        response = json.dumps(
            data,
            ensure_ascii=False
        ).encode("utf-8")

        self.send_response(status_code)

        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(response))
        )

        self.end_headers()

        # JSON-Antwort an den Client senden.
        self.wfile.write(response)


    # ==============================================
    # 4. HTTP GET - Daten abrufen
    # ==============================================

    def do_GET(self):

        path = urlsplit(self.path).path

        # Alle vorhandenen Tickets zurückgeben.
        if path == "/api/tickets":

            self.send_json(200, tickets)

        # Healthcheck der temporären Test-API.
        elif path == "/api/health":

            self.send_json(200, {"status": "ok"})

        # Unbekannter Endpoint.
        else:

            self.send_json(404, {"error": "not_found"})


    # ==============================================
    # 5. HTTP POST - Ticket erstellen
    # ==============================================

    def do_POST(self):

        path = urlsplit(self.path).path

        # POST ist nur für /api/tickets vorgesehen.
        if path != "/api/tickets":

            if path == "/api/health":
                self.send_json(
                    405,
                    {"error": "method_not_allowed"}
                )
            else:
                self.send_json(
                    404,
                    {"error": "not_found"}
                )

            return

        # Grösse des HTTP-Request-Bodys überprüfen.
        try:
            content_length = int(
                self.headers.get("Content-Length", "0")
            )
        except ValueError:
            self.send_json(400, {"error": "invalid_input"})
            return

        if content_length > MAX_BODY_SIZE:

            self.send_json(
                413,
                {"error": "payload_too_large"}
            )

            return

        if content_length <= 0:

            self.send_json(400, {"error": "invalid_input"})
            return


        # ==========================================
        # 6. JSON-Daten empfangen und überprüfen
        # ==========================================

        try:

            # Request-Body lesen und JSON interpretieren.
            body = self.rfile.read(content_length)
            data = json.loads(body.decode("utf-8"))

        except (ValueError, UnicodeError):

            # Ungültiges JSON zurückweisen.
            self.send_json(400, {"error": "invalid_input"})
            return

        # Die Anfrage muss ein JSON-Objekt enthalten.
        if not isinstance(data, dict):

            self.send_json(400, {"error": "invalid_input"})
            return

        # Nur die vereinbarten Felder akzeptieren.
        if set(data.keys()) != {"title", "description"}:

            self.send_json(400, {"error": "invalid_input"})
            return

        # Titel und Beschreibung müssen Strings sein.
        if (
            not isinstance(data["title"], str)
            or not isinstance(data["description"], str)
        ):

            self.send_json(400, {"error": "invalid_input"})
            return

        # Führende und nachfolgende Leerzeichen entfernen.
        title = data["title"].strip()
        description = data["description"].strip()

        # Maximale und minimale Zeichenlänge überprüfen.
        if not (
            1 <= len(title) <= 150
            and 1 <= len(description) <= 2000
        ):

            self.send_json(400, {"error": "invalid_input"})
            return


        # ==========================================
        # 7. Neues Ticket erstellen
        # ==========================================

        # Ticket gemäss dem vereinbarten API-Vertrag erstellen.
        # ID, Status und Zeitstempel werden automatisch erzeugt.
        ticket = {
            "id": len(tickets) + 1,
            "title": title,
            "description": description,
            "status": "open",
            "created_at": datetime.now(
                timezone.utc
            ).strftime("%Y-%m-%dT%H:%M:%SZ")
        }

        # Ticket im temporären Arbeitsspeicher speichern.
        tickets.append(ticket)

        # HTTP 201: Ticket erfolgreich erstellt.
        self.send_json(201, ticket)


    # ==============================================
    # 8. Nicht erlaubte HTTP-Methoden
    # ==============================================

    # Tickets dürfen weder verändert noch gelöscht werden.
    def do_PUT(self):
        self.send_json(405, {"error": "method_not_allowed"})

    def do_PATCH(self):
        self.send_json(405, {"error": "method_not_allowed"})

    def do_DELETE(self):
        self.send_json(405, {"error": "method_not_allowed"})


# ==================================================
# 9. HTTP-Server starten
# ==================================================

if __name__ == "__main__":

    # Der Server lauscht innerhalb des Containers
    # auf allen Netzwerkschnittstellen und Port 5000.
    server = HTTPServer(
        ("0.0.0.0", 5000),
        TicketHandler
    )

    print(
        "AlpineService Mock API gestartet auf Port 5000",
        flush=True
    )

    # Server dauerhaft ausführen.
    server.serve_forever()
