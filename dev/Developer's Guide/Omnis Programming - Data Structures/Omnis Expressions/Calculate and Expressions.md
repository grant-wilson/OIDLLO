# Omnis Expressions

This section describes how to use the `Calculate` command with its accompanying expression language. It also discusses the square bracket notation for strings mentioned above in Client/Server Programming. See the separate section below for an extensive discussion of the Omnis Dot Notation Expressions.

## Calculate and Expressions

The Omnis `Calculate` command lets you assign a value calculated from an Omnis expression to a field or variable. Expressions consist of field names, functions, variables, dot notation strings, operators, and constants. For example:

```omnis
con('Jon', 'McBride')
```

The `con()` function joins together, or concatenates, the two string constants `"Jon"` and `"McBride"`. You must enclose a string in single quotes.

### Operator Precedence

The table shows the Omnis operators in precedence order—the order in which they get evaluated by Omnis. The heavy borders inside the table separate operators at the same level, which get evaluated left to right in the expression.

| Operator | Symbol |
|----------|--------|
| Parentheses | `()` |
| Unary minus | `-` |
| Multiplication | `*` |
| Division | `/` |
| Addition | `+` |
| Subtraction | `-` |
| Less than | `<` |
| Greater than | `>` |
| Equal to | `=` |
| Less than or equal to | `<=` |
| Greater than or equal to | `>=` |
| Not equal to | `<>` |
| AND | `&` |
| OR | `|` |

When you combine expressions with operators, the order of expressions will often make a difference in interpretation of the expression; this is a consequence of the mathematical properties of the operators such as subtraction and division. You can group expressions using parentheses to ensure the right results. For example:

```omnis
Calculate #1 as 100 * (2 + 7)
```

This evaluates the expression in parentheses first, giving a value of 900. If you leave off the parentheses:

```omnis
Calculate #1 as 100 * 2 + 7
```

Omnis evaluates the `*` operator first, so it multiplies `100*2`, then adds `7` for a value of 207.