#!/bin/sh
# Erstellt die API-Rolle alpineuser, legt das Schema an und vergibt die Rechte.
# Laeuft nur einmal beim ersten Start mit leerem Volume.
# Kein set -x und kein echo des Passworts!
set -eu

APP_PASSWORD_FILE=/run/secrets/db_app_password
if [ ! -s "$APP_PASSWORD_FILE" ]; then
    echo "init.sh: $APP_PASSWORD_FILE fehlt oder ist leer" >&2
    exit 1
fi

APP_PASSWORD="$(cat "$APP_PASSWORD_FILE")"
export APP_PASSWORD

psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<'EOSQL'
\getenv app_password APP_PASSWORD
CREATE ROLE alpineuser LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD :'app_password';
EOSQL

unset APP_PASSWORD

psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
     -f /opt/alpine/init.sql

psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<'EOSQL'
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT CONNECT ON DATABASE alpineservice TO alpineuser;
GRANT USAGE ON SCHEMA public TO alpineuser;
GRANT SELECT, INSERT ON public.tickets TO alpineuser;
GRANT USAGE ON SEQUENCE public.tickets_id_seq TO alpineuser;
EOSQL

echo "init.sh: Rolle alpineuser, Tabelle tickets und Rechte erstellt"
