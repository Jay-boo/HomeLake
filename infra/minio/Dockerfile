# --------------------------------------------------
# Stage 1: Build MinIO and MinIO Client
# --------------------------------------------------
FROM golang:1.24.8-alpine AS builder

ARG MINIO_VERSION=RELEASE.2025-10-15T17-29-55Z
ARG MC_VERSION=RELEASE.2025-08-13T08-35-41Z

RUN apk add --no-cache git

RUN mkdir -p /out

# Build MinIO server
WORKDIR /build/minio

RUN git clone \
    --depth 1 \
    --branch ${MINIO_VERSION} \
    https://github.com/minio/minio.git .

RUN CGO_ENABLED=0 \
    GOOS=linux \
    go build \
    -tags kqueue \
    -trimpath \
    -o /out/minio .

# Build MinIO Client
WORKDIR /build/mc

RUN git clone \
    --depth 1 \
    --branch ${MC_VERSION} \
    https://github.com/minio/mc.git .

RUN CGO_ENABLED=0 \
    GOOS=linux \
    go build \
    -trimpath \
    -o /out/mc .

# --------------------------------------------------
# Stage 2: Runtime
# --------------------------------------------------
FROM alpine:3.21

RUN apk add --no-cache ca-certificates tzdata \
    && addgroup -S minio \
    && adduser -S -G minio minio

COPY --from=builder /out/minio /usr/local/bin/minio
COPY --from=builder /out/mc /usr/local/bin/mc

COPY --chmod=755 init-bucket.sh /usr/local/bin/init-bucket.sh

RUN mkdir -p /data \
    && chown -R minio:minio /data

USER minio

EXPOSE 9000 9001

VOLUME ["/data"]

ENTRYPOINT ["minio"]

CMD ["server", "/data", "--console-address", ":9001"]