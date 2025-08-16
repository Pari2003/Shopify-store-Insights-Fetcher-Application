#!/bin/bash
# This script runs the FastAPI application using Uvicorn

# Navigate to the src directory
cd src

# Run the FastAPI application
uvicorn main:app --host 0.0.0.0 --port 8000 --reload