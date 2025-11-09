# Library variable

This command sets up a variable that is "visible" to all procedures within a library. Library variables are defined in any procedure within a library and are confined to that library. They are an alternative to fields in a memory-only File format.

**Platform:** All

**Parameters:**
- Variable name
- Field type, including Max Length for Character and National only
- Initial value or calculation

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Library variable variable-name (field-type) [= initial-value]
```

## Description

No two library variables within the same library can have the same name. If a library variable and a local or format variable share the same name, the local or format variable will have priority. If a library variable and a File format field share the same name, the library variable will have priority. The Field names window shows the list of library variables.

Within the procedure editor, library variables behave similarly to format and local variables. For example, when a `Library variable` command is copied and pasted, the library variable continues to exist, even after the library variable command is deleted. The definitions for library variables are stored in `#LIBVARS`, a system table format within the library.

Unused library variables can be deleted by holding down the Shift key when selecting the Remove unused variables option from the Modify procedures menu. This is a lengthy operation since the entire library needs to be scanned for a reference to each variable.