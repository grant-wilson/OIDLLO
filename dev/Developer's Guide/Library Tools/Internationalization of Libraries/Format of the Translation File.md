# Format of the Translation File

Omnis structures the export text file as a sequence of three elements per string literal. Each element is on a separate line in the export file. Each line starts with a keyword that identifies its purpose:

- `REF=` – an identifier for the text string location
- `OLD=` – the original text string in quotes, including control characters
- `NEW=` – an empty string (`""`) for you to fill in with the translation

Omnis regards all other lines as comments and ignores them on import.

> **Warning:** You must not change the `REF=` and `OLD=` strings, as they identify the string.

```omnis
REF=2/56/6
OLD=" "
NEW=""
```

To translate the library, you type the `NEW` text item within the supplied quotes so the final file is in this form:

```omnis
REF=2/56/6
OLD=" "
NEW=" "
```

If the old string contains a double quote character, Omnis places it within single quotes, and the `NEW` string should match it. If any item contains more than a single literal, the `OLD=` line will consist of the right number of separate, quoted strings, each separated by a space. This is common in parameter lists.

> **Note:** Strings can be 255 characters or fewer in length.

## Translation Options

Leaving the `NEW=` as it is:

```omnis
NEW=""
```

tells Omnis to leave the `OLD=` string unchanged and untranslated.

Removing the quotes after `NEW=`:

```omnis
NEW=
```

tells Omnis to replace `OLD=` with an empty string.

Finally, putting an empty space character between the quotes has the effect of displaying an empty string but this, in fact, stores the space character. This is not a recommended way of blanking out text.

## REF= Line Structure

The `REF=` line is made up of seven numeric values separated by slashes. For example:

```omnis
REF=5/257/-1/1/4/1/0
```

The first value represents the field type (menu, window, and so on). The six remaining values are members of an internal structure and provide the following information:

- Object number
- Field number or `-1`
- Procedure number or `-1`
- Offset within procedure
- Flags (for completeness)

## Additional Export Content

Other text output by Export includes:

- A header giving the library name
- A subhead at each change of object
- A comment before each triplet which gives the complete context for the literal text

The text has no other control codes. Each platform terminates the lines in its own way.