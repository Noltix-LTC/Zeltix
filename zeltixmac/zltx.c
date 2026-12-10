#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "zeltix_manifest.h"

#define MAX_CMD 1024

static int verify_file_exists(const char *path, const char *label) {
    FILE *fp = fopen(path, "rb");
    if (!fp) {
        fprintf(stderr, "[Zeltix C Loader] Missing %s: %s\n", label, path);
        return 0;
    }
    fclose(fp);
    return 1;
}

static int dispatch_to_swift_runtime(const char *bin_path, const char *script_path) {
    char command[MAX_CMD];
    int written = snprintf(command, sizeof(command), "%s \"%s\"", bin_path, script_path);
    if (written < 0 || written >= (int)sizeof(command)) {
        fprintf(stderr, "[Zeltix C Loader] Command buffer overflow\n");
        return 1;
    }
    printf("[Zeltix C Loader] Launching %s -> %s\n", bin_path, script_path);
    return system(command);
}

int main(int argc, char *argv[]) {
    const char *runtime_bin = ZELTIX_MAC_RUNTIME_BIN;
    const char *target_script = (argc > 1) ? argv[1] : ZELTIX_DEFAULT_ENTRY;

    printf("=== %s v%s (macOS C Host Bridge) ===\n", ZELTIX_LANG_NAME, ZELTIX_VERSION);
    printf("[Manifest] Target OS: %s | Macro Prefix: %c\n",
           ZELTIX_TARGET_PLATFORM, ZELTIX_MACRO_PREFIX);

    if (!verify_file_exists(runtime_bin, "Swift runtime binary")) {
        fprintf(stderr, "[Zeltix C Loader] Run 'swiftc zeltix.swift -o zeltix' first.\n");
        return EXIT_FAILURE;
    }

    if (!verify_file_exists(target_script, "Zeltix source file")) {
        return EXIT_FAILURE;
    }

    if (strstr(target_script, ZELTIX_FILE_EXT) == NULL) {
        fprintf(stderr, "[Zeltix C Loader] Expected %s extension.\n", ZELTIX_FILE_EXT);
        return EXIT_FAILURE;
    }

    int status = dispatch_to_swift_runtime(runtime_bin, target_script);
    if (status != 0) {
        fprintf(stderr, "[Zeltix C Loader] Runtime exited with code %d\n", status);
        return EXIT_FAILURE;
    }

    printf("[Zeltix C Loader] Execution completed cleanly.\n");
    return EXIT_SUCCESS;
}

