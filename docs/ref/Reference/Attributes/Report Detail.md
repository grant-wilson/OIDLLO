# Report Detail

## Notation

```omnis
[$root.$libs.LIBRARYNAME.]$reports.REPORTNAME.$objs.OBJNAME.Attribute
```

## Description

A report format object attribute.

A report detail can be a report field, graphic object (line or background picture), or report section marker. Report fields are of entry or picture type. A report section can be one of several types set by `$sectiontype`.

Attributes that return a measurement are in inches or centimeters depending on `$root.$prefs.$usecms`. To add a new object, use `$add(type,top,left,height,width)`.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | YES | Name of the report format object |
| `$canassign` | NO | True if you can change the report format object's value |
| `$ident` | NO | Unique numeric identifier of the report format object within its group |
| `$objtype` | YES | Object type: `kEntry`, `kPictureobj`, `kText`, `kRect`, `kRoundrect`, `kOval`, `kLine`, `kBackpicture`, or `kSection` |
| `$lineno` | YES | Report line number of the object |
| `$lineoffset` | YES | Offset of the object from the top of the line |
| `$left` | YES | Position of the lefthand edge of the object |
| `$height` | YES | Height of the object as the number of lines |
| `$width` | YES | Width of the object |
| `$floating` | YES | True for a floating report field |
| `$fieldname` | YES | Field name of the object |
| `$text` | YES | Text or calculation stored with the object |
| `$picture` | NO | Picture stored with the object |
| `$visible` | YES | True if the object is visible |
| `$calculated` | YES | True for calculated fields |
| `$totaled` | YES | True for totaled fields, false when `$totalmode` is `kTmNone` |
| `$autofind` | YES | True for automatic find fields |
| `$dupblanks` | YES | True for duplicates blank fields |
| `$nolineifempty` | YES | True for no line if empty fields |
| `$nosecifempty` | YES | True for skip section if empty fields |
| `$zeroempty` | YES | True for zero shown empty fields |
| `$shownulls` | YES | Show nulls attribute for the object |
| `$negbrackets` | YES | True for show negatives with brackets fields |
| `$showcommas` | YES | True for show numbers with commas fields |
| `$noscale` | YES | True for do not scale picture fields |
| `$sectiontype` | YES | Section header type: `kHeading`, `kRecord`, `kSubtotalhead`, `kTotals`, `kPositioning`, `kEndreport`, `kSubtotal1..9`, `kSubtotalhead1..9`, `kReporthead`, `kFooter` |
| `$pagemode` | YES | Page break mode for section header: `kNobreak`, `kNewpage`, or `kTestspace` |
| `$pagespacing` | YES | Page break spacing for section header |
| `$startmode` | YES | Start mode for section headers: `kFollow`, `kFromtop`, `kFromend`, `kFromtopmarg`, or `kFrombottommarg` |
| `$startspacing` | YES | Start spacing measurement for section header |
| `$userecspacing` | YES | True for use record spacing after record section headers |
| `$forecolor` | YES | Foreground color of the object: number between 1 and 16 corresponding to the color table entry or one of the color constants |
| `$backcolor` | YES | Background color of the object or window: number between 1 and 16 corresponding to the color table entry or one of the color constants |
| `$font` | YES | Font for the text |
| `$fontsize` | YES | Font size for the text |
| `$fontextra` | YES | Extra text spacing for report objects |
| `$fontstyle` | YES | Font style for the text; this is a constant or the sum of constants: `kPlain`, `kBold`, `kItalic`, `kUnderline`, `kOutline`, `kShadow` |
| `$align` | YES | Alignment or justification of the object: `kLeft`, `kRight`, or `kCenter` |
| `$backpattern` | YES | Background pattern of the object or window |
| `$linestyle` | YES | Line style for drawing the object border |
| `$desgroup` | YES | Identifier of the head object of this group |
| `$deslock` | YES | True if this object is locked in design mode |
| `$horzslide` | YES | True for horizontally sliding report fields |
| `$horzextend` | YES | True if the object extends horizontally |
| `$pixheight` | NO | Returns the height of the object in pixels |
| `$totalmode` | YES | Totaling mode for report fields, one of the following constants: `kTmNone`, `kTmTotal`, `kTmAverage`, `kTmCount`, `kTmMinimum`, or `kTmMaximum` |
| `$formatstring` | YES | Formatting string for the object |
| `$formatmode` | YES | Type of formatting string for the object, one of the following: `kCharacter`, `kInteger`, `kNumber`, `kDate` |