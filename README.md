# MLOps Batch Job - Task 0
This project is a minimal MLOps-style batch job that computes a rolling mean and generates trading signals based on OHLCV data.

## Features
- **Reproducibility:** Seeded random operations and YAML-based configuration.
- **Observability:** Detailed logging in `run.log` and structured output in `metrics.json`.
- **Containerized:** Ready to run via Docker.

## Local Execution
To run the script locally, install dependencies and execute the CLI:
```bash
pip install -r requirements.txt
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log