# Zeltix Plugin (.plugz) Build System
PLUGIN_NAME ?= my_plugin
VERSION     ?= 1.0.0
EXT         := .plugz

# Directories
SRC_DIR     := src
BUILD_DIR   := build
DIST_DIR    := dist
ZPM_DIR     := $(HOME)/.zeltix/plugins

# Tools & Flags
ZELTIX_CC   := zeltixc
PACKAGER    := zip
PACK_FLAGS  := -r -q

# Source & Target Files
SOURCES     := $(wildcard $(SRC_DIR)/*.zltx)
MANIFEST    := manifest.json
COMPILED    := $(patsubst $(SRC_DIR)/%.zltx,$(BUILD_DIR)/%.zbc,$(SOURCES))
TARGET      := $(DIST_DIR)/$(PLUGIN_NAME)-$(VERSION)$(EXT)

.PHONY: all build validate package install clean help

# Default target
all: validate build package

# Validate source syntax and manifest presence
validate:
	@echo "[VALIDATE] Checking manifest and Zeltix source files..."
	@test -f $(MANIFEST) || (echo "Error: $(MANIFEST) not found!" && exit 1)
	@$(ZELTIX_CC) --check $(SOURCES)

# Compile .zltx scripts into Zeltix bytecode (.zbc)
build: $(COMPILED)

$(BUILD_DIR)/%.zbc: $(SRC_DIR)/%.zltx
	@mkdir -p $(BUILD_DIR)
	@echo "[COMPILE] $< -> $@"
	@$(ZELTIX_CC) -O2 -o $@ $<

# Bundle compiled bytecode and manifest into a .plugz archive
package: build
	@mkdir -p $(DIST_DIR)
	@echo "[PACKAGE] Creating $(TARGET)..."
	@cp $(MANIFEST) $(BUILD_DIR)/
	@cd $(BUILD_DIR) && $(PACKAGER) $(PACK_FLAGS) ../$(TARGET) .
	@echo "[SUCCESS] Built $(TARGET)"

# Install the .plugz file into the local Zeltix plugin directory
install: package
	@mkdir -p $(ZPM_DIR)
	@cp $(TARGET) $(ZPM_DIR)/
	@echo "[INSTALL] Installed $(PLUGIN_NAME)$(EXT) to $(ZPM_DIR)"

# Remove build and distribution artifacts
clean:
	@echo "[CLEAN] Removing build and dist directories..."
	@rm -rf $(BUILD_DIR) $(DIST_DIR)

# Display available commands
help:
	@echo "Usage: make [target]"
	@echo "Targets:"
	@echo "  all      - Validate, compile, and package into $(EXT) (default)"
	@echo "  validate - Check manifest and .zltx syntax"
	@echo "  build    - Compile .zltx files to bytecode"
	@echo "  package  - Bundle artifacts into $(DIST_DIR)/<name>-<version>$(EXT)"
	@echo "  install  - Copy built $(EXT) to $(ZPM_DIR)"
	@echo "  clean    - Remove temporary build files"
  
