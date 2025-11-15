#!/usr/bin/env python3
"""
Simple validation script for the Omnis7.g4 grammar file.
This performs basic syntax checks without requiring ANTLR4 to be installed.
"""

import re
import sys

def validate_grammar(grammar_file):
    """Validate basic syntax of an ANTLR4 grammar file."""
    
    errors = []
    warnings = []
    
    with open(grammar_file, 'r') as f:
        content = f.read()
        lines = content.split('\n')
    
    # Check for basic structure
    if 'grammar Omnis7;' not in content:
        errors.append("Missing grammar declaration: 'grammar Omnis7;'")
    
    # Check for balanced braces
    open_braces = content.count('{')
    close_braces = content.count('}')
    if open_braces != close_braces:
        errors.append(f"Unbalanced braces: {open_braces} opening vs {close_braces} closing")
    
    # Check for balanced parentheses
    open_parens = content.count('(')
    close_parens = content.count(')')
    if open_parens != close_parens:
        errors.append(f"Unbalanced parentheses: {open_parens} opening vs {close_parens} closing")
    
    # Check for balanced brackets
    open_brackets = content.count('[')
    close_brackets = content.count(']')
    if open_brackets != close_brackets:
        errors.append(f"Unbalanced brackets: {open_brackets} opening vs {close_brackets} closing")
    
    # Check for parser rules (start with lowercase)
    parser_rules = re.findall(r'^([a-z][a-zA-Z0-9_]*)\s*:', content, re.MULTILINE)
    print(f"Found {len(parser_rules)} parser rules")
    
    # Check for lexer rules (start with uppercase)
    lexer_rules = re.findall(r'^([A-Z][A-Z0-9_]*)\s*:', content, re.MULTILINE)
    print(f"Found {len(lexer_rules)} lexer rules")
    
    # Check for unterminated strings in lexer rules
    for i, line in enumerate(lines, 1):
        if ':' in line and "'" in line:
            single_quotes = line.count("'")
            if single_quotes % 2 != 0 and not line.strip().endswith(';'):
                warnings.append(f"Line {i}: Possible unterminated string: {line.strip()}")
    
    # Check for missing semicolons after rules
    rule_pattern = re.compile(r'^[a-zA-Z_][a-zA-Z0-9_]*\s*:.*', re.MULTILINE)
    for match in rule_pattern.finditer(content):
        rule_start = match.start()
        # Find the end of this rule (next rule or EOF)
        next_rule = rule_pattern.search(content, match.end())
        if next_rule:
            rule_content = content[rule_start:next_rule.start()]
        else:
            rule_content = content[rule_start:]
        
        # Check if rule ends with semicolon
        if not rule_content.rstrip().endswith(';'):
            rule_name = match.group(0).split(':')[0].strip()
            warnings.append(f"Rule '{rule_name}' may be missing a semicolon")
    
    # Report results
    print(f"\nValidation results for {grammar_file}:")
    print(f"  Parser rules: {len(parser_rules)}")
    print(f"  Lexer rules: {len(lexer_rules)}")
    print(f"  Errors: {len(errors)}")
    print(f"  Warnings: {len(warnings)}")
    
    if errors:
        print("\nErrors:")
        for error in errors:
            print(f"  ❌ {error}")
    
    if warnings:
        print("\nWarnings:")
        for warning in warnings[:10]:  # Limit to first 10 warnings
            print(f"  ⚠️  {warning}")
        if len(warnings) > 10:
            print(f"  ... and {len(warnings) - 10} more warnings")
    
    if not errors:
        print("\n✅ Grammar file appears to be syntactically valid!")
        print("Note: Full validation requires ANTLR4 to parse the grammar.")
        return True
    else:
        print("\n❌ Grammar file has errors that need to be fixed.")
        return False

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python validate_grammar.py <grammar_file>")
        sys.exit(1)
    
    grammar_file = sys.argv[1]
    success = validate_grammar(grammar_file)
    sys.exit(0 if success else 1)
