#!/bin/bash
echo "=== My Linux System Info ==="
echo "Date: $(date)"
echo "User: $(whoami)"
echo "Current Folder: $(pwd)"
echo "Python Version: $(python3 --version)"
echo "Disk Usage:"
df -h /workspaces
