# OIDLLO - OMNIS IDE Low-Level Operations

Tools for working with OMNIS Studio, including an ANTLR4 grammar specification for the Omnis 7 programming language.

## Overview

This repository provides tools and specifications for working with Omnis Studio development:

1. **Omnis 7 ANTLR4 Grammar** - Complete formal grammar specification for the Omnis 7 programming language
2. **Omnis Project Format Specification** - JSON Schema definitions for Omnis project files (`omnisproj-spec/`)
3. **Documentation** - Comprehensive Omnis 7 reference materials (`docs/`)
4. **Sample Projects** - Example Omnis code and projects (`omnisproj/`)

## Quick Navigation

### For Omnis 7 Grammar Users

If you're here for the ANTLR4 grammar:

- **[QUICK_START.md](QUICK_START.md)** - Get started quickly with step-by-step instructions
- **[GRAMMAR_README.md](GRAMMAR_README.md)** - Complete grammar documentation and reference
- **[GRAMMAR_SUMMARY.md](GRAMMAR_SUMMARY.md)** - Project summary and statistics
- **[Omnis7.g4](Omnis7.g4)** - The ANTLR4 grammar file
- **[grammar-tests/](grammar-tests/)** - Test files demonstrating syntax
- **[validate_grammar.py](validate_grammar.py)** - Grammar validation script

### For Omnis Project Format

If you're interested in the Omnis project format:

- **[omnisproj-spec/README.md](omnisproj-spec/README.md)** - JSON Schema specifications for Omnis project files

### For Omnis Reference Documentation

Complete Omnis 7 documentation:

- **[docs/ref/Reference/](docs/ref/Reference/)** - Language reference (commands, functions, constants, etc.)
- **[docs/dev/Developer's Guide/](docs/dev/Developer's%20Guide/)** - Developer's guide and tutorials

## Omnis 7 ANTLR4 Grammar

### What Is It?

A complete, formal ANTLR4 grammar specification for the Omnis 7 programming language. This grammar enables:

