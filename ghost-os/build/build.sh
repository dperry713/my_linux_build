#!/bin/bash
# GhostOS Build Script
# --------------------

set -e

# Load environment variables
if [ -f .env ]; then
    source .env
fi

echo "Starting GhostOS Build process..."

# Check if running as root
if [ "$EUID" -ne 0 ]; then
  echo "Please run as root (or with sudo)"
  exit 1
fi

# Run the build
# We use lb build to generate the ISO
lb build

# Move output to output directory
mkdir -p output
mv *.iso output/ 2>/dev/null || echo "No ISO found to move."
mv *.contents output/ 2>/dev/null || true
mv *.zsync output/ 2>/dev/null || true

echo "Build process completed. Check the 'output/' directory."
