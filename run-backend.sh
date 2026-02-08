#!/bin/bash
# Script to run backend server for integration testing

cd $(dirname "$0")/backend
source venv/bin/activate
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload