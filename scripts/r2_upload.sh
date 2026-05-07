#!/usr/bin/env bash
# scripts/r2_upload.sh
# Usage: r2_upload.sh <local_file> <slug> <version> <filename>
# Uploads to s3://openclaw-jeff-obsidian/jujubit/cpp-csl/<slug>/<version>/<filename>
# Prints public URL to stdout.
set -euo pipefail

LOCAL_FILE="$1"
SLUG="$2"
VERSION="$3"
FILENAME="$4"

ENDPOINT="https://9208ec43eec425bdc78e507bb3819360.r2.cloudflarestorage.com"
BUCKET="openclaw-jeff-obsidian"
PUB_PREFIX="https://pub-3ffb17ad444640baae764bb0eb0d16c9.r2.dev"

S3_PATH="jujubit/cpp-csl/${SLUG}/${VERSION}/${FILENAME}"

aws s3 cp "$LOCAL_FILE" "s3://${BUCKET}/${S3_PATH}" \
  --profile r2-s3 \
  --endpoint-url "$ENDPOINT" \
  --acl public-read \
  >&2

echo "${PUB_PREFIX}/${S3_PATH}"
