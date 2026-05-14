#!/bin/bash
# GhostOS Agent Kali Installation Script
# --------------------------------------

set -e

echo "Installing Agent Kali into GhostOS..."

# 1. Create destination directory
mkdir -p /opt/agent-kali

# 2. Copy source code (assuming it's available in the build context)
# In a real build, we might clone from git or copy from a local path.
# For now, we'll assume the files are provided to the chroot.

# 3. Set environment variables for GhostOS
cat <<EOF > /opt/agent-kali/.env
GHOSTOS=true
AGENT_API_KEY=ghost-secret-key
KALI_WSL_DISTRO=none
EOF

# 4. Install python dependencies via pip if needed 
# (Most are already in packages.list as debian packages)

echo "Agent Kali installation completed."
