#!/bin/sh

set -eu

: "${MINIO_ROOT_USER:?Missing MINIO_ROOT_USER}"
: "${MINIO_ROOT_PASSWORD:?Missing MINIO_ROOT_PASSWORD}"
: "${MINIO_BUCKET:?Missing MINIO_BUCKET}"

echo "Waiting for MinIO readiness..."

until wget -q --spider http://127.0.0.1:9000/minio/health/ready; do
    sleep 2
done

echo "MinIO is ready."

mc alias set homelake \
    http://127.0.0.1:9000 \
    "$MINIO_ROOT_USER" \
    "$MINIO_ROOT_PASSWORD"

echo "Ensuring bucket ${MINIO_BUCKET} exists..."

mc mb --ignore-existing "homelake/${MINIO_BUCKET}"

echo "Bucket initialization completed."