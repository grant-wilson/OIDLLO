# Background Detail

The background detail has no additional attributes except the identifying one, `$background`, which you can use to separate background and foreground objects in a list of window or report details.

# Window Detail

Window details are the foreground objects in windows, such as entry fields, radio buttons, and pictures. All window details share a common set of attributes, most of which you set through the tool palette or tool box for each detail object:

- The color of the border of the detail (`$bordercolor`)
- Whether the detail is calculated (`$calculated`)
- Whether the detail is display only (`$display`)
- Whether the detail is enabled (`$enabled`) and/or active (`$active`) when you open the window (see Open Window Detail below)
- The drag and drop options (`$drag` and `$drop`)
- The floating edge options (`$edgefloat`)
- The 3D effects options (`$effect`)
- The name of the field to which the object corresponds (`$fieldname`)
- Whether the detail is local (`$local`)
- The tab order number of the detail (`$order`)
- The field procedure (`$proc`)
- The color of the field text, if any (`$textcolor`)
- The position of the top edge of the object (`$top`)
- Whether the detail is visible (`$visible`)

**Note:** `$top` represents the pixel position at runtime. The position during design may differ from this by a pixel.

**Note:** The `$display` attribute is not valid for open windows (see the section below on Open Window Detail).

## Window Detail Attributes

- `$active`
- `$bordercolor`
- `$calculated`
- `$display`
- `$drag`
- `$drop`
- `$edgefloat`
- `$effect`
- `$enabled`
- `$fieldname`
- `$local`
- `$order`
- `$proc`
- `$textcolor`
- `$top`
- `$visible`

## Scrolling Detail and Iconic Detail

Window details come in two basic flavors: scrolling details and iconic details. 

- **Scrolling details** are those objects that have scroll bars. These include entry/display fields, list fields of various sorts, and picture fields. They can have horizontal and vertical scroll bars (`$horzscroll` and `$vertscroll`).
- **Iconic details** are those objects that have icons. These include pushbuttons, button areas, and check boxes. They can have an icon id for looking up the icon that represents the field in the window (`$iconid`).

### Scrolling Detail Attributes

- `$horzscroll`
- `$vertscroll`

### Iconic Detail Attributes

- `$iconid`

# Scrolling Detail Types

Scrolling details come in three basic varieties: entry, list, and picture details.

## Entry Detail

The entry detail has several attributes that you set through the tool box for entry and display fields and also for combo boxes, which are entry fields combined with list fields:

- Whether the field is an automatic find field (not relevant for client/server applications, `$autofind`)
- The autotab length of the field (`$autotablength`)
- The format string for displaying the field value (`$formatstring`)
- The type of format string (`$formatmode`)
- Whether the field has a border (`$hasborder`)
- The input mask (entry fields only, `$inputmask`)
- Whether the field has more than one line (`$multiline`)
- Whether to allow negative values (`$negallowed`)
- Whether to make the values unique (`$uniqindex`)
- Whether to force the letters you enter to upper case (`$uppercase`)
- Whether to show null values as NULL or empty (`$shownulls`)
- Whether to show zero values as empty (`$zeroshownempty`)

### Entry Detail Attributes

- `$autofind`
- `$autotablen`
- `$formatmode`
- `$formatstring`
- `$hasborder`
- `$inputmask`
- `$multiline`
- `$negallowed`
- `$uniqindex`
- `$uppercase`
- `$shownulls`
- `$zeroshownempty`

## List Detail

List details add an attribute containing the number of lines in the list (`$listheight`) and whether to show the lines selected in the list using highlighting (`$showselected`).

### List Detail Attributes

- `$listheight`
- `$showselected`

## Picture Detail

Picture details add an attribute containing the picture (`$picture`) and one specifying whether to scale the picture with the field (`$noscale`).

### Picture Detail Attributes

- `$noscale`
- `$picture`

## Table

### Table Attributes

- `$colheader`
- `$enterable`
- `$extendable`
- `$fixedcolumn`
- `$horzdividers`
- `$rowsection`
- `$tabcbobjs`
- `$tabcheight`
- `$tabclinestyle`
- `$tabcobjs`
- `$tabhbobjs`
- `$tabhheight`
- `$tabhlinestyle`
- `$tabhobjs`
- `$tableheader`
- `$tabrbobjs`
- `$tabrheight`
- `$tabrlinestyle`
- `$tabrobjs`
- `$vertdividers`

# Iconic Detail Types

Iconic details include the button and check box details.

## Button Detail

Button details have several attributes corresponding to settings you make in the tool box for pushbuttons and button areas:

- Whether the detail is active in enter data mode (`$actedata`)
- Whether the detail is active when no procedures are executing (`$actnoproc`)
- The kind of button (user-defined, Cancel, OK, and so on, `$buttonmode`)
- Whether the detail is inactive when there is no record in the CRB (`$inactnorec`)
- Whether the button area flashes or not when you press it (`$noflash`)
- Whether Omnis grays out the button when it disables it (`$nogray`)

### Button Detail Attributes

- `$actedata`
- `$actenoproc`
- `$buttonmode`
- `$inactnorec`
- `$noflash`
- `$nogray`

## Check Box Detail

Check box details have no additional attributes beyond the standard iconic detail attributes.

### Check Box Detail Attributes

- `$actedata`
- `$actenoproc`
- `$buttonmode`
- `$inactnorec`
- `$noflash`
- `$nogray`