# GhostOS Makefile
# -----------------

include .env

.PHONY: all config build clean help

all: build

help:
	@echo "GhostOS Build System"
	@echo "Usage: make [target]"
	@echo ""
	@echo "Targets:"
	@echo "  config    - Initialize live-build configuration"
	@echo "  build     - Run the full ISO build process"
	@echo "  clean     - Remove build artifacts and reset state"
	@echo "  all       - Run build (default)"

config:
	@echo "Configuring GhostOS..."
	./build/config.sh

build: config
	@echo "Building GhostOS ISO..."
	./build/build.sh

clean:
	@echo "Cleaning GhostOS build..."
	./build/clean.sh
