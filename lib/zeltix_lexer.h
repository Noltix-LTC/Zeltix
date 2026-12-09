#ifndef ZELTIX_LEXER_H
#define ZELTIX_LEXER_H

#include <stddef.h>

typedef enum {
    TOKEN_KEYWORD,
    TOKEN_IDENTIFIER,
    TOKEN_NUMBER,
    TOKEN_STRING,
    TOKEN_OPERATOR,
    TOKEN_COMMENT,
    TOKEN_UNKNOWN,
    TOKEN_EOF
} ZeltixTokenType;

typedef struct {
    ZeltixTokenType type;
    const char *start;
    size_t length;
    int line;
} ZeltixToken;

typedef struct {
    const char *source;
    const char *current;
    int line;
} ZeltixLexer;

void zeltix_init_lexer(ZeltixLexer *lexer, const char *source);
ZeltixToken zeltix_next_token(ZeltixLexer *lexer);
const char *zeltix_token_type_name(ZeltixTokenType type);

#endif // ZELTIX_LEXER_H
