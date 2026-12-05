# AlpineService Portal

Modul 169 – Services mit Containern bereitstellen

## 1. Projektbeschreibung

Das AlpineService Portal ist ein lokales IT-Ticketportal für ein KMU.
Mitarbeitende melden Störungen mit Titel und Beschreibung. Das Portal
speichert die Tickets dauerhaft in PostgreSQL und zeigt sie in einer Liste an.
Neue Tickets erhalten automatisch den Status `open`.

Das Gruppenprojekt demonstriert den Einsatz von Containern, getrennten
Netzwerken, persistenten Daten, Sicherheitsmassnahmen sowie die Bereitstellung
und den Betrieb. Anmeldung, Bearbeitung und Löschung von Tickets liegen
ausserhalb des Projektumfangs. Die Gruppe verwendet fiktive Daten im
isolierten Schulnetz.

## 2. Konzept und Architektur

| Dienst | Aufgabe | Interner Port | Host-Port | Docker-Netze |
| --- | --- | ---: | --- | --- |
| `web` | NGINX, Weboberfläche und Reverse Proxy | `8080` | `8080:8080` | `frontend-net` |
| `api` | Flask mit Gunicorn, Ticket-API | `5000` | Kein Host-Port | `frontend-net`, `backend-net` |
| `db` | PostgreSQL 16, dauerhafte Speicherung | `5432` | Kein Host-Port | `backend-net` |

Der Browser greift über Port `8080` auf `web` zu. NGINX leitet Anfragen
unter `/api/` an `api:5000` weiter. Die API greift auf `db:5432` zu.
`backend-net` ist ein internes Docker-Netz. PostgreSQL speichert die Daten
im Volume `db-data` unter `/var/lib/postgresql/data`.

Der Compose-Projektname lautet `alpineservice`. Als Zielumgebung ist Ubuntu
Server 24.04 LTS auf `amd64` vorgesehen. Die Teamfreigabe sowie die effektiven
VM- und Netzwerkdaten werden nach der gemeinsamen Prüfung eingetragen.

## 3. Aufgaben und Arbeitsjournal

| Stufe | Verantwortung | Ergebnis für die Übergabe |
| --- | --- | --- |
| 0 | Alle, `.gitignore` bei Marc | Konzeptfreigabe, Repository, README, `.gitignore`, VM und Registry klären |
| 1 | Francesco | Weboberfläche, NGINX und Test-API |
| 2 | Martin | Flask-API und Integration mit der Weboberfläche |
| 3 | Marko | PostgreSQL, Schema, Rollen und persistente Daten |
| 4 | Marc | Netzwerk, Secrets, Sicherheitsprüfungen und Netzwerkschemata |
| 5 | Sathujan | Docker Compose, Images in der Registry und vollständiger Start |
| 6 | Marco | Monitoring, Ressourcenlimits und Betriebsnachweise |
| 7 | Niclas | Re-Deploy mit Sathujan, Fehlersuche und Nachprüfung |
| 8 | Alle | Schlussabnahme, Abgabe und Demo |

Jede Person startet vom geprüften `main`, arbeitet im eigenen Branch,
erstellt mindestens zwei fachliche Commits und erfasst die ausgeführten
Tests mit Test-ID und Beleg unter `evidence/`. Die nächste Person prüft
den Branch vor dem Merge in `main`. Die Commits bleiben beim Merge einzeln
sichtbar.

Jeder Übergabeeintrag enthält Datum und Uhrzeit, Name, Commit-SHA,
Änderungen, Testergebnisse, Belege und offene Punkte. Zum Projektstart
liegen noch keine Testergebnisse vor.


## 4. Web / Reverse Proxy

**Verantwortlich:** Francesco Messina

### 4.1 Zielsetzung

Der Web-Service stellt die Benutzeroberfläche des
AlpineService Portals bereit.

Mitarbeitende können IT-Tickets mit einem Titel und
einer Beschreibung erstellen und bestehende Tickets
in einer Tabelle anzeigen.

NGINX übernimmt gleichzeitig die Funktion eines
Webservers und eines Reverse Proxys.

### 4.2 Entwicklungsumgebung

| Komponente | Version / Technologie |
| --- | --- |
| Betriebssystem | Ubuntu Desktop 26.04.1 LTS |
| Virtualisierung | VMware |
| Architektur | amd64 |
| Docker Engine | 29.1.3 |
| Docker Compose | 5.4.0 |
| Entwicklungsumgebung | Visual Studio Code |
| Webserver | NGINX 1.28 |
| Frontend | HTML5, CSS3, JavaScript |
| Test-API | Python 3.12 |

