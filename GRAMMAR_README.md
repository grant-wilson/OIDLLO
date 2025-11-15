# Omnis 7 ANTLR4 Grammar

This document describes the ANTLR4 grammar for the Omnis 7 programming language.

## Overview

The grammar (`Omnis7.g4`) provides a complete formal specification of the Omnis 7 programming language syntax. Omnis 7 is a Pascal-like interpreted language used in Omnis Studio for building client/server applications.

## Grammar Structure

The grammar is organized into the following major sections:

### 1. Program Structure
- **Program**: Root rule - a sequence of statements
- **Statement**: Commands, control structures, variable declarations, or comments
- **Comment**: Single-line comments starting with semicolon (`;`)

### 2. Variable Declarations
Supports four types of variable declarations:
- **Local Variable**: Visible only within the procedure
- **Format Variable**: Visible within a format (window, report, etc.)
- **Library Variable**: Visible throughout the library
- **Parameter**: Procedure parameters

#### Data Types
The grammar supports all Omnis data types:
- `Character` - Text/string data (with optional max length)
- `Integer`, `Long integer`, `Short integer` - Integer numbers
- `Number` - Floating point or fixed decimal (with optional precision: 0-14 dp)
- `Date` - Date and time values (subtypes: Date 1900/1980/2000, Time, Datetime)
- `Boolean` - True/false values
- `List` - List/array data
- `Picture` - Image data
- `Binary` - Binary data
- `Itemref` - Item references
- `Fieldname` - Field name references

#### Variable Naming
- Standard identifiers: `fieldName`, `myVariable`
- Hash variables (global): `#1` to `#60`, `#S1` to `#S5`, `#L1` to `#L8`, `#F`, `#NULL`, etc.
- Local percent variables: `%count`, `%total`
- Local double-percent variables: `%%name`, `%%text`

### 3. Control Structures

#### If-End If
```omnis
If calculation
  ; statements
Else If flag true
  ; statements
Else
  ; statements
End If
```

Variants:
- `If calculation` - Test calculated expression
- `If flag true` / `If flag false` - Test flag status
- `If canceled` - Test if operation was canceled
- `Else If calculation` / `Else If flag true` / `Else If flag false`

#### While-End While
```omnis
While calculation
  ; statements
End While
```

Variants:
- `While calculation` - Continue while expression is true
- `While flag true` / `While flag false` - Continue based on flag status

#### Repeat-Until
```omnis
Repeat
  ; statements
Until calculation
```

Variants:
- `Until calculation` - Exit when expression is true
- `Until flag true` / `Until flag false` - Exit based on flag status
- `Until break` - Explicit break condition

#### For-End For
```omnis
For each line in list from 1 to #LN step 1
  ; statements
End For

For field value myVar from 1 to 100 step 5
  ; statements
End For
```

Options:
- `Selected lines only` - Process only selected list lines
- `Descending` - Iterate in reverse order

#### Switch-End Switch
```omnis
Switch
  Case value1
    ; statements
  Case value2
    ; statements
  Default
    ; statements
End Switch
```

#### Reversible Block
```omnis
Begin reversible block
  ; statements that will be reversed when block ends
End reversible block
```

### 4. Commands

The grammar includes over 450 built-in Omnis commands organized into categories:

#### Calculation Commands
- `Calculate fieldName as expression` - Assign value to field/variable
- `Set reference expression` - Set reference value

Options: `Use fld() of name`, `Redraw field`, `All windows`

#### Data Manipulation Commands
- `Find`, `Find first`, `Find last` - Search for records
- `Next`, `Previous` - Navigate records
- `Enter data` - Open data entry
- `Clear data` - Clear current record
- `Delete`, `Delete with confirmation` - Delete records
- `Prepare for edit`, `Prepare for insert` - Prepare for data modification
- `Update files` - Save changes
- `Flush data` - Force write to disk

