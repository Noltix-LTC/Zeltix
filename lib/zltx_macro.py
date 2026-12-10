import re

MACROS = {
    "TACHYON_BOOT": "flux init_grid() -> emit(\"Grid Online\")",
    "SYNC_CLOCK":   "let tick_rate = 1000"
}

def expand_macros(source_code):
    def replacer(match):
        macro_name = match.group(1)
        return MACROS.get(macro_name, f"# UNKNOWN_MACRO: {macro_name}")

    return re.sub(r"@([A-Z0-9_]+)", replacer, source_code)

if __name__ == "__main__":
    raw_zltx = "@TACHYON_BOOT\n@SYNC_CLOCK\nlet status = 1"
    print(expand_macros(raw_zltx))
