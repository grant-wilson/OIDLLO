# Open lookup file

Opens an Omnis data file for use as a lookup file with an optional reference label for identification in `lookup()` functions.

**Platform:** All

**Parameters:**
- Lookup reference or label (optional)
- Data file name
- File format name
- Index field number

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Open lookup file {[lookup-reference/]data-file-name/file-name/field-number}
```

## Description

This command opens an Omnis data file for use as a lookup file. Each lookup file can be given a reference name which is used in subsequent `lookup()` functions to select a particular data file and file format. Once a lookup file has been opened, the file formats within it can be used to look up field values based on an indexed search.

Each file format should consist of at least two fields: the first is the index (usually a character field), and the second can be any field type. For example, the data file `LAREAS.DF1` has the following file structure:

```
File name FPIC
Field1    Char Indexed
Field2    Picture

File name FCITIES
Field1    Char Indexed
Field2    Char
```

The parameters for the Open lookup command are entered with "/" between each one. The first parameter is a label that you create to become the reference to that lookup "channel". If you omit this label, Omnis assumes that you will use only one lookup file and the `lookup()` function can be used without its first parameter. The label you give to each lookup is case-insensitive, and if you use the same one twice, the previous lookup file is closed.

A flag true is returned if the data file can be found and opened.

Note that the index and field are specified as numbers because your particular library may not include the file format used in the lookup data file. If you omit either number, the default is to use the first field as the index and the second as the field value to be returned in the `lookup()` function.

## File Path Resolution

Omnis looks for the data file using the following rules:

- **Windows:** The current PATH and additional paths included in the Omnis environment variable are searched. The `AUTOEXEC.BAT` file sets up the environment variables, for example:
  ```
  PATH C:\;C:\WINDOWS;C:\DOS;C:\DOS\TOOLS
  SET OMNIS=C:\WINDOWS\LOOKUPS
  ```

- **Macintosh:** The System folder, Omnis folder, and then the root of each mounted volume is searched, in that order.

## Multiple Lookup Files

You can open more than one file format within a particular data file by assigning a different label to each lookup:

```omnis
Open lookup file {City2/LOOKUP.DF1/FCITIES2}
Open lookup file {City/LOOKUP.DF1/FCITIES}
Open lookup file {Country/LOOKUP.DF1/FCOUNTRIES}
```

The flag is set if the lookup is successful, that is, the data file is opened, the file slot exists, and the indexed field is indeed indexed. The lookup file is closed if the command is reversed (see `Begin reversible block`).

## Closing Lookup Files

Lookup files can be closed by using the `Close lookup file` command, but this is not necessary. All lookup files associated with a library are closed automatically when the library quits.

## Maintaining Lookup Data

You can maintain the data within the lookup file from within the library by:

1. Adding the appropriate file formats to your library
2. Changing the data file to the lookup file using `Open data file`
3. Opening a window and editing/inserting data in the usual way
4. Returning to the original data file

You can also load multiple data files with the `Open data file` command.

## Example

```omnis
Open lookup file {City/HD:LOOKUP.DF1/FCITIES/1}
If flag true
    OK message {The city you require is [lookup('City','I',2)]}
End If
```

This example opens a data file called `LOOKUP.DF1` and assigns the label "City" to the lookup channel. The City lookup uses the file format `FCITIES` within that data file and uses the first index to search for the required data. The OK message uses the `lookup()` function to search the first indexed field for an exact match with the value "I". If the match is found, the value of field 2 in the matched record is returned and displayed as part of the OK message. If no match is found, the `lookup()` function returns an empty value.

## See also

`Open data file`, `Set current data file`, `Set default data file`, `Close lookup file`, `Begin reversible block`