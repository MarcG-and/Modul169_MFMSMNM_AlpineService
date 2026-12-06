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
| `web` | NGINX, Weboberfläche und Reverse Proxy | `8080` | `127.0.0.1:8080:8080` | `frontend-net` |
| `api` | Flask mit Gunicorn, Ticket-API | `5000` | Kein Host-Port | `frontend-net`, `backend-net` |
| `db` | PostgreSQL 16, dauerhafte Speicherung | `5432` | Kein Host-Port | `backend-net` |

Der Browser greift ausschliesslich lokal über
http://localhost:8080 auf den Web-Service zu.
Der Host-Port wird an die Loopback-Adresse
127.0.0.1 gebunden. NGINX leitet Anfragen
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



## 5. Web / Reverse Proxy

**Verantwortlich:** Francesco Messina

### 5.1 Zielsetzung

Der Web-Service stellt die Benutzeroberfläche des
AlpineService Portals bereit.

Mitarbeitende können IT-Tickets mit einem Titel und
einer Beschreibung erstellen und bestehende Tickets
in einer Tabelle anzeigen.

NGINX übernimmt gleichzeitig die Funktion eines
Webservers und eines Reverse Proxys.

### 5.2 Entwicklungsumgebung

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
| Temporäre Test-API | Python 3.12 |

Für die Entwicklung und die lokalen Funktionstests
wurde Ubuntu Desktop mit grafischer Oberfläche verwendet.

Die gemeinsame Zielumgebung des Gruppenprojekts
wird separat in Kapitel 2 dokumentiert.

### 5.3 Dateistruktur

| Datei | Funktion |
| --- | --- |
| `web/Dockerfile` | Erstellung des Web-Images |
| `web/nginx.conf` | Webserver- und Reverse-Proxy-Konfiguration |
| `web/index.html` | Struktur der Benutzeroberfläche |
| `web/style.css` | Gestaltung der Benutzeroberfläche |
| `web/app.js` | API-Kommunikation und Ticketverwaltung |
| `tests/web_mock.py` | Temporäre Test-API für unabhängige Funktionstests |

Die wichtigsten Quellcodeblöcke sind kommentiert,
damit ihre Funktion nachvollziehbar ist.

### 5.4 Technische Konfiguration

| Parameter | Wert |
| --- | --- |
| Basisimage | `nginxinc/nginx-unprivileged:1.28-alpine` |
| Entwicklungsimage | `alpine-web:dev` |
| Entwicklungscontainer | `alpine-web-dev` |
| Test-API-Container | `alpine-mock` |
| Entwicklungsnetzwerk | `alpine-dev` |
| Finaler Service-Name | `web` |
| Finales Netzwerk | `frontend-net` |
| Interner Web-Port | `8080` |
| Host-Port-Mapping | `127.0.0.1:8080:8080` |
| Webadresse | `http://localhost:8080` |
| Internes API-Ziel | `api:5000` |
| Container-Benutzer | `nginx`, UID 101 |
| Docker-DNS-Resolver | `127.0.0.11` |
| DNS-Gültigkeitsdauer | 10 Sekunden |
| Maximale API-Anfragegrösse | 16 KiB |
| Proxy Connect Timeout | 3 Sekunden |
| Proxy Read Timeout | 10 Sekunden |
| Vorgesehenes CPU-Limit | 0.25 CPU |
| Vorgesehenes RAM-Limit | 64 MiB |

Die Ressourcenlimits werden in der finalen
Docker-Compose-Konfiguration umgesetzt und überprüft.

### 5.5 Funktionsweise und Datenfluss

NGINX liefert die statischen HTML-, CSS- und
JavaScript-Dateien an den Browser aus.

Alle Anfragen unter `/api/` werden durch den
Reverse Proxy unverändert an `api:5000` weitergeleitet.

Die Namensauflösung erfolgt dynamisch über den
internen Docker-DNS-Resolver `127.0.0.11`.

Dadurch kann der Webserver auch ohne laufenden
API-Service gestartet werden.

