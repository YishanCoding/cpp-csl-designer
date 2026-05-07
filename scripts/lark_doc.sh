#!/usr/bin/env bash
# scripts/lark_doc.sh
# Usage:
#   lark_doc.sh create <title> <markdown_file>    -> prints doc URL
#   lark_doc.sh update <doc_token> <markdown_file>
set -euo pipefail

ROOT_FOLDER="JYkBft85xlLkVQdpan3ceBDEn6g"
ACTION="$1"

case "$ACTION" in
  create)
    TITLE="$2"
    MD_FILE="$3"
    lark-cli docs create \
      --folder-token "$ROOT_FOLDER" \
      --title "$TITLE" \
      --content-file "$MD_FILE" \
      --content-type markdown \
      --output url
    ;;
  update)
    DOC_TOKEN="$2"
    MD_FILE="$3"
    lark-cli docs update \
      --doc-token "$DOC_TOKEN" \
      --content-file "$MD_FILE" \
      --content-type markdown
    ;;
  *)
    echo "usage: $0 create <title> <md_file> | update <doc_token> <md_file>" >&2
    exit 1
    ;;
esac
