#!/bin/bash
source backend/venv/bin/activate
pip install fastapi "uvicorn[standard]" SQLAlchemy psycopg2-binary
