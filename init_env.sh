#!/usr/bin/env bash
set -e

if [ -f .env ]; then
  echo ".env already exists ✅ (won't overwrite)"
else
  cp .env.example .env
  echo ".env created from .env.example ✅"
  echo "Now edit .env and set real values."
fi
