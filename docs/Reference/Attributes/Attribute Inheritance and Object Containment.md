âœ“ List directory . (19 files)

# Attribute Inheritance and Object Containment

Omnis Studio implements two fundamental hierarchies: an **attribute tree** and an **object tree**. The attribute tree defines the relationship between object attributes and how objects inherit attributes from their parent objects. The object tree defines the containment relationship between objectsâ€”which objects contain which other objects.

## Syntax

```omnis
AttributeInheritance -> ParentObject.Attributes -> ChildObject.Attributes
ObjectContainment -> ContainerObject -> ContainedObject
```

## Hierarchies

### Attribute Tree
The attribute tree shows inheritance relationships between object attributes:

- **Can assign**: N/A (conceptual structure)
- **Description**: Defines how child objects inherit and extend attributes from parent objects. For example, a Library inherits all Standard attributes and adds its own specific attributes.

### Object Tree
The object tree shows containment relationships between objects:

- **Can assign**: N/A (conceptual structure)
- **Description**: Defines which objects contain other objects. For example, a File Format object contains all File Format Field objects for that file.

## Examples

```omnis
; Standard attributes inherited by Library
Library.$name
Library.$version

; File Format contains File Format Fields
FileFormat.FieldList -> Field1, Field2, Field3
```

## Remarks

The organization of attribute groups in this documentation follows the attribute tree structure. For a complete description of the attribute tree and object containment hierarchies, refer to the Omnis Developer's Guide.