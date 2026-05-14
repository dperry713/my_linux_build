# GhostOS

GhostOS is a production-grade, amnesic, privacy-first Linux distribution built on Debian Bookworm. It is designed to run entirely from RAM, leaving no forensic trace after shutdown, and forcing all network traffic through the Tor network with a strict nftables kill-switch.

## Features

- **Amnesic Operation:** Runs entirely from RAM (`toram`).
- **Tor Enforcement:** All traffic (TCP, DNS) is routed through Tor.
- **Strict Kill-Switch:** `nftables` drops all non-Tor outbound traffic.
- **MAC Randomization:** Automatic MAC address spoofing on boot.
- **Modular Architecture:** Plugin-based system for extending functionality.
- **GUI Control Panel:** Python+GTK4 application to monitor security status.
- **Dell Compatibility:** Includes firmware and power management for modern Dell hardware.

## Quick Start

### Prerequisites
- Debian/Ubuntu host
- `live-build`, `make`, `bash`

### Build Instructions
1. Clone the repository.
2. Review configuration in `.env`.
3. Run the build process:
   ```bash
   make
   ```
4. The resulting ISO will be in the `output/` directory.

### Usage
Burn the ISO to a USB drive and boot. By default, GhostOS will:
1. Randomize MAC addresses.
2. Initialize the Tor service.
3. Lock down the network with nftables.
4. Launch the XFCE desktop environment with the GhostOS Control Panel.

## Project Structure

- `build/`: Core build and configuration scripts.
- `config/`: live-build configuration, includes package lists and chroot files.
- `modules/`: Modular system for extra features (VPN, Kali tools, etc.).
- `opt/ghostos-gui/`: Source code for the GTK Control Panel.
- `tests/`: Automated security validation scripts.

## Security Model

GhostOS operates under the assumption that the underlying hardware might be compromised or under surveillance.
- **Network Layer:** Only Tor is allowed. DNS leaks are prevented by a hardcoded `resolv.conf` pointing to Tor's DNSPort.
- **Storage Layer:** All data is kept in RAM. No disk writes occur unless explicitly configured for persistence.
- **User Layer:** Low-privilege user execution for day-to-day tasks.

## CI/CD

Automated builds are handled by GitHub Actions, producing an ISO artifact on every push to the `main` branch.
