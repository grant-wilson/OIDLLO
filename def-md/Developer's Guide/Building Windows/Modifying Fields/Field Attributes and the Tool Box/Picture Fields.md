End If

End If

(cid:73)(cid:32) The #MOUSEENTER and #MOUSELEAVE events do not distinguish between separate

rows of a table field.

Table Grid Lines

Fields such as bordered entry and display fields appear with their bordering lines intact, and you can create
a spreadsheet cell structure without adding more lines.  You can add grid lines and graphics by drawing or
pasting them into the table in the normal way.  Any graphic placed in the Rows section appears once for
each line in the list.

SHIFT-drag on the left side of the column header section to create a vertical grid, which continues through
the Column and Header.  SHIFT-dragging the left border of the Row section adds a grid line to rows of the
table object.   SHIFT-drag on the top border of the table to create a horizontal grid line.  You can position a
horizontal grid line at any height, and you can make it dissect a field if required.

Picture Fields
Many server databases permit you to store graphics in the database, usually in binary fields (blobs).  You
can display these through picture fields, which must correspond to fields of type picture in Omnis, the name
of which you enter as the Data Field Name.  Picture fields also have Object Names.

You can paste any kind of graphical data into the field from the clipboard with Edit>>Paste, or you can
read a Windows metafile or a Macintosh PICT format file directly with the Edit>>Paste From File menu
item.

You can give picture fields the following attributes:

q Calculated

displays a Calculation entry field for an expression that returns a picture

q Do not scale

causes the display not to scale the picture to the size of the field but to just display that part of the
picture that fits within the field; only applicable without scroll bars; does not affect storage of the
picture

(cid:73)(cid:32) This attribute does not apply to OLE objects.
q Horizontal scroll bar

displays a horizontal scroll bar

q Vertical scroll bar

displays a vertical scroll bar

Omnis runs the field procedure when you click or double-click on the picture field.

If you set the Shared picture format option on (File>>Omnis Preferences>>Options), you tell Omnis to
store the picture in a special format valid across all Omnis platforms.
(cid:73)(cid:32) Storing pictures in shared picture format results in slower displays and increased disk
storage.  Once you put pictures in shared format, you can convert them back again by
copying them to the clipboard.  When you paste, the picture will appear in a standard
graphics format.

