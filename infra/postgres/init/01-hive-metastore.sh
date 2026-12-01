mkdir -p infra/postgres/init

cat > infra/postgres/init/01-hive-metastore.sh <<'EOF'
#!/bin/bash
set -Eeuo pipefail

echo "[hive-init] Initializing Hive Metastore schema 2.3.0..."

: "${POSTGRES_USER:?POSTGRES_USER is required}"
: "${POSTGRES_DB:?POSTGRES_DB is required}"

# The main Hive SQL script includes the transaction schema
# using a relative psql \i command, so we run it from /schema.
cd /schema

psql \
  --username "$POSTGRES_USER" \
  --dbname "$POSTGRES_DB" \
  --no-password \
  --set ON_ERROR_STOP=1 \
  --file hive-schema-2.3.0.postgres.sql

echo "[hive-init] Hive Metastore schema initialized successfully."
EOF

chmod +x infra/postgres/init/01-hive-metastore.sh