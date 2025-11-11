# Function Syntax Conventions

This document describes the syntax conventions used throughout the Omnis function documentation.

## Argument Notation

All possible arguments to each function are shown in italic and parentheses. Square brackets enclose optional arguments (for example, `[,number2]`); do not type the brackets when entering an optional argument.

## Type Identifiers

Arguments are represented by type identifiers that indicate the expected data type:

- `string` â€” string values
- `number` â€” numerical values
- `listname` â€” list names
- And similar identifiers for other data types

When a function requires multiple arguments of the same type, a number is appended to the identifier. For example, `string1` represents the first string argument, `string2` represents the second string argument, and so on.

Literal strings in the documentation are always enclosed in quotes.

## Variable-Length Arguments

Some functions accept a list of values or arguments. An ellipsis (`...`) indicates that multiple values can be provided. For example:

```omnis
fld(string1[,string2]...)
```

The ellipsis indicates that the list can contain several values or arguments of the specified type.