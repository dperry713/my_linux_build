#!/bin/bash
# GhostOS Configuration Script
# ----------------------------

set -e

# Load environment variables
if [ -f .env ]; then
    source .env
fi

echo "Initializing live-build configuration for GhostOS..."

# Ensure we are in the project root
if [ ! -d "config" ]; then
    echo "Error: Directory 'config' not found. Please run from project root."
    exit 1
fi

# Run lb config
# --bootappend-live: apparmor=1 security=apparmor for sandboxing
# --apt-recommends: false to keep system minimal
# --source: true for reproducible build compliance
lb config \
    --mode debian \
    --debian-installer none \
    --architectures "${ARCH:-amd64}" \
    --distribution "${RELEASE:-bookworm}" \
    --archive-areas "main contrib non-free non-free-firmware" \
    --bootappend-live "boot=live components hostname=${IMAGE_HOSTNAME:-ghost} username=${IMAGE_USERNAME:-ghost} noswap toram locales=en_US.UTF-8 keyboard-layouts=us quiet splash apparmor=1 security=apparmor" \
    --iso-application "GhostOS" \
    --iso-publisher "GhostOS Project" \
    --iso-volume "GhostOS_${IMAGE_VERSION:-1.0.0}" \
    --binary-images iso-hybrid \
    --binary-indices true \
    --image-name ghost-os \
    --memtest none \
    --win32-loader false \
    --apt-recommends false \
    --uefi-secure-boot enable \
    --source true

echo "Configuration completed successfully."
