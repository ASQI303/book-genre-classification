#!/usr/bin/env bash
# This tells the system to use bash to interpret this script

# Safety flags - these make your script more robust:
set -euo pipefail
# -e: Exit immediately if any command fails (no silent failures)
# -u: Treat unset variables as errors (catch typos)
# -o pipefail: Ensure pipeline commands fail properly (detect failures in pipes)
# Why these flags matter: Without these flags, your script might continue running even after errors occur, leading to inconsistent or corrupted results. 
# This is especially critical for data processing scripts!
#!/bin/bash

echo "=== Git Workflow ==="

echo
echo "Current branch:"
git branch --show-current

echo
echo "Current changes:"
git status --short

echo
read -p "Continue and stage all changes? (y/n): " answer

if [ "$answer" != "y" ]; then
    echo "Cancelled."
    exit 0
fi

git add .

echo
echo "=== Staged changes ==="
git diff --cached --stat

echo
read -p "Commit message: " message

if [ -z "$message" ]; then
    echo "Commit message cannot be empty."
    exit 1
fi

git commit -m "$message"

if [ $? -ne 0 ]; then
    echo "Commit failed."
    exit 1
fi

echo
echo "=== Pushing ==="

git push -u origin "$(git branch --show-current)"

if [ $? -ne 0 ]; then
    echo "Push failed."
    exit 1
fi

echo
echo "=== Done! ==="
echo "Your branch has been pushed."
echo "Now create a Pull Request."