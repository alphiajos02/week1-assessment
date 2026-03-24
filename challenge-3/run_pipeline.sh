#!/bin/bash
set -euo pipefail
if [ ! -f config.env ]; then
    echo "Error: config.env not found"
    exit 1
fi
source config.env
if [ -z "${POSTS_URL:-}" ] || [ -z "${USERS_URL:-}" ] || [ -z "${COMMENTS_URL:-}" ]; then
    echo "Error: required variables missing in config.env"
    exit 1
fi
