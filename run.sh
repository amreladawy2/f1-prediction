#!/usr/bin/env bash
# Pit Wall - one-command start on macOS / Linux. First run installs everything, later runs start at once.
set -e
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  echo "Creating the Python 3.10 environment ..."
  python3.10 -m venv .venv
  .venv/bin/pip install --upgrade pip
  .venv/bin/pip install -r requirements.txt
fi
if [ ! -f config.txt ]; then
  cp config.example.txt config.txt
  echo "config.txt was created: fill in the Neo4j connection and your API keys, then run ./run.sh again."
  exit 0
fi
exec .venv/bin/streamlit run app.py --server.port 8501
