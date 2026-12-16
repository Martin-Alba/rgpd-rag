#!/bin/sh
# Creates rgpd_reader, the database user the API connects as: it can read the index, not
# change it. `rgpd-rag index` grants it access to the tables it creates.
#
# PostgreSQL runs this once, when the database volume is first created. For a database created
# before this file existed, run it by hand:
#   docker compose up -d db && docker compose exec db sh /docker-entrypoint-initdb.d/10-read-only-user.sh
set -e
psql -v ON_ERROR_STOP=1 -v password="${READER_PASSWORD:-rgpd_reader}" \
    --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<'SQL'
SELECT 'CREATE ROLE rgpd_reader LOGIN'
WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'rgpd_reader') \gexec
ALTER ROLE rgpd_reader PASSWORD :'password';
GRANT USAGE ON SCHEMA public TO rgpd_reader;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO rgpd_reader;
-- Keep the reader out of the maintenance databases (it only needs this one). Superusers,
-- which own and index the data, are unaffected.
REVOKE CONNECT ON DATABASE postgres FROM PUBLIC;
REVOKE CONNECT ON DATABASE template1 FROM PUBLIC;
SQL
