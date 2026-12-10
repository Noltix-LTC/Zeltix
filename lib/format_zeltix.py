import re

def format_zeltix(code):
    lines = [line.strip() for line in code.strip().splitlines()]
    formatted = []
    indent = 0
    for line in lines:
        if line.startswith("}"):
            indent = max(0, indent - 1)
        clean_line = re.sub(r"\s*->\s*", " -> ", line)
        clean_line = re.sub(r"\s*=\s*", " = ", clean_line)
        formatted.append(("    " * indent) + clean_line)
        if line.endswith("{"):
            indent += 1
    return "\n".join(formatted)

if __name__ == "__main__":
    messy = "fn main(){\nlet a=10->emit(a)\n}"
    print(format_zeltix(messy))
