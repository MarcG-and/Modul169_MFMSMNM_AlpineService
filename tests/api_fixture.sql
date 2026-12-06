-- ==================================================
-- AlpineService Portal - temporaere Test-DB fuer die API
-- Verantwortlich: Martin Reisbacher
--
-- NUR Entwicklungstest (Konzept Kap. 9). Wird durch das finale
-- DB-Image von Marko (db/) ersetzt. Das Passwort dev-only-app ist
-- absichtlich nicht produktiv.
--
-- Ausfuehren als postgres in der Datenbank alpineservice:
--   docker exec -i alpine-db-fixture psql -v ON_ERROR_STOP=1 \
--     -U postgres -d alpineservice < tests/api_fixture.sql
-- ==================================================

-- Anwendungsrolle ohne Superuser-/CREATEDB-/CREATEROLE-Rechte
CREATE ROLE alpineuser LOGIN PASSWORD 'dev-only-app'
    NOSUPERUSER NOCREATEDB NOCREATEROLE;

-- Schema gemaess Konzept Kap. 6 (identisch mit db/init.sql)
CREATE TABLE public.tickets (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title VARCHAR(150) NOT NULL CHECK (length(btrim(title)) > 0),
    description TEXT NOT NULL CHECK (length(btrim(description)) BETWEEN 1 AND 2000),
    status VARCHAR(20) NOT NULL DEFAULT 'open' CHECK (status = 'open'),
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Rechte gemaess Konzept Kap. 6: nur SELECT/INSERT, kein UPDATE/DELETE/DDL
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT CONNECT ON DATABASE alpineservice TO alpineuser;
GRANT USAGE ON SCHEMA public TO alpineuser;
GRANT SELECT, INSERT ON public.tickets TO alpineuser;
GRANT USAGE ON SEQUENCE public.tickets_id_seq TO alpineuser;
