package main

import (
	"fmt"
	"log"
	"os"
	"os/exec"
	"strings"
)

// applyLockdown enforces strict nftables rules.
func applyLockdown() error {
	fmt.Println("[*] GhostGuard: Enforcing Network Lockdown...")
	
	// Pre-defined nftables ruleset for GhostOS
	rules := `
flush ruleset

table inet filter {
    chain input {
        type filter hook input priority 0; policy drop;
        ct state established,related accept
        iifname "lo" accept
    }

    chain forward {
        type filter hook forward priority 0; policy drop;
    }

    chain output {
        type filter hook output priority 0; policy drop;
        oifname "lo" accept
        skuid "debian-tor" accept
        ct state established,related accept
    }
}
`
	cmd := exec.Command("nft", "-f", "-")
	cmd.Stdin = strings.NewReader(rules)
	
	output, err := cmd.CombinedOutput()
	if err != nil {
		return fmt.Errorf("nftables failed: %v, output: %s", err, string(output))
	}
	
	fmt.Println("[+] Network Lockdown active.")
	return nil
}

// randomizeMAC randomizes all non-loopback interfaces.
func randomizeMAC() error {
	fmt.Println("[*] GhostGuard: Randomizing MAC addresses...")
	
	// We'll use macchanger directly for reliability
	// In a full Go implementation, we'd use netlink directly.
	cmd := exec.Command("/usr/local/bin/ghost-mac-randomize")
	output, err := cmd.CombinedOutput()
	if err != nil {
		return fmt.Errorf("mac-randomize failed: %v, output: %s", err, string(output))
	}
	
	fmt.Println("[+] MAC randomization complete.")
	return nil
}

func main() {
	if len(os.Args) < 2 {
		fmt.Println("GhostGuard Security Daemon v1.0")
		fmt.Println("Usage: ghost-guard [lockdown|randomize|boot]")
		os.Exit(1)
	}

	command := os.Args[1]

	switch command {
	case "lockdown":
		if err := applyLockdown(); err != nil {
			log.Fatal(err)
		}
	case "randomize":
		if err := randomizeMAC(); err != nil {
			log.Fatal(err)
		}
	case "boot":
		// Order matters: Lockdown BEFORE randomization ensures 
		// no packets leak during the randomization process.
		if err := applyLockdown(); err != nil {
			log.Fatal(err)
		}
		if err := randomizeMAC(); err != nil {
			log.Fatal(err)
		}
	default:
		fmt.Printf("Unknown command: %s\n", command)
		os.Exit(1)
	}
}
