#!/usr/bin/env bash

# Start FastAPI application on Render
# Render provides the PORT environment variable

uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-10000}
