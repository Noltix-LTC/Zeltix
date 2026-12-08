# Compiler and Toolchain Configuration
ZTLX_COMPILER ?= ztlxc
ZTLX_FLAGS    ?= -O2 -Wall
TARGET_EXT    ?= .bin

# Directories
SRC_DIR   := src
BUILD_DIR := build

# Automatically find all .ztlx files in src/
SRCS := $(wildcard $(SRC_DIR)/*.ztlx)
# Map each src/file.ztlx to build/file.bin (or your chosen output extension)
OBJS := $(patsubst $(SRC_DIR)/%.ztlx,$(BUILD_DIR)/%$(TARGET_EXT),$(SRCS))

# Default rule
.PHONY: all clean rebuild info

all: $(OBJS)

# Pattern rule to compile each .ztlx file
$(BUILD_DIR)/%$(TARGET_EXT): $(SRC_DIR)/%.ztlx | $(BUILD_DIR)
	@echo "[ZTLX] Compiling $< -> $@"
	$(ZTLX_COMPILER) $(ZTLX_FLAGS) -o $@ $<

# Create the build directory if it doesn't exist
$(BUILD_DIR):
	@mkdir -p $(BUILD_DIR)

# Remove build artifacts
clean:
	@echo "[CLEAN] Removing $(BUILD_DIR) directory..."
	@rm -rf $(BUILD_DIR)

# Clean and build from scratch
rebuild: clean all

# Print current configuration and detected files
info:
	@echo "Compiler:   $(ZTLX_COMPILER)"
	@echo "Flags:      $(ZTLX_FLAGS)"
	@echo "Sources:    $(SRCS)"
	@echo "Targets:    $(OBJS)"
  
