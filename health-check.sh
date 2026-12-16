#!/bin/bash
echo "=== SERVER HEALTH REPORT ==="
date
echo "--- Uptime & Load ---"
uptime
echo "--- Memory (RAM) ---"
free -h
echo "--- Disk Space ---"
df -h /
