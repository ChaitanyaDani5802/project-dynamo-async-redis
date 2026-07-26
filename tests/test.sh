#!/bin/bash
redis-server --daemonize yes
sleep 1
python3 -m pytest /tests/test_concurrency.py