#!/bin/bash
while true
do
  echo "--- Guardian: Checking for updates ---"
  python3 hunter.py
  git add .
  git commit -m "Guardian Auto-Sync: Tue Apr 14 20:12:10 IST 2026"
  git push origin main
  echo "--- Guardian: Cloud Sync Done. Sleeping for 5 minutes ---"
  sleep 300
done
