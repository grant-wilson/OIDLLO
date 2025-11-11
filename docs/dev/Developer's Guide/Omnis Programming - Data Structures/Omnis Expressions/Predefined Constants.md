# Function Parameters

## Indirect References

Square bracket notation gives you the ability to refer to a value indirectly, letting you code quite general expressions that evaluate to different results based on the values of variables in the expression.

**Note:** There is a significant performance penalty in using indirection.

### Escaping Square Brackets

If you need to use `[` or `]` in a string but do not want the contents evaluated, then use `[[` and `]]` to enclose the contents—double up the first or opening square bracket. This is useful when you use square bracket notation with external languages that also use square brackets, such as the VMS file system or DDE.

## Predefined Constants

You will often find situations in Omnis where you must assign a value that represents some discrete thing or choice. Omnis has a set of predefined constants you should use for this kind of data.

For example, a format type (represented by the `$formattype` attribute in dot notation expressions) can be one of the following cases: File, Window, Report, Search, Menu and Table. Each of these is represented by a predefined constant: `kFile`, `kWindow`, `kReport`, `kSearch`, `kMenu` and `kTable`, respectively.