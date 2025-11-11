# Format Detail

A detail is an object contained within a format object. For example, window objects have a set of foreground and background objects, all of which are details of the window. There are several kinds of format details: window details, report details, report section details, and background details.

## Detail Types and Properties

### Format Detail
- `$align`
- `$backcolor`
- `$backpattern`
- `$desgroup`
- `$deslock`
- `$font`
- `$fontsize`
- `$fontstyle`
- `$forecolor`
- `$height`
- `$left`
- `$linestyle`
- `$pixheight`
- `$text`
- `$width`

### Report Section Detail
- `$sectiontype`
- `$startmode`
- `$startspacing`

### Report Detail
- `$calculated`
- `$fieldname`
- `$fontextra`
- `$lineno`
- `$nolineifempty`
- `$visible`

### Window Detail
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

### Background Detail
- `$background`

## Common Attributes

All format details share some common attributes, most of which you set through the Arrange and Text menus or through drawing in design windows:

- **Alignment or justification** (left, right, center, none) of the detail (`$align`)
- **Background color and pattern** (`$backcolor`, `$backpattern`)
- **Identifier of the head object** of the group of which this detail is a part, if any (`$desgroup`)
- **Lock status** - whether you have locked the detail into position in design mode (`$deslock`)
- **Font properties** - the font, font size, and font style of text in the detail (`$font`, `$fontsize`, `$fontstyle`) and the text itself (`$text`)
- **Foreground color** of the detail (`$forecolor`)
- **Height and width** of the detail (`$height`, `$width`) in lines or pixels, depending on the type of object, and the height in pixels (`$pixheight`)
- **Position** of the left edge of the detail (`$left`)
- **Line style** of the detail border (`$linestyle`)

> **Note:** `$height` can be a negative number representing the number of lines of text the object has (-1, for example, means a single-line entry field or pushbutton) or a positive number representing the height in pixels. `$pixheight` represents the height in pixels for any object, regardless of whether `$height` is negative.