# Bind Variables vs Square Bracket Notation

## Performance and Flexibility Considerations

> **Note**: Some remote database systems do not allow bind variables. In these cases, Omnis will behave as though they do, though performance will reflect text substitution overhead.

> **Best Practice**: Generally, using bind variables performs better and is more flexible with respect to data representation than square bracket notation.

## When to Use Square Bracket Notation

You should use square bracket notation only when:

- The notation expression evaluates to a part of a SQL statement broader than just a value reference (such as an entire WHERE clause, for example)
- You know that simple value substitution is all you need

### Limitations of Square Bracket Notation

Square bracket notation works best for numeric data. Strings tend to cause problems because of the issues with quoting:

- You **must** include quotes when using square bracket notation
- You **don't** need quotes when using bind variables

### When Bind Variables Are Required

You should use bind variables in the following scenarios:

- **NULL data**: If you are inserting `NULL` data into the database, you should use bind variables, since square bracket notation tends to insert empty strings into the SQL statement, not SQL nulls
- **Pictures**: Binary image data
- **Binary data**: Any binary data types
- **Very long text**: Large text fields or content

## Data Type Matching

Omnis converts the data in an Omnis field or variable into the corresponding SQL data type. Since each DAM maps to a wide variety of data types on servers, the DAM determines the correct conversion.

See the appendix **DAM Data Type Mappings** for details on how each DAM maps SQL data types into Omnis and vice versa.