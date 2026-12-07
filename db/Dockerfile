# Datenbank-Image fuer das AlpineService Portal
# Offizielles PostgreSQL-Image, fester Release-Zweig 16 (kein latest)
FROM postgres:16-alpine

# Auch TCP-Verbindungen ueber 127.0.0.1 brauchen ein Passwort (Standard waere "trust")
ENV POSTGRES_INITDB_ARGS="--auth-host=scram-sha-256"

# Schema liegt ausserhalb von initdb.d, damit es nur ueber init.sh ausgefuehrt wird
COPY init.sql /opt/alpine/init.sql

# init.sh laeuft beim ersten Start mit leerem Volume automatisch
COPY init.sh /docker-entrypoint-initdb.d/10-init.sh
RUN chmod 0755 /docker-entrypoint-initdb.d/10-init.sh \
 && chmod 0644 /opt/alpine/init.sql

# Keine Passwoerter im Image: sie kommen zur Laufzeit als Secret-Dateien
# (/run/secrets/db_admin_password und /run/secrets/db_app_password)
