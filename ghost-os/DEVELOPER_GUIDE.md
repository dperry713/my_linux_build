# GhostOS Developer Guide

## Core Architecture
GhostOS uses `live-build` to orchestrate the creation of a Debian-based ISO. The build process is wrapped in a `Makefile` for ease of use.

## Adding Packages
Modify `config/package-lists/tools.list.chroot` to add new GUI or CLI tools. Always prefer Debian stable packages for stability and security.

## Adding Files to the Live System
Any file placed in `config/includes.chroot/` will be copied to the live system at the same path. For example, a file at `config/includes.chroot/etc/ghost.conf` will appear at `/etc/ghost.conf` in the booted OS.

## Customizing Initialization
The `ghost-init.service` (located at `/etc/systemd/system/ghost-init.service` in the live system) handles early boot tasks. To add more initialization logic:
1. Create a script in `usr/local/bin/`.
2. Add an `ExecStart` line to the service file.
3. Ensure it runs before `network.target` if it affects connectivity.

## Modifying the GUI
The GUI is a Python application using GTK4 and Libadwaita. It is located in `/opt/ghostos-gui/`. 
To test changes locally:
1. Ensure you have `python3-gi` and `gir1.2-gtk-4.0` installed.
2. Run `python3 main.py`.

## Building the ISO
Always run `make clean` before a fresh build if you have made significant changes to the package lists or chroot files to ensure a clean state.
