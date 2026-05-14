# Define the root directory
$rootDir = "zerotrace-os"

# Array of all directory paths to create
$directories = @(
    "$rootDir/build",
    "$rootDir/config/bootloaders",
    "$rootDir/config/includes.chroot/etc",
    "$rootDir/config/includes.chroot/usr/local/bin",
    "$rootDir/config/includes.chroot/opt/zerotrace",
    "$rootDir/config/package-lists",
    "$rootDir/config/hooks/normal",
    "$rootDir/config/hooks/live",
    "$rootDir/modules/tor",
    "$rootDir/modules/firewall",
    "$rootDir/modules/mac",
    "$rootDir/modules/persistence",
    "$rootDir/modules/kali-tools",
    "$rootDir/scripts",
    "$rootDir/iso",
    "$rootDir/output"
)

# Array of all file paths to create
$files = @(
    "$rootDir/build/build.sh",
    "$rootDir/build/clean.sh",
    "$rootDir/build/config.sh",
    "$rootDir/config/package-lists/base.list.chroot",
    "$rootDir/config/package-lists/security.list.chroot",
    "$rootDir/config/package-lists/tools.list.chroot",
    "$rootDir/scripts/init.sh",
    "$rootDir/scripts/network-lockdown.sh",
    "$rootDir/scripts/mac-randomize.sh",
    "$rootDir/scripts/tor-enforce.sh",
    "$rootDir/.env",
    "$rootDir/Makefile",
    "$rootDir/README.md"
)

# 1. Create the directories
foreach ($dir in $directories) {
    New-Item -Path $dir -ItemType Directory -Force | Out-Null
}

# 2. Create the empty files
foreach ($file in $files) {
    New-Item -Path $file -ItemType File -Force | Out-Null
}

Write-Host "Directory structure for '$rootDir' has been created successfully!" -ForegroundColor Green