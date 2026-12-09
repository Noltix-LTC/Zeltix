module main

enum TokenType {
	keyword
	identifier
	number
	string_lit
	operator
	comment
	unknown
}

struct Token {
	kind  TokenType
	value string
	line  int
}

const keywords = ['fn', 'let', 'const', 'if', 'else', 'while', 'for', 'return', 'struct']

fn tokenize_zeltix(source string) []Token {
	mut tokens := []Token{}
	mut i := 0
	mut line := 1

	for i < source.len {
		c := source[i]

		// Whitespace
		if c in [` `, `\t`, `\r`] {
			i++
			continue
		}
		if c == `\n` {
			line++
			i++
			continue
		}

		// Comments
		if c == `/` && i + 1 < source.len && source[i + 1] == `/` {
			start := i
			for i < source.len && source[i] != `\n` {
				i++
			}
			tokens << Token{.comment, source[start..i], line}
			continue
		}

		// Strings
		if c == `"` {
			start := i
			i++
			for i < source.len && source[i] != `"` {
				if source[i] == `\n` {
					line++
				}
				i++
			}
			if i < source.len && source[i] == `"` {
				i++
			}
			tokens << Token{.string_lit, source[start..i], line}
			continue
		}

		// Numbers
		if c.is_digit() {
			start := i
			for i < source.len && (source[i].is_digit() || source[i] == `.`) {
				i++
			}
			tokens << Token{.number, source[start..i], line}
			continue
		}

		// Identifiers & Keywords
		if c.is_letter() || c == `_` {
			start := i
			for i < source.len && (source[i].is_alnum() || source[i] == `_`) {
				i++
			}
			word := source[start..i]
			kind := if word in keywords { TokenType.keyword } else { TokenType.identifier }
			tokens << Token{kind, word, line}
			continue
		}

		// Operators & Punctuation
		if c in [`+`, `-`, `*`, `/`, `=`, `<`, `>`, `!`, `&`, `|`, `(`, `)`, `{`, `}`, `[`, `]`, `;`, `:`, `,`, `.`] {
			tokens << Token{.operator, c.ascii_str(), line}
			i++
			continue
		}

		// Unknown character
		tokens << Token{.unknown, c.ascii_str(), line}
		i++
	}

	return tokens
}

fn main() {
	zeltix_code := '// Sample Zeltix script
fn main() {
    let count = 42;
    let msg = "Hello, Zeltix!";
    return count;
}'

	tokens := tokenize_zeltix(zeltix_code)
	for tok in tokens {
		println('[Line ${tok.line}] ${tok.kind:-10} : ${tok.value}')
	}
}
