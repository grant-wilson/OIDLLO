# Graph Object and Attribute Names

Each graph object or attribute is assigned a predefined name that can be used to identify it. Each name starts with the `$` character, contains no special characters, and is case-insensitive. For example, the attribute for the title of a graph is named `$title`.

## Object Name Prefixes

Most object names begin with `$o` representing the word "object". Objects are further identified by the next two characters of the object name depending on the type of graph to which they belong. The following prefixes are used for objects:

- `$o2d_` represents 2D graph objects
- `$o3d_` represents 3D graph objects
- `$opi_` represents pie chart objects

Some objects appear for all graph types. These are called common graph objects and do not use any prefix in their name. `$title` is a common graph object.

## Attribute Name Prefixes

Most attribute names begin with `$a` representing the word "attribute". Attributes are further identified by the next two characters of their name representing the type of graph or object to which they apply. The following prefixes are used for attributes:

- `$a_` represents common attributes
- `$asg_` represents series group attributes
- `$a2d_` represents 2D graph attributes
- `$a3d_` represents 3D graph attributes
- `$api_` represents pie chart attributes
- `$acm_` represents color model attributes
- `$asm_` represents High/Low/Open/Close or "Stock Market" attributes
- Other attributes include `$color_rgb`, `$visible`, `$text`, and `$locate` which refer to many object classes

## Attribute-to-Object Mapping

The object names help you identify which group of attributes control the appearance of objects in the group. The following table identifies the attributes that primarily control objects in each object group:

| Attribute name prefix | Object group |
|----------------------|--------------|
| `$a_` and `$asg_` | In general, all objects including the common graph objects |
| `$a2d_...` | Primarily `$o2d_` objects, but also some `$o3d_` objects |
| `$a3d_...` | Primarily `$o3d_` objects, but also some `$o2d_` objects |
| `$api_...` | `$opi_` objects |