Die Entwicklungsumgebung verwendet Ubuntu Desktop.
Die gemeinsame Zielumgebung wird durch die Gruppe
abschliessend festgelegt.

### 4.3 Dateistruktur

| Datei | Funktion |
| --- | --- |
| `web/Dockerfile` | Erstellung des Web-Images |
| `web/nginx.conf` | Webserver- und Reverse-Proxy-Konfiguration |
| `web/index.html` | Struktur der Benutzeroberfläche |
| `web/style.css` | Gestaltung der Benutzeroberfläche |
| `web/app.js` | API-Kommunikation und Ticketverwaltung |
| `tests/web_mock.py` | Temporäre Test-API |

Die wichtigsten Quellcodeblöcke sind kommentiert,
damit ihre Funktion nachvollziehbar ist.

### 4.4 Technische Konfiguration

| Parameter | Wert |
| --- | --- |
| Basisimage | `nginxinc/nginx-unprivileged:1.28-alpine` |
| Entwicklungsimage | `alpine-web:dev` |
| Entwicklungscontainer | `alpine-web-dev` |
| Entwicklungsnetzwerk | `alpine-dev` |
| Finaler Service-Name | `web` |
| Finales Netzwerk | `frontend-net` |
| Interner Web-Port | `8080` |
| Host-Port-Mapping | `127.0.0.1:8080:8080` |
| Webadresse | `http://localhost:8080` |
| Internes API-Ziel | `api:5000` |
| Container-Benutzer | `nginx`, UID 101 |
| Maximale API-Anfragegrösse | 16 KiB |
| Proxy Connect Timeout | 3 Sekunden |
| Proxy Read Timeout | 10 Sekunden |
| Vorgesehenes CPU-Limit | 0.25 |
| Vorgesehenes RAM-Limit | 64 MiB |

### 4.5 Funktionsweise und Datenfluss

NGINX liefert die statischen HTML-, CSS- und
JavaScript-Dateien an den Browser aus.

Alle Anfragen unter `/api/` werden durch den
Reverse Proxy an `api:5000` weitergeleitet.

Die Namensauflösung erfolgt dynamisch über den
internen Docker-DNS-Resolver `127.0.0.11`.

Der Browser kommuniziert ausschliesslich mit
dem Webserver. Ein direkter Zugriff auf die
API oder Datenbank ist nicht erforderlich.

### 4.6 API-Schnittstellen

| Methode | Endpoint | Funktion |
| --- | --- | --- |
| GET | `/health` | NGINX-Healthcheck |
| GET | `/api/health` | API-Healthcheck |
| GET | `/api/tickets` | Bestehende Tickets abrufen |
| POST | `/api/tickets` | Neues Ticket erstellen |

Beim Erstellen eines Tickets übermittelt das
Frontend folgende JSON-Daten:

```json
{
  "title": "Drucker offline",
  "description": "Der Drucker funktioniert nicht."
}
```

Die API generiert automatisch die Ticket-ID,
den Status und den Erstellungszeitpunkt.

Beispiel einer erfolgreichen API-Antwort:

```json
{
  "id": 1,
  "title": "Drucker offline",
  "description": "Der Drucker funktioniert nicht.",
  "status": "open",
  "created_at": "2026-12-05T19:38:35Z"
}
```

### 4.7 Sicherheitsmassnahmen

Folgende Sicherheitsmassnahmen wurden umgesetzt:

- Verwendung eines versionierten NGINX-Basisimages.
- Betrieb von NGINX ohne Root-Rechte.
- Veröffentlichung des Webservers nur auf localhost.
- Keine direkte Veröffentlichung des API-Ports.
- Ausblenden der NGINX-Versionsnummer.
- Begrenzung der API-Anfragegrösse auf 16 KiB.
- Konfiguration von Proxy-Timeouts.
- Validierung der Benutzereingaben.
- Verwendung von `textContent` zur sicheren
  Darstellung der Ticketdaten.
- Fehlerbehandlung bei nicht erreichbarer API.
- Keine externen JavaScript- oder CSS-Bibliotheken.

Der Titel ist auf 150 Zeichen und die Beschreibung
auf 2000 Zeichen begrenzt.

### 4.8 Web-Image erstellen

Alle folgenden Befehle werden aus dem
Repository-Hauptverzeichnis ausgeführt.

```bash
docker build -t alpine-web:dev web
```

### 4.9 Temporäre Testumgebung

Für unabhängige Funktionstests wurde eine
temporäre Python-Test-API implementiert.

Entwicklungsnetzwerk erstellen:

```bash
docker network create alpine-dev
```

