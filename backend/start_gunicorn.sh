#!/bin/bash

# Gunicorn startup script for ERP-Shalon backend

# Activate virtual environment
source ven/bin/activate

# Run gunicorn with our configuration
echo "Starting ERP-Shalon backend with Gunicorn (6 workers)..."
gunicorn -c gunicorn_config.py app:app
