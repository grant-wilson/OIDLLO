# Rebuild Indexes

```omnis
Calculate %FIN as #CT

Ok message {Time for build indexes is [(%FIN-%START)/60] minutes

Close import file
```

# Importing Connected Files

The rules discussed for the Utilities menu items **Import Data** and **Export Data** apply to procedures as well.

When connected files are involved, one unique indexed field for each parent record must be exported so that connected data can be reconstructed. When a file with connections is imported, an automatic find field must be included on the window for each parent file. This field must be indexed and is used to locate the parent record so that the connection is re-established as the main file is updated.

# Translate Input/Output Option

The Windows environment uses the ANSI character set and not the standard DOS extended ASCII characters as used by many other programs and printers. The **Translate input/output** option available on **File >> Omnis Preferences >> Options** causes Omnis to convert ANSI to ASCII when text is exported, and to convert ASCII to ANSI when data is imported. This option has an effect only if ASCII/ANSI values greater than 127 are used.