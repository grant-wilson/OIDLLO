# Strings

## #S1, #S2, #S3, #S4, #S5

These string variables store string values up to 10,000,000 characters long. Initialized to an empty value, their values are retained when a new library is opened. They can be reinitialized using the `Clear range of fields` command.

For compatibility with earlier versions of Omnis, these variables have fixed lengths when used as list columns (that is, the "Store long data" option is unchecked). In this case, their maximum capacities or lengths are:

- `#S1`: 80 characters
- `#S2`: 80 characters
- `#S3`: 40 characters
- `#S4`: 20 characters
- `#S5`: 15 characters

### Example

```omnis
Define list {#S5}
```

This creates a list with a column width of 15 characters. You can override the column widths by specifying the number of characters along with the list definition using `fieldname/number`. For example:

```omnis
Define list {#S5/255}
```

Alternatively, checking the "Store long data" option for a list field will allow up to 10,000,000 characters for a list column.