class ASTNode:
    def __init__(self, node_type, value=None, children=None):
        self.type = node_type
        self.value = value
        self.children = children or []

    def __repr__(self):
        return f"{self.type}({self.value}, {self.children})"

def parse_tokens(tokens):
    ast = ASTNode("Program")
    i = 0
    while i < len(tokens):
        kind, val = tokens[i]
        if kind == "KEYWORD" and val == "let":
            ident = tokens[i + 1][1]
            expr = tokens[i + 3][1]
            ast.children.append(ASTNode("VarDecl", ident, [ASTNode("Literal", expr)]))
            i += 4
        elif kind == "KEYWORD" and val == "emit":
            arg = tokens[i + 2][1]
            ast.children.append(ASTNode("EmitCall", arg))
            i += 4
        else:
            i += 1
    return ast

if __name__ == "__main__":
    toks = [("KEYWORD", "let"), ("IDENT", "core"), ("OP", "="), ("NUMBER", "99")]
    print(parse_tokens(toks))
  
