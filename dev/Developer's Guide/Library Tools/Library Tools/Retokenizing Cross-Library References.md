# Report Documentation

Both commands send the report to the current report destination that you set with the **File >> Report Destination** menu item (see *Developing Client/Server Applications in Omnis*).

You can build your own report that generates documentation automatically using dot notation expressions to access the attributes of each object. Using this approach, you can document any library, not just the design library.

# Retokenizing Cross-Library References

As you write your Omnis procedures, the Omnis procedure editor translates the commands you enter into a special internal object that can replace field and file format names with numbers. Omnis calls this translation process **tokenization**. Omnis tokenizes the file format and field name into their identifying numbers: the file format identifier and the field number within the file format.

For instance, you might refer to the `ZIP_CODE` field in the `FCUSTOMERS` file format defined in library `TOURS.LBR`. In that library, Omnis refers to `FCUSTOMERS` by its identifier, for example, 7, and to the `ZIP_CODE` field by its field number in the file format, for example, 4.

When you make a cross-library reference to an object defined in another library, you refer to the library name, the object name, and the field name. In this case, Omnis tokenizes only the field name, leaving the file format and library names in their text form.

> **ℹ️ Note:** The Omnis Find and Replace dialog with the **Field Names** option for searching for field names does not see external field names. You can search for the entire command, including the external field names, using the **Complete Text** option, but you cannot replace text this way.

## Retokenize External Fields Menu

The hierarchical **Retokenize external fields** menu in the **Library** file menu has three menu items, each of which searches the current library for external field references with the library specified and replaces the reference with a specific object:

### Use file names and field tokens

Represent field references with the file format name and field number; ensures existing tokens are safe to use; this is the Omnis default behavior. You use this menu item to convert references after completely tokenizing them with the **Use file and field tokens** menu item, or when converting a library with changed file format identifiers from a previous version of Omnis (see below).

### Use file and field tokens

Represent field references with fully tokenized file format and field numbers; this makes the library smaller and more efficient, but you should use it only when the libraries are stable, just before deployment, for example.

### Use file and field names

Represent field references with file format and field names and no tokenization at all. You use this to convert a library with changed field identifiers from previous versions of Omnis (see below).

> **💡 Best Practice:** For the best mix of performance and safety, you should convert your libraries with **Use file and field tokens** just before deploying the application, then retokenize with **Use file names and field tokens** to continue working on the libraries for the next release. You should not continue working on libraries once you have fully tokenized the external field references.

> **⚠️ Warning:** Whenever you run any of the retokenizing options, you must have open all the external libraries to which the current library refers. Not doing so will cause the loss of the external field names.

> **ℹ️ Note:** Retokenizing specifies the object for conversion but does not change the standard format of Omnis; any external field references you add after retokenizing are represented by the file format name and field number.

## Converting from Previous Versions

In previous versions of Omnis, you could invalidate field references in a number of ways:

- By deleting a file format and creating a new one with the same name
- By entering a field reference to another library, then clicking on the line with the reference in the procedure editor later with the external library not open
- By entering a field reference to another library, then rebuilding the other library from the VCS

In a multiple library scenario, each developer might have had a copy of a shared library on a local file system. As you developed your own library, making references to the shared library copy, Omnis tokenized names based on the identifiers in the copy. When you integrated, however, it might have been with a base, official copy that changed since you made your copy. Alternatively, you could have changed the numbers in your copy. In either case, the identifiers may therefore have changed, making your tokenized names invalid. The name may refer to a different field; it may even refer to nothing at all.

When converting to the current version of Omnis, you need to convert your libraries to use the new field reference scheme using external file format names. You will only need to do this once for libraries from previous versions of Omnis; the current version automatically tokenizes correctly.

### Converting Libraries with External Field References

To convert your old Omnis libraries with external field references:

1. Open all the external libraries in their original form, then open the dependent library and make it the current library
2. Retokenize the current library with **Use file names and field tokens**
3. Close the external libraries

If you have changed only file format objects but not fields in the objects, then you're done; you have libraries using the new, safer tokenization scheme.

### Converting Libraries with Restructured File Formats

You may want to restructure your file formats, changing the field identifiers by rearranging or otherwise changing the order of the fields within the objects in an external library. This requires more extensive retokenization, since you need to keep the field names untokenized as well as the file format names.

1. Open all the external libraries in their original form, then open the dependent library and make it the current library
2. Retokenize the current library with **Use file and field names**
3. Close the external libraries
4. Restructure the libraries
5. Open the restructured libraries and the dependent library, making it the current library
6. Retokenize the dependent library with **Use file names and field tokens**