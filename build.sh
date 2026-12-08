#!/usr/bin/env bash
set -o errexit

# Install Python dependencies.
python -m pip install -r requirements.txt

# Prepare static files.
python manage.py collectstatic --noinput

# Apply database migrations.
python manage.py migrate --noinput