#### Flow Control Commands
- `Break to end of loop` - Exit loop early
- `Break to end of switch` - Exit switch statement
- `Jump to start of loop` - Continue to next iteration
- `Quit procedure` - Exit procedure
- `Quit all procedures` - Exit all procedures
- `Quit to enter data` - Return to data entry
- `Quit Omnis` - Exit application

#### Procedure Commands
- `Call procedure Format/Number (params)` - Call procedure
- `Call procedure with return value` - Call with return value
- `Call external routine` - Call external DLL function
- `Call method $cinst.$minv/10` - Call object method (notation)

#### Window Commands
- `Open window`, `Close window`, `Close all windows`
- `Redraw windows`, `Redraw named fields`, `Redraw numbered fields`
- `Enable fields`, `Disable fields`
- `Show fields`, `Hide fields`

#### File Commands
- `Open data file`, `Close data file`
- `Set current data file`, `Set main file`
- `Clear main file`, `Clear all files`
- `Create data file`

#### List Commands
- `Set current list` - Set the current list
- `Define list {col1,col2}` - Define list columns
- `Add line to list`, `Insert line in list`, `Delete line in list`
- `Replace line in list`, `Clear line in list`, `Clear list`
- `Load from list` - Load data from list to fields
- `Build list from file` - Build list from data file
- `Build list from select table` - Build list from SQL result
- `Select list line(s)`, `Deselect list line(s)`
- `Sort list`, `Search list`, `Merge list`

#### SQL Commands
- `Start session {sessionType}` - Start database session
- `Set current session`, `Set database version`
- `Set hostname`, `Set username`, `Set password`
- `Perform SQL {SELECT * FROM table}` - Execute SQL
- `Begin SQL script`, `End SQL script`, `Execute SQL script`
- `Commit current session`, `Rollback current session`
- `Declare cursor`, `Open cursor`, `Close cursor`
- `Fetch first row`, `Fetch next row`, `Fetch last row`, `Fetch previous row`

#### Message Commands
- `OK message {text}` - Display OK dialog
- `Yes/No message {text}` - Display Yes/No dialog
- `No/Yes message {text}` - Display No/Yes dialog
- `Working message {text}` - Display working message
- `Close working message` - Close working message
- `Sound bell` - Play system beep

#### System Commands
- `Open library`, `Close library` - Library management
- `Launch program` - Launch external program
- `Trace on`, `Trace off` - Toggle execution trace
- `Breakpoint` - Debug breakpoint

#### External Commands
- `Call DLL`, `Register DLL`
- `Load external routine`, `Unload external routine`

#### Test Commands
All test commands set the flag based on the test result:
- `Test for valid calculation {expression}` - Test if calculation is valid
- `Test for a current record` - Test if record exists
- `Test for window open` - Test if window is open
- `Test for field enabled` - Test if field is enabled
- `Test if file exists` - Test if file exists
- `Test clipboard` - Test if clipboard has data

#### Set Commands
- `Set return value` - Set procedure return value
- `Set event recipient` - Set event handler
- `Set window control procedure`, `Set library control procedure`
- `Set timer procedure` - Set timer callback

### 5. Expressions

The grammar supports full expression evaluation with proper operator precedence:

#### Operator Precedence (highest to lowest)
1. Unary minus (`-`)
2. Multiplication (`*`), Division (`/`), Modulo (`mod`)
3. Addition (`+`), Subtraction (`-`)
4. Relational operators (`>`, `<`, `>=`, `<=`, `=`, `<>`)
5. Logical operators (`&`, `|`, `AND`, `OR`)

#### Expression Types
- Arithmetic: `10-2*3`, `COST*(1+MARKUP/100)`
- Relational: `CODE=0`, `PRICE>100`, `NAME<>'Smith'`
- Logical: `(A>0) & (B<100)`, `FLAG1 | FLAG2`
- String concatenation: Not explicitly defined (use `con()` function)
- Function calls: `con('Hello', ' ', 'World')`, `len(#S1)`

### 6. Functions

The grammar includes all major Omnis function categories:

