class ZeltixTypeError(Exception):
    pass

def check_types(declarations):
    symbol_table = {}
    for name, declared_type, value in declarations:
        inferred = type(value).__name__
        type_map = {"int": "i64", "float": "f64", "str": "str"}
        actual_zltx_type = type_map.get(inferred, "unknown")

        if declared_type != actual_zltx_type:
            raise ZeltixTypeError(f"Type mismatch on '{name}': expected {declared_type}, got {actual_zltx_type}")
        symbol_table[name] = declared_type
    return symbol_table

if __name__ == "__main__":
    ast_decls = [("speed", "i64", 300), ("label", "str", "Zeltix")]
    print("Verified Symbols:", check_types(ast_decls))
