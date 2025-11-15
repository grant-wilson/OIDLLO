# Omnis 7 Grammar Quick Start Guide

This guide provides a quick introduction to using the Omnis 7 ANTLR4 grammar.

## What is This?

This repository contains a formal ANTLR4 grammar specification for the Omnis 7 programming language. The grammar can be used to:

- **Parse** Omnis 7 code and build abstract syntax trees (AST)
- **Validate** Omnis 7 code syntax
- **Generate parsers** in multiple programming languages (Java, Python, JavaScript, C#, etc.)
- **Build tools** like syntax highlighters, code analyzers, formatters, and IDEs
- **Transform** Omnis 7 code to other formats or languages

## Files in This Repository

```
OIDLLO/
├── Omnis7.g4              # The ANTLR4 grammar definition
├── GRAMMAR_README.md      # Comprehensive grammar documentation
├── QUICK_START.md         # This file
├── validate_grammar.py    # Python script to validate grammar syntax
└── grammar-tests/         # Test files demonstrating Omnis 7 syntax
    ├── test_basic.omnis
    ├── test_control_structures.omnis
    ├── test_functions.omnis
    ├── test_lists.omnis
    ├── test_procedures_windows.omnis
    ├── test_real_json.omnis
    └── test_sql.omnis
```

## Prerequisites

To use this grammar, you need:

1. **ANTLR4** - The parser generator tool
   - Download from: https://www.antlr.org/download.html
   - Or install via package managers (pip, npm, brew, etc.)

2. **Java Runtime** (for ANTLR4)
   - Version 8 or higher

3. **Target Language Runtime** (depending on your use case)
   - Python: `pip install antlr4-python3-runtime`
   - JavaScript: `npm install antlr4`
   - Java: Included with ANTLR4
   - C#: Install via NuGet

## Quick Start

### Option 1: Using ANTLR4 Command Line (Java)

```bash
# 1. Download ANTLR4
cd /tmp
curl -O https://www.antlr.org/download/antlr-4.13.1-complete.jar

# 2. Set up alias (add to ~/.bashrc or ~/.zshrc)
alias antlr4='java -jar /tmp/antlr-4.13.1-complete.jar'
alias grun='java -cp ".:/tmp/antlr-4.13.1-complete.jar:$CLASSPATH" org.antlr.v4.gui.TestRig'

# 3. Generate parser (Java)
cd /path/to/OIDLLO
antlr4 Omnis7.g4
javac Omnis7*.java

# 4. Test with sample file
grun Omnis7 program -gui grammar-tests/test_basic.omnis

# Or view tokens
grun Omnis7 program -tokens grammar-tests/test_basic.omnis

# Or view parse tree
grun Omnis7 program -tree grammar-tests/test_basic.omnis
```

### Option 2: Using Python

```bash
# 1. Install ANTLR4 tools
pip install antlr4-python3-runtime

# 2. Generate Python parser
cd /path/to/OIDLLO
antlr4 -Dlanguage=Python3 Omnis7.g4

# 3. Use in your Python code
```

```python
from antlr4 import *
from Omnis7Lexer import Omnis7Lexer
from Omnis7Parser import Omnis7Parser

# Parse Omnis code
def parse_omnis_file(filename):
    input_stream = FileStream(filename, encoding='utf-8')
    lexer = Omnis7Lexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = Omnis7Parser(token_stream)
    tree = parser.program()
    return tree

# Example usage
tree = parse_omnis_file('grammar-tests/test_basic.omnis')
print(tree.toStringTree(recog=parser))
```

### Option 3: Using JavaScript/Node.js

```bash
# 1. Install ANTLR4 runtime
npm install antlr4

# 2. Generate JavaScript parser
antlr4 -Dlanguage=JavaScript Omnis7.g4

# 3. Use in your Node.js code
```

```javascript
const antlr4 = require('antlr4');
const Omnis7Lexer = require('./Omnis7Lexer').Omnis7Lexer;
const Omnis7Parser = require('./Omnis7Parser').Omnis7Parser;
const fs = require('fs');

// Parse Omnis code
function parseOmnisFile(filename) {
    const input = fs.readFileSync(filename, 'utf-8');
    const chars = new antlr4.InputStream(input);
    const lexer = new Omnis7Lexer(chars);
    const tokens = new antlr4.CommonTokenStream(lexer);
    const parser = new Omnis7Parser(tokens);
    return parser.program();
}

// Example usage
const tree = parseOmnisFile('grammar-tests/test_basic.omnis');
console.log(tree.toStringTree(null, parser));
```

### Option 4: Validate Grammar Syntax

```bash
# Basic validation without ANTLR4
python3 validate_grammar.py Omnis7.g4
```

## Example Use Cases

### 1. Syntax Validator

Create a tool to validate Omnis 7 code syntax:

```python
from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from Omnis7Lexer import Omnis7Lexer
from Omnis7Parser import Omnis7Parser

class SyntaxErrorListener(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errors = []
    
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"Line {line}:{column} - {msg}")

def validate_omnis_code(code):
    input_stream = InputStream(code)
    lexer = Omnis7Lexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = Omnis7Parser(token_stream)
    
    error_listener = SyntaxErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(error_listener)
    
    parser.program()
    
    if error_listener.errors:
        print("Syntax errors found:")
        for error in error_listener.errors:
            print(f"  {error}")
        return False
    else:
        print("✅ Code is syntactically valid!")
        return True

# Example
code = """
Local variable L_NUM (Integer) = 10
Calculate L_NUM as L_NUM + 5
OK message {con('Result: ', L_NUM)}
"""
validate_omnis_code(code)
```

### 2. Code Analyzer

Build an AST visitor to analyze code:

```python
from Omnis7Parser import Omnis7Parser
from Omnis7Visitor import Omnis7Visitor

class CodeAnalyzer(Omnis7Visitor):
    def __init__(self):
        self.variables = []
        self.commands = []
    
    def visitLocalVariable(self, ctx):
        var_name = ctx.variableName().getText()
        var_type = ctx.fieldType().getText()
        self.variables.append((var_name, var_type))
        return self.visitChildren(ctx)
    
    def visitCalculationCommand(self, ctx):
        self.commands.append('Calculate')
        return self.visitChildren(ctx)

# Usage
analyzer = CodeAnalyzer()
tree = parse_omnis_file('grammar-tests/test_basic.omnis')
analyzer.visit(tree)

print(f"Variables: {analyzer.variables}")
print(f"Commands: {analyzer.commands}")
```

### 3. Code Formatter

Create a formatter that pretty-prints Omnis code:

```python
class OmnisFormatter(Omnis7Visitor):
    def __init__(self):
        self.output = []
        self.indent_level = 0
    
    def indent(self):
        return '    ' * self.indent_level
    
    def visitIfStatement(self, ctx):
        self.output.append(f"{self.indent()}If ...")
        self.indent_level += 1
        self.visitChildren(ctx)
        self.indent_level -= 1
        self.output.append(f"{self.indent()}End If")
    
    # ... implement other visit methods
```

### 4. Syntax Highlighter

Use token information for syntax highlighting:

```python
def highlight_omnis_code(code):
    input_stream = InputStream(code)
    lexer = Omnis7Lexer(input_stream)
    tokens = lexer.getAllTokens()
    
    highlighted = []
    for token in tokens:
        token_type = token.type
        token_text = token.text
        
        if token_type in [Omnis7Lexer.LOCAL_VARIABLE, Omnis7Lexer.CALCULATE]:
            highlighted.append(f"<keyword>{token_text}</keyword>")
        elif token_type == Omnis7Lexer.STRING:
            highlighted.append(f"<string>{token_text}</string>")
        elif token_type == Omnis7Lexer.NUMBER:
            highlighted.append(f"<number>{token_text}</number>")
        else:
            highlighted.append(token_text)
    
    return ''.join(highlighted)
```

## Testing the Grammar

Use the provided test files to verify the grammar works correctly:

```bash
# Test basic syntax
grun Omnis7 program -tree grammar-tests/test_basic.omnis

# Test control structures
grun Omnis7 program -tree grammar-tests/test_control_structures.omnis

# Test functions
grun Omnis7 program -tree grammar-tests/test_functions.omnis

# Test SQL
grun Omnis7 program -tree grammar-tests/test_sql.omnis

# Test real Omnis code
grun Omnis7 program -tree grammar-tests/test_real_json.omnis
```

## Common Issues and Solutions

### Issue: "antlr4: command not found"

**Solution**: Install ANTLR4 tools or set up the alias:
```bash
# Download ANTLR4 jar
curl -O https://www.antlr.org/download/antlr-4.13.1-complete.jar

# Create alias
alias antlr4='java -jar /path/to/antlr-4.13.1-complete.jar'
```

### Issue: Parser errors on valid Omnis code

**Solution**: The grammar may need adjustment for edge cases. Please report issues with:
1. The Omnis code that fails to parse
2. The error message from ANTLR4
3. Expected behavior

### Issue: Case sensitivity problems

**Solution**: Omnis commands are case-insensitive. You may need to:
1. Convert input to lowercase before parsing
2. Or modify the grammar to handle case variations

## Next Steps

1. **Read the full documentation**: See `GRAMMAR_README.md` for complete details
2. **Study the test files**: Explore `grammar-tests/` for syntax examples
3. **Generate a parser**: Choose your target language and generate
4. **Build your tool**: Use the parser in your application

## Resources

- **ANTLR4 Documentation**: https://github.com/antlr/antlr4/blob/master/doc/index.md
- **ANTLR4 Book**: "The Definitive ANTLR 4 Reference" by Terence Parr
- **Omnis Studio**: https://www.omnis.net/
- **Grammar Reference**: See `GRAMMAR_README.md` in this repository

## Contributing

To improve the grammar:

1. Study the Omnis 7 documentation in `docs/ref/`
2. Test with real Omnis code
3. Submit issues or pull requests with improvements
4. Add test cases for new features

## License

[Specify license - should match parent project]

## Support

For questions or issues:
- Review the documentation in this repository
- Check the ANTLR4 documentation
- Consult the Omnis Studio reference manual
- Open an issue in the repository
