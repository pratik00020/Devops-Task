#!/bin/bash

set -e

cd /app

# Fix dependency issue
sed -i 's/pydantic==2.0.0/pydantic==1.10.7/' requirements.txt

pip install --no-cache-dir -r requirements.txt

# Fix logging env variable
export LOG_FILE=/app/app.log

# Fix app bug
sed -i 's/data\["message"\]/data["status"]/g' app.py

# Fix CI pipeline
sed -i 's/python-version: "3.9"/python-version: "3.12"/g' .github/workflows/ci.yml

# Fix FastAPI run command in CI
sed -i 's/python app.py/uvicorn app:app --host 0.0.0.0 --port 8000 \& sleep 5/g' .github/workflows/ci.yml

# Start app locally for tests
uvicorn app:app --host 0.0.0.0 --port 8000 &

sleep 5
