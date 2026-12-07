-- Schema des AlpineService Portals (Konzept Kap. 6)
-- Laeuft nur einmal auf einem frischen Volume. Keine Demo-Daten, keine Passwoerter.
CREATE TABLE public.tickets (
    id          INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title       VARCHAR(150) NOT NULL CHECK (length(btrim(title)) > 0),
    description TEXT         NOT NULL CHECK (length(btrim(description)) BETWEEN 1 AND 2000),
    status      VARCHAR(20)  NOT NULL DEFAULT 'open' CHECK (status = 'open'),
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP
);