Die zentrale Reverse-Proxy-Konfiguration lautet:

```nginx
resolver 127.0.0.11 valid=10s ipv6=off;

location /api/ {
    set $api_upstream api:5000;

    proxy_pass http://$api_upstream$request_uri;

    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;

    proxy_connect_timeout 3s;
    proxy_read_timeout 10s;

    client_max_body_size 16k;
}
```

Der Browser kommuniziert ausschliesslich mit
dem Webserver.

Da die Weboberfläche und die API-Anfragen über
denselben Host und Port erreichbar sind, ist
keine separate CORS-Konfiguration erforderlich.

Der Web-Port wird ausschliesslich an die lokale
Loopback-Adresse `127.0.0.1` gebunden.

Ein direkter Zugriff vom Browser auf die API
oder die Datenbank ist nicht erforderlich.

### 5.6 API-Schnittstellen

| Methode | Endpoint | Funktion | Erfolgsstatus |
| --- | --- | --- | --- |
| GET | `/health` | NGINX-Healthcheck | 200 |
| GET | `/api/health` | API-Healthcheck | 200 |
| GET | `/api/tickets` | Bestehende Tickets abrufen | 200 |
| POST | `/api/tickets` | Neues Ticket erstellen | 201 |

Beim Laden der Webseite ruft JavaScript die
bestehenden Tickets über GET `/api/tickets` ab.

Beim Erstellen eines Tickets übermittelt das
Frontend ausschliesslich den Titel und die
Beschreibung als JSON.

Beispiel einer POST-Anfrage:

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
  "created_at": "2026-12-06T16:17:48Z"
}
```

Nach einer erfolgreichen POST-Anfrage mit
HTTP 201 wird das Formular automatisch geleert.

Anschliessend wird die Ticketliste erneut über
GET `/api/tickets` geladen und aktualisiert.

Die Erstellungszeit wird im Frontend in der
Zeitzone Europe/Zurich dargestellt.

### 5.7 Sicherheitsmassnahmen

Folgende Sicherheitsmassnahmen wurden umgesetzt:

- Verwendung eines versionierten NGINX-Basisimages.
- Betrieb von NGINX ohne Root-Rechte.
- Veröffentlichung des Webservers nur auf localhost.
- Keine Veröffentlichung des API-Ports am Host.
- Ausblenden der NGINX-Versionsnummer.
- Begrenzung der API-Anfragegrösse auf 16 KiB.
- Konfiguration von Proxy-Timeouts.
- Validierung der Benutzereingaben.
- Verwendung von `textContent` anstelle von
  `innerHTML` zur Darstellung der Ticketdaten.
- Verständliche Fehlerbehandlung bei API-Ausfällen.
- Keine externen JavaScript- oder CSS-Bibliotheken.

Für die Eingabefelder gelten folgende Grenzen:

| Feld | Minimale Länge | Maximale Länge |
| --- | --- | --- |
| Titel | 1 Zeichen | 150 Zeichen |
| Beschreibung | 1 Zeichen | 2000 Zeichen |

Führende und nachfolgende Leerzeichen werden
vor der Verarbeitung entfernt.

Die Eingabevalidierung im Frontend ersetzt
nicht die serverseitige Eingabevalidierung.

Die Verwendung von `textContent` verhindert,
dass Ticketinhalte an dieser Stelle als HTML
interpretiert werden.

Bei einem Ausfall der API bleibt der Webserver
weiterhin erreichbar und zeigt eine verständliche
Fehlermeldung an.

### 5.8 Web-Image erstellen

Alle folgenden Befehle werden aus dem
Repository-Hauptverzeichnis ausgeführt.

```bash
docker build -t alpine-web:dev web
```

Das Dockerfile basiert auf dem unprivilegierten
NGINX-Image und übernimmt dessen Startbefehl
sowie den Non-Root-Benutzer.

Die eigene NGINX-Konfiguration und die
statischen Webdateien werden während des
Build-Prozesses in das Image kopiert.

Das Image kann anschliessend überprüft werden:

```bash
docker images alpine-web
```

### 5.9 Temporäre Testumgebung

Für unabhängige Funktionstests wurde eine
temporäre Python-Test-API implementiert.

Sie verwendet ausschliesslich die
Python-Standardbibliothek und benötigt
keine zusätzlichen Python-Pakete.

Entwicklungsnetzwerk erstellen:

```bash
docker network create alpine-dev
```

Temporäre Test-API starten:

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

Die Test-API ist innerhalb des gemeinsamen
Docker-Netzwerks über `api:5000` erreichbar.

Der Netzwerk-Alias `api` entspricht dem
vereinbarten Service-Namen der späteren
produktiven API.

Die Weboberfläche ist unter folgender Adresse
erreichbar:

http://localhost:8080

Die Test-API wird ausschliesslich für lokale
Entwicklungstests verwendet und nicht in die
finale Compose-Konfiguration oder Registry
aufgenommen.

### 5.10 Technische Testbefehle

#### W01 – Build und HTTP-Test

Für den erneuten Test wurde das Web-Image
ohne Build-Cache erstellt:

```bash
docker build --no-cache -t alpine-web:dev web
```

Der bisherige Web-Container wurde entfernt:

```bash
docker rm -f alpine-web-dev
```

Anschliessend wurde der Container aus dem
neu gebauten Image erstellt:

```bash
docker run -d \
  --name alpine-web-dev \
  --network alpine-dev \
  -p 127.0.0.1:8080:8080 \
  alpine-web:dev
