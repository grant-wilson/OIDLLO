# Omnis Graphs External Commands

The Omnis Graphs External commands allow you to retrieve and set the attributes of components within a graph. Graphs are drawn on a window as extended area fields using the Graphit II external. The data for a graph is passed to the extended area via an Omnis list.

This documentation covers three related commands: `Get selected object`, `Get graph attribute`, and `Set graph attribute`.

---

## Get selected object

This command retrieves identifiers of a selected object within a graph, allowing you to write procedures that take action depending on what was selected.

**Platform:** All

**Parameters:**
- Window name
- Field number
- Object name
- Series and Group

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Get selected object ('window-name',field-number,object-name,series,group)
```

The graph is specified by the `window-name` it belongs to and its `field-number` (the field number of the extended area field), followed by the fields for the identifiers of the selected graphic object.

---

## Get graph attribute

This command retrieves the attributes of a graph.

**Platform:** All

**Parameters:**
- Window name
- Field number (of Extended area)
- Attribute name
- Field or list of fields

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Get graph attribute ('window-name',field-number,'attribute-name',field1[,field2]...)
```

The graph is specified by the `window-name` it belongs to and its `field-number` (the field number of the extended area field), followed by the attributes for the graph.

---

## Set graph attribute

This command sets a single attribute for an object within the specified graph. This could be its background color, the color and font style of a label, title, or legend, and so on.

**Platform:** All

**Parameters:**
- Window name
- Field number (of Extended area)
- Attribute name
- Value or list of values

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Set graph attribute ('window-name',field-number,'attribute-name',value1[,value2]...)
```

The graph is drawn within an Omnis Extended area field on a window. The graph is specified by the `window-name` it belongs to and its `field-number` (the field number of the extended area field). The attributes for the graph object are quoted, followed by the value or values for that attribute which are represented by the various graph constants. See chapter 4 in this manual for a complete list of graph constants.

**Example:**

To set the graph type, you could use:

```omnis
Set graph attribute ("MyWin",5,"$a_graph_preset",kGraphBars,kAbsolute)
; refers to field 5 on MyWin (an extended area with Graph loaded) and
; sets the graph type to Bar chart with absolute representation
```