# Field Type: Character Case Formatting

## Upper Case

```omnis
q U
```

Forces all characters in the field to upper case.

## Lower Case

```omnis
q L
```

Forces all characters in the field to lower case.

## Left Adjustment

```omnis
q <
```

Fills placeholders from left to right for left adjustment of the field. Must be leading characters in field.

## Truncation

```omnis
q X
```

Truncates the value if it exceeds format length.

> **Note:** `X` truncates the front of the string. Use the sequence `<X` to truncate the end of the string.

# National Fields

National fields are similar to character fields. They can store up to 10,000,000 single-byte characters.

When you sort national fields, Omnis sorts the values according to the ordering used by a particular national character set.

## Sorting Behavior

The ordering for the English language follows: A, a, B, b, C, c, D, ...

For example, if the previous values were values of a national field, Omnis would sort them as follows:

AARDVARK, ANT, Antelope, adder, aSP, BABOON

## Platform-Specific Ordering

- **Windows**: The national field ordering is defined in the `OMNIS.INI` file
- **Macintosh**: The ordering is stored in a resource

## Data File Ordering

If you store data in an Omnis data file, Omnis stores a copy of the ordering in the file along with the data. If you use the data on another machine, Omnis preserves the original ordering.

## Formatting

National fields use the same formatting characters as character strings.