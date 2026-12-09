#include "zeltix_lexer.h"
#include <ctype.h>
#include <stdio.h>
#include <string.h>

static const char *KEYWORDS[] = {
    "fn", "let", "const", "if", "else", "while", "for", "return", "struct", NULL
};

void zeltix_init_lexer(ZeltixLexer *lexer, const char *source) {
    lexer->source = source;
    lexer->current = source;
    lexer->line = 1;
}

static int is_keyword(const char *start, size_t length) {
    for (int i = 0; KEYWORDS[i] != NULL; i++) {
        if (strlen(KEYWORDS[i]) == length && strncmp(start, KEYWORDS[i], length) == 0) {
            return 1;
        }
    }
    return 0;
}

static void skip_whitespace(ZeltixLexer *lexer) {
    while (*lexer->current != '\0') {
        char c = *lexer->current;
        if (c == ' ' || c == '\r' || c == '\t') {
            lexer->current++;
        } else if (c == '\n') {
            lexer->line++;
            lexer->current++;
        } else {
            break;
        }
    }
}

ZeltixToken zeltix_next_token(ZeltixLexer *lexer) {
    skip_whitespace(lexer);

    ZeltixToken token;
    token.start = lexer->current;
    token.line = lexer->line;

    if (*lexer->current == '\0') {
        token.type = TOKEN_EOF;
        token.length = 0;
        return token;
    }

    char c = *lexer->current;

    // Comments (// ...)
    if (c == '/' && *(lexer->current + 1) == '/') {
        while (*lexer->current != '\0' && *lexer->current != '\n') {
            lexer->current++;
        }
        token.type = TOKEN_COMMENT;
        token.length = (size_t)(lexer->current - token.start);
        return token;
    }

    // Strings ("...")
    if (c == '"') {
        lexer->current++; // skip opening quote
        while (*lexer->current != '\0' && *lexer->current != '"') {
            if (*lexer->current == '\n') lexer->line++;
            lexer->current++;
        }
        if (*lexer->current == '"') lexer->current++; // skip closing quote
        token.type = TOKEN_STRING;
        token.length = (size_t)(lexer->current - token.start);
        return token;
    }

    // Numbers
    if (isdigit((unsigned char)c)) {
        while (isdigit((unsigned char)*lexer->current) || *lexer->current == '.') {
            lexer->current++;
        }
        token.type = TOKEN_NUMBER;
        token.length = (size_t)(lexer->current - token.start);
        return token;
    }

    // Identifiers and Keywords
    if (isalpha((unsigned char)c) || c == '_') {
        while (isalnum((unsigned char)*lexer->current) || *lexer->current == '_') {
            lexer->current++;
        }
        token.length = (size_t)(lexer->current - token.start);
        token.type = is_keyword(token.start, token.length) ? TOKEN_KEYWORD : TOKEN_IDENTIFIER;
        return token;
    }

    // Operators and Punctuation
    if (strchr("+-*/=<>!&|(){}[];:,.", c) != NULL) {
        lexer->current++;
        token.type = TOKEN_OPERATOR;
        token.length = 1;
        return token;
    }

    // Unknown character
    lexer->current++;
    token.type = TOKEN_UNKNOWN;
    token.length = 1;
    return token;
}

const char *zeltix_token_type_name(ZeltixTokenType type) {
    switch (type) {
        case TOKEN_KEYWORD:    return "KEYWORD";
        case TOKEN_IDENTIFIER: return "IDENTIFIER";
        case TOKEN_NUMBER:     return "NUMBER";
        case TOKEN_STRING:     return "STRING";
        case TOKEN_OPERATOR:   return "OPERATOR";
        case TOKEN_COMMENT:    return "COMMENT";
        case TOKEN_UNKNOWN:    return "UNKNOWN";
        case TOKEN_EOF:        return "EOF";
        default:               return "INVALID";
    }
}

int main(void) {
    const char *zeltix_code =
        "// Sample Zeltix script\n"
        "fn main() {\n"
        "    let count = 42;\n"
        "    let msg = \"Hello, Zeltix!\";\n"
        "    return count;\n"
        "}\n";

    ZeltixLexer lexer;
    zeltix_init_lexer(&lexer, zeltix_code);

    ZeltixToken tok;
    do {
        tok = zeltix_next_token(&lexer);
        if (tok.type != TOKEN_EOF) {
            printf("[Line %d] %-10s : %.*s\n",
                   tok.line,
                   zeltix_token_type_name(tok.type),
                   (int)tok.length,
                   tok.start);
        }
    } while (tok.type != TOKEN_EOF);

    return 0;
}
