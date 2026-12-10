OPCODES = {
    "LOAD_CONST": 0x01,
    "STORE_VAR":  0x02,
    "EMIT_OUT":   0x03,
    "HALT":       0xFF
}

def compile_to_bytecode(instructions):
    bytecode = bytearray()
    for op, arg in instructions:
        bytecode.append(OPCODES[op])
        if arg is not None:
            bytecode.append(arg & 0xFF)
    bytecode.append(OPCODES["HALT"])
    return bytecode

if __name__ == "__main__":
    ir = [("LOAD_CONST", 75), ("STORE_VAR", 0), ("EMIT_OUT", 0)]
    compiled = compile_to_bytecode(ir)
    print("Hex Bytecode:", compiled.hex(" ").upper())
