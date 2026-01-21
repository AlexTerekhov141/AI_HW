"""CLI entry point for hh_pipeline.

Usage: python app.py path/to/hh.csv
"""
import sys
import pandas as pd
import numpy as np
from pipeline.data_pipeline import run_pipeline
from pathlib import Path

def main():
    if len(sys.argv) != 2:
        print("Usage: python app.py path/to/hh.csv")
        sys.exit(1)

    csv_path = Path(sys.argv[1])
    out_x = csv_path.with_name('x_data.npy')
    out_y = csv_path.with_name('y_data.npy')
    df = pd.read_csv(csv_path)

    x, y = run_pipeline(df)

    np.save(out_x, x)
    np.save(out_y, y)
    print(f"Saved x_data.npy and y_data.npy")

if __name__ == "__main__":
    main()
