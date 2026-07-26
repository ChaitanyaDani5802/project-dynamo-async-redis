# project-dynamo-async-redis

Harbor benchmark task testing async Redis cache invalidation and concurrency handling in FastAPI.

## Task Overview

This benchmark evaluates autonomous agents on resolving data race conditions between database operations and cache updates under high concurrency.

## Directory Structure

```text
D:\PROJECT-DYNAMO-ASYNC-REDIS
│   instruction.md       # Task description for benchmark runners
│   task.toml            # Harbor configuration
│
├───app                  # Target application
│       cache.py
│       database.py
│       main.py
│       requirements.txt
│       __init__.py
│
├───environment          # Container setup
│       Dockerfile
│
├───solution             # Oracle reference solution
│       solve.sh
│
└───tests                # Task verifier
        test.sh
        test_concurrency.py