```

Image-ID des gebauten Images überprüfen:

```bash
docker image inspect alpine-web:dev --format '{{.Id}}'
```

Image-ID des laufenden Containers überprüfen:

```bash
docker inspect alpine-web-dev --format '{{.Image}}'
```

Beide Image-IDs müssen identisch sein.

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

HTTP-Erreichbarkeit der Webseite überprüfen:

```bash
curl -I http://127.0.0.1:8080/
```

#### W02 – Datenfluss

Test-API starten:

```bash
docker start alpine-mock
```

API-Healthcheck überprüfen:

```bash
curl -i http://127.0.0.1:8080/api/health
```

Beispiel für die Erstellung eines Tickets
über die API:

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

Zusätzlich wird ein Ticket über das Webformular
erstellt.

Die HTTP-Anfragen werden mit der
Firefox-Netzwerkanalyse überprüft.

Erwartet werden HTTP POST 201 und
HTTP GET 200 sowie die Anzeige des Tickets
in der Ticketliste.

#### W03 – Fehlerbehandlung und Sicherheit

Test-API stoppen:

```bash
docker stop alpine-mock
```

API-Erreichbarkeit überprüfen:

```bash
curl -i http://127.0.0.1:8080/api/tickets
```

Erwartetes Ergebnis:

HTTP 502 Bad Gateway.

Webserver-Healthcheck überprüfen:

```bash
curl -i http://127.0.0.1:8080/health
```

Erwartetes Ergebnis:

HTTP 200 OK.

Im Browser wird die Webseite neu geladen
und anschliessend versucht, ein Ticket
zu erstellen.

Die Firefox-Netzwerkanalyse muss für
GET und POST jeweils HTTP 502 anzeigen.

Die Weboberfläche muss weiterhin
erreichbar bleiben und eine verständliche
Fehlermeldung anzeigen.

Test-API wieder starten:

```bash
docker start alpine-mock
```

API-Healthcheck erneut überprüfen:

```bash
curl -i http://127.0.0.1:8080/api/health
```

Anschliessend wird ein Ticket mit HTML-Tags
im Titel erstellt:

```text
<b>Test</b>
```

Die HTML-Tags müssen wörtlich in der
Ticketliste angezeigt werden.

### 5.11 Testprotokoll

**Testperson:** Francesco Messina

**Testdatum:** 06.12.2026

**Testumgebung:** Ubuntu Desktop, Docker,
NGINX und temporäre Python-Test-API.

| ID | Datum | Person | Befehl / Durchführung | Soll-Ergebnis | Ist-Ergebnis | Status | Beleg |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W01 | 06.12.2026 | Francesco Messina | Image bauen, Container neu erstellen, Image-IDs vergleichen, NGINX-Syntax und HTTP prüfen | Build erfolgreich, identische Image-IDs, gültige Syntax, HTTP 200, Non-Root | Image-IDs identisch, NGINX-Syntax gültig, UID 101, Healthcheck HTTP 200 mit ok, Webseite HTTP 200 | BESTANDEN | [W01.txt](evidence/W01.txt) |
| W02 | 06.12.2026 | Francesco Messina | Ticket im Browser erstellen, Netzwerkanalyse und GET-Anfrage prüfen | POST 201, GET 200, Ticket in der Liste sichtbar | POST 201 und GET 200, gültige JSON-Antwort, Ticket erfolgreich erstellt und angezeigt | BESTANDEN | [W02.png](evidence/W02.png) |
| W03 | 06.12.2026 | Francesco Messina | Mock stoppen, GET/POST prüfen, Web-Healthcheck prüfen, Mock starten und HTML-Titel eingeben | GET/POST 502, Web-Healthcheck 200, Fehlermeldung sichtbar, HTML-Tags werden wörtlich angezeigt | GET/POST 502 in Firefox nachgewiesen, Web-Healthcheck 200, Fehlermeldung sichtbar, API nach Neustart wieder erreichbar, HTML-Tags als Text dargestellt | BESTANDEN | [W03.png](evidence/W03.png), [W03-02.png](evidence/W03-02.png) |

Verwendete Statuswerte gemäss Umsetzungskonzept:

- OFFEN
- BESTANDEN
- FEHLGESCHLAGEN

### 5.12 Testnachweise

#### W01 – Build und HTTP-Test

Der Test wurde am 06.12.2026 nach dem
Code-Review erneut durchgeführt.

Das Web-Image wurde neu gebaut und der
bisherige Container durch einen Container
aus dem aktuellen Image ersetzt.

Image-ID des gebauten Images:

```text
sha256:c89d7166e45938bcce90da875b9a24c6e0c93cb12dc590a0fbcffcdb7b815a68
```

Image-ID des laufenden Containers:

```text
sha256:c89d7166e45938bcce90da875b9a24c6e0c93cb12dc590a0fbcffcdb7b815a68
```

Beide Image-IDs stimmen vollständig überein.

| Prüfung | Ist-Ergebnis |
| --- | --- |
| Docker Build | Erfolgreich |
| Container-Neuerstellung | Erfolgreich |
| Image-ID-Vergleich | Identisch |
| NGINX-Syntax | Gültig |
| Container-Benutzer | nginx, UID 101 |
| Host-Port-Mapping | 127.0.0.1:8080:8080 |
| Web-Healthcheck | HTTP 200, ok |
| Webseite | HTTP 200 |
| Status | BESTANDEN |

Der vollständige technische Nachweis wurde
mit `tee` in der folgenden Datei gespeichert:

[W01 – Technischer Testnachweis](evidence/W01.txt)

#### W02 – Datenfluss und Ticketverwaltung

![W02 - Datenfluss und Ticketverwaltung](evidence/W02.png)

Die Ticketerstellung über das Webformular
wurde erfolgreich durchgeführt.

Die Firefox-Netzwerkanalyse zeigt die
erfolgreichen HTTP-Anfragen:

- POST `/api/tickets`: HTTP 201.
- GET `/api/tickets`: HTTP 200.

Das erstellte Ticket wird in der
Ticketliste dargestellt.

#### W03 – Fehlerbehandlung und Sicherheit

![W03 - API-Ausfall mit HTTP 502](evidence/W03.png)

Bei gestoppter Test-API wurden die
GET- und POST-Anfragen mit HTTP 502
Bad Gateway beantwortet.

Die Weboberfläche blieb erreichbar.

Der NGINX-Healthcheck lieferte weiterhin
HTTP 200 OK.

Das Frontend zeigte folgende Fehlermeldung:

> Der API-Service ist momentan nicht erreichbar.

![W03-02 - XSS-Sicherheitstest](evidence/W03-02.png)

Nach dem Neustart der Test-API wurde
ein Ticket mit HTML-Tags im Titel erstellt.

Die eingegebenen HTML-Tags wurden wörtlich
in der Ticketliste angezeigt und nicht
als HTML interpretiert.

Damit wurde die sichere Textdarstellung
für den vorgesehenen Testfall nachgewiesen.

Die beiden Screenshots gehören zur
gemeinsamen Test-ID W03.

### 5.13 Einschränkungen der Testumgebung

Die temporäre Test-API dient ausschliesslich
der Entwicklung und den Funktionstests.

Die Tickets werden nur im Arbeitsspeicher
gespeichert.

Bei einem Neustart der Test-API gehen
die gespeicherten Testtickets verloren.

Eine dauerhafte Datenspeicherung wurde
in dieser Entwicklungsphase nicht getestet.

Die produktive API und die persistente
PostgreSQL-Datenbank werden in den
nachfolgenden Projektstufen integriert.

Die endgültigen Ressourcenlimits,
automatischen Container-Healthchecks
und Netzwerkregeln werden in der
gemeinsamen Docker-Compose-Umgebung
konfiguriert und überprüft.

### 5.14 Testumgebung entfernen

Nach Abschluss der Entwicklungstests
können die temporären Container
entfernt werden:

```bash
docker rm -f alpine-mock alpine-web-dev
```

Das Entwicklungsnetzwerk kann entfernt
werden, sofern es nicht mehr verwendet wird:

```bash
docker network rm alpine-dev
```

Der Quellcode der temporären Test-API
und die Testnachweise bleiben für
reproduzierbare Tests im Repository erhalten.

### 5.15 Code-Review und Übergabe

**Verantwortlich:** Francesco Messina

**Nachfolgende Projektstufe:** Martin Reisbacher,
API-Implementierung.

**Entwicklungsbranch:** `feature/web`

**Pull Request:**

https://github.com/MarcG-and/Modul169_MFMSMNM_AlpineService/pull/1

Bisherige fachliche Commits:

| Commit-SHA | Beschreibung |
| --- | --- |
| `2f717dd` | Implementiere NGINX-Webserver und Reverse Proxy |
| `17857bf` | Implementiere Ticketoberfläche, Test-API und Web-Dokumentation |

Beim Code-Review wurden folgende
Korrekturpunkte festgestellt:

| Review-Punkt | Korrektur |
| --- | --- |
| Vertauschte W03-Screenshots | Testnachweise neu erstellt und korrekt zugeordnet |
| Fehlender HTTP-502-Nachweis | GET und POST mit HTTP 502 in der Firefox-Netzwerkanalyse dokumentiert |
| Unterschiedliche Image-IDs bei W01 | Image neu gebaut, Container neu erstellt und Image-IDs verglichen |
| Falsche README-Kapitelnummerierung | Web-Dokumentation in Kapitel 5 verschoben |
| Unvollständiges Testprotokoll | Datum, Person, Ist-Ergebnisse, Status und Belege ergänzt |
| Uneinheitliche Benennung der W03-Nachweise | W03.png und W03-02.png verwendet |

Die Korrekturen werden in einem zusätzlichen
Git-Commit dokumentiert.

Folgende Komponenten werden nach erfolgreichem
Review an Martin übergeben:

- Weboberfläche mit HTML, CSS und JavaScript.
- Dockerfile des Web-Service.
- NGINX- und Reverse-Proxy-Konfiguration.
- Temporäre Test-API.
- Technische Dokumentation.
- Testnachweise W01, W02 und W03.

Offene Punkte:

- Erneutes Review und Freigabe durch Martin.
- Merge des geprüften Branches in main.
- Integration mit der echten Flask-API.
- Integration mit PostgreSQL.
- Finale Docker-Compose-Konfiguration.
- Gemeinsame Integrationstests.

Der endgültige Commit-SHA und der
Übergabezeitpunkt werden nach der Freigabe
im Arbeitsjournal dokumentiert.
