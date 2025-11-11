# Error Handling

If `#ER=7`, the next action can be altered by changing `#ER`, so the SNA perform a tab command could be replaced by:

```omnis
Calculate #ER as 4
```

**Note:** You should use the message variables in preference to `#ER` and `#EM`, which exist for backwards compatibility with prior versions of Omnis. Using message variables results in much clearer code in your procedures.

# Graphics

Omnis Graphs is an external package made up of five elements:

- Extended Area
- Three External Commands: `Get graph attribute`, `Set graph attribute`, and `Get selected object`
- One External Function: `getgraph()`

An Omnis graph is a complex object that contains a set of graph detail objects that you identify with specific names. Each of these graph detail objects has a series of attributes, again identified by specific names. Most attributes have single values (numbers, strings, Booleans, or whatever); some are multi-valued, such as a color specified by the three color components red, green, and blue. Certain attributes have enumerated values that Omnis represents in the usual way with constants.

## Graph Data Lists

You supply data for the graphs in an Omnis list. This list can be single-dimensioned or multidimensional, depending on the graph you want to display. Certain details (risers in bar charts, slices in pie charts, and markers in scatter or line graphs) represent a part of the data you supply in the multidimensional list. The columns of the list result in series of detail objects, each member of which you identify with a group identifier. For example, in a bar chart, you may have four series of risers, each of which has five risers in series. You identify a particular riser detail by its series identifier and its group identifier.

## Setting Up a Graph

To display a graph, you must set up a graph object in an extended area field in a window.

**Important:** You must have the Graphs extension in your Omnis Extensions folder or the `GRAPHS.DLL` file in your Windows EXTERNAL directory to use graphics.

### Steps to Add a Graph

1. Add an extended area to the window through the window tool palette, then select the Graph line in the list to the side of the Attributes tool box
2. Make the List Name the name of the list of data to display in the graph
3. The list columns result in graph series. The rows in the list correspond to groups.

When you have data in the list and open the window in run mode, the window displays a graph with the default attributes set. You then set the attributes of the graph to whatever you want in procedures using the `Set graph attribute` command. Using the `Set graph attribute` command, you can set the `$a_graph_preset` attribute to change the style of the graph from Bars, Lines, Area, 3D, and special graph types. Not all graphs look correct unless the data in the list is sufficient for the chosen graph type. The graph is interactive, depending on the attributes you set; so you may need to get attributes back from the graph when the user takes some action in the field. You do this with the `Get graph attribute` command. To identify a selected object, use the `Get selected object` command.

**Note:** For details of external areas, see Building Windows. For the details of the graphics commands, please consult the Omnis Reference. The Reference has a separate chapter on the graphics attributes and object names as well, and also documents the graphics constants. Finally, please consult the online documentation file `O_GRAPH.PDF`, which you can read with Adobe Acrobat, for a complete description of the attributes.

## Attribute Expressions

The commands identify the graph by the window object name and field number within the object. You specify a graph expression using a dot notation similar to the notation you use in `Calculate` commands (see Omnis Programming—Data Structures), but these expressions are valid only within the graphics commands. You pass the expressions into the commands as quoted strings.

There are several possible attribute expressions:

- `$attribute` — an attribute that applies to a single object
- `$objname.$attribute` — an attribute that is not series or group dependent
- `$objname(SeriesID, *).$attribute` — an attribute that is series dependent
- `$objname(*, GroupID).$attribute` — a group dependent attribute
- `$objname(SeriesID, GroupID).$attribute` — a series and group dependent attribute

## Examples

### Setting Depth Mode

A simple example sets the depth mode of a graph. With this, you can give a two-dimensional graph a three-dimensional appearance (`kFalse` means normal, `kTrue` means 3D effects):

```omnis
Set graph attribute("W_TOUR_DIST", 1, "$a2d_depth_mode", kTrue)
```

### Setting Frame Color

A more complex example sets the color of the graph frame (the detail object that represents the axes of the graph separating the labels and titles from the data display):

```omnis
Set graph attribute("W_TOUR_DIST", 1, "$frame.$color_rgb", 30000, 0, 30000)
```

The `$color_rgb` attribute represents a color by the red, green, and blue values in a standard RGB color representation, the three integers following the attribute string.

### Getting Attribute Values

You can get the value or values for an attribute in the same way:

```omnis
Get graph attribute("W_TOUR_DIST", 1, "$a2d_depth_mode", LV_Depth_Mode)
```

This command sets the local variable `LV_Depth_Mode` to the current depth mode of the graph.

```omnis
Get graph attribute("W_TOUR_DIST", 1, "$frame.$color_rgb", LV_Red, LV_Green, LV_Blue)
```

This command sets the three local variables `LV_Red`, `LV_Green`, and `LV_Blue` to the current color values for the graph.