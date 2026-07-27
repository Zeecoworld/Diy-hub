#!/usr/bin/env bash
set -o errexit

python manage.py migrate --noinput
gunicorn diyhub_project.wsgi:application --bind 0.0.0.0:$PORT --workers 3
