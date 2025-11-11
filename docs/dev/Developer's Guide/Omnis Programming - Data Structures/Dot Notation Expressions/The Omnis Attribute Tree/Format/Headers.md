# Format Headers

The dot notation actually represents all format types within a single type internally, though the validity of the attributes depends on the actual type of format object you are dealing with in the expression. The type breakdown is solely for the purpose of clarifying the attribute structure.

## Overview

A header is a structure that contains information about an object.

There are three types of format header object: file format headers, window headers, and report headers. Each header contains information about the format. The data header contains some extra information for file formats relating to the data file and CRB slot associated with the file format if you are using data files.

> **Note:** You can think of header types as continuations of the attributes for the three format objects; there is a one-to-one relationship between the format headers and the format objects.

These types actually share nothing in common and are quite distinct in the attribute tree.

## Window Header

The window header extends the window type with the various window attributes that you can set through the Window attributes dialog (Modify >> Window Attributes):

- The title of the window (`$title`) and whether to show it (`$showtitle`), which is meaningful only for palette and dialog windows, which have the option of not having a title
- The bounding box of the window (`$top`, `$left`, `$height`, and `$width`, all in pixels)
- The style of window (`$style`)
- The boxes the window possesses (`$closebox`, `$growbox`, `$zoombox`, `$minimizebox`)
- The scroll bars (`$horzscroll`, `$vertscroll`)
- The various check box options (`$showcommands`, `$clickbehind`, `$keepclicks`, `$enablemenu`, `$bringinfront`, and `$modelessdata`)

### Available Attributes

| | | |
|---|---|---|
| `$aligntogrid` | `$showtitle` | `$showcommands` |
| `$backcolor` | `$startfield` | `$sizetogrid` |
| `$backpattern` | `$style` | `$title` |
| `$bringinfront` | `$title` | `$top` |
| `$clickbehind` | `$top` | `$vertgrid` |
| `$closebox` | `$vertgrid` | `$vertscroll` |
| `$defaultsizes` | `$vertscroll` | `$width` |
| `$enablemenu` | `$width` | `$zoombox` |
| `$growbox` | `$zoombox` | |
| `$height` | `$horzgrid` | |
| `$horzgrid` | `$horzscroll` | |
| `$horzscroll` | `$keepclicks` | |
| `$keepclicks` | `$left` | |
| `$left` | `$minimizebox` | |
| `$minimizebox` | `$modelessdata` | |
| `$modelessdata` | `$proc` | |
| `$proc` | `$showgrid` | |
| `$showgrid` | `$sizetogrid` | |

### Tool Palette Attributes

There are two attributes set through the tool palette:
- `$backcolor` - the background color for the window
- `$backpattern` - the background pattern for the window

### Arrange Menu Attributes

The next set of attributes are the items from the Arrange menu:
- Show the grid (`$showgrid`)
- Align or size to the grid (`$aligntogrid`, `$sizetogrid`)
- Grid size (`$horzgrid`, `$vertgrid`, `$defaultsizes`)

### Start Field

The `$startfield` attribute contains the number of the first enterable field on the window. This lets you force that particular field to be the first field the cursor enters in the window without having to reorder all the fields.

## Report Header

The report header extends the report format object with the various report attributes that you can set through the Parameters dialog (Modify >> Parameters):

- Margins (`$topmargin`, `$leftmargin`, `$bottommargin`)
- Record spacing (`$recordspacing`)
- Repeat factor (`$repeatfactor`)
- Print horizontal pages (`$horzpages`)
- Label report options (`$islabel`, `$labelcount`, `$labelwidth`)
- Export format report (`$isexport`, `$exportformat`)

### Available Attributes

| | | |
|---|---|---|
| `$aligntogrid` | `$leftmargin` | `$showprinterpagesize` |
| `$bottommargin` | `$mainfile` | `$sizetogrid` |
| `$exportformat` | `$mainlist` | `$sorts` |
| `$horzgrid` | `$recordspacing` | `$topmargin` |
| `$horzpages` | `$repeatfactor` | `$vertgrid` |
| `$isexport` | `$showgrid` | |
| `$islabel` | | |
| `$islist` | | |
| `$labelcount` | | |
| `$labelwidth` | | |

### Sort and Data Attributes

The `$islist` attribute comes from the check box on the Sort fields dialog (Modify >> Sort Fields) that specifies that the report comes from a list instead of from the current report buffer or the CRB. The `$sorts` group contains any sort fields you've defined through the Sort fields dialog. The `$mainfile` and `$mainlist` attributes show the data file or list the report uses.

### Arrange Menu Attributes

The next set of attributes are the items from the Arrange menu:
- Show the grid (`$showgrid`)
- Align or size to the grid (`$aligntogrid`, `$sizetogrid`)
- Grid size (`$horzgrid`, `$vertgrid`)
- Whether to make the design window show the printer page width after taking margins into account (`$showprinterpagesize`); from the Arrange menu for reports only

## File Format Header

The file format header extends the file format object with three attributes set through the Modify menu (not relevant for client/server applications):

- The initial file mode in which to open the data file (`$filemode`) (set through the Modify >> Set File Mode menu item)
- The group of open indexes (`$indexes`) (set through the indexing of fields in the file format design window)
- The group of connected files (`$conns`) (set through the Modify >> Set Connections menu item)

### Available Attributes

| | |
|---|---|
| `$filemode` | `$conns` |
| `$indexes` | |

## File Format Data Header

The file format data header contains some attributes relating to the current values associated with an open data file (not relevant for client/server applications):

- The current file mode (`$filemode`)
- The default data file (`$ddata`)
- The CRB slot for the file format (`$slot`)

### Available Attributes

| | |
|---|---|
| `$filemode` | `$slot` |
| `$ddata` | |