# Export

The **Utilities >> Language Tools >> Export** menu item opens a standard file dialog that lets you select the name of the export file. The name defaults to that of the library plus `.TXT` for Windows and `.TEXT` for the Macintosh. Omnis generates a file consisting of all the literal text strings as a standard ASCII text file in the format of the current platform. If the file already exists, Omnis asks if you want to overwrite it.

As Omnis writes each text item to the file, it creates an empty text string as a template for the translated text. The translator then adds the new text using a text editor.

## Export with Merge

The **Utilities >> Language Tools >> Export with merge** menu item works the same way as Export but first asks for the name of an existing (already translated) file whose text items will be merged with the exported output. If a text item in the library exactly matches one in the merge file, and you have translated that text item, then Omnis retains the translated text and uses it as the starting point for further translation work.

## Strip Comments

You generally don't translate comments in procedures into foreign languages. The **Utilities >> Language Tools >> Strip Comments** toggle menu item lets you filter out comments when you build a text file for translation. If you select this menu item, then Omnis exports no comments of any kind when you choose Export or Export Merge. In any case, a note at the head of the output file reports whether Omnis includes comments or not.