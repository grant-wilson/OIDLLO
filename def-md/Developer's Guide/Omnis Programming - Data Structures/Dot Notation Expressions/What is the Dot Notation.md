Dot Notation Expressions

What is the Dot Notation?

The dot notation is a structured way to refer to any Omnis object in an expression.  You can refer to any
attribute of the object by name; you can make various tests on the object; and you can also execute certain
functions that operate on the object.

To use the dot notation effectively, you need to understand the object structure of Omnis.  The elements of
the dot notation are objects, groups of objects, and attributes of objects.  Omnis structures its objects in an
object tree, a hierarchical arrangement of objects that contain other objects.  The section below on the
Omnis object tree describes these relationships.

In addition to the objects, you need to understand how the types of objects relate to one another.  That is,
you do not only need to know that a pushbutton belongs to a certain window.  You also must understand
that a pushbutton is a kind of field object.  These relationships, which resemble an inheritance hierarchy
from object-oriented programming, show how the attributes of each type of object relate to the attributes of
other types of objects.  Understanding this attribute tree makes it easy to figure out what objects have what
attributes.  As well, Omnis gives you some elements of the expression language that tell you dynamically
whether an attribute is valid for a given kind of object.  Attributes have values that are themselves objects of
specific types; the object tree shows the types of the attribute objects.  Certain special attributes apply to
attributes as objects, such as the $cando attribute, which tells you whether you can evaluate a specific

attribute.  The section below on the Omnis attribute tree describes the attribute relationships and the
attribute structure of the different types of object.

In summary, the attribute tree reflects the type relationships between objects in Omnis, while the object tree
reflects the physical relationships between objects (what objects contain what other objects).

You can use the dot notation in various ways to access objects; in particular, you can use notation strings to
build objects dynamically at runtime.  For example, you can create dialogs or windows on demand rather
than in advance, and you can give the user an interface to do this without giving the user the full Omnis
design structure.  You can build a preferences dialog that lets the user control attributes of windows.  You
can add and remove objects from windows.

You can use a dot notation string in an Omnis expression anywhere you can use a variable or field.

