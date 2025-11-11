# Date Comparisons

```omnis
If dtm('11 June 92')<(dtm('11 Dec 92')+0)
   OK message {6 is less than 12}
End If
```

> **Note:** You should usually use straight date comparisons if you are comparing full dates. Don't try to convert them into integers or other types of fields. Let Omnis do the work for you.

# Picture Data Type

The `Picture` data type holds color graphics with a size limited only by memory. The space each picture consumes depends on the size and resolution of the image. The internal storage of a picture is either in native format (Windows metafile or Macintosh PICT) or in shared color format. See the explanation of picture fields in *Building Windows* for details. Server databases store the data as a binary object (blob); see the *DAM Data Type Mappings* appendix.

# Binary Fields

The `Binary` type lets you have structured data of unlimited length up to maximum available memory. Omnis does not know anything about the format and structure of the data. In this type of field, you could place, for example, desktop publishing files, MIDI system exclusive files, CAD files, and so on.

There is no built-in conversion between binary fields and other field types and no way of displaying or altering binary fields through commands. You can use an external area in a window to display binary data as long as you have an Omnis extension to manage the display in the external area; see the explanation of external areas in *Building Windows*. You can assign one binary object to another using a calculation command, or you can assign `0` (or anything other than a binary object) to it to empty it.