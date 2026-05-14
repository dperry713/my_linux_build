# GhostOS Module Development Guide

GhostOS supports a modular system where optional features can be toggled during the build process.

## Module Structure
Each module in `modules/` should follow this structure:
```text
modules/my-module/
├── packages.list       # List of Debian packages to install
├── config/             # Configuration files to inject into chroot
└── install.sh          # Script to run during the build chroot phase
```

## Creating a Module
1. Create a new directory under `modules/`.
2. Add your package list and config files.
3. Use the `install.sh` script to automate any complex setup (e.g., adding a repository or creating a user).

## Integrating Modules into the Build
The `build/build.sh` script can be extended to look for modules in the `modules/` directory and apply their configurations before running `lb build`.

Example logic to add to `build.sh`:
```bash
for MODULE in modules/*; do
  if [ -d "$MODULE" ]; then
    echo "Applying module: $(basename $MODULE)"
    # Copy configs
    cp -r $MODULE/config/* config/includes.chroot/
    # Append packages
    cat $MODULE/packages.list >> config/package-lists/tools.list.chroot
    # Run install script (needs careful chroot handling)
  fi
done
```
Currently, GhostOS includes skeletons for:
- `tor`: Core Tor configuration.
- `firewall`: Nftables rules.
- `mac`: MAC randomization.
- `persistence`: Encrypted LUKS support.
- `kali-tools`: Optional security tools.
