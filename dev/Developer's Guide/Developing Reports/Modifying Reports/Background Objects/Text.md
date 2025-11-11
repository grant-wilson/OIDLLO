# Record Sections

Record sections have, in addition to the **Start mode** setting, a checkbox: **Use record spacing after a record section**. Checking this box sets the vertical spacing between the records in the report. The actual measurement of spacing comes from the report parameters (**Modify >> Parameters**) or the `Set record spacing` command in a procedure.

## Background Objects

You can enhance your report with background objects such as text, rectangles, rounded rectangles, circles, ovals, lines, or pictures. If you put these objects in a repeating section such as a Record or Page header section, the objects repeat on the report.

### Text

You can type text within the sections of a report to provide headings and explanations for the data. You can also paste text files directly onto a report by selecting the **Edit >> Paste From File** menu item. Omnis draws text on top of graphics and pictures.

- Select the text tool on the tool palette (or if you want to place several text objects in succession, double-click on the text icon)
- Select a foreground and background color for text objects from the palette if you are using a color system
- Click the mouse at the required position
- Type in the required text

See the description of Text in Building Windows for details on changing font, size, style, and justification using the **Text** menu.

#### Square Bracket Notation

You can use square bracket notation within the text placed directly on a report. This is particularly useful when concatenating text objects so that they form one continuous block of text. A common example is:

```omnis
Dear [FIRSTNAME] [LASTNAME]
```

If you used normal fields in this example, Omnis would sometimes leave a space between the two names depending on the length of the data stored in the fields. Using square bracket notation guarantees the right spacing.

#### Hash Variables

You can put any hash variable on a report either as fields or within square brackets in text strings. For example, you could put the page number (`#P`) and date (`#D`) in a Page header section as follows:

```omnis
Page [#P]
[#D]
```

The record number (`#R`) and time of printing (`#T`) variables may also be of interest. See the Omnis Reference manual for a complete list of hash variables.