#### String Functions
- `asc(string, position)` - ASCII value of character
- `cap(string)` - Capitalize words
- `chk(string1, string2, string3)` - Character-by-character comparison
- `chr(code1, code2, ...)` - Convert ASCII codes to string
- `con(string1, string2, ...)` - Concatenate strings
- `len(string)` - String length
- `low(string)` - Convert to lowercase
- `mid(string, start, length)` - Extract substring
- `pos(substring, string)` - Find position of substring
- `upp(string)` - Convert to uppercase

#### Numeric Functions
- `abs(number)` - Absolute value
- `int(number)` - Integer part
- `rnd(number, precision)` - Round to precision
- `sqr(number)` - Square
- `sqrt(number)` - Square root
- `mod(dividend, divisor)` - Modulo
- `max(n1, n2, ...)` - Maximum value
- `min(n1, n2, ...)` - Minimum value
- `sin(angle)`, `cos(angle)`, `tan(angle)` - Trigonometric
- `log(number)`, `exp(number)` - Logarithm and exponential

#### Date/Time Functions
- `year(date)`, `month(date)`, `day(date)` - Extract date parts
- `hour(time)`, `minute(time)`, `second(time)` - Extract time parts
- `dat(datetime)` - Extract date from datetime
- `tim(datetime)` - Extract time from datetime

#### List Functions
- `lst(col1, col2, ...)` - Build list value
- `jst(value, column, ...)` - Justified list value

#### System Functions
- `fld(fieldname1, fieldname2, ...)` - Field value by name
- `eval(string)` - Evaluate calculation string
- `evalf(string)` - Evaluate and tokenize calculation string

#### Lookup Functions
- `lkp(...)` - Lookup value in related file

### 7. Literals

The grammar supports:
- **Numbers**: `123`, `45.67`, `0.5`
- **Strings**: `'Hello'`, `"World"`, `'It''s'` (doubled quotes for escaping)
- **Booleans**: `true`, `false`, `kTrue`, `kFalse`
- **Null**: `#NULL`, `kNull`

### 8. Comments

Single-line comments start with semicolon:
```omnis
; This is a comment
Calculate #1 as 10  ; Comment after statement
```

## Usage Examples

### Example 1: Simple Calculation
```omnis
Local variable L_TOTAL (Number 2 dp)
Calculate L_TOTAL as PRICE * QUANTITY
OK message {con('Total: ', L_TOTAL)}
```

### Example 2: If Statement
```omnis
If CODE=0&#AFTER
   Sound bell
   OK message {'Invalid code'}
End If
```

### Example 3: While Loop
```omnis
Calculate %count as 1
While %count<=10
   Calculate %sum as %sum + %count
   Calculate %count as %count + 1
End While
```

### Example 4: For Loop with List
```omnis
Set current list #L1
Define list {NAME,PRICE,QUANTITY}
For each line in list from 1 to #LN step 1
   Load from list
   Calculate TOTAL as PRICE * QUANTITY
   Print record
End For
```

### Example 5: SQL Operations
```omnis
Set current session {mySession}
Start session {SQLINK}
Set database version {ORACLE}
Set hostname {'localhost'}
Perform SQL {SELECT * FROM CUSTOMERS WHERE CITY='London'}
If flag true
   Set current list #L1
   Build list from select table
End If
```

### Example 6: Procedure Call
```omnis
; Call procedure 10 in MyWindow format
Call procedure MyWindow/10 (param1, param2)

; Call with return value
Call procedure Utils/5 (input) with return value %result

; Call object method using notation
Call method $cinst.$validate(#S1)
```

## Using the Grammar

### With ANTLR4

1. **Install ANTLR4**:
   ```bash
   # Using pip
   pip install antlr4-tools
   
   # Or download from https://www.antlr.org/
   ```

2. **Generate Parser**:
   ```bash
   # For Java
   antlr4 Omnis7.g4
   javac Omnis7*.java
   
   # For Python
   antlr4 -Dlanguage=Python3 Omnis7.g4
   
   # For JavaScript
   antlr4 -Dlanguage=JavaScript Omnis7.g4
   
   # For C#
   antlr4 -Dlanguage=CSharp Omnis7.g4
   ```

