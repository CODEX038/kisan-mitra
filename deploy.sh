#!/usr/bin/env bash
# One-command Cloud Run deploy (Day 5 deployability).
# Prereqs: gcloud CLI authed, a GCP project, GOOGLE_API_KEY set locally.
set -euo pipefail
PROJECT="${1:?usage: ./deploy.sh <gcp-project-id> <region>}"
REGION="${2:-asia-south1}"   # Mumbai region, close to Indian users
gcloud run deploy kisan-mitra \
  --source . \
  --project "$PROJECT" \
  --region "$REGION" \
  --allow-unauthenticated \
  --set-env-vars "GOOGLE_API_KEY=${GOOGLE_API_KEY},GOOGLE_GENAI_USE_VERTEXAI=0"
