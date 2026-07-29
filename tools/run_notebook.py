#!/usr/bin/env python3
"""Execute a notebook headlessly and save outputs in place, for a quick 'run both and compare'
without leaving the terminal. Wraps jupyter nbconvert.

    python tools/run_notebook.py tasks/003_eda_customer_churn/work.ipynb
    python tools/run_notebook.py tasks/003_eda_customer_churn/solution_revealed.ipynb
"""
import subprocess
import sys


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python tools/run_notebook.py <path/to/notebook.ipynb>")
    nb_path = sys.argv[1]
    cmd = [
        sys.executable, "-m", "jupyter", "nbconvert",
        "--to", "notebook", "--execute", "--inplace",
        "--ExecutePreprocessor.timeout=120",
        nb_path,
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
