# Format Inheritance and Structure

The diagram represents inheritance relationships with a connecting line containing a triangle pointing at the parent from which the children inherit attributes. In the above diagram, for example, procedural formats and container formats inherit from formats.

## Format Attributes

The type of format (`$formattype`) tells you what kind of format you're dealing with. There are several attributes that represent version control information:

- Date you last modified the format (`$moddate`)
- Date you created the format (`$createdate`)
- Version of the format (`$version`)
- Disk size of the format (`$disksize`)
- Whether the format is protected or is external (`$protected`, `$external`)

All format types have format variables, and the format type thus has groups for the format variables (`$fvars`) and their definitions (`$fvardefs`). All format types (except menus) have a header (`$head`), and all format types (except menus) have a set of detail objects contained within the format object (`$objs`). All format types have a binary representation of the format (`$formatdata`), which you can assign to another format. The `$formatdata` attribute includes all the information in `$fvars`, `$head`, `$objs`, `$bobjs`, `$procs`, `$protected` and `$external`.

## Format Types

The tree structure of the format object types reflects the complex relationships between the different formats. The first level below the format type contains two types: the procedural format and the container format.

### Procedural Formats

Procedural formats have the `$procs` attribute, a group that contains the set of procedures associated with the format. Container formats have a group, `$objs`, that contains the details (see the section below on format details).

Procedural formats can be either menus or windows. The `$procs` group contains the procedures for the menu or window; the `$toolgroup` object contains the tool group for the menu or window (see the section on tool bars in Developing Client/Server Applications in Omnis). Menus have no additional attributes. Windows have the `$bobjs` group attribute that lists the background objects. File formats have an additional data header, `$datahead`; see the Headers section below.

### Container Formats

Container formats can be either header formats or searches. Header formats have the `$head` attribute, the format header; windows, file formats, and reports are all header formats. Searches have no additional attributes.

> **Note:** Format headers are actually three different types of object: file format header, window header, and report header. There is no overlap in their attributes. See the section on Headers below for details.

> **Note:** Windows inherit from both procedural formats and header formats; this is called multiple inheritance. While menus have procedures, they don't have objects or headers and so must be outside the container format tree. Although this may seem complex, it just represents the real-world relationships between the different kinds of objects.