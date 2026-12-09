import re

# ANSI 256-color escape code helper
def fg(code):
    return f"\033[38;5;{code}m"

RESET = "\033[0m"

# 45 Syntax Token Rules: (Category Name, Regex Pattern, ANSI 256 Color Code)
ZELTIX_SYNTAX_45 = [
    # 1-5: Comments & Documentation
    ("DOC_COMMENT",      r"///.*",                                      108), # Sage Green
    ("BLOCK_COMMENT",    r"/\*[\s\S]*?\*/",                             242), # Dark Gray
    ("LINE_COMMENT",     r"//.*",                                       245), # Medium Gray
    ("TODO_TAG",         r"\b(TODO|FIXME|NOTE|HACK)\b",                 226), # Bright Yellow
    ("ANNOTATION",       r"@[a-zA-Z_][a-zA-Z0-9_]*",                    214), # Orange

    # 6-10: Strings, Chars & Escapes
    ("RAW_STRING",       r'r"[^"]*"',                                   180), # Tan
    ("FORMAT_STRING",    r'f"([^"\\]|\\.)*"',                           221), # Light Gold
    ("STRING",           r'"([^"\\]|\\.)*"',                            220), # Yellow (Strings)
    ("CHAR_LITERAL",     r"'([^'\\]|\\.)'",                             215), # Peach
    ("REGEX_LITERAL",    r"/[^/\n]+/[gim]*",                            173), # Terracotta

    # 11-15: Numbers & Constants
    ("HEX_NUMBER",       r"\b0x[0-9a-fA-F_]+\b",                        141), # Lavender
    ("BIN_NUMBER",       r"\b0b[01_]+\b",                               147), # Periwinkle
    ("FLOAT_NUMBER",     r"\b\d+\.\d+([eE][+-]?\d+)?\b",                209), # Coral
    ("INT_NUMBER",       r"\b\d[\d_]*\b",                               208), # Vivid Orange
    ("BOOLEAN_NULL",     r"\b(true|false|null|nil|none)\b",             204), # Rose Pink

    # 16-20: Build, Compile & Execution (Blue/Purple Spectrum)
    ("BUILD_DIRECTIVE",  r"\b(build|compile|bundle|target|emit)\b",     129), # Purple (Building)
    ("EXEC_COMMAND",     r"\b(exec|run|spawn|simulate|eval|launch)\b",   39), # Electric Blue (Execution)
    ("PLUGIN_IMPORT",    r"\b(plugz|import|use|require|module)\b",       99), # Indigo
    ("MACRO_CALL",       r"\b[a-zA-Z_][a-zA-Z0-9_]*!",                  165), # Magenta
    ("PREPROCESSOR",     r"#\s*(define|ifdef|ifndef|endif|pragma)\b",   135), # Orchid

    # 21-25: Control Flow & Loops
    ("CONDITIONAL",      r"\b(if|else|elif|match|case|default)\b",      197), # Crimson
    ("LOOP_KEYWORD",     r"\b(for|while|loop|until|each|in)\b",         198), # Hot Pink
    ("JUMP_KEYWORD",     r"\b(return|break|continue|yield|goto)\b",     161), # Ruby Red
    ("EXCEPTION",        r"\b(try|catch|throw|panic|defer|recover)\b",  196), # Pure Red
    ("ASYNC_FLOW",       r"\b(async|await|task|thread|channel|sync)\b",  45), # Cyan

    # 26-30: Declarations & Structures
    ("FUNC_DECL",        r"\b(fn|func|def|lambda|proc)\b",               33), # Royal Blue
    ("STRUCT_CLASS",     r"\b(struct|class|enum|union|trait|impl)\b",    81), # Sky Blue
    ("VAR_DECL",         r"\b(let|var|const|mut|static|global)\b",       75), # Steel Blue
    ("VISIBILITY",       r"\b(pub|priv|prot|internal|export|extern)\b", 111), # Ice Blue
    ("SELF_SUPER",       r"\b(self|this|super|base)\b",                 177), # Light Violet

    # 31-35: Data Types & Memory
    ("PRIMITIVE_TYPE",   r"\b(i8|i16|i32|i64|u8|u16|u32|u64|f32|f64)\b", 48), # Mint Green
    ("CORE_TYPE",        r"\b(str|bool|char|byte|void|any|auto)\b",      49), # Seafoam
    ("COLLECTION_TYPE",  r"\b(vec|map|set|list|array|tuple|dict)\b",     84), # Light Emerald
    ("MEMORY_OP",        r"\b(alloc|free|ptr|ref|deref|sizeof|move)\b", 202), # Vermilion
    ("CUSTOM_TYPE",      r"\b[A-Z][a-zA-Z0-9_]*\b",                      51), # Bright Aqua

    # 36-40: Identifiers & Invocations
    ("FUNC_CALL",        r"\b[a-z_][a-zA-Z0-9_]*(?=\s*\()",            117), # Soft Cyan
    ("PROPERTY_ACCESS",  r"(?<=\.)[a-zA-Z_][a-zA-Z0-9_]*",              159), # Pale Blue
    ("NAMESPACE",        r"\b[a-zA-Z_][a-zA-Z0-9_]*(?=::)",             123), # Aquamarine
    ("CONSTANT_IDENT",   r"\b[A-Z][A-Z0-9_]{2,}\b",                     213), # Pink
    ("VARIABLE_IDENT",   r"\b[a-z_][a-zA-Z0-9_]*\b",                    252), # Off-White

    # 41-45: Operators & Punctuation
    ("ARROW_OP",         r"(=>|->|<-|::)",                              219), # Pastel Pink
    ("COMPARE_OP",       r"(==|!=|<=|>=|<|>)",                          228), # Pale Yellow
    ("LOGIC_BIT_OP",     r"(&&|\|\||!|&|\||\^|~|<<|>>)",                156), # Lime Tint
    ("MATH_ASSIGN_OP",   r"(\+=|-=|\*=|/=|%=|\+|-|\*|/|%|=)",           192), # Chartreuse
    ("DELIMITER",        r"[\(\)\[\]\{\};:,.]",                         248), # Silver Gray
]

