# key_streching_demo

A small demo that benchmarks several key-stretching / password-hashing methods in Python.

The repository contains a single script, `main.py`, that measures execution time for various algorithms (SHA-256 baseline, PBKDF2, bcrypt, scrypt, and Argon2) so you can compare how they perform on your machine.

**Contents**

- `main.py`: Benchmark script for multiple key-stretching algorithms.
- `requirements.txt`: Python dependencies used by the demo.

**Requirements**

- Python 3.8+ recommended
- A virtual environment (recommended)

**Install**
Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Run**
Run the benchmark script:

```bash
python main.py
```

The script prints timings for each algorithm. It uses a short demo iteration counts and parameters (suitable for demonstration). For production use, use stronger parameters appropriate for your threat model and hardware.

**Notes**

- `main.py` uses `argon2-cffi`, `bcrypt`, and Python's `hashlib` (PBKDF2 + scrypt) to run the comparisons.
- The parameters in the script (iteration counts, memory cost, etc.) are set for demo/benchmark convenience. Increase them when using these algorithms for real password hashes.

**License**
MIT — feel free to copy and adapt this demo.

**Author / Contact**
Created for demonstration purposes.
