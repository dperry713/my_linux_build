#!/bin/bash
# GhostOS Clean Script
# --------------------

set -e

echo "Cleaning GhostOS build environment..."

# Run lb clean --purge to remove all artifacts
lb clean --purge

# Remove output directory
rm -rf output/
rm -rf .build/

echo "Clean completed."
