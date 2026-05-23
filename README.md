# MRV Mission Analyzer

Simple FastAPI backend prototype for environmental mission monitoring and sensor validation.

## Features

- Sensor mission ingestion
- CO2 and temperature validation
- Risk-level classification
- Mission tracking
- Operational API endpoints
- Swagger documentation

## Stack

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic

## Run locally

```bash
uvicorn app.main:app --reload