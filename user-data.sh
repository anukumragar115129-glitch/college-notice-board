#!/bin/bash
# Paste into the Launch Template "User data" box AFTER replacing the CHANGE values.
# Never commit your real values to GitHub.
apt update && apt install -y python3-venv git
git clone https://github.com/anukumragar115129-glitch/college-notice-board.git /opt/app
cd /opt/app && python3 -m venv venv && venv/bin/pip install -r requirements.txt
export DB_HOST=CHANGE-rds-endpoint DB_PASSWORD='CHANGE-db-password'
export S3_BUCKET=CHANGE-bucket-name ADMIN_PASSWORD='CHANGE-admin-password'
export LOAD_TEST=1
venv/bin/gunicorn -w 4 -b 0.0.0.0:8000 app:app --daemon
