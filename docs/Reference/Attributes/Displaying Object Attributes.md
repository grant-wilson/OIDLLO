# Displaying Object Attributes

The Attribute Inspector displays the Omnis object tree and provides a visual interface for browsing and modifying object attributes. While there is no comprehensive list of all available attributes like with hash variables and constants, the Attribute Inspector allows you to navigate any level of the object hierarchy and copy the dot notation representation of an object path to the clipboard for use elsewhere in Omnis. The Attribute Inspector also enables you to change attribute values and save modifications to disk.

## Syntax

```omnis
$cinst.$objs.[objectname].$attribute
```

## Features

The Attribute Inspector provides the following capabilities:

- **Browse Object Tree**: Navigate through the complete Omnis object hierarchy to view all available attributes at any level
- **Copy Notation**: Copy the dot notation representation of any object path to the clipboard for use in code
- **Modify Values**: Change attribute values directly through the inspector interface
- **Persist Changes**: Save attribute modifications to disk

## Usage

To access the Attribute Inspector:

1. Open the inspector from the Tools menu or appropriate context menu
2. Navigate through the object tree to locate desired attributes
3. View or modify attribute values as needed
4. Save changes when modifications are complete

## Notes

Unlike hash variables (`#`) and constants (`k`), which can be enumerated in a list, object attributes must be explored through the Attribute Inspector's hierarchical interface. This reflects the dynamic and context-dependent nature of object attributes in Omnis.