def highlight_zeltix(code: str) -> str:
    # Combine all 45 patterns into one master regular expression
    master_pattern = "|".join(
        f"(?P<{name}>{pattern})" for name, pattern, _ in ZELTIX_SYNTAX_45
    )
    color_map = {name: color for name, _, color in ZELTIX_SYNTAX_45}

    def replace_token(match):
        token_type = match.lastgroup
        token_text = match.group(token_type)
        color_code = color_map[token_type]
        return f"{fg(color_code)}{token_text}{RESET}"

    return re.sub(master_pattern, replace_token, code)

def print_color_legend():
    print("=== ZELTIX 45-COLOR SYNTAX PALETTE ===")
    for idx, (name, _, code) in enumerate(ZELTIX_SYNTAX_45, 1):
        print(f"{idx:02d}. {fg(code)}{name:<18} (ANSI {code}){RESET}", end="\t")
        if idx % 3 == 0:
            print()
    print("\n" + "=" * 40 + "\n")

if __name__ == "__main__":
    print_color_legend()

    sample_zeltix_code = '''
    /// Zeltix Core Runtime & Plugin Test
    plugz std::io;
    @entry(mode = "fast")
    build target "zeltix_app.plugz" {
        const MAX_NODES: u32 = 0xFF;
        let mut status: str = "Initializing Zeltix...";
        
        fn simulate_engine(id: i32) -> bool {
            if id >= 10 && status != null {
                exec run_pipeline!(id, 3.14);
                return true;
            }
            return false;
        }
    }
    '''

    print("=== HIGHLIGHTED ZELTIX OUTPUT ===")
    print(highlight_zeltix(sample_zeltix_code))
