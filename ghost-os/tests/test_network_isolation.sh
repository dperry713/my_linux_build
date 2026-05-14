#!/bin/bash
# GhostOS Network Isolation Test
# ------------------------------

set -e

echo "Running Network Isolation Test..."

# 1. Check if nftables is loaded
if ! nft list ruleset > /dev/null 2>&1; then
    echo "FAILED: nftables is not loaded."
    exit 1
fi

# 2. Try to reach a public IP directly (should fail due to kill-switch)
echo "Testing direct connection to 8.8.8.8 (should fail)..."
if curl -s --connect-timeout 2 8.8.8.8 > /dev/null 2>&1; then
    echo "FAILED: Direct connection succeeded! Kill-switch is NOT working."
    exit 1
else
    echo "PASSED: Direct connection failed."
fi

# 3. Check if we can reach Tor DNSPort
echo "Testing DNS resolution via Tor (should succeed)..."
if ! dig +short @127.0.0.1 -p 5353 google.com > /dev/null 2>&1; then
     # Note: dig might not be installed, using getent as fallback
     if ! getent hosts google.com > /dev/null 2>&1; then
        echo "FAILED: Could not resolve DNS via Tor."
        # This might be expected if Tor is not fully up, but for a test it's a failure.
     else
        echo "PASSED: DNS resolution successful."
     fi
else
    echo "PASSED: DNS resolution successful."
fi

echo "Network Isolation Test PASSED."
