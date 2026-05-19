#!/bin/bash
# Скрипт автозапуску для Linux/macOS

cd "$(dirname "$0")/.."
python3 run.py &

echo "Bot started in background mode"
echo "PID: $!"
