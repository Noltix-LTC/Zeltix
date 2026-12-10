import re

TOKEN_SPEC = [
    ("KEYWORD", r"\b(fn|let|macro|emit|flux|halt|return|if|loop)\b"),
    ("NUMBER",  r"\b\d+(\.\d+)?\b"),
    ("IDENT",   r"\b[a-zA-Z_][a-zA-Z0-9_]*\b"),
    ("OP",      r"(->|=>|==|!=|[+\-*/=<>])"),
    ("DELIM",   r"[(){}\[\]:;,]"),
    ("STRING",  r'"[^"]*"'),
    ("SKIP",    r"[ \t\n]+|#.*"),
]

def tokenize(code):
    regex = "|".join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPEC)
    tokens = []
    for match in re.finditer(regex, code):
        kind = match.lastgroup
        if kind != "SKIP":
            tokens.append((kind, match.group()))
    return tokens

if __name__ == "__main__":
    sample = 'let x = 42 -> emit("Zeltix Ready")'
    print(tokenize(sample))
  
