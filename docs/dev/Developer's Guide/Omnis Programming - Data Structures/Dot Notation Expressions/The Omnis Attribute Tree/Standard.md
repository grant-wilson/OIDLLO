# Standard Object Type

The standard object type is an abstract type that serves as the root of the Omnis attribute tree. Every Omnis object is a kind of standard object and has all the standard attributes. All the objects in the subsections below inherit the standard attributes, though some attributes do not apply in certain situations. In practice, you use these attributes all the time in dot notation expressions on every kind of object.

## Standard Attributes

```omnis
$lib
$maxparms
$minparms
$name
$proc
$obj
$ref
$subtype
$sublen
$type
$wind

$attcount
$canassign
$cando
$canomit
$chaincount
$data
$desc
$fullname
$format
$group
$ident

$assign
$att
$chain
```

## Name and Description Attributes

The `$name` and `$desc` attributes give you the name and description of the item. Several kinds of Omnis objects let you enter descriptions of the object; for others, Omnis supplies a description or makes this attribute empty.

## Reference Attributes

The `$fullname` attribute contains the dot notation expression that refers to the object. This will vary depending on the particular object, since the notation is the path through the object tree and doesn't have anything to do with the type.

The `$ref` attribute supplies the reference to the object. The `$chaincount` attribute gives you the number of items in the reference chain for a reference to the object; the `$chain` method gives you the nth item in that chain. See the section on references below.

## Identifier Attribute

The `$ident` attribute applies to objects contained within a group of objects and is the unique identifier for the object within the group.

## Procedure Attribute

The `$proc` attribute identifies a procedure that contains the object, if any. For certain objects, such as local variables, this is the procedure that defines the object; for other objects, such as libraries or Omnis preferences, this is empty. For window headers, this contains the window initialization procedure; for window details, it contains the procedure for the detail; and for open window details, it contains a reference to the procedure for the detail.

## Container Attributes

The rest of the object properties are references to objects that contain the object: procedures, objects, formats, libraries, open data files, open windows, or groups can all contain objects of various sorts. To put it another way, these identify the owner of the object in the object tree.

## Type Attributes

The dot notation is self-describing: the `$type`, `$subtype`, and `$sublen` properties describe the type of the value of the dot notation expression to which you attach them. For character types, the `$sublen` identifies the maximum length of the string.

## Method Parameter Attributes

The `$minparms` and `$maxparms` are special attributes that apply to method attributes; you use them to determine how many parameters the methods require. This is useful if you are building the dot notation string automatically and need to check the parameters on the method call.

## Attribute Inspection

The `$attcount` attribute returns the number of attributes the object has; the `$att` method returns the nth attribute for the item. You can use these attributes to get a list of all the attributes of the object (as the Attribute Inspector does).

## Capability Attributes

The special attributes `$cando` and `$canomit` provide you with information about attributes of the object: whether you can evaluate the attribute (is the attribute valid for this object) or whether you can omit the attribute from the notation string (see below).

The `$canassign` attribute tells you whether you can assign a value to this object.