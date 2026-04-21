import pandas as pd
import numpy as np
import yaml
import json
import logging
import time
import argparse
import sys
import os

def setup_logging(log_file):
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(sys.stdout)
        ]
    )

def main():
    # 1. Argument Parsing (No hard-coded paths!)
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--config', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--log-file', required=True)
    args = parser.parse_args()

    start_time = time.time()
    setup_logging(args.log_file)
    logging.info("Job started")

    try:
        # 2. Load and Validate Config
        with open(args.config, 'r') as f:
            config = yaml.safe_load(f)
        
        seed = config.get('seed', 42)
        window = config.get('window', 5)
        version = config.get('version', 'v1')
        np.random.seed(seed)
        logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")

        # 3. Load Dataset
        if not os.path.exists(args.input):
            raise FileNotFoundError(f"Input file {args.input} not found")
        
        df = pd.read_csv(args.input)
        if 'close' not in df.columns:
            raise KeyError("Column 'close' missing from dataset")
        
        logging.info(f"Loaded dataset with {len(df)} rows")

        # 4. Rolling Mean & Signal Generation
        # Signal = 1 if close > rolling_mean, else 0
        df['rolling_mean'] = df['close'].rolling(window=window).mean()
        df['signal'] = (df['close'] > df['rolling_mean']).astype(int)
        
        # Handle the NaNs at the start by filling with 0 (consistent approach)
        df['signal'] = df['signal'].fillna(0)
        logging.info("Rolling mean and signal generation complete")

        # 5. Metrics Calculation
        latency_ms = (time.time() - start_time) * 1000
        metrics = {
            "version": version,
            "rows_processed": len(df),
            "metric": "signal_rate",
            "value": float(df['signal'].mean()),
            "latency_ms": round(latency_ms, 2),
            "seed": seed,
            "status": "success"
        }

        with open(args.output, 'w') as f:
            json.dump(metrics, f, indent=4)
        
        print(json.dumps(metrics)) # Print to stdout as required
        logging.info("Job finished successfully")

    except Exception as e:
        error_msg = str(e)
        logging.error(f"Error occurred: {error_msg}")
        error_json = {"version": "v1", "status": "error", "error_message": error_msg}
        with open(args.output, 'w') as f:
            json.dump(error_json, f, indent=4)
        sys.exit(1)

if __name__ == "__main__":
    main()