3. **Test the Parser**:
   ```bash
   # Using grun (Java TestRig)
   grun Omnis7 program -gui < test.omnis
   
   # Or with tokens
   grun Omnis7 program -tokens < test.omnis
   
   # Or with parse tree
   grun Omnis7 program -tree < test.omnis
   ```

### Integration Examples

#### Python Example
```python
from antlr4 import *
from Omnis7Lexer import Omnis7Lexer
from Omnis7Parser import Omnis7Parser

def parse_omnis_code(code):
    input_stream = InputStream(code)
    lexer = Omnis7Lexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = Omnis7Parser(token_stream)
    tree = parser.program()
    return tree

# Parse Omnis code
code = """
Local variable L_COUNT (Integer)
Calculate L_COUNT as 0
While L_COUNT < 10
    Calculate L_COUNT as L_COUNT + 1
End While
"""
tree = parse_omnis_code(code)
print(tree.toStringTree(recog=parser))
```

#### JavaScript/TypeScript Example
```javascript
import antlr4 from 'antlr4';
import Omnis7Lexer from './Omnis7Lexer.js';
import Omnis7Parser from './Omnis7Parser.js';

function parseOmnisCode(code) {
    const chars = new antlr4.InputStream(code);
    const lexer = new Omnis7Lexer(chars);
    const tokens = new antlr4.CommonTokenStream(lexer);
    const parser = new Omnis7Parser(tokens);
    return parser.program();
}

// Usage
const code = `Calculate #1 as 10`;
const tree = parseOmnisCode(code);
```

## Grammar Limitations and Notes

1. **Case Sensitivity**: The grammar is case-insensitive for keywords but case-sensitive for identifiers. You may need to preprocess input to handle case variations.

2. **String Escaping**: Omnis uses doubled quotes for escaping within strings (e.g., `'It''s'` for "It's").

3. **Command Variations**: Many commands have multiple forms. The grammar attempts to cover the most common variations.

4. **External Commands**: External commands (from DLLs/extensions) are not explicitly defined since they can vary by installation. They're handled by the generic `otherCommand` rule.

5. **Notation Syntax**: Object notation (e.g., `$cinst.$fieldname`) is partially supported through the IDENTIFIER rule that allows `$` prefix.

6. **SQL Statements**: SQL statements within `Perform SQL {...}` blocks are treated as arbitrary text and not parsed by this grammar.

7. **Hash Variables**: The grammar includes common hash variables but may not cover all system-defined hash variables.

8. **Line Continuations**: The grammar supports backslash line continuations.

## Testing

Create test files with `.omnis` extension and use them to validate the grammar:

**test_simple.omnis**:
```omnis
; Simple test
Local variable L_NUM (Integer) = 10
Calculate L_NUM as L_NUM + 5
OK message {con('Result: ', L_NUM)}
```

**test_loop.omnis**:
```omnis
; Loop test
For field value %i from 1 to 10 step 1
   Calculate %sum as %sum + %i
End For
```

**test_sql.omnis**:
```omnis
; SQL test
Start session {ORACLE}
Perform SQL {SELECT * FROM USERS}
If flag true
   Build list from select table
End If
```

## Contributing

To extend or improve the grammar:

1. Review the Omnis 7 documentation in `docs/ref/Reference/`
2. Add or modify parser/lexer rules in `Omnis7.g4`
3. Test with real Omnis code samples from `omnisproj/`
4. Update this README with any new features or changes

## References

- [ANTLR Documentation](https://www.antlr.org/)
- [Omnis Studio Documentation](https://www.omnis.net/documentation/)
- Omnis 7 Reference Manual: `docs/ref/Reference/`
- Omnis 7 Developer's Guide: `docs/dev/Developer's Guide/`

## License

[Specify license here - same as parent project]
