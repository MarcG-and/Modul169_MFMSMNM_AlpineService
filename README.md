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



### Übergabejournal

| Datum / Zeit | Name / Stufe | Commit-SHA | Änderungen | Tests / Belege | Offene Punkte |
| --- | --- | --- | --- | --- | --- |
| 06.12.2026 22:27 (Merge 07.12.2026 08:39) | Marko Strainovic / 3 Datenbank | 701b9fe, b96395f; Merge 7e4b3ea (PR #4) | `db/Dockerfile`, `db/init.sh`, `db/init.sql`; README Kap. 7 und 13 | D01–D03 BESTANDEN, Integration Web → API → DB; `evidence/D01.txt`, `D02.txt`, `D02-web.png`, `D03.txt` | D02/D03 nach Compose wiederholen; S01/S02 am Compose-Stack (Marc, Saathujan) |

### Arbeitsjournal – Stufe 5 (Zwischenstand)

- Datum: 07.12.2026, ca. 14:55 Uhr (MEZ)
- Bearbeiter: kingops
- Bereich: Docker Compose und Registry
- Branch: `feature/compose`
- Basis-Commit: `ca69ca8`
- Compose-Commit: `c00f85b`

**Durchgeführte Arbeiten:**

- Docker Compose gemäss Umsetzungskonzept V1.2 eingerichtet.
- Webserver, API und Datenbank integriert.
- Netzwerke, Volume, Secrets und Ressourcenlimits konfiguriert.
- Drei Docker-Images mit Version 1.0.0 erfolgreich gebaut.
- Alle drei Container erfolgreich gestartet.
- README-Kapitel 9 und 10 ergänzt.

**Testergebnisse:**

- C01: BESTANDEN – drei gesunde Container und HTTP 200.
- Testnachweis: [C01.txt](evidence/C01.txt).

**Offene Punkte:**

- S01 und S02 gemeinsam mit Marc prüfen.
- Registry-Erstveröffentlichung mit Marc koordinieren.
- C02 und C03 gemeinsam mit Nicolas abschliessen.
- Release-Tag und Image-Digests dokumentieren.

### Arbeitsjournal – Stufe 5 (Übergabestand)

- Datum: 07.12.2026 21:54 Uhr (MEZ)
- Bearbeiter: kingops (Saathujan)
- Branch: `feature/compose`
- Dokumentationsstand: `9dc99d580c26c805374b20b3529d5bc03a8be6ee`
- Build-Commit: `7412f0e85bc5262136ea5a157bba3e6b5dd802b3`

**Durchgeführte Arbeiten:**

- Docker Compose vollständig integriert.
- Sicherheitstests S01 und S02 vorgeprüft.
- Alle drei Images der Version 1.0.1 gebaut und in GHCR veröffentlicht.
- SHA256-Image-Digests verifiziert und dokumentiert.
- Git-Release-Tag `v1.0.1` veröffentlicht.
- README-Merge-Konflikt gelöst und beide Arbeitsjournale erhalten.

**Testergebnisse und Belege:**

- C01: BESTANDEN.
- C02: Registry-Push und Digest-Prüfung erfolgreich.
- [GHCR-Push](evidence/13_GHCR_Push_1.0.1.png)
- [Image-Digests](evidence/14_GHCR_Image_Digests.png)
- [Git-Release-Tag](evidence/15_Git_Release_Tag.png)
- [S01-Vorprüfung](evidence/S01-precheck.txt)
- [S02-Vorprüfung](evidence/S02-precheck.txt)

**Offene Punkte:**

- Gemeinsame Abnahme S01 und S02 mit Marc.
- Registry-Pull und Re-Deploy auf der zweiten Ubuntu-VM (C02/C03).
- Review und Freigabe des Pull Requests.

## 4. Netzwerkschema

**Verantwortlich:** Marc Greub · **Branch:** `feature/security`

### 4.1 Logisches Netzwerkschema

Das [logische Netzwerkschema](evidence/network-logical.png) zeigt den
Datenfluss vom Browser über `web` und `api` bis zur Datenbank `db`.

Der Browser greift über `http://localhost:8080` auf `web` zu. Die
Portzuordnung lautet `127.0.0.1:8080:8080`. `web` leitet `/api/` über
`frontend-net` an `api:5000` weiter. Die API ist Mitglied beider
Docker-Netze und greift über `backend-net` auf `db:5432` zu. Beide
Netze verwenden den Treiber `bridge`. Für `backend-net` gilt
zusätzlich `internal: true`. API und Datenbank bleiben containerintern.

### 4.2 Physisches Netzwerkschema

Das [physische Netzwerkschema](evidence/network-physical.png) zeigt
Browser und Docker auf derselben Ubuntu-VM. Der Webzugriff läuft
ausschliesslich über das Loopback-Interface `lo` der VM.
S01 prüft die Erreichbarkeit und die Portbindung am vollständigen
Compose-Stack auf diesem Host.

### 4.3 Integrationsumgebung

| Merkmal | Wert |
| --- | --- |
| Betriebssystem der Integrations-VM | Ubuntu 24.04.5 LTS |
| Architektur | `x86_64` (`amd64`) |
| Loopback-Interface | `lo` |
| Loopback-Adresse | `127.0.0.1/8` |
| Portal-URL auf dem Docker-Host | `http://localhost:8080` |
| Portzuordnung für `web` | `127.0.0.1:8080:8080` |
| Docker-Engine-Version | `29.10.1` |
| Docker-Compose-Version | `v5.8.1` |
| Git-Version | `2.43.0` |
| Container-Registry und Namespace | GitHub Container Registry (GHCR), `ghcr.io/marcg-and` |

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


## 6. API

Verantwortlich: Martin Reisbacher · Branch `feature/api`

### 6.1 Zielsetzung

Die API ersetzt die temporäre Test-API (`tests/web_mock.py`) durch eine echte
Flask-Anwendung mit PostgreSQL-Anbindung. Der API-Vertrag aus dem Konzept
(Kap. 5) bleibt unverändert, damit die Weboberfläche ohne Anpassung
funktioniert.

Entwicklungsumgebung Martin (Prüfwerte gemäss Konzept Kap. 3, erfasst am
06.12.2026, VMware Workstation Pro, x86_64/amd64). In Klammern steht die
gemeinsame Referenz, wo der Ist-Wert abweicht.

- [X] Ubuntu Desktop 26.04.1 LTS mit GUI eingerichtet (Referenz: 24.04 LTS – Abweichung)
- [X] Docker Engine 29.10.1 installiert (entspricht Referenz)
- [X] Docker Compose 5.8.1 installiert (Referenz: V2.40.3 – Abweichung)
- [X] Git 2.53.0 installiert (Referenz: 2.43.0 – Abweichung)
- [X] curl 8.18.0 und OpenSSL 3.5.5 geprüft (Referenz: 8.5.0 / 3.0.13 – Abweichung)
- [X] Persönliche Git-Identität für das Projekt eingerichtet
- [X] AlpineService-Repository lokal geklont
- [X] Docker mit hello-world getestet
- [X] TCP-Port 8080 ist frei

Begründung der Abweichungen: Es war kein Installationsabbild für Ubuntu
24.04 verfügbar. Ubuntu 26.04.1 liefert Git, curl und OpenSSL in neueren
Versionen mit, und aus dem offiziellen Docker-Repository für 26.04 wurde die
aktuelle Compose-Version installiert. Die Container bringen ihre eigenen
Basis-Images mit, die Abweichungen betreffen nur die Host-Werkzeuge.

### 6.2 Dateistruktur

| Datei | Inhalt |
| --- | --- |
| `api/Dockerfile` | `python:3.12-slim-bookworm`, `WORKDIR /app`, Benutzer `10001:10001`, Start mit Gunicorn auf `0.0.0.0:5000` (1 Worker, 2 Threads, Timeout 15 s), kein Debugmodus |
| `api/requirements.txt` | `Flask==3.1.2`, `gunicorn==23.0.0`, `psycopg[binary]==3.2.10` |
| `api/app.py` | Endpunkte, Validierung, Fehlerbehandlung, DB-Zugriff |
| `tests/api_fixture.sql` | Nur Entwicklungstest: Rolle `alpineuser` mit Dev-Passwort, Schema und Rechte gemäss Kap. 6 des Konzepts |

### 6.3 Endpunkte und Statuscodes

| Methode / Pfad | Erfolg | Beschreibung |
| --- | --- | --- |
| `GET /api/tickets` | `200`, JSON-Array | Alle Tickets nach `id` aufsteigend, leer `[]` |
| `POST /api/tickets` | `201`, JSON-Objekt | Erstellt ein Ticket und gibt das gespeicherte Objekt zurück |
| `GET /api/health` | `200`, `{"status":"ok"}` | Führt `SELECT 1` mit der Anwendungsrolle aus |

Anfrage (`Content-Type: application/json`):

```json
{"title":"Drucker offline","description":"Büro 1"}
```

Antwort (`201`, ebenso jedes Element von `GET`):

```json
{"id":1,"title":"Drucker offline","description":"Büro 1","status":"open","created_at":"2026-12-05T12:00:00Z"}
```

| Code | Antwort | Auslöser |
| --- | --- | --- |
| `400` | `{"error":"invalid_input"}` | Ungültiges JSON, kein Objekt, andere Felder als `title`/`description`, falscher Typ, leer oder zu lang nach dem Trimmen |
| `404` | `{"error":"not_found"}` | Unbekannter Pfad |
| `405` | `{"error":"method_not_allowed"}` | z. B. `DELETE /api/tickets`, `POST /api/health` |
| `413` | `{"error":"payload_too_large"}` | Request grösser als 16 KiB (NGINX liefert davor bereits ein eigenes 413) |
| `503` | `{"error":"database_unavailable"}` | DB nicht erreichbar oder Secret nicht lesbar |
| `500` | `{"error":"internal_error"}` | Unerwarteter Fehler, Details nur im Container-Log |

### 6.4 Validierungsregeln

- Der Body muss ein JSON-Objekt mit genau den Feldern `title` und `description` sein.
- Beide Werte müssen Strings sein und werden vor der Prüfung getrimmt.
- `title`: 1–150 Zeichen, `description`: 1–2000 Zeichen (nach dem Trimmen).
- NUL-Zeichen werden abgelehnt, weil PostgreSQL sie in Text nicht speichert.
- `id`, `status` und `created_at` erzeugt die Datenbank. `created_at` wird
  als UTC im Format `YYYY-MM-DDTHH:MM:SSZ` ausgegeben.

### 6.5 Datenbankanbindung

Die API liest ihre Verbindungsdaten ausschliesslich aus Umgebungsvariablen:
`DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` und `DB_PASSWORD_FILE`. Das
Passwort steht nur in der Secret-Datei und wird nie geloggt.

- Pro Anfrage eine Verbindung mit `connect_timeout=3`; nach `commit` bzw.
  `rollback` wird sie geschlossen.
- Alle Abfragen sind parametrisiert (`%s`), Benutzereingaben werden nie in SQL
  eingesetzt:
  - `SELECT id, title, description, status, created_at FROM public.tickets ORDER BY id ASC`
  - `INSERT INTO public.tickets (title, description) VALUES (%s, %s) RETURNING id, title, description, status, created_at`
  - `SELECT 1` (Health)
- Die Rolle `alpineuser` braucht nur `SELECT` und `INSERT` auf
  `public.tickets` sowie `USAGE` auf der Sequenz.
- Clients erhalten keine SQL-Details, Passwörter oder Stacktraces. Gunicorn
  schreibt Logs auf stdout/stderr (`docker logs alpine-api-dev`).

### 6.6 Temporäre Testumgebung (aus der Repo-Wurzel)

```bash
docker network create alpine-dev   # falls noch nicht vorhanden
docker run -d --name alpine-db-fixture --network alpine-dev --network-alias db \
  -e POSTGRES_DB=alpineservice -e POSTGRES_PASSWORD=dev-only-admin \
  postgres:16-alpine
until docker exec alpine-db-fixture pg_isready -U postgres -h 127.0.0.1; do sleep 1; done
docker exec -i alpine-db-fixture psql -v ON_ERROR_STOP=1 -U postgres \
  -d alpineservice < tests/api_fixture.sql
mkdir -p secrets; printf %s dev-only-app > secrets/dev_password
chmod 0444 secrets/dev_password
docker build -t alpine-api:dev api
docker build -t alpine-web:dev web
docker run -d --name alpine-api-dev --network alpine-dev --network-alias api \
  -e DB_HOST=db -e DB_PORT=5432 -e DB_NAME=alpineservice -e DB_USER=alpineuser \
  -e DB_PASSWORD_FILE=/run/secrets/db_app_password \
  -v "$PWD/secrets/dev_password:/run/secrets/db_app_password:ro" \
  alpine-api:dev
docker run -d --name alpine-web-dev --network alpine-dev \
  -p 127.0.0.1:8080:8080 alpine-web:dev
```

`secrets/dev_password` ist durch `.gitignore` ausgeschlossen und wird nie
committed.

### 6.7 Testbefehle

```bash
mkdir -p evidence
BASE=http://127.0.0.1:8080

# A01 – Build und Health
{ docker build -t alpine-api:dev api && docker exec alpine-api-dev id \
  && curl -i "$BASE/api/health"; } 2>&1 | tee evidence/A01.txt

# A02 – Vertrag
{ curl -i -H "Content-Type: application/json" \
    -d '{"title":"Test","description":"API-Test"}' "$BASE/api/tickets"; echo
  curl -i "$BASE/api/tickets"; echo
  curl -i -H "Content-Type: application/json" \
    -d '{"title":" ","description":"Test"}' "$BASE/api/tickets"; echo
  curl -i -H "Content-Type: application/json" \
    -d '{"title":123,"description":"Test"}' "$BASE/api/tickets"; echo
  curl -i -H "Content-Type: application/json" \
    -d '{"title":"a","description":"b","status":"closed"}' "$BASE/api/tickets"; echo
  curl -i -X DELETE "$BASE/api/tickets"; echo
} 2>&1 | tee evidence/A02.txt

# A03 – DB-Ausfall
{ docker stop alpine-db-fixture
  curl -i "$BASE/api/health"; echo
  curl -i "$BASE/api/tickets"; echo
  docker start alpine-db-fixture
  until docker exec alpine-db-fixture pg_isready -U postgres -h 127.0.0.1; do sleep 1; done
  curl -i "$BASE/api/health"; echo
  curl -i "$BASE/api/tickets"; echo
} 2>&1 | tee evidence/A03.txt
```

### 6.8 Testprotokoll

| ID / Datum / Person | Befehl / Soll | Ist / Status / Beleg |
| --- | --- | --- |
| A01 / 06.12.2026 / Martin | Build OK, Prozess `uid=10001`, `GET /api/health` → `200 {"status":"ok"}` | Build OK, `uid=10001 gid=10001`, über NGINX `HTTP/1.1 200` mit `{"status":"ok"}` / BESTANDEN / [A01.txt](evidence/A01.txt) |
| A02 / 06.12.2026 / Martin | POST gültig → `201` mit 5 Feldern; GET → `200` sortiert; leerer Titel, falscher Typ, Zusatzfeld → `400`; DELETE → `405` | POST `201` mit `id`, `title`, `description`, `status: open`, `created_at` (`…Z`); GET `200` mit Liste; drei ungültige POSTs je `400 invalid_input`; DELETE `405` mit `Allow`-Header / BESTANDEN / [A02.txt](evidence/A02.txt) |
| A03 / 06.12.2026 / Martin | DB gestoppt → `503 {"error":"database_unavailable"}` für Health und Tickets; nach Start → `200` | DB gestoppt: Health und Tickets je `503 database_unavailable`; nach Start `200 {"status":"ok"}` und Ticket-Liste unverändert vorhanden / BESTANDEN / [A03.txt](evidence/A03.txt) |

### 6.9 Testumgebung entfernen

```bash
docker rm -f alpine-web-dev alpine-api-dev alpine-db-fixture
docker network rm alpine-dev
rm -f secrets/dev_password
```

Keine pauschalen `prune`-Befehle auf gemeinsam genutzten Hosts.

### 6.10 Übergabe

**Absender:** Martin Reisbacher · **Empfänger:** Marko Strainovic

Übergeben werden die echte API (`api/`), die Test-Fixture
(`tests/api_fixture.sql`) und reproduzierbare Tests A01–A03. Marko ersetzt die
Fixture durch das finale DB-Image und prüft, dass der unveränderte
API-Vertrag weiterhin funktioniert.

Offene Punkte:

- Datum, Uhrzeit, Commit-SHA und Testergebnisse werden bei der Übergabe im
  Arbeitsjournal eingetragen.

## 7. Datenbank

Verantwortlich: Marko Strainovic · Branch `feature/database`

### 7.1 Dateien

| Datei | Inhalt |
| --- | --- |
| `db/Dockerfile` | `FROM postgres:16-alpine` (offizielles Image, fester Release-Zweig, kein `latest`), kopiert `init.sql` nach `/opt/alpine/` und `init.sh` nach `/docker-entrypoint-initdb.d/10-init.sh`. Keine Passwörter im Image. |
| `db/init.sh` | Liest `/run/secrets/db_app_password`, erstellt die Rolle `alpineuser` (LOGIN, kein Superuser/CREATEDB/CREATEROLE) über eine psql-Variable (`\getenv`, `:'app_password'`), führt `init.sql` aus und vergibt die Rechte. Kein `set -x`, kein Echo des Passworts. |
| `db/init.sql` | Tabelle `public.tickets` (id, title, description, status, created_at) mit CHECK-Regeln gemäss Konzept Kap. 6. Keine Demo-Daten. |

### 7.2 Rechte, Authentifizierung, Persistenz

- `alpineuser` darf nur `SELECT` und `INSERT` auf `public.tickets` und `USAGE` auf der Sequenz. Kein `UPDATE`, `DELETE` oder DDL. `REVOKE CREATE ON SCHEMA public FROM PUBLIC`.
- Admin `postgres` nur für Initialisierung, Backup und Restore.
- Passwort-Authentifizierung (scram-sha-256) für alle TCP-Verbindungen, auch über `127.0.0.1`.
- Daten im Volume `db-data` → `/var/lib/postgresql/data`. `init.sh`/`init.sql` laufen nur beim ersten Start mit leerem Volume.
- Der PostgreSQL-Prozess läuft als `postgres` (UID 70). Nachweis: `docker top` bzw. `docker compose top db`.
- Basis-Image: `postgres@sha256:f2f98726820d0342055351c6e9d36e705f5bfffb3dd53ff556325114b08afb6d` (16.16, gezogen am 06.12.2026).

**Entscheid (nicht wörtlich im Konzept):** Im `db/Dockerfile` steht zusätzlich `ENV POSTGRES_INITDB_ARGS="--auth-host=scram-sha-256"`. Grund: Das offizielle Image erlaubt sonst Verbindungen über `127.0.0.1` ohne Passwort (`trust`). Das Konzept verlangt "kein trust für TCP". Nachweis: falsches Passwort wird abgelehnt (D01).

**Achtung:** Secret-Dateien nie neu erzeugen, solange das Volume existiert. Die Rolle `alpineuser` behält sonst das alte Passwort, und die API kann sich nicht mehr anmelden.

### 7.3 Isolierter Test (vor Compose, aus der Repo-Wurzel)

```bash
mkdir -p secrets evidence; chmod 0700 secrets
(umask 077; openssl rand -hex 32 | tr -d '\n' > secrets/db_admin_password; \
 openssl rand -hex 32 | tr -d '\n' > secrets/db_app_password)
chmod 0444 secrets/db_admin_password secrets/db_app_password
docker network create alpine-dev
docker volume create alpine-dev-db-data
docker build -t alpine-db:dev db
docker run -d --name alpine-db-dev --network alpine-dev --network-alias db \
  -e POSTGRES_DB=alpineservice -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD_FILE=/run/secrets/db_admin_password \
  -v "$PWD/secrets/db_admin_password:/run/secrets/db_admin_password:ro" \
  -v "$PWD/secrets/db_app_password:/run/secrets/db_app_password:ro" \
  -v alpine-dev-db-data:/var/lib/postgresql/data alpine-db:dev
```

Die Secret-Dateien brauchen `0444`, weil PostgreSQL und `init.sh` als User `postgres` (UID 70) laufen. Der Ordner `secrets/` bleibt `0700`.

Integration: API und Web wie Kap. 6.6 starten, aber die API mountet `secrets/db_app_password` (nicht `dev_password`).

### 7.4 Testprotokoll

| ID / Datum / Person | Befehl / Soll | Ist / Status / Beleg |
| --- | --- | --- |
| D01 / 06.12.2026 / Marko | psql als `alpineuser` via TCP (`-h 127.0.0.1`): SELECT und INSERT erlaubt; UPDATE verweigert; falsches Passwort abgelehnt | `current_user = alpineuser`; INSERT mit `status = open`; SELECT ok; UPDATE `permission denied for table tickets`; falsches Passwort `password authentication failed` / BESTANDEN / [D01.txt](evidence/D01.txt) |
| D02 / 06.12.2026 / Marko | Ticket bleibt nach `docker restart` und nach Neuerstellung des Containers mit gleichem Volume; Integration Web → API → DB | Tickets `D01 Test` und `D02 Persistenz` in beiden Fällen vorhanden; über NGINX `GET /api/health` 200, `POST /api/tickets` 201 (id 3), `GET /api/tickets` 200 mit 3 Tickets; Weboberfläche zeigt alle 3 Tickets / BESTANDEN / [D02.txt](evidence/D02.txt), [D02-web.png](evidence/D02-web.png) |
| D03 / 06.12.2026 / Marko | Dump (`pg_dump -Fc`), Restore in `alpine_restore_test`, Ticketanzahl vergleichen | Backup vorhanden; vorher 2 Tickets, nach Restore 2 Tickets; Testdatenbank danach entfernt / BESTANDEN / [D03.txt](evidence/D03.txt) |

### 7.5 Übergabe

**Absender:** Marko Strainovic · **Empfänger:** Marc Greub

Übergeben werden das finale DB-Image (`db/`), Schema, Rechte, Backup/Restore (Kap. 13) und D01–D03. Für Compose (Saathujan) passt der `db`-Block aus Konzept Kap. 14 ohne Änderung.

Offene Punkte:

- S01/S02 (Netz, Rechte) am finalen Compose-Stack prüfen (Marc, Saathujan).
- D02/D03 nach Compose mit `docker compose exec -T db` wiederholen.

## 8. Sicherheitskonzept

**Verantwortlich:** Marc Greub · **Branch:** `feature/security`

### 8.1 Netzwerk und Host-Ports

Die Netzwerkschemata und die Integrationsumgebung stehen in Kapitel 4.
`web` und `api` sind mit `frontend-net` verbunden. `api` und `db` sind
mit dem internen `backend-net` verbunden. `web` bindet den Host-Port
ausschliesslich an `127.0.0.1` mit der Portzuordnung
`127.0.0.1:8080:8080`. Die Ports `5000` der API und `5432` der Datenbank
bleiben containerintern. S01 prüft den Zugriff über
`http://localhost:8080`, die Host-Portbindung und die Netztrennung auf
dem Docker-Host am vollständigen Compose-Stack.

### 8.2 Secrets und Prozessrechte

| Dienst | Secret-Dateien unter `/run/secrets/` | Prozessrechte |
| --- | --- | --- |
| `web` | Keine | Ohne Root-Rechte |
| `api` | `db_app_password` | Ohne Root-Rechte |
| `db` | `db_admin_password`, `db_app_password` | PostgreSQL läuft als `postgres` |

Der Quellordner `secrets/` hat den Modus `0700`. Die Passwortdateien
haben den Modus `0444`, damit die vorgesehenen Container-Benutzer sie
lesen können. Compose bindet die Dateien schreibgeschützt ein.
`.gitignore` schliesst die Passwortdateien und `.env` von Git aus.
Passwortwerte werden aus Logs und Prüfbelegen herausgehalten.

Auf einem frischen Zielhost werden beide Passwortdateien einmalig mit
OpenSSL erzeugt. Bei einem bestehenden Datenvolume bleiben die
zugehörigen Passwortdateien erhalten.

Für alle drei Dienste ist `no-new-privileges:true` vorgesehen. S02 prüft
die Prozessrechte, diese Einstellung und die eingebundenen Secrets am
vollständigen Compose-Stack.

### 8.3 Eingaben, Images und Ressourcen

Die API übergibt Titel und Beschreibung als separate SQL-Parameter.
Die Weboberfläche zeigt die Ticketfelder über `textContent` an.
S03 bestätigt beides anhand des Quellcodes und eines fiktiven Tickets.

Die Dienste verwenden offizielle beziehungsweise Hersteller-Basisimages.
Die drei Release-Images werden in der GitHub Container Registry (GHCR)
unter `ghcr.io/marcg-and` veröffentlicht. Die Image-Digests werden beim
Registry-Release dokumentiert. Für `web` sind `0.25 CPU` und `64 MiB`
vorgesehen, für `api` und `db` je `0.50 CPU` und `256 MiB`. PostgreSQL
speichert die Daten im Volume `db-data`. Der Nachweis für Backup und
Restore steht bei D03.

### 8.4 Sicherheitsprüfungen

| ID | Soll-Ergebnis | Ist-Ergebnis | Status | Beleg |
| --- | --- | --- | --- | --- |
| S01 | `http://localhost:8080/health` liefert auf dem Docker-Host HTTP 200. Compose veröffentlicht nur `web` auf `127.0.0.1:8080`. API und DB haben keine veröffentlichten Host-Ports. Die Netzmitgliedschaften entsprechen Kapitel 4. Ein direkter Verbindungsversuch von `web` zu `db:5432` scheitert. | Prüfung am vollständigen Compose-Stack ausstehend. | OFFEN | `evidence/S01.txt` |
| S02 | Prozessrechte, `no-new-privileges` und Secret-Mounts entsprechen Kapitel 8.2. | Prüfung am vollständigen Compose-Stack ausstehend. | OFFEN | `evidence/S02.txt` |
| S03 | Passwortdateien werden ignoriert. Die API speichert Eingaben als Text und das Web-UI zeigt sie wörtlich an. | Am 07.12.2026 geprüft. Unter `secrets/` ist nur `.gitkeep` versioniert. POST lieferte HTTP 201, GET lieferte HTTP 200 mit dem unveränderten Ticket `1`. Der Browser zeigte `<b>Hinweis</b>` mit sichtbaren Tags. Die Quellcodeprüfung bestätigte SQL-Parameter und `textContent`. | BESTANDEN | [S03.txt](evidence/S03.txt) |

### 8.5 Übergabe

**Absender:** Marc Greub · **Empfänger:** Sathujan

Übergeben werden die Netzwerkschemata und Angaben zur Integrationsumgebung
aus Kapitel 4, die Vorgaben für Netze und Secrets aus Kapitel 8, die
geprüften Git-Ignore-Regeln sowie der bestandene Sicherheitsnachweis
[S03.txt](evidence/S03.txt). Sathujan übernimmt die Netzwerk- und
Secret-Zuordnung für Docker Compose gemäss Umsetzungskonzept.

**Offene Punkte**

- S01 – Marc und Sathujan prüfen den Client-Zugriff, die veröffentlichten
  Ports und die Netztrennung am vollständigen Compose-Stack.
- S02 – Marc und Sathujan prüfen die Prozessrechte, `no-new-privileges`
  und die eingebundenen Secrets am vollständigen Compose-Stack.
- Datum, Uhrzeit, Commit-SHAs und Prüfstatus werden bei der Übergabe im
  Arbeitsjournal in Kapitel 3 erfasst.

## 9. Installation

### 9.1 Voraussetzungen

- Ubuntu Desktop 24.04 LTS gemäss Umsetzungskonzept V1.2
- Docker Engine und Docker Compose
- Git, curl und OpenSSL
- Freier TCP-Port 8080
- Internetzugang für den Image-Download

Der lokale Integrationstest wurde auf Ubuntu 24.04.5 LTS über SSH durchgeführt.

### 9.2 Repository und Umgebungsvariablen

```bash
git clone https://github.com/MarcG-and/Modul169_MFMSMNM_AlpineService.git ~/alpineservice-portal
cd ~/alpineservice-portal
test -e .env || cp .env.example .env
```

Die Datei `.env.example` enthält den Registry-Namensraum und die Anwendungsversion:

```env
REGISTRY_USER=marcg-and
APP_VERSION=1.0.0
```

### 9.3 Secrets vorbereiten

Vor der erstmaligen Installation prüfen, ob bereits Secret-Dateien oder Datenbank-Volumes vorhanden sind.

```bash
ls -la secrets/
sudo docker volume ls
```

Nur bei einer Neuinstallation ohne bestehende Secrets und ohne vorhandenes Projektvolume:

```bash
mkdir -p secrets
chmod 0700 secrets
(umask 077; openssl rand -hex 32 | tr -d '\n' > secrets/db_admin_password; openssl rand -hex 32 | tr -d '\n' > secrets/db_app_password)
chmod 0444 secrets/db_admin_password secrets/db_app_password
```

Die Passwörter werden lokal generiert und niemals in Git veröffentlicht.

### 9.4 Docker Compose

Die zentrale Datei `compose.yaml` verwaltet die drei Dienste:

| Service | Netzwerk | CPU-Limit | RAM-Limit |
|---|---|---|---|
| web | frontend-net | 0.25 | 64 MB |
| api | frontend-net, backend-net | 0.50 | 256 MB |
| db | backend-net | 0.50 | 256 MB |

Die Datenbank verwendet das persistente Volume `db-data`.
Die Startreihenfolge wird über Healthchecks und `depends_on` gesteuert.

### 9.5 Images bauen und Anwendung starten

```bash
sudo docker compose config -q
sudo docker compose build --pull
sudo docker compose up -d --no-build --pull never --wait
sudo docker compose ps
```

### 9.6 Funktionsprüfung

```bash
curl -fsS http://127.0.0.1:8080/health
curl -fsS http://127.0.0.1:8080/api/health
```

Die Webseite ist auf dem Docker-Host unter http://127.0.0.1:8080 erreichbar.

### 9.7 Testergebnis C01

- Datum: 07.12.2026
- Compose-Commit: `c00f85b`
- Compose-Validierung: erfolgreich
- Image-Build: 3 von 3 erfolgreich
- Containerstatus: 3 von 3 Healthy
- Webseite, Web-Healthcheck und API-Healthcheck: HTTP 200

**Status: BESTANDEN**

Testnachweis: [C01.txt](evidence/C01.txt)

**Visuelle Testnachweise C01**

![Erfolgreicher Docker-Image-Build](evidence/C01-build.png)

*Abbildung C01-1: Erfolgreicher Build aller drei Images mit Version 1.0.0.*

![Docker-Containerstatus](evidence/C01-containers.png)

*Abbildung C01-2: Alle drei Container laufen mit dem Status Healthy.*

![Web- und API-Erreichbarkeit](evidence/C01-health.png)

*Abbildung C01-3: Erfolgreiche HTTP-200-Antworten der Webseite und der Health-Endpunkte.*

## 10. Registry und Re-Deploy

### 10.1 GitHub Container Registry

Die Images werden in der GitHub Container Registry (GHCR) versioniert bereitgestellt.

| Image | Version |
|---|---|
| ghcr.io/marcg-and/alpineservice-web | 1.0.0, 1.0.1 |
| ghcr.io/marcg-and/alpineservice-api | 1.0.0, 1.0.1 |
| ghcr.io/marcg-and/alpineservice-db | 1.0.0, 1.0.1 |

Bereits veröffentlichte Release-Tags werden nicht überschrieben.
Bei Änderungen wird eine neue Versionsnummer vergeben.

### 10.2 Veröffentlichung

Die Erstveröffentlichung wird mit Marc koordiniert. Die Images werden als öffentliche Packages bereitgestellt und mit dem Projekt-Repository verknüpft.

Zugangstokens und Secrets dürfen nicht veröffentlicht werden.

**Status: Registry-Veröffentlichung erfolgreich.**

- Erstveröffentlichung 1.0.0 durch Marc
- Veröffentlichung 1.0.1 durch Saathujan
- Datum: 07.12.2026
- Build-Commit: `7412f0e85bc5262136ea5a157bba3e6b5dd802b3`
- Build und Push: 3 von 3 erfolgreich

#### Image-Digests der Version 1.0.1

| Service | SHA256-Digest |
|---|---|
| API | `sha256:26ecadee0aae8ca9d2c4cb8e91f54c21b9d1b07e18928705b829422aeba5a426` |
| DB | `sha256:c786f9e97aa872f40d2a4374a5c91dd8ad2b1b5d10e0def9dcf6b3f7a167aafd` |
| Web | `sha256:b3f99654cb86e6b1d035de2347fd6959b52462f7d7050a054571c4838d248ea1` |

Registry-Push und Digest-Prüfung erfolgreich.
Pull- und Re-Deploy-Tests stehen noch aus.


**Visuelle Testnachweise C02**

![Erfolgreicher GHCR-Push](evidence/13_GHCR_Push_1.0.1.png)

*Abbildung C02-1: Erfolgreicher Build und Push aller drei Images der Version 1.0.1.*

![GHCR Image-Digests](evidence/14_GHCR_Image_Digests.png)

*Abbildung C02-2: Verifikation der veröffentlichten Image-Digests und des Build-Commits.*


![Git-Release-Tag](evidence/15_Git_Release_Tag.png)

*Abbildung C02-3: Veröffentlichung und Verifikation des Git-Release-Tags v1.0.1.*

### 10.3 Re-Deploy

Nach erfolgreicher Veröffentlichung werden die Images auf einer zweiten lokalen Ubuntu-VM heruntergeladen und ohne erneuten Build gestartet.

```bash
sudo env REGISTRY_USER=marcg-and APP_VERSION=1.0.1 docker compose pull
sudo env REGISTRY_USER=marcg-and APP_VERSION=1.0.1 docker compose up -d --wait --no-build --pull never
sudo docker compose ps
```

### 10.4 Testübersicht

| Test-ID | Beschreibung | Status |
|---|---|---|
| C01 | Syntax, Build und Start | BESTANDEN |
| C02 | Registry-Push, Digests und Pull | OFFEN |
| C03 | Re-Deploy auf zweiter VM | OFFEN |

C02 und C03 werden gemeinsam mit Nicolas abgeschlossen. Die Registry-Digests sind dokumentiert. Der Git-Release-Tag `v1.0.1` wurde veröffentlicht und dem Build-Commit zugeordnet.

## 11. Monitoring

**Verantwortlich:** Marco Sbroglia, Nicolas Lehner · **Branch:** `feature/monitoring`

### 11.1 Healthchecks

Jeder Dienst prüft sich alle 10 Sekunden selbst. Nach 5 Fehlversuchen
gilt der Container als `unhealthy`. Die Startreihenfolge `db` → `api` →
`web` wird über `depends_on` mit `condition: service_healthy` gesteuert.

| Dienst | Prüfung im Container | Gesund, wenn | Startzeit |
| --- | --- | --- | ---: |
| `web` | `wget` auf `http://127.0.0.1:8080/health` | HTTP 200 | 10 s |
| `api` | Python-Aufruf auf `http://127.0.0.1:5000/api/health` | HTTP 200 (`{"status":"ok"}`) | 15 s |
| `db` | `pg_isready -U postgres -d alpineservice` | Datenbank nimmt Verbindungen an | 30 s |

Alle Dienste: `interval: 10s`, `timeout: 3s`, `retries: 5`.
Ist die Datenbank nicht erreichbar, liefert `/api/health` HTTP 503 und
`api` wird nach rund 50 Sekunden `unhealthy` (siehe A03).

### 11.2 Ressourcenlimits

| Dienst | CPU-Limit | RAM-Limit | Gemessen (Leerlauf) | Begründung |
| --- | ---: | ---: | ---: | --- |
| `web` | 0.25 | 64 MiB | ca. 3 MiB | NGINX liefert nur statische Dateien aus und leitet weiter. |
| `api` | 0.50 | 256 MiB | ca. 46 MiB | Python mit Gunicorn braucht am meisten RAM, Reserve für Lastspitzen. |
| `db` | 0.50 | 256 MiB | ca. 25 MiB | PostgreSQL braucht Puffer für Abfragen, Reserve für wachsende Daten. |
| **Total** | **1.25** | **576 MiB** | **ca. 74 MiB** | Passt auf eine kleine VM mit 2 vCPU. |

Unter Last lief `api` mit rund 48 % CPU an ihrem Limit von 0.50. Das Limit greift also.
Die Limits verhindern, dass ein fehlerhafter Dienst die ganze VM blockiert.
Überschreitet ein Container sein RAM-Limit, beendet ihn der Kernel.
`restart: unless-stopped` startet ihn danach automatisch neu.

### 11.3 Logs

Alle Dienste schreiben ihre Logs auf die Standardausgabe. Docker speichert
sie mit dem Log-Treiber `json-file`. Die Logs werden mit
`docker compose logs` gelesen (Befehle in Kapitel 12.2).
Passwörter erscheinen nicht in den Logs.

### 11.4 Testbefehle

Alle Befehle aus der Repo-Wurzel bei laufendem Stack.

```bash
mkdir -p evidence/06-monitoring
```

#### M01 – Healthchecks (Marco)

```bash
{
  date
  sudo docker compose ps --format "table {{.Service}}\t{{.Status}}"
  curl -fsS -i http://127.0.0.1:8080/health; echo
  curl -fsS -i http://127.0.0.1:8080/api/health; echo
} 2>&1 | tee evidence/06-monitoring/M01_health.txt
```

#### M02 – Ressourcenlimits (Nicolas)

```bash
{
  date
  sudo docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}"
  for c in $(sudo docker compose ps -q); do
    sudo docker inspect --format '{{.Name}} RAM={{.HostConfig.Memory}} CPU={{.HostConfig.NanoCpus}} Restart={{.HostConfig.RestartPolicy.Name}}' "$c"
  done
} 2>&1 | tee evidence/06-monitoring/M02_limits.txt
```

`RAM` steht in Bytes (`67108864` = 64 MiB, `268435456` = 256 MiB),
`CPU` in Nano-CPUs (`250000000` = 0.25, `500000000` = 0.50).

#### M03 – Logs (Nicolas)

```bash
{
  date
  sudo docker compose logs --tail 15 web
  sudo docker compose logs --tail 15 api
  sudo docker compose logs --tail 15 db
} 2>&1 | tee evidence/06-monitoring/M03_logs.txt
```

### 11.5 Testprotokoll

| ID / Datum / Person | Befehl / Soll | Ist / Status / Beleg |
| --- | --- | --- |
| M01 / 08.12.2026 / Marco | `docker compose ps` → alle 3 Dienste `healthy`; `/health` und `/api/health` → HTTP 200 | Alle 3 healthy, beide HTTP 200 / BESTANDEN / [M01_health.txt](evidence/06-monitoring/M01_health.txt) |
| M02 / 09.12.2026 / Nicolas | Limits gemäss 11.2 aktiv, Verbrauch unter Limit, Restart `unless-stopped` | Limits per inspect bestätigt, api unter Last ca. 48 % CPU am Limit 0.50 / BESTANDEN / [M02_limits.txt](evidence/06-monitoring/M02_limits.txt) |
| M03 / 09.12.2026 / Nicolas | Logs aller 3 Dienste lesbar, Restart und down/up ohne Datenverlust | Logs lesbar, nach down/up 4117 Tickets erhalten / BESTANDEN / [M03_logs.txt](evidence/06-monitoring/M03_logs.txt) |

### 11.6 Übergabe

**Absender:** Marco Sbroglia · **Empfänger:** Nicolas Lehner (Stufe 7)

Übergeben werden die geprüften Healthchecks, Limits und Logbefehle sowie
die Betriebsanleitung in Kapitel 12. Nicolas nutzt diese Befehle für
Re-Deploy (C02/C03) und Störungsanalyse.

Offene Punkte:

- Log-Rotation (`logging: max-size`) ist noch nicht in `compose.yaml`
  gesetzt. Für den Schulbetrieb reicht der Standard.

## 12. Betrieb

**Verantwortlich:** Marco Sbroglia · Alle Befehle aus der Repo-Wurzel.

### 12.1 Starten, Stoppen, Status

| Aufgabe | Befehl |
| --- | --- |
| Starten | `sudo docker compose up -d --wait` |
| Status | `sudo docker compose ps` |
| Stoppen (Daten bleiben) | `sudo docker compose down` |
| Einen Dienst neu starten | `sudo docker compose restart api` |
| Webseite prüfen | `curl -fsS http://127.0.0.1:8080/api/health` |

**Achtung:** Nie `docker compose down -v` verwenden. `-v` löscht das
Volume `db-data` und damit alle Tickets.

### 12.2 Logs und Ressourcen

| Aufgabe | Befehl |
| --- | --- |
| Logs aller Dienste | `sudo docker compose logs --tail 50` |
| Logs live verfolgen | `sudo docker compose logs -f api` (Ende mit `Ctrl+C`) |
| RAM und CPU | `sudo docker stats --no-stream` |
| Health-Details | `sudo docker inspect --format '{{json .State.Health}}' alpineservice-api-1` |

### 12.3 Update auf eine neue Version

Die Version steht in `.env` unter `APP_VERSION`.

```bash
nano .env                    # z. B. APP_VERSION=1.0.1
sudo docker compose pull
sudo docker compose up -d --no-build --wait
sudo docker compose images   # zeigt die laufende Version
```

Rollback: In `.env` die alte Version eintragen und die letzten zwei
Befehle wiederholen. Die Daten im Volume bleiben erhalten.
Vor einem Update ein Backup erstellen (Kapitel 13.1).

### 12.4 Secrets erzeugen

Nur bei einer Neuinstallation ohne bestehendes Volume `db-data`
(Details Kapitel 9.3):

```bash
mkdir -p secrets && chmod 0700 secrets
(umask 077; openssl rand -hex 32 | tr -d '\n' > secrets/db_admin_password; openssl rand -hex 32 | tr -d '\n' > secrets/db_app_password)
chmod 0444 secrets/db_admin_password secrets/db_app_password
```

Bestehende Secrets nie neu erzeugen, sonst passt das Passwort nicht mehr
zur Datenbank im Volume.

### 12.5 Häufige Störungen

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| `port is already allocated` (8080) | Ein anderer Container belegt Port 8080 | `sudo docker ps --filter publish=8080` zeigt ihn, dann `sudo docker stop <name>` und neu starten |
| Port 8080 belegt, aber kein Container | Anderes Programm auf dem Host | `sudo ss -ltnp \| grep 8080` zeigt das Programm |
| Dienst bleibt `unhealthy` | Abhängiger Dienst fehlt oder Fehler im Dienst | `sudo docker compose logs <dienst>` lesen, zuerst `db` prüfen |
| Fehler `secret ... not found` | Datei in `secrets/` fehlt | Secrets gemäss 12.4 erzeugen |
| `api` meldet `database_unavailable` | `db` gestoppt oder nicht gesund | `sudo docker compose ps`, dann `sudo docker compose start db` |
| Container startet immer wieder neu | RAM-Limit überschritten | `sudo docker inspect --format '{{.State.OOMKilled}}' <container>`, Limit prüfen |


## 13. Backup/Restore

Verantwortlich: Marko Strainovic. Alle Befehle aus der Repo-Wurzel. Backups bleiben lokal in `backups/` und werden nicht committet (`.gitignore`).

### 13.1 Backup

```bash
mkdir -p backups; chmod 0700 backups
(umask 077; docker compose exec -T db pg_dump -U postgres -d alpineservice -Fc > backups/alpineservice.dump)
test -s backups/alpineservice.dump
docker compose exec -T db pg_restore -l < backups/alpineservice.dump
```

### 13.2 Restore-Test (separate Datenbank)

Vorher Ticketanzahl dokumentieren. Die laufende DB wird nicht überschrieben.

```bash
docker compose exec -T db createdb -U postgres alpine_restore_test
docker compose exec -T db pg_restore -U postgres --exit-on-error -d alpine_restore_test < backups/alpineservice.dump
docker compose exec -T db psql -U postgres -d alpine_restore_test -c "SELECT count(*) FROM public.tickets;"
docker compose exec -T db dropdb -U postgres alpine_restore_test
```

### 13.3 Vollständige Wiederherstellung bei Datenverlust

Ziel und Backup vorher prüfen.

```bash
docker compose stop web api
docker compose exec -T db pg_restore -U postgres --clean --if-exists --exit-on-error -d alpineservice < backups/alpineservice.dump
docker compose start api web
```

Danach Abnahmetest wiederholen (`/api/health`, Ticketliste).

