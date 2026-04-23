import hashlib
import bcrypt
import os
import time
from argon2 import PasswordHasher

password = input("Enter a password to hash: ").encode()


def benchmark(name, func):
    start = time.time()
    result = func()
    end = time.time()
    print(f"{name:<15} | {end - start:.6f} seconds")
    return result


print("\n=== Key Stretching Benchmark (with baseline) ===\n")

# ------------------------------
# Baseline: Single SHA-256 hash
# ------------------------------


def run_baseline_sha256():
    return hashlib.sha256(password).digest()


benchmark("SHA-256 (raw)", run_baseline_sha256)

# ------------------------------
# PBKDF2
# ------------------------------


def run_pbkdf2():
    salt = os.urandom(16)
    return hashlib.pbkdf2_hmac(
        'sha256',
        password,
        salt,
        100_000  # demo iteration count
    )


benchmark("PBKDF2", run_pbkdf2)

# ------------------------------
# bcrypt
# ------------------------------


def run_bcrypt():
    return bcrypt.hashpw(password, bcrypt.gensalt(rounds=12))


benchmark("bcrypt", run_bcrypt)

# ------------------------------
# scrypt
# ------------------------------


def run_scrypt():
    salt = os.urandom(16)
    return hashlib.scrypt(
        password,
        salt=salt,
        n=2**14,
        r=8,
        p=1,
        dklen=32
    )


benchmark("scrypt", run_scrypt)

# ------------------------------
# Argon2
# ------------------------------
ph = PasswordHasher(time_cost=2, memory_cost=102400, parallelism=8)


def run_argon2():
    return ph.hash(password.decode())


benchmark("Argon2", run_argon2)

print("\nBenchmark complete.\n")
