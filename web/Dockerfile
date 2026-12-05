
# ==================================================
# AlpineService Portal
# Modul 169 - LB3
# Dockerfile: Webserver und Reverse Proxy
# Verantwortlich: Francesco Messina
# ==================================================


# 1. Basisimage definieren.
# Alpine Linux benötigt wenig Speicherplatz.
# Die unprivileged Variante betreibt NGINX ohne Root-Rechte.
FROM nginxinc/nginx-unprivileged:1.28-alpine


# 2. Eigene NGINX-Konfiguration in das Image kopieren.
# Die Standardkonfiguration wird dadurch ersetzt.
COPY nginx.conf /etc/nginx/conf.d/default.conf


# 3. Statische Webdateien in das Webserver-Verzeichnis kopieren.
# NGINX stellt diese Dateien dem Browser zur Verfügung.
COPY index.html /usr/share/nginx/html/index.html
COPY style.css /usr/share/nginx/html/style.css
COPY app.js /usr/share/nginx/html/app.js


# 4. Internen HTTP-Port des Containers dokumentieren.
# EXPOSE veröffentlicht noch keinen Port am Host.
EXPOSE 8080


# 5. Der Startbefehl und der Non-Root-Benutzer werden
# vom NGINX-Basisimage übernommen.