Test-API starten:

```bash
docker run -d \
  --name alpine-mock \
  --network alpine-dev \
  --network-alias api \
  -v "$PWD/tests/web_mock.py:/mock.py:ro" \
  python:3.12-slim-bookworm \
  python /mock.py
```

Web-Container starten:

```bash
docker run -d \
  --name alpine-web-dev \
  --network alpine-dev \
  -p 127.0.0.1:8080:8080 \
  alpine-web:dev
```

Die Weboberfläche ist anschliessend unter
http://localhost:8080 erreichbar.

### 4.10 Technische Testbefehle

Containerstatus überprüfen:

```bash
docker ps
```

NGINX-Konfiguration überprüfen:

```bash
docker exec alpine-web-dev nginx -t
```

Non-Root-Betrieb überprüfen:

```bash
docker exec alpine-web-dev id
```

Webserver-Healthcheck überprüfen:

```bash
curl -i http://127.0.0.1:8080/health
```

API-Healthcheck überprüfen:

```bash
curl -i http://127.0.0.1:8080/api/health
```

Neues Ticket erstellen:

```bash
curl -i \
  -H "Content-Type: application/json" \
  -d '{"title":"Drucker offline","description":"Funktionstest"}' \
  http://127.0.0.1:8080/api/tickets
```

Bestehende Tickets abrufen:

```bash
curl -i http://127.0.0.1:8080/api/tickets
```

API-Ausfall simulieren:

```bash
docker stop alpine-mock
```

API wiederherstellen:

```bash
docker start alpine-mock
```

### 4.11 Testprotokoll

| Test-ID | Prüfung | Soll-Ergebnis | Nachweis |
| --- | --- | --- | --- |
| W01 | Build und HTTP | Build erfolgreich, HTTP 200 | [W01.txt](evidence/W01.txt) |
| W02 | Ticketverwaltung | POST 201, GET 200, Tickets sichtbar | [W02.png](evidence/W02.png) |
| W03-A | API-Ausfall | HTTP 502, Fehlermeldung sichtbar | [W03-api-down.png](evidence/W03-api-down.png) |
| W03-B | XSS-Schutz | HTML-Tags werden als Text angezeigt | [W03.png](evidence/W03.png) |

### 4.12 Testnachweise

#### W01 – Build und HTTP

Das Docker-Image wurde erfolgreich erstellt.
Die NGINX-Konfiguration ist gültig.

Der Container verwendet den Benutzer nginx
mit der UID 101.

Der Webserver-Healthcheck liefert HTTP 200 OK.

[Vollständiger technischer Nachweis](evidence/W01.txt)

#### W02 – Ticketverwaltung

![Ticketverwaltung](evidence/W02.png)

#### W03-A – API-Ausfall

![API-Ausfall](evidence/W03-api-down.png)

#### W03-B – XSS-Schutz

![XSS-Sicherheitstest](evidence/W03.png)

### 4.13 Einschränkungen

Die temporäre Test-API dient ausschliesslich
der Entwicklung und den Funktionstests.

Die Testtickets werden im Arbeitsspeicher gespeichert.
Bei einem Neustart der Test-API gehen sie verloren.

Die Test-API ist kein Bestandteil der finalen
Docker-Compose-Umgebung.

Die dauerhafte Datenspeicherung wird durch den
PostgreSQL-Service sichergestellt, sobald die
echte API und Datenbank integriert sind.

Die endgültigen Ressourcenlimits und automatischen
Container-Healthchecks werden in Docker Compose
definiert und gemeinsam getestet.

### 4.14 Testumgebung entfernen

Nach Abschluss der Entwicklungstests können
die temporären Container und das Netzwerk
entfernt werden.

```bash
docker rm -f alpine-mock alpine-web-dev
docker network rm alpine-dev
```

Der Quellcode und die Testnachweise bleiben
im Repository erhalten.

### 4.15 Übergabe

**Absender:** Francesco Messina

**Empfänger:** Martin Reisbacher

Übergeben werden:

- Weboberfläche mit HTML, CSS und JavaScript.
- Dockerfile für den Web-Service.
- NGINX- und Reverse-Proxy-Konfiguration.
- Temporäre Test-API.
- Technische Dokumentation.
- Testnachweise W01, W02 und W03.

Offene Punkte:

- Integration mit der echten Flask-API.
- Integration mit PostgreSQL.
- Gemeinsame Docker-Compose-Konfiguration.
- Abschliessende Integrationstests.

Datum, Uhrzeit, Commit-SHA und endgültige
Testergebnisse werden bei der Übergabe
im Arbeitsjournal eingetragen.