- **Parsing** Omnis 7 code and building abstract syntax trees (AST)
- **Validating** Omnis 7 code syntax
- **Generating parsers** in multiple languages (Java, Python, JavaScript, C#, Go, etc.)
- **Building tools** like syntax highlighters, code analyzers, formatters, and IDEs
- **Transforming** Omnis 7 code to other formats or languages

### Features

- ✅ **Complete Coverage**: 450+ commands, 50+ functions, all data types
- ✅ **76 Parser Rules**: Program structure, statements, expressions, control flow
- ✅ **262 Lexer Rules**: Keywords, operators, literals, identifiers
- ✅ **Well-Documented**: 35KB+ of documentation with examples
- ✅ **Tested**: 7 comprehensive test files with 321 lines of code
- ✅ **Validated**: Syntax checked and error-free
- ✅ **Multi-Language**: Generate parsers for any ANTLR4-supported language

### Language Coverage

The grammar supports all major Omnis 7 features:

**Variables & Data Types**
- Local, Format, Library variables, Parameters
- All data types: Character, Integer, Number, Date, Boolean, List, Picture, Binary, etc.
- Hash variables (`#1-#60`, `#S1-#S5`, `#L1-#L8`, `#F`, `#NULL`, etc.)
- Percent variables (`%var`, `%%var`)

**Control Structures**
- If-End If (with Else If, Else)
- While-End While
- For-End For (list iteration, field value)
- Repeat-Until
- Switch-End Switch
- Reversible blocks

**Commands (450+)**
- Calculations & expressions
- Data manipulation (Find, Next, Update, Delete)
- Flow control (Break, Jump, Quit)
- Procedures (Call, Call with return value)
- Windows (Open, Close, Redraw, Enable/Disable)
- Files (Open, Close, Set current/main)
- Lists (Define, Add, Sort, Search)
- SQL (Sessions, Queries, Cursors, Transactions)
- Messages (OK, Yes/No, Working)
- System (Libraries, Launch, Trace)
- External (DLL, External routines)
- Testing (12+ test commands)

**Functions (50+)**
- String: con, upp, low, cap, len, mid, pos, asc, chr, chk
- Numeric: abs, int, rnd, sqr, sqrt, mod, max, min, sin, cos, tan, log, exp
- Date/Time: year, month, day, hour, minute, second, dat, tim
- List: lst, jst
- System: fld, eval, evalf, lkp

**Expressions**
- Arithmetic operators: +, -, *, /, mod
- Relational operators: =, <>, <, >, <=, >=
- Logical operators: AND, OR, &, |, NOT
- Proper operator precedence
- Parenthesized expressions
- Function calls

### Quick Start

```bash
# 1. Install ANTLR4
pip install antlr4-python3-runtime

# 2. Generate parser (Python example)
antlr4 -Dlanguage=Python3 Omnis7.g4

# 3. Use in your code
from antlr4 import *
from Omnis7Lexer import Omnis7Lexer
from Omnis7Parser import Omnis7Parser

input_stream = FileStream('mycode.omnis')
lexer = Omnis7Lexer(input_stream)
tokens = CommonTokenStream(lexer)
parser = Omnis7Parser(tokens)
tree = parser.program()
```

See **[QUICK_START.md](QUICK_START.md)** for detailed instructions for Java, JavaScript, C#, and more.

### Documentation

- **[QUICK_START.md](QUICK_START.md)** - Installation, setup, and basic usage (10KB)
- **[GRAMMAR_README.md](GRAMMAR_README.md)** - Complete grammar reference (15KB)
- **[GRAMMAR_SUMMARY.md](GRAMMAR_SUMMARY.md)** - Project overview and statistics (11KB)

### Test Files

The `grammar-tests/` directory contains 7 test files (321 lines) demonstrating:

1. **test_basic.omnis** - Variables, calculations, messages
2. **test_control_structures.omnis** - If, While, For, Repeat, Switch
3. **test_functions.omnis** - String, numeric, date, system functions
4. **test_lists.omnis** - List operations and iteration
5. **test_sql.omnis** - SQL sessions, queries, cursors, transactions
6. **test_procedures_windows.omnis** - Procedures, windows, files, messages
7. **test_real_json.omnis** - Real-world example from omnisproj

### Validation

```bash
# Validate grammar syntax
python3 validate_grammar.py Omnis7.g4
```

Result: ✅ 0 errors, grammar is syntactically valid

## Omnis Project Format Specification

JSON Schema definitions for the Omnis project format (`.omnisproj`) that enables source control friendly representation of Omnis libraries.

See **[omnisproj-spec/README.md](omnisproj-spec/README.md)** for details.

## Sample Projects

The `omnisproj/` directory contains example Omnis code:
- JSON handling procedures
- File operations
- Test procedures

## Development

### Requirements

- Python 3.10+
- ANTLR4 (for grammar work)
- Java 8+ (for ANTLR4)

### Installation

```bash
# Clone repository
git clone https://github.com/grant-wilson/OIDLLO.git
cd OIDLLO

# Install Python dependencies
pip install -r requirements.txt  # If available

# Or install manually
pip install anthropic markitdown pypdf2 python-dotenv
```

### Using the Grammar

1. Review documentation in [QUICK_START.md](QUICK_START.md)
2. Generate parser for your target language
3. Build your Omnis tooling (validator, analyzer, formatter, etc.)

## Use Cases

### For Language Tool Developers
- Build IDEs with syntax highlighting and code completion
- Create linters and code analyzers
- Develop code formatters and refactoring tools
- Generate documentation from code

### For Migration Projects
- Parse existing Omnis code
- Transform to other languages
- Generate API documentation
- Analyze code metrics and dependencies

### For Education
- Study formal language specification
- Learn ANTLR4 grammar development
- Understand Pascal-like language design
- Compare with other languages

## Contributing

Contributions welcome! To improve the grammar:

1. Review Omnis documentation in `docs/ref/`
2. Test with real Omnis code
3. Update `Omnis7.g4` with improvements
4. Add test cases to `grammar-tests/`
5. Update documentation
6. Submit pull request

## Resources

- **ANTLR4**: https://www.antlr.org/
- **Omnis Studio**: https://www.omnis.net/
- **Omnis Documentation**: https://www.omnis.net/documentation/

## License

[Specify license here]

## Authors

- Grammar created by analyzing Omnis 7 documentation and real code examples
- Based on Omnis Studio documentation and reference materials

## Acknowledgments

- Omnis Studio team for comprehensive documentation
- ANTLR4 project for excellent parser generator tools
- Community contributions and feedback

---

## Project Structure

```
OIDLLO/
├── Omnis7.g4                      # ANTLR4 grammar for Omnis 7
├── GRAMMAR_README.md              # Complete grammar documentation
├── GRAMMAR_SUMMARY.md             # Project summary
├── QUICK_START.md                 # Quick start guide
├── validate_grammar.py            # Grammar validation script
├── grammar-tests/                 # Test files for grammar
│   ├── test_basic.omnis
│   ├── test_control_structures.omnis
│   ├── test_functions.omnis
│   ├── test_lists.omnis
│   ├── test_procedures_windows.omnis
│   ├── test_real_json.omnis
│   └── test_sql.omnis
├── docs/                          # Omnis documentation
│   ├── ref/Reference/             # Language reference
│   └── dev/Developer's Guide/     # Developer's guide
├── omnisproj/                     # Sample Omnis projects
├── omnisproj-spec/                # Omnis project format specs
│   └── README.md
├── scripts/                       # Utility scripts
├── pyproject.toml                 # Python project config
└── .gitignore                     # Git ignore rules
```

## Getting Help

1. Check the documentation files (QUICK_START.md, GRAMMAR_README.md)
2. Review test files in `grammar-tests/`
3. Consult Omnis documentation in `docs/`
4. Open an issue on GitHub

---

**Ready to get started?** See [QUICK_START.md](QUICK_START.md) for installation and usage instructions!
