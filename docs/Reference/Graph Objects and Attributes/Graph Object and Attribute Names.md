Graph Object and Attribute Names

Each graph object or attribute is assigned a predefined name that can be used to identify it. Each name starts
with the "$" character, contains no special characters and is case-insensitive. For example, the attribute for
the title of a graph is named $title.

Most  object names begin with "$o" representing the word "object". Objects are further identified by the next
two characters of the object name depending on the type of graph to which they belong. The following
prefixes are used for objects.
n "$o2d_" represents 2D graph objects
n "$o3d_" represents 3D graph objects
n "$opi_" represent pie chart objects

Some objects appear for all graph types. These are called common graph objects and do not use any prefix
in their name. $title is a common graph object.

Most attribute names begin with "$a" representing the word "attribute". Attributes are further identified by
the next two characters of their name representing the type of graph or object to which they apply. The
following prefixes are used for attributes.
n "$a_" represents common attributes
n "$asg_" represents series group attributes
n "$a2d_" represents 2D graph attributes
n "$a3d_" represents 3D graph attributes
n "$api_" represents pie chart attributes
n "$acm_" represents color model attributes
n "$asm_" represents High/Low/Open/Close or "Stock Market" attributes
n Other attributes include $color_rgb, $visible, $text and $locate which refer to many object classes

The object names help you identify which group of attributes control the appearance of objects in the group.
The following table identifies the attributes that primarily control objects in each object group.

Attribute name prefix Object group
$a_ and $asg_
$a2d_...
$a3d_...
$api_...

In general, all objects including the common graph objects
Primarily $o2d_ objects, but also some $o3d_ objects
Primarily $o3d_ objects, but also some $o2d_ objects
$opi